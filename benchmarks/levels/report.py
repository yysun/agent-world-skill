"""Recompute scores, hashes, matched preferences, production costs and judge costs."""
from pathlib import Path
import csv,itertools,json,sys,statistics as stats,hashlib
from collections import Counter,defaultdict
from datetime import datetime
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'verification'))
from validate import validate
from speech import pace
def read(name):return list(csv.DictReader((here/name).open()))
def save(name,rows):
    with (here/name).open('w') as out:
        w=csv.DictWriter(out,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def cost(group):
    seconds=(max(stamp(r['end']) for r in group)-min(stamp(r['start']) for r in group)).total_seconds()
    c=dict(threads=len(set(r['role'] for r in group)),turns=len(group),elapsed=round(seconds,3),active=round(sum(float(r['seconds']) for r in group),3))
    for k in ('fresh','cached','output','net','total'): c[k]=sum(int(r[k]) for r in group)
    assert c['net']==c['fresh']+c['output'] and c['total']==c['net']+c['cached']
    return c
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def aggregate():
    roles=read('roles.csv')
    assert len({(r['model'],r['effort']) for r in roles})==1
    checks=read('checks.csv')
    trials={r['trial']:r for r in checks}
    assert len(checks)==len(trials)==9
    tallies=defaultdict(float); rivals=defaultdict(float)
    scores=[]; prefs=[]; jury=[]
    orders=['123','321','231','132','312','213']
    for n,order in enumerate(orders,1):
        b=str((n+1)//2)
        ids=dict(zip('XYZ',[b+l for l in order]))
        name='J'+str(n)
        ballot=json.loads((here/'ballots'/(name+'.json')).read_text())
        hashes=(here/'ballots'/(name+'.txt')).read_text().splitlines()
        assert hashes==[trials[v]['sha256'] for v in ids.values()]
        assert set(ballot)==set('XYZ')|{'pairs'}
        assert set(ballot['pairs'])=={'XY','XZ','YZ'}
        jury.append(dict(judge=name,order=order,**cost([r for r in roles if r['trial']==name])))
        for c,trial in ids.items():
            entry=ballot[c]
            ratings=entry['scores']; tasks=entry['tasks']
            assert len(ratings)==5 and all(x in range(1,6) for x in ratings)
            assert len(tasks)==6 and set(tasks)<={0,1}
            scores.append(dict(judge=name,trial=trial,letter=c,**dict(zip(['accuracy','beginner','story','demo','pacing'],ratings)),score=sum(ratings)*4,tasks=sum(tasks),flags=len(entry['flags'])))
        for pair,choice in ballot['pairs'].items():
            assert choice in [*pair,'TIE']
            a,z=map(ids.get,pair)
            prefs.append(dict(judge=name,left=a,right=z,pick=ids.get(choice,'TIE')))
            for x,y in [(a,z),(z,a)]:
                points=.5 if choice=='TIE' else int(x==ids[choice])
                tallies[x]+=points
                rivals[x,y[-1]]+=points
    results=[]
    for name,check in trials.items():
        path=here/(name+'.md')
        assert hashfile(path)==check['sha256']
        info=validate(path)
        assert info['rewritten']==77 and info['prompts']==15
        assert sum(v[0]>135 for v in pace(path.read_text()))==int(check['expanded_over'])
        group=[r for r in roles if r['trial']==name]
        assert len([r for r in group if r['role']=='coordinator'])==1
        prod=cost(group)
        workers=cost([r for r in group if r['role']!='coordinator'])
        ballots=[r for r in scores if r['trial']==name]
        assert len(ballots)==2
        results.append(dict(trial=name,level=name[1],score=stats.mean(x['score'] for x in ballots),points=tallies[name],tasks=sum(x['tasks'] for x in ballots),flags=sum(x['flags'] for x in ballots),**prod,child_net=workers['net'],child_output=workers['output'],child_elapsed=workers['elapsed']))
    assert sum(tallies.values())==18
    summary=[]; matches=[]
    for i in '123':
        group=[r for r in results if r['level']==i];assert len(group)==3
        agg=dict(level=i,mean_score=round(stats.mean(r['score'] for r in group),2),points=sum(r['points'] for r in group),tasks=sum(r['tasks'] for r in group),flags=sum(r['flags'] for r in group))
        for k in ['elapsed','active','net','output','fresh','cached','total','threads','turns','child_net','child_output','child_elapsed']:agg[k]=stats.median(x[k] for x in group)
        for k in ['accuracy','beginner','story','demo','pacing']:agg[k]=round(stats.mean(r[k] for r in scores if r['trial'][1]==i),2)
        summary.append(agg)
    for a,b in itertools.combinations('123',2):
        votes=[rivals[block+a,b] for block in '123']
        matches.append(dict(first=a,second=b,block1=votes[0],block2=votes[1],block3=votes[2],first_points=sum(votes),second_points=6-sum(votes),first_blocks=sum(x>1 for x in votes),second_blocks=sum(x<1 for x in votes)))
    for name,rows in [('trials',results),('summary',summary),('scores',scores),('preferences',prefs),('matches',matches),('judges',jury)]:save(name+'.csv',rows)
    print((here/'summary.csv').read_text(),(here/'matches.csv').read_text())
    print('Position wins',Counter('tie' if x['pick']=='TIE' else 'first' if x['pick']==x['left'] else 'second' for x in prefs))
    print('Judges:',sum(r['net'] for r in jury),'net,',sum(r['total'] for r in jury),'total')
    print('Production:',sum(r['net'] for r in results),'net,',sum(r['total'] for r in results),'total')
if __name__=='__main__':aggregate()
