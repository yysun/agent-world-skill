"""Conservative spoken pacing estimate for the edited teaching script only."""
from build import cue,windows,sec
from pathlib import Path
import re,sys
def pace(text):
    out=[]
    for i,(t,a,v) in enumerate(cue.findall(text),1):
        start,end=map(sec,t.split('–'))
        pauses=sum(sec(w[-5:])-sec(w[:5]) for w in windows if w in a)
        speech=v.replace('ChatGPT','Chat G P T').replace('CSV','C S V')
        speech=re.sub(r'\bAI\b','A I',speech)
        speech=re.sub(r'\b([ap])\.?m\b',r'\1 m',speech,flags=re.I)
        speech=re.sub(r'\$([0-9]+)',r'\1 dollars',speech).replace('%',' percent')
        words=re.findall(r"[\w]+(?:[’'][\w]+)*",speech)
        count=sum(2 if w.isdigit() and 20<int(w)<100 and int(w)%10 else 1 for w in words)
        out.append((count*60/(end-start-pauses),i,t,count,v))
    return out
if __name__=='__main__':
    for name in sys.argv[1:]:
        out=pace(Path(name).read_text())
        print(name,len(out),'cues',sum(x[3] for x in out),'spoken units',round(max(out)[0],1),'peak')
        for x in out:
            if x[0]>135 or re.search(r'[0-9$%]',x[4]):print(*x)
