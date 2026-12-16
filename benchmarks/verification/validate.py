"""Check rendered Markdown, original prompts, links, actual speaking time and navigation."""
import re,sys
from pathlib import Path
from markdown_it import MarkdownIt
from build import audit,template,base,cue

def inspect(s):
    md=MarkdownIt('commonmark',{'html':True}).enable('table')
    tokens=md.parse(s)
    rows=[]
    prompts=[]
    for i,t in enumerate(tokens):
        if t.type=='tr_open':row=[]
        if t.type=='td_open':row.append(tokens[i+1].content)
        if t.type=='tr_close' and row and re.fullmatch(r'\d\d:\d\d–\d\d:\d\d',row[0]):rows.append(tuple(row))
        if t.type=='fence':prompts.append(t.content)
    return rows,prompts

def validate(p,production=False):
    s=p.read_text()
    rows,prompts=inspect(s)
    orig,pr=inspect((base/'before.txt').read_text())
    assert len(orig)==len(rows)==77 and rows==cue.findall(s)
    assert [r[0] for r in orig]==[r[0] for r in rows]
    assert len(pr)==14 and pr==prompts[1:] and len(prompts)==15
    assert [a for a in re.findall(r'^## \d\d:\d\d · Chat (\d\d)',s,re.M)]==[f'{i:02}' for i in range(1,15)]
    for url in re.findall(r'\]\(([^)]+)\)',s):
        if url.startswith('#'):assert s.count('id="'+url[1:]+'"')==1,url
        elif not url.startswith(('http:','https:')):
            folder=p.parent if production else base
            assert (folder/url.split('#')[0]).exists(),url
    if production:
        assert s.count('<details>')==s.count('</details>')==18
        assert s.count('<summary>Reveal the answer and recording cues')==3
        for i,t in enumerate(['11:51','12:36','13:21'],1):
            copy=s.index('<details>\n<summary>Copy practice prompt '+str(i)+'</summary>')
            copied=s.index('</details>',copy)+len('</details>')
            start=s.index('<details>\n<summary>Reveal the answer and recording cues · '+t+'</summary>')
            end=s.index('</details>',start)+len('</details>')
            assert copied<start<s.index('| '+t+'–')<end
            assert len(cue.findall(s[start:end]))==2
            # The shared audit expects all cues before each Copy panel.
            s=s[:copy]+s[start+len('<details>'):end-len('</details>')]+s[copy:copied]+s[end:]
        for part in re.split(r'^## \d\d:\d\d · (?:Starter|Chat \d\d) ·',s,flags=re.M)[1:]:
            screen=' '.join(r[1] for r in cue.findall(part.split('<details>')[0])).lower()
            assert all(term in screen for term in ('paste','skills')),screen
    info=audit(s)
    assert not info['errors'],info
    info['prompts']=len(prompts)
    info['rewritten']=sum((a!=x and v!=y) for (_,a,v),(_,x,y) in zip(rows,orig))
    return info
if __name__=='__main__':
    for name in sys.argv[1:]:
        p=Path(name)
        print(name,validate(p,p.name=='Agent-World-Tutorial-Script.md'))
