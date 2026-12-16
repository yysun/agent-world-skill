"""Copy complete submissions verbatim. Never expose workflow notes to judges."""
from pathlib import Path
from hashlib import sha256
import sys,json,csv,itertools
here=Path(__file__).resolve().parent
ref=here.parent/'verification'
sys.path.insert(0,str(ref))
from validate import validate
from speech import pace
work=Path(sys.argv[1]).resolve()
def digest(p): return sha256(p.read_bytes()).hexdigest()
def copy_once(src,dst):
    if dst.exists():assert digest(src)==digest(dst),dst
    else:dst.write_bytes(src.read_bytes())
def freeze():
    rows=[]
    for b,l in itertools.product('123',repeat=2):
        name=b+l
        d=work/name
        if not d.exists(): continue
        events=(d/'events.jsonl').read_text().strip().splitlines()
        if not events or json.loads(events[-1])['type']!='turn.completed':continue
        assert digest(d/'SKILL.md')=='9d49665536f6c574a63582d621c5218970b9b237e917b95b1fe9e45848494f69'
        for f in ('build.py','template.md','evidence.md'): assert digest(d/f)==digest(ref/f)
        if not (d/'final.md').exists():
            print('No final',name)
            continue
        p=here/(name+'.md')
        copy_once(d/'final.md',p)
        info=validate(p)
        assert info['rewritten']==77
        peaks=pace(p.read_text())
        v1=d/'v1.md'
        rows.append(dict(trial=name,sha256=digest(p),first_sha256=digest(v1) if v1.exists() else '',cues=info['cues'],prompts=info['prompts'],rewritten=info['rewritten'],words=info['words'],peak=info['peak'],expanded_peak=round(max(peaks)[0],1),expanded_over=sum(x[0]>135 for x in peaks)))
        print(name,digest(p)[:10],info['words'],round(max(peaks)[0],1))
    if len(rows)==9:
        with (here/'checks.csv').open('w') as f:
            cs=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
            cs.writeheader();cs.writerows(rows)
if __name__=='__main__':freeze()
