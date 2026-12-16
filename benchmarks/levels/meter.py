"""Extract only study turn timings, observed skill headers and cumulative token deltas."""
import csv,json,sys,re
from pathlib import Path
from datetime import datetime,timedelta
from collections import defaultdict
from hashlib import sha256
here=Path(__file__).resolve().parent
work=Path(sys.argv[1]).resolve()
def t(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
def save(name,rows):
    with (here/name).open('w') as f:
        c=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        c.writeheader()
        c.writerows(rows)
def events(f):
    for line in f.open():
        try: yield json.loads(line)
        except ValueError:continue
def sessions():
    starts={}; paths={}
    starttime=1e20
    for d in work.iterdir():
        if not re.fullmatch(r'[1-3][1-3]|J[1-6]',d.name):continue
        if not (d/'events.jsonl').exists():continue
        first=next(events(d/'events.jsonl'),{})
        if 'thread_id' not in first:continue
        starts[first['thread_id']]=d.name
        paths[str(d)]=d.name
        starttime=min(starttime,(d/'request.txt').stat().st_mtime)
    if not starts:return
    date=datetime.fromtimestamp(starttime)-timedelta(seconds=5)
    while date.date()<=datetime.now().date():
        folder=Path.home()/'.codex/sessions'/date.strftime('%Y/%m/%d')
        for p in sorted(folder.glob('rollout-*.jsonl')):
            if p.name[:27]<'rollout-'+date.strftime('%Y-%m-%dT%H-%M-%S'):continue
            with p.open() as handle: first=handle.readline()
            if str(work)+'/' not in first:continue
            meta=json.loads(first)['payload']
            if meta['cwd'] not in paths:continue
            trial=paths[meta['cwd']]
            if starts.get(meta['id'])==trial: role='judge' if trial.startswith('J') else 'coordinator'
            else:
                spawn=meta['source']['subagent']['thread_spawn']
                assert starts[spawn['parent_thread_id']]==trial
                role=spawn['agent_path'].split('/')[-1]
            yield trial,role,p
        date=(date+timedelta(days=1)).replace(hour=0,minute=0,second=0)
def turns(trial,role,path):
    previous=dict(input_tokens=0,cached_input_tokens=0,output_tokens=0)
    turn=0;start=None;current=None;markers=set()
    for event in events(path):
        p=event['payload'];k=p.get('type')
        if event['type']=='turn_context':
            model,effort=p['model'],p.get('effort','')
        if k=='task_started':
            turn+=1;start=event['timestamp'];markers=set()
        if k=='token_count' and p.get('info'):current=p['info']['total_token_usage']
        if k in ('function_call_output','custom_tool_call_output'):
            out=p.get('output','')
            if isinstance(out,list):out='\n'.join(x.get('text','') for x in out)
            for match in re.findall(r'(?m)^name:\s*([a-zA-Z0-9_-]+)\s*\ndescription:',out):markers.add(match)
            if '## Planner' in out and '## Assign skills' in out:markers.add('agent-world')
            if 'ChatGPT and Codex changelog' in out:markers.add('openai-docs')
            if '信息密度' in out and '分镜' in out:markers.add('video-spec-builder')
        if k=='task_complete' and start:
            end=event['timestamp']
            assert current,(trial,role)
            inp,cache,output=[current[x]-previous[x] for x in previous]
            assert inp>=cache>=0 and output>=0
            yield dict(trial=trial,role=role,turn=turn,model=model,effort=effort,start=start,end=end,seconds=round((t(end)-t(start)).total_seconds(),3),fresh=inp-cache,cached=cache,output=output,net=inp-cache+output,total=inp+output,headers=' '.join(sorted(markers)))
            start=None
            previous={x:current[x] for x in previous}
    if start: print('active',trial,role,turn,current and current['output_tokens'])
if __name__=='__main__':
    rows=[]
    for trial,role,path in sessions():
        rows.extend(turns(trial,role,path))
    rows.sort(key=lambda r:(r['trial'],r['start']))
    if 'save' in sys.argv: save('roles.csv',rows)
    for trial in sorted(set(r['trial'] for r in rows)):
        group=[r for r in rows if r['trial']==trial]
        print(trial,' '.join(r['role']+':'+str(r['output']) for r in group),sum(r['net'] for r in group))
