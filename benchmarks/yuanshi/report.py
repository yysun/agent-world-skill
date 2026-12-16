"""Compute comparisons offline, using only saved receipts and anonymous ballots."""
import csv,json,statistics as stats,sys,hashlib
from pathlib import Path
from datetime import datetime as dt
from blind import choices,orders,base
def save(name,rows):
 with (base/name).open('w') as h:
  w=csv.DictWriter(h,fieldnames=rows[0].keys(),lineterminator='\n')
  w.writeheader();w.writerows(rows)
with (base/'roles.csv').open() as h: roles=list(csv.DictReader(h))
assert len({(r['role'],r['turn']) for r in roles})==len(roles)
assert len({(r['model'],r['effort']) for r in roles})==1
for r in roles:
 assert int(r['fresh'])+int(r['output'])==int(r['net'])
 assert int(r['net'])+int(r['cached'])==int(r['total'])
def group(g):return [r for r in roles if r['group']==g]
A=group('archive');C=group('rerun')
B=[r for r in C if r['turn']=='1' and r['role']!='yuanverify']
assert len(A)==5 and len(B)==7
assert sum(int(r['images']) for r in B)==10
assert len(C)<=16
def elapsed(rows):
 return (dt.fromisoformat(max(r['end'] for r in rows))-dt.fromisoformat(min(r['start'] for r in rows))).total_seconds()
def cost(label,rows):
 return dict(stage=label,turns=len(rows),wall=round(elapsed(rows),3),summed=round(sum(float(r['seconds']) for r in rows),3),**{k:sum(int(r[k]) for r in rows) for k in ('fresh','cached','output','net','total')})
usage=[cost('original',A),cost('draft',B),cost('final',C)]
if len(C)>len(B):
 delta=cost('verification+repairs',[r for r in C if r not in B])
 delta['wall']=round(elapsed(C)-elapsed(B),3)
 usage.append(delta)
if group('judge'):usage.append(cost('judges',group('judge')))
save('usage.csv',usage)
for r in usage: print(*r.values())
if not (base/'ballots/3.json').exists():sys.exit()
vals=choices()
dims=['fidelity','comprehension','engagement','sequencing','execution']
rows=[];votes=[]
for j,order in enumerate(orders(vals),1):
 d=json.loads((base/'ballots'/f'{j}.json').read_text())
 assert set(d)==set('XYZ'[:len(order)])
 v=dict(judge=j,order=order)
 for letter,c in zip('XYZ',order):
  if len(sys.argv)>1: assert (Path(sys.argv[1])/f'j{j}'/(letter+'.md')).read_bytes()==vals[c]
  scores=d[letter]['scores']
  assert len(scores)==5
  for i,marks in enumerate(scores,1):
   assert len(marks)==5 and all(type(x)==int and 1<=x<=5 for x in marks)
   rows.append(dict(judge=j,letter=letter,stage=c,story=i,**dict(zip(dims,marks)),total=sum(marks)*4))
  v[c]=sum(map(sum,scores))*.8
 votes.append({k:round(v[k],2) if k in vals else v[k] for k in ['judge','order',*vals]})
save('scores.csv',rows);save('votes.csv',votes)
def mean(c,i):
 rs=[r for r in rows if r['stage']==c and (not i or r['story']==i)]
 return dict(stage=c,story=i or 'all',**{k:round(stats.mean(r[k] for r in rs),2) for k in [*dims,'total']})
summaries=[mean(c,i) for c in vals for i in range(6)]
save('quality.csv',summaries)
for row in summaries:
 if row['story']=='all':print(row)
assert len(group('judge'))==3 and all(r['images']=='5' for r in group('judge'))
if len(sys.argv)>2:
 for line in (base/'inputs.sha256').read_text().splitlines():
  digest,name=line.split('  ',1)
  p=Path(sys.argv[2]) if name.endswith('.html') else Path(sys.argv[1])/'inputs'
  assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest,name
 print('Verified inputs and anonymous review copies.')
