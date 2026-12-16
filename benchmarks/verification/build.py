"""Assemble timed cue pairs against a frozen scaffold. Run from the study directory."""
from pathlib import Path
import re,sys
base=Path(__file__).resolve().parent
template=(base/'template.md').read_text()
cue=re.compile(r'^\| (\d\d:\d\d–\d\d:\d\d) \| (.*?) \| (.*?) \|$',re.M)
windows=['00:09–00:12','11:46–11:51','12:31–12:36','13:16–13:21']
def sec(t):
    m,s=map(int,t.split(':'))
    return m*60+s
def audit(text):
    errors=[]
    orig=cue.findall(template)
    rows=cue.findall(text)
    assert len(rows)==len(orig)==77
    last=0
    rates=[]
    count=0
    for n,((t,a,v),(ot,oa,ov)) in enumerate(zip(rows,orig),1):
        start,end=map(sec,t.split('–'))
        assert t==ot and start==last
        last=end
        pause=0
        for w in windows:
            x,y=map(sec,w.split('–'))
            if start<=x<y<=end:
                if w not in a:errors.append((n,'missing silent window '+w))
                pause=y-x
        if a==oa or v==ov or not a or not v:errors.append((n,'rewrite both cells'))
        length=len(re.findall(r"[\w]+(?:[’'-][\w]+)*",v))
        limit=(end-start-pause)*135//60
        if length>limit:errors.append((n,t,length,'max',limit))
        count+=length
        rates.append(length*60/(end-start-pause))
    assert last==885
    for i,part in enumerate(re.split(r'^## \d\d:\d\d · (?:Starter|Chat \d\d) ·',text,flags=re.M)[1:]):
        screen=' '.join(x[1] for x in cue.findall(part.split('<details>')[0])).lower()
        for term in ['new chat','@agent','agent world','send','subagents']:
            if term not in screen:errors.append(('demo',i,'missing '+term))
    assert i==14 and text.count('<details>')==text.count('</details>')==15
    assert re.findall(r'```text\n(.*?)```',text,re.S)==re.findall(r'```text\n(.*?)```',template,re.S)
    return dict(cues=len(rows),words=count,peak=round(max(rates),1),errors=errors)
if __name__=='__main__':
    d=Path(sys.argv[1])
    lines=[x.strip().strip('|').strip() for x in (d/'rows.txt').read_text().splitlines() if x.strip()]
    if len(lines)!=77:print('expected 77 lines, got',len(lines))
    for n,x in enumerate(lines,1):
        if x.count('|')!=1:print('bad separator',n,x[:50])
    if len(lines)!=77 or any(x.count('|')!=1 for x in lines):
        for n,x in enumerate(lines,1):print(n,x[:32])
        sys.exit(1)
    it=iter(lines)
    text=cue.sub(lambda m:'| '+m[1]+' | '+' | '.join(y.strip() for y in next(it).split('|'))+' |',template)
    (d/'draft.md').write_text(text)
    result=audit(text)
    print(result)
    sys.exit(bool(result['errors']))
