from pass_on import base,put
from pathlib import Path
import sys

def order(code):
    which=['abc','bca','cab'][int(code[1])-1]
    return which if code[-1]=='1' else which[::-1]

def prepare(block,root):
    for method in 'abc':
        d=root/(block+method)
        if not (d/'review.md').exists():return
    for method in 'abc':
        d=root/(block+method)
        out=base/d.name
        out.mkdir(exist_ok=True)
        for f in sorted(d.iterdir()):
            if f.name in ['frozen.md','revision.md','engine.txt']:continue
            if f.suffix in ['.md','.txt']:put(out/f.name,f.read_bytes())
    (base/'ballots').mkdir(exist_ok=True)
    for i in '12':
        code=block+'j'+i
        folder=root/code
        folder.mkdir(exist_ok=True)
        for letter,method in zip('XYZ',order(code)):
            put(folder/(letter+'.md'),(base/(block+method)/'review.md').read_bytes())
        if (folder/'ballot.json').exists():
            put(base/'ballots'/(code+'.json'),(folder/'ballot.json').read_bytes())
        print(code,order(code),(folder/'ballot.json').exists())
if __name__=='__main__':
    for block in sys.argv[1:]:prepare(block,Path('/private/tmp/awop'))
