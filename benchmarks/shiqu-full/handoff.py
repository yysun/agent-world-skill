"""Replay the skill's handoffs using the original coverage checks."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import csv,sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'yuanshi-extraction'))
from extract import collect,require_coverage
def put(p,s):
    if p.exists():assert p.read_bytes()==s,p
    else:p.write_bytes(s)
def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')
def questions(d,names):
    return collect([(n,(d/(n+'.md')).read_text()) for n in names])
if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in sys.argv[2:]:
        folder=root/key
        rows=[r for r in csv.DictReader((base/'roles.csv').open()) if r['role'].startswith('sv'+key)]
        last=rows[-1]['role'][3:]
        names=['text-questions','art-questions','recovery']
        txt,ids=questions(folder,names)
        put(folder/'concerns.md',txt.encode())
        if last=='c':
            print(key,len(ids),'for editor')
            continue
        txt,ids=questions(folder,names+['new'])
        put(folder/'all.md',txt.encode())
        require_coverage(ids,(folder/'decisions.md').read_text())
        revision=(folder/'corrected.md').exists()
        source,copy,stampfile,check=('corrected.md','revision.md','revision.txt','recheck.md') if revision else ('draft.md','frozen.md','freeze.txt','audit.md')
        raw=(folder/source).read_bytes()
        digest=sha256(raw).hexdigest()
        assert raw.count(b'## ')==6
        if last=='e':
            assert all('sv'+key+n in [r['role'] for r in rows] for n in 'ptrce')
            put(folder/copy,raw)
            (folder/copy).chmod(0o444)
            if not (folder/stampfile).exists():(folder/stampfile).write_text(stamp()+' '+digest+'\n')
            print(key,len(ids),digest)
            continue
        assert last=='v'
        assert (folder/copy).read_bytes()==raw
        verdict=(folder/check).read_text()
        assert digest in verdict
        require_coverage(ids,verdict)
        print(key,verdict.splitlines()[0],len(ids))
        if verdict.startswith('PASS'):put(folder/'review.md',raw)
