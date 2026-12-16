"""Reproduce the four-way comparison from the frozen trials and six ballots."""
import csv, json, re
from collections import defaultdict
from datetime import datetime
from hashlib import sha256
from statistics import median,mean
from blind import order,letters,refs,src,check
from handoff import base,questions,require_coverage

def read(p):
    with p.open() as f:return list(csv.DictReader(f))

def write(name,rows):
    if not rows:return
    with (base/name).open('w') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def duration(rs):
    def parse(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
    return (parse(max(r['end'] for r in rs))-parse(min(r['start'] for r in rs))).total_seconds()

def costs(rs):
    result={'turns':len(rs),'seconds':round(sum(float(r['seconds']) for r in rs),3)}
    result.update({k:sum(int(r[k]) for r in rs) for k in ['fresh','cached','output','net','total']})
    assert result['net']==result['fresh']+result['output']
    assert result['total']==result['net']+result['cached']
    assert all((r['model'],r['effort'])==('gpt-6.3-astra','high') for r in rs)
    return result

def prior(m,b):
    code=str(refs[m][b-1])
    folder='shiqu-research' if m=='D' else 'shiqu'
    records=read(base.parent/folder/'roles.csv')
    roles=[r for r in records if r['agent'][2:4]==code and r['agent'][-1] in 'prac']
    assert len(roles)==(4 if m=='D' else 3)
    stats=costs(roles)
    old=next(x for x in read(base.parent/'shiqu-research/usage.csv') if x['review']==code and x['stage']==('joined' if m=='D' else 'raw'))
    for k in stats:
        if k!='turns':assert stats[k]==float(old[k])
    span=duration(roles) if m!='D' else ''
    return dict(method=m,block=b,answer=code,wall=span,**stats)

check()
receipts=read(base/'roles.csv')
judge=[r for r in receipts if r['group']=='judge']
prod=[r for r in receipts if r['group']=='production']
cost=[]
for b in range(1,4):
    cost.extend(prior(m,b) for m in refs)
    rs=[r for r in prod if r['role'].startswith(f'sv{b}')]
    cost.append(dict(method='E',block=b,answer=b,wall=duration(rs),**costs(rs)))
    assert len(rs)<=16
    assert [r['role'][3:] for r in rs[:6]]==list('ptrcev')
    assert int(rs[0]['web'])<=4
    assert all(int(x['web'])==0 for x in rs[1:])
    assert all(int(rs[i]['images'])==13 for i in [2,4,5])
    assert max(r['end'] for r in rs[1:3])<rs[3]['start']
    d=base/str(b)
    names=['text-questions','art-questions','recovery']
    assert questions(d,names)[0]==(d/'concerns.md').read_text()
    text,ids=questions(d,names+['new'])
    assert text==(d/'all.md').read_text()
    require_coverage(ids,(d/'decisions.md').read_text())
    print(b,len(ids),'questions')
    def verify(source,stampfile,audit,editor,verifier):
        stamp,digest=(d/stampfile).read_text().split()
        raw=(d/source).read_bytes()
        assert editor['role'].endswith('e') and verifier['role'].endswith('v')
        assert editor['end']<=stamp<verifier['start']
        assert sha256(raw).hexdigest()==digest
        verdict=(d/audit).read_text()
        assert digest in verdict
        require_coverage(ids,verdict)
        return raw,verdict
    raw,status=verify('draft.md','freeze.txt','audit.md',rs[4],rs[5])
    if (d/'corrected.md').exists():
        raw,status=verify('corrected.md','revision.txt','recheck.md',rs[-2],rs[-1])
    assert (d/'review.md').read_bytes()==raw and status.startswith('PASS')
    print(b,rs[-1]['role'],status.splitlines()[0])
write('usage.csv',cost)
assert len(judge)==6 and all(int(r['images'])==13 for r in judge)
write('batch.csv',[dict(group=name,wall=duration(group),**costs(group)) for name,group in [('production',prod),('judging',judge)]])
dims=['fidelity','coherence','engagement','pacing','actionable']
scores,votes,issues=[],[],[]
for j in range(1,7):
    block=(j+1)//2
    data=json.loads((base/'ballots'/f'{j}.json').read_text())
    assert set(data)==set(letters)
    totals={}
    for code,m in zip(letters,order(j)):
        matrix=data[code]['scores']
        assert len(matrix)==6
        for n,row in enumerate(matrix,1):
            assert len(row)==5 and all(type(x)==int and 1<=x<=5 for x in row)
            scores.append(dict(judge=j,block=block,method=m,story=n,**dict(zip(dims,row)),score=4*sum(row)))
        totals[m]=mean(4*sum(row) for row in matrix)
        for field in ('flags','conflicts'):
            for issue in data[code][field]:
                quote=issue.get('quote','')
                issues.append(dict(judge=j,block=block,method=m,type=field,story=issue['story'],quote=quote,
                                    match=quote in src(m,block).read_text() if quote else '',reason=issue['reason']))
    votes.append(dict(judge=j,order=order(j),**{k:round(totals[k],3) for k in 'ABDE'},
                      highest=' '.join(m for m in totals if totals[m]==max(totals.values()))))
write('votes.csv',votes)
write('scores.csv',scores)
write('issues.csv',issues)
summary=[]
for m in 'ABDE':
    for b in ['all',1,2,3]:
        select=lambda r:r['method']==m and (b=='all' or r['block']==b)
        results=list(filter(select,scores))
        expenses=list(filter(select,cost))
        summary.append(dict(method=m,block=b,**{k:round(mean(r[k] for r in results),2) for k in ['score']+dims},
                       **{k:median(r[k] for r in expenses) for k in ['turns','seconds','output','net','total']}))
write('summary.csv',summary)
for m in 'ABD':
    print('E vs',m,'wins ties losses',*[sum(fn(r['E'],r[m]) for r in votes) for fn in [lambda x,y:x>y,lambda x,y:x==y,lambda x,y:x<y]])
stages=[]
for b in range(1,4):
    rs=[r for r in prod if r['role'].startswith(f'sv{b}')]
    for i,stage in enumerate(['planner','text','visual','omissions','editor','verification','repair_and_recheck']):
        part=rs[i:] if i==6 else rs[i:i+1]
        if part:stages.append(dict(block=b,stage=stage,**costs(part)))
write('stages.csv',stages)
by_story=[]
for m in 'ABDE':
    for i in range(1,7):
        subset=[r for r in scores if r['method']==m and r['story']==i]
        by_story.append(dict(method=m,story=i,**{k:round(mean(r[k] for r in subset),2) for k in ['score']+dims}))
write('stories.csv',by_story)
if (base/'checksums.txt').exists():
    for line in (base/'checksums.txt').read_text().splitlines():
        digest,name=line.split('  ',1)
        assert sha256((base/name).read_bytes()).hexdigest()==digest,name
panels=read(base/'panels.csv')
assert [sum(int(row[k]) for row in panels) for k in panels[0] if k!='story']==[44,45,46,43]
for b in (1,2,3):
    d=base/str(b)
    chapters=(d/'review.md').read_text().split('## ')[1:]
    assert len(chapters)==6
    for row,chapter in zip(panels,chapters):
        assert row['story'] in chapter.splitlines()[0]
        assert row[f'trial{b}']+'幅' in chapter
    before=(d/'draft.md').read_text().splitlines()
    after=(d/'review.md').read_text().splitlines()
    assert len(before)==len(after)
    assert [i for i,(a,c) in enumerate(zip(before,after),1) if a!=c]==[[3,35],[],[5]][b-1]
