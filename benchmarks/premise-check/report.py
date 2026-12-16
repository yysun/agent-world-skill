"""Recalculate from archived receipts, handoffs and anonymous ballots."""
from pass_on import base,rows,sha256,csv,datetime,transfer,require_coverage,re
from blind import order,prior,submission
from statistics import mean,median
import json
def save(name,items):
    if not items:return
    with (base/name).open('w') as out:
        writer=csv.DictWriter(out,fieldnames=list(items[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
def span(group):
    def time(s):
        return datetime.fromisoformat(s.replace('Z','+00:00'))
    return round((max(time(r['end']) for r in group)-min(time(r['start']) for r in group)).total_seconds(),3)
def usage(group):
    d=dict(turns=len(group),seconds=round(sum(float(r['seconds']) for r in group),3),wall=span(group))
    for k in ['fresh','cached','output','net','total']:
        d[k]=sum(int(r[k]) for r in group)
    assert d['fresh']+d['output']==d['net']
    assert d['net']+d['cached']==d['total']
    return d
for v in ['candidate','control']:
    lines=(base/('replay-'+v+'.md')).read_text().splitlines()
    assert [' '.join(x.split()[:2]) for x in lines]==(base/'key.txt').read_text().splitlines()
candidate=(base/'candidate.txt').read_text()
control=(base/'control.txt').read_text()
assert len(candidate.encode('utf-16-le'))//2 < 8000
assert (base/'agent-world/SKILL.md').read_text().endswith(candidate)
assert candidate.split('### Independent verification')[0]==control.split('### Independent verification')[0]
assert candidate.split('### Review loop')[1]==control.split('### Review loop')[1]
assert 'Check question premises against sources. Reject unsupported claims despite consensus.' in (base/'verify.md').read_text() and 'Check question premises against sources. Reject unsupported claims despite consensus.' in candidate
log=rows()
production=[r for r in log if r['group']=='production']
archive=[r for r in csv.DictReader((prior/'roles.csv').open()) if r['group']=='production' and r['role'][4]=='a']
log+=archive
assert len(set((r['model'],r['effort']) for r in log))==1
prod=[r for r in log if r['group']=='production']
judges=[r for r in log if r['group']=='judge']
trials=[]; stages=[]; ratings=[]; votes=[]; issues=[]; stats=[]
dims=['fidelity','coherence','engagement','pacing','actionability']
def frozen(folder,group,second=False):
    doc,stampfile,report=('corrected.md','revision.txt','recheck.md') if second else ('draft.md','freeze.txt','audit.md')
    stamp,digest=(folder/stampfile).read_text().split()
    raw=(folder/doc).read_bytes()
    assert sha256(raw).hexdigest()==digest
    edits=[r for r in group if r['role'].endswith('e') and r['end']<=stamp]
    checks=[r for r in group if r['role'].endswith('v') and r['start']>stamp]
    assert len(edits)==1+int(second) and checks
    assert edits[-1]['end']<=stamp
    assert all(r['end']<=stamp or r['start']>stamp for r in group)
    assert int(checks[0]['turn'])==1+int(second)
    assert edits[-1]['end']<=stamp<checks[0]['start']
    if second:
        assert group[-1]==checks[0]
        initial=next(r for r in group if r['role'].endswith('v'))
        assert initial['end']<=edits[-1]['start']
    verdict=(folder/report).read_text()
    assert digest in verdict and verdict.splitlines()[0].strip() in ("PASS","FAIL")
    return raw,verdict
def assess(code):
    is_old=code[-1]=='a'
    group=[r for r in prod if r['role'].startswith(('op' if is_old else 'pc')+code)]
    folder=(prior if is_old else base)/code
    n=int(code[0])
    k=int(re.search(r'OWNERS\s+(\d+)',(folder/'plan.md').read_text()).group(1))
    assert group[0]['role'].endswith('p')
    assert len(group)<=16 and int(group[0]['web'])<=4 and all(int(r['web'])==0 for r in group[1:])
    assert k==(2 if n==6 else 5)
    first=[r for r in group if int(r['turn'])==1]
    workers=[r for r in first if r['role'][5]=='w']
    assert len(workers)==k and first[0]['end']<=min(r['start'] for r in workers)
    recovery=next(r for r in first if r['role'].endswith('r'))
    editor=next(r for r in first if r['role'].endswith('e'))
    verifier=next(r for r in first if r['role'].endswith('v'))
    if not is_old:
        assert 'premise' in verifier['observed'],code
        assert (folder/'route.txt').read_bytes()==(prior/(code[:2]+'a')/'route.txt').read_bytes()
        assert 'engine' in first[0]['observed']
        assert sum(int(r['images']) for r in workers)>=(5 if n==5 else 13)
        assert first[0]['role']=='pc'+code+'p'
        assert len([r for r in group if r['role'].endswith('v')])<=2
    assert max(r['end'] for r in workers)<=recovery['start']<recovery['end']<=editor['start']
    assert all(int(r['images'])>=(5 if n==5 else 13) for r in [editor,verifier])
    assert transfer(folder)[0]==(folder/'all.md').read_text()
    text,ids=transfer(folder,True)
    assert text==(folder/'checks.md').read_text()
    require_coverage(ids,(folder/'decisions.md').read_text())
    raw,verdict=frozen(folder,group)
    require_coverage(ids,verdict)
    firstpass=verdict.startswith('PASS')
    if not firstpass:
        raw,verdict=frozen(folder,group,True)
        require_coverage(ids,verdict)
    assert raw==(folder/'review.md').read_bytes()
    for text in [raw.decode(),(folder/'plan.md').read_text(),(folder/'tests.md').read_text()]:
        assert len(re.findall('[一-鿿]',text))>len(re.findall('[a-zA-Z]',text)),code
    trials.append(dict(code=code,owners=k,questions=len(ids),firstpass=firstpass,verified=verdict.startswith('PASS'),**usage(group)))
    for name,stage in [('planner',first[:1]),('specialists',workers),('omissions',[recovery]),('editor',[editor]),('verification',[verifier]),('repair',[r for r in group if r['start']>verifier['end']])]:
        if stage:stages.append(dict(code=code,stage=name,**usage(stage)))
def score(code):
    group=[r for r in judges if r['role']=='pc'+code]
    assert len(group)==1 and int(group[0]['images'])>=(13 if code[0]=='6' else 5)
    for m in 'av':
        assert max(r['end'] for r in prod if r['role'][2:5]==code[:2]+m)<=group[0]['start']
    data=json.loads((base/'ballots'/(code+'.json')).read_text())
    assert set(data)==set('XY')
    hashes=(base/'ballots'/(code+'.txt')).read_text().splitlines()
    assert hashes==[sha256(submission(code[:2]+m)).hexdigest() for m in order(code)]
    results={}
    for pos,m in zip('XY',order(code)):
        answer=code[:2]+m
        values=data[pos]['scores']
        assert len(values)==int(code[0])
        for i,row in enumerate(values,1):
            assert len(row)==5 and all(type(v)==int and 1<=v<=5 for v in row)
            ratings.append(dict(judge=code,answer=answer,position=pos,story=i,**dict(zip(dims,row)),score=4*sum(row)))
        results[m]=mean(4*sum(row) for row in values)
        for field in ['flags','conflicts']:
            for issue in data[pos][field]:
                quote=issue.get('quote','')
                issues.append(dict(judge=code,answer=answer,story=issue['story'],field=field,quote=quote,exact=quote in submission(answer).decode() if quote else '',reason=issue['reason']))
    votes.append(dict(judge=code,order=order(code),**{k:round(results[k],3) for k in 'av'},best=''.join(k for k in 'av' if results[k]==max(results.values()))))
for n in '56':
    for i in '123':
        block=n+i
        if not (base/(block+'v')).exists():continue
        for m in 'av':assess(block+m)
        for j in '12':
            code=block+'j'+j
            if (base/'ballots'/(code+'.json')).exists():score(code)
    for m in 'av':
        group=[trial for trial in trials if trial['code'][0]==n and trial['code'][-1]==m]
        scores=[r for r in ratings if r['answer'][0]==n and r['answer'][-1]==m]
        if not scores:continue
        values={k:round(mean(r[k] for r in scores),3) for k in ['score']+dims}
        costs={k:median(r[k] for r in group) for k in ['owners','turns','seconds','wall','net','output','total']}
        stats.append(dict(case=n,condition=m,trials=len(group),**values,**costs))
for r in trials:
    scores=[s['score'] for s in ratings if s['answer']==r['code']]
    r['score']=round(mean(scores),3) if scores else ''
for name,data in [('trials',trials),('stages',stages),('scores',ratings),('votes',votes),('issues',issues),('results',stats)]:
    save(name+'.csv',data)
save('batch.csv',[dict(group=label,**usage(group)) for label,group in [('archived',archive),('production',production),('judging',judges),('replay',[r for r in log if r['group']=='replay'])] if group])
if (base/'checksums.txt').exists():
    assert len(trials)==12 and len(votes)==12 and len(ratings)==132
    assert all(sum(v['order']=='av' for v in votes if v['judge'].startswith(n))==3 for n in '56')
    assert sum(int(r['turns']) for r in trials if r['code'].endswith('v'))==len(production)
    for line in (base/'checksums.txt').read_text().splitlines():
        h,name=line.split('  ',1)
        assert sha256((base/name).read_bytes()).hexdigest()==h,name
print(len(trials),'trials,',len(votes),'ballots,',len(ratings),'ratings')
