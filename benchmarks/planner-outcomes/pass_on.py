from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import csv,sys,re
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'yuanshi-extraction'))
from extract import collect,require_coverage
sys.path.pop(0)
def put(p,s):
    if p.exists():assert p.read_bytes()==s,p
    else:p.write_bytes(s)
def transfer(d,new=False):
    n=int(re.search(r'OWNERS\s+(\d+)',(d/'plan.md').read_text()).group(1))
    items=['q'+str(i) for i in range(1,n+1)]+['missing']+(['new'] if new else [])
    return collect([(key,(d/(key+'.md')).read_text()) for key in items])
def rows():
    return list(csv.DictReader((base/'roles.csv').open()))
def run(d):
    roles=[r for r in rows() if r['role'].startswith('op'+d.name)]
    end=roles[-1]['role'][5:]
    text,ids=transfer(d)
    put(d/'all.md',text.encode())
    if end=='r':
        print(d.name,len(ids),'ready for editor')
        return
    text,ids=transfer(d,True)
    put(d/'checks.md',text.encode())
    require_coverage(ids,(d/'decisions.md').read_text())
    revision=(d/'corrected.md').exists()
    a,b,c,f=('corrected.md','revision.md','revision.txt','recheck.md') if revision else ('draft.md','frozen.md','freeze.txt','audit.md')
    raw=(d/a).read_bytes()
    digest=sha256(raw).hexdigest()
    if end=='e':
        assert all(r['end']<=roles[-1]['end'] for r in roles)
        put(d/b,raw)
        (d/b).chmod(0o444)
        if not (d/c).exists():
            (d/c).write_text(datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')+' '+digest+'\n')
        print(d.name,len(ids),digest)
        return
    assert end=='v' and (d/b).read_bytes()==raw
    verdict=(d/f).read_text()
    assert digest in verdict
    require_coverage(ids,verdict)
    good=verdict.startswith('PASS')
    print(d.name,verdict[:6],len(ids))
    if good or revision:put(d/'review.md',raw)
if __name__=='__main__':
    for lane in sys.argv[1:]:run(Path('/private/tmp/awop')/lane)
