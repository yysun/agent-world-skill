"""Freeze only complete blocks and alternate the reading order."""
from handoff import base,work,digest,put
import sys

def order(name):
    order=['bca','cab','abc'][int(name[0])-1]
    return order if name[-1]=='1' else order[::-1]

def prepare(block):
    assert all((base/(block+m+'.md')).exists() for m in 'abc')
    ballots=base/'ballots'
    ballots.mkdir(exist_ok=True)
    for j in '12':
        key=block+'j'+j
        d=work/key
        d.mkdir(exist_ok=True)
        hashes=[]
        for x,m in zip('XYZ',order(key)):
            src=base/(block+m+'.md')
            dst=d/(x+'.md')
            put(dst,src.read_bytes())
            hashes.append(digest(dst))
        put(ballots/(key+'.txt'),'\n'.join(hashes)+'\n')
        if (d/'ballot.json').exists():put(ballots/(key+'.json'),(d/'ballot.json').read_bytes())
        print(key,order(key),(d/'ballot.json').exists())
if __name__=='__main__':
    for block in sys.argv[1:]:prepare(block)
