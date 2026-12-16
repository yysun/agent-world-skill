"""Check whether each judge received every screen and narration pair in tool responses."""
from meter import sessions,work,here,events,save
import sys
sys.path.insert(0,str(here.parent/'verification'))
from build import cue
rows=[]
for n,role,f in sessions():
    if role!='judge': continue
    lines=[]
    for e in events(f):
        a=e['payload']
        if a.get('type') in ('custom_tool_call_output','function_call_output'):
            raw=a['output']
            if isinstance(raw,list):lines.extend(x.get('text','') for x in raw if isinstance(x,dict))
            else:lines.append(str(raw))
    text='\n'.join(lines)
    for k in 'XYZ':
        cues=cue.findall((work/n/(k+'.md')).read_text())
        missing=[t for t,a,v in cues if a not in text or v not in text]
        rows.append(dict(judge=n,copy=k,seen=len(cues)-len(missing),missing=' '.join(missing)))
    print(n,[r['seen'] for r in rows[-3:]])
if len(rows)==18:save('coverage.csv',sorted(rows,key=lambda x:(x['judge'],x['copy'])))
