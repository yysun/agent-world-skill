"""Pair each block with its three archived answers and reverse the order."""
from pathlib import Path
import sys
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from handoff import put,base
orders=['ABDE','BEAD','DAEB']
letters='XYZW'
refs={'A':[41,33,87],'B':[72,16,29],'D':[24,63,51]}
def order(j):
    o=orders[(j-1)//2]
    return o if j%2 else o[::-1]
def src(method,block):
    if method=='E':return base/str(block)/'review.md'
    sub='shiqu-research/final' if method=='D' else 'shiqu/reviews'
    return base.parent/sub/(str(refs[method][block-1])+'.md')
def check():
    for directory in ('shiqu','shiqu-research'):
        path=base.parent/directory
        for line in (path/'checksums.txt').read_text().splitlines():
            hash_,file=line.split('  ',1)
            assert sha256((path/file).read_bytes()).hexdigest()==hash_,file
if __name__=='__main__':
    check()
    w=Path(sys.argv[1])
    (base/'ballots').mkdir(exist_ok=True)
    for n in range(1,4):
        d=w/str(n)
        if not (d/'review.md').exists():continue
        out=base/str(n)
        out.mkdir(exist_ok=True)
        for file in [*d.glob('*.md'),*d.glob('*.txt')]:
            if file.name not in ('engine.txt','catalog.txt','revision.md','frozen.md'):
                put(out/file.name,file.read_bytes())
        for j in [2*n-1,2*n]:
            judged=w/f'j{j}'
            judged.mkdir(exist_ok=True)
            for key,m in zip(letters,order(j)):
                put(judged/(key+'.md'),src(m,n).read_bytes())
            if (judged/'ballot.json').exists():
                put(base/'ballots'/f'{j}.json',(judged/'ballot.json').read_bytes())
            print(j,order(j),(judged/'ballot.json').exists())
