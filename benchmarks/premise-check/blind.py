"""Package each completed pair only after the verification gate."""
from pathlib import Path
import sys
from pass_on import base, put, sha256
prior = base.parent/'planner-outcomes'

def order(code):
    return 'av' if (int(code[0])+int(code[1])+int(code[-1]))%2 else 'va'

def submission(code):
    return ((base if code[-1]=='v' else prior)/code/'review.md').read_bytes()

def prepare(pair):
    work = Path('/private/tmp/awpc')
    d=work/(pair+'v')
    assert (d/'review.md').exists()
    assert (d/'engine.txt').read_bytes()==(base/'candidate.txt').read_bytes()
    out=base/d.name
    out.mkdir(exist_ok=True)
    for f in sorted(d.iterdir()):
        if f.name in ['frozen.md','revision.md','engine.txt']:continue
        if f.suffix in ['.md','.txt']:put(out/f.name,f.read_bytes())
    ballots=base/'ballots'
    ballots.mkdir(exist_ok=True)
    for i in '12':
        code=pair+'j'+i
        folder=work/code
        folder.mkdir(exist_ok=True)
        hashes=[]
        for letter,m in zip('XY',order(code)):
            raw=submission(pair+m)
            put(folder/(letter+'.md'),raw)
            hashes.append(sha256(raw).hexdigest())
        put(ballots/(code+'.txt'),('\n'.join(hashes)+'\n').encode())
        if (folder/'ballot.json').exists():
            put(ballots/(code+'.json'),(folder/'ballot.json').read_bytes())
        print(code,order(code),(folder/'ballot.json').exists())
if __name__=='__main__':
    for pair in sys.argv[1:]: prepare(pair)
