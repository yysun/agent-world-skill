"""Run from the repository root with one or more script paths."""
from pathlib import Path
from markdown_it import MarkdownIt
import re,sys,math,statistics,hashlib
root=Path(__file__).resolve().parents[1]/'comparison'
source=(root/'source.txt').read_text()
md=MarkdownIt('commonmark',{'html':True}).enable('table')
def sec(v):
  a,b=v.split(':')
  return int(a)*60+int(b)
def inspect(s):
  tokens=md.parse(s)
  rows=[]
  prompts=[]
  for j,t in enumerate(tokens):
    if t.type=="tr_open": row=[]
    if t.type=="td_open": row.append(tokens[j+1].content.strip())
    if t.type=="tr_close" and row and re.fullmatch(r'\d\d:\d\d–\d\d:\d\d',row[0]):
      rows.append(row)
    if t.type=="fence": prompts.append(t.content)
  return rows,prompts
orig,op=inspect(source)
assert len(orig)==77 and len(op)==14

def audit(p):
    p=Path(p)
    s=p.read_text()
    rows,pr=inspect(s)
    errors=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
    def blocks(x): return re.findall(r'^```text\n.*?^```',x,re.M|re.S)
    def chapters(x): return re.findall(r'^## (\d\d:\d\d) · (Chat \d\d)?',x,re.M)
    def nav(x): return set(re.findall(r'\]\(#(at-\d{4})\)',x))
    check(len(rows)==77 and [r[0] for r in rows]==[r[0] for r in orig],'cue times')
    check(all(len(r)==3 and all(r) for r in rows),'cue columns')
    check(len(pr)==14 and op==pr and blocks(s)==blocks(source),'verbatim prompts')
    check(chapters(source)==chapters(s),'timed chapters / chat numbers')
    check(nav(source)<=nav(s),'navigation')
    check(s.count('<details>')==s.count('</details>')==14,'14 prompt panels')
    check('## Recording notes' in s,'recording notes')
    for x in re.findall(r'\]\(([^)]+)\)',s):
        if x.startswith('#'): check(f'id="{x[1:]}"' in s,x)
        elif not x.startswith(('http:','https:')): check((p.parent/x.split('#')[0]).exists(),x)
    parts=re.split(r'^## (?=\d\d:\d\d · Chat \d\d)',s,flags=re.M)[1:]
    for i,part in enumerate(parts,1):
        screen=part.split('<details>')[0].lower()
        for term in ['new chat','@agent','agent world','send','subagents']:
            check(term in screen,f'chat {i} missing {term}')
    words=0
    rates=[]
    pauses=[]
    changed=[0,0]
    for r,o in zip(rows,orig):
        if len(r)!=3:continue
        t,a,v=r
        for j in (1,2):changed[j-1]+=r[j]!=o[j]
        start,end=map(sec,t.split('–'))
        windows=[sec(y)-sec(x) for x,y in re.findall(r'(\d\d:\d\d)[–-](\d\d:\d\d)',a) if start<=sec(x)<sec(y)<=end]
        pause=sum(windows)
        if pause: pauses.append([t[:5],pause])
        n=len(re.findall(r"[\w]+(?:[’'-][\w]+)*",re.sub(r'<[^>]*>',' ',v)))
        words+=n
        rate=n*60/max(1,end-start-pause)
        rates.append(rate)
        check(rate<=135,f'{t} {rate:.1f} wpm')
    return dict(cues=len(rows),prompts=len(pr),chats=len(parts),changed=changed,words=words,peak=round(max(rates or [0]),1),pauses=pauses,errors=errors)
if __name__=='__main__':
    for p in sys.argv[1:]:print(p,audit(p))
