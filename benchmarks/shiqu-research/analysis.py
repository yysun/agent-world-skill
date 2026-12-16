"""Derive role costs, votes and per-story scores from anonymized files and usage receipts."""
from pathlib import Path
from collections import Counter, defaultdict
import csv, json, statistics, itertools, re
from datetime import datetime
root=Path(__file__).resolve().parent
prior=root.parent/'shiqu'
orders=['41 24 72 58','16 95 33 63','64 51 87 29']
methods={n:c for c,nums in zip('ABCD',('41 33 87','72 16 29','58 95 64','24 63 51')) for n in nums.split()}
dimensions=['accuracy','narrative','engagement','pacing','actionable']
fields=['seconds','fresh','cached','output','net','total']
def write(file,rows):
 if not rows:return
 with (root/file).open('w') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def read(p):
 with p.open() as f:return list(csv.DictReader(f))
def costs():
 roles=read(root/'roles.csv')
 prev={r['review']:r for r in read(prior/'usage.csv')}
 def aggregate(rs):
  t={k:round(sum(float(r[k]) for r in rs),3) if k=='seconds' else sum(int(r[k]) for r in rs) for k in fields}
  assert t['net']==t['fresh']+t['output'] and t['net']+t['cached']==t['total']
  return t
 rows=[]
 for i,seq in enumerate(orders,1):
  for n in seq.split():
   c=methods[n]
   if c=='D':
    rs=[r for r in roles if r['agent'][2:4]==n and r['agent'][-1] in 'pra']
    if len(rs)!=3:continue
    d=aggregate(rs)
    span=(datetime.fromisoformat(max(r['end'] for r in rs))-datetime.fromisoformat(min(r['start'] for r in rs))).total_seconds()
   else:d=aggregate([prev[n]]);span=float(prev[n]['wall'])
   joins=[r for r in roles if r['agent']=='rx'+n+'c']
   for stage in ('raw','joined'):
    if stage=='joined' and not joins: continue
    report=d if stage=='raw' else aggregate([d,*joins])
    rows.append(dict(block=i,method=c,review=n,stage=stage,**report,rawWall=span,withinBudget=report['seconds']<=480 and report['net']<=160000 and report['output']<=12000))
 write('usage.csv',rows)
 return rows
def score():
 scores=[];votes=[];flags=[];seen=defaultdict(set)
 for stage,tag in [('raw','r'),('joined','f')]:
  for j in range(1,7):
   order=orders[(j-1)//2].split()[::1 if j%2 else -1]
   path=root/'ballots'/f'{tag}{j}.json'
   if not path.exists():continue
   d=json.loads(path.read_text())
   assert set(d)==set('XYZW'),path
   sums={}
   for k,n in zip('XYZW',order):
    c=methods[n]
    a=d[k]['scores']
    assert len(a)==6 and all(len(row)==5 and all(type(x)==int and 1<=x<=5 for x in row) for row in a)
    for t,row in enumerate(a,1):
     scores.append(dict(stage=stage,judge=j,label=k,method=c,review=n,story=t,**dict(zip(dimensions,row)),total=sum(row)))
    sums[c]=sum(map(sum,a))
    for field in ('flags','conflicts'):
     for x in d[k][field]:
      assert 1<=int(x['story'])<=6
      flags.append(dict(stage=stage,judge=j,method=c,review=n,story=x['story'],type=field,quote=x.get('quote',''),reason=x['reason']))
      seen[stage,c,field].add((n,int(x['story'])))
   votes.append(dict(stage=stage,judge=j,order=' '.join(order),**{k:sums[k] for k in 'ABCD'},**{l+'over'+r:(1 if sums[l]>sums[r] else 0 if sums[l]<sums[r] else .5) for l,r in itertools.combinations('ABCD',2)}))
 write('scores.csv',scores);write('votes.csv',votes);write('issues.csv',flags)
 return scores,votes,seen
if __name__=='__main__':
 runs=costs()
 scores,votes,seen=score()
 summary=[]
 for stage in ('raw','joined'):
  for c in 'ABCD':
   dat=[r for r in runs if r['method']==c and r['stage']==stage]
   marks=[s for s in scores if s['method']==c and s['stage']==stage]
   if len(dat)!=3:continue
   out={'stage':stage,'method':c,**{k:statistics.median(r[k] for r in dat) for k in fields}}
   if len(marks)==36:
    out.update(quality=round(statistics.mean(m['total'] for m in marks)*4,2),**{k:round(statistics.mean(r[k] for r in marks),3) for k in dimensions},conflicts=len(seen[stage,c,'conflicts']),flags=len(seen[stage,c,'flags']))
   summary.append(out)
 if len(scores)==288:write('summary.csv',summary)
 print(len(runs),'cost rows,',len(votes),'ballots')
 for x in summary:print(x)
