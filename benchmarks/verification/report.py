"""Check the actual handoffs and compute matched comparisons from receipts and ballots."""
from handoff import roles, base, digest,questions,covered
from blind import order
from validate import validate
import csv,json,itertools
from datetime import datetime
from statistics import median,mean
from collections import Counter

def save(name,rows):
    if not rows:return
    with (base/(name+'.csv')).open('w') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

log=roles()
assert len({(r['model'],r['effort']) for r in log})==1
def cost(group):
    delta=datetime.fromisoformat(group[-1]['end'].replace('Z','+00:00'))-datetime.fromisoformat(group[0]['start'].replace('Z','+00:00'))
    c=dict(turns=len(group),elapsed=round(delta.total_seconds(),3),active=round(sum(float(r['seconds']) for r in group),3))
    for key in ['fresh','cached','output','net','total']:
        c[key]=sum(int(r[key]) for r in group)
    assert c['net']==c['fresh']+c['output'] and c['total']==c['net']+c['cached']
    return c

def assess(l):
    d=base/l
    rs=[r for r in log if r['role'].startswith('tu'+l)]
    assert ''.join(r['role'][-1] for r in rs) in ['pwrwv','pwrwvwv'],l
    assert all(a['end']<=b['start'] for a,b in zip(rs,rs[1:]))
    for i,v in [(1,'v1'),(3,'frozen'),(5,'revision')]:
        if i>=len(rs):break
        stamp,h=(d/(v+'.txt')).read_text().split()
        assert rs[i]['end']<=stamp<=rs[i+1]['start']
        assert h==digest(d/(v+'.md'))
        validate(d/(v+'.md'))
        if i==1:continue
        verdict=d/('audit.md' if i==3 else 'recheck.md')
        s=verdict.read_text()
        assert h in s and s.splitlines()[0] in ('PASS','FAIL')
        ids=questions(d,['checks.md'])[1]
        covered(ids,verdict)
        if i==3:
            covered(ids,d/'changes.md')
            assert questions(d,['wq.md','rq.md','extra.md','new.md'])[0]==(d/'checks.md').read_text()
            if len(rs)==7:assert s.startswith('FAIL')
    assert digest(base/(l+'.md'))==h
    stats=validate(base/(l+'.md'))
    assert stats['rewritten']==77
    return dict(code=l,approved=s.startswith('PASS'),questions=len(ids),repairs=int(len(rs)==7),words=stats['words'],peak=stats['peak'],**cost(rs),sha256=h)

def ballot(k):
    data=json.loads((base/'ballots'/(k+'.json')).read_text())
    receipt=[r for r in log if r['role']=='tu'+k]
    assert len(receipt)==1 and int(receipt[0]['web'])==0
    assert set(data)=={'X','Y','Z','pairs'}
    assert set(data['pairs'])=={'XY','XZ','YZ'}
    labels=dict(zip('XYZ',order(k)))
    assert (base/'ballots'/(k+'.txt')).read_text().splitlines()==[digest(base/(k[0]+m+'.md')) for m in labels.values()]
    for x,m in labels.items():
        r=data[x]
        assert len(r['scores'])==5 and all(1<=v<=5 and type(v)==int for v in r['scores'])
        assert len(r['tasks'])==6 and all(v in (0,1) for v in r['tasks'])
        scores.append(dict(judge=k,script=k[0]+m,position=x,score=sum(r['scores'])*4,**dict(zip(dims,r['scores'])),walkthroughs=sum(r['tasks']),flags=len(r['flags'])))
    for pair,x in data['pairs'].items():
        assert x in [*pair,'TIE'],x
        a,b=sorted(labels[c] for c in pair)
        winner=labels.get(x,'tie')
        points=0.5 if winner=='tie' else float(winner==a)
        votes.append(dict(judge=k,order=order(k),pair=a+b,winner=winner,first_points=points))
        totals[k[0]+a]+=points
        totals[k[0]+b]+=1-points

dims=['accuracy','usability','story','feasibility','pacing']
scores=[];votes=[];totals=Counter()
def compute():
    trials=[assess(i+m) for i in '123' for m in 'abc' if (base/(i+m+'.md')).exists()]
    for i in '123':
        for j in '12':
            k=i+'j'+j
            if (base/'ballots'/(k+'.json')).exists():ballot(k)
    summary=[]
    for t in trials:
        rs=[s for s in scores if s['script']==t['code']]
        t.update(points=totals[t['code']],mean_score=mean(s['score'] for s in rs) if rs else '',walkthroughs=sum(s['walkthroughs'] for s in rs))
    for m in 'abc':
        rows=[t for t in trials if t['code'][-1]==m]
        if not rows:continue
        s=[x for x in scores if x['script'][1]==m]
        summary.append(dict(version=m,n=len(rows),approved=sum(t['approved'] for t in rows),repairs=sum(t['repairs'] for t in rows),points=sum(t['points'] for t in rows),walkthroughs=sum(x['walkthroughs'] for x in s),flags=sum(x['flags'] for x in s),**{key:round(mean(x[key] for x in s),3) if s else '' for key in ['score']+dims},**{key:median(t[key] for t in rows) for key in ['elapsed','active','output','net','total']}))
    pairs=[]
    if len(votes)==18:
        for pair in ('ab','ac','bc'):
            per=[sum(v['first_points'] for v in votes if v['pair']==pair and v['judge'][0]==i) for i in '123']
            pairs.append(dict(pair=pair,first=sum(per),second=6-sum(per),first_block_wins=sum(x>1 for x in per),second_block_wins=sum(x<1 for x in per),split=per.count(1)))
        assert len(trials)==9 and len(scores)==18 and len({order(k['judge']) for k in votes})==6
        assert sum(r['points'] for r in summary)==18
        assert len(log)==sum(t['turns'] for t in trials)+6
    for name,data in [('trials',trials),('votes',votes),('results',summary),('scores',scores),('pairs',pairs)]:save(name,data)
    print(len(trials),'trials,',len(scores),'script ratings,',len(votes),'pair preferences')
    if (base/'checksums.txt').exists():
        for line in (base/'checksums.txt').read_text().splitlines():
            h,f=line.split('  ',1)
            assert digest(base/f)==h,f
if __name__=='__main__':compute()
