"""Collect role reports without private logs, session IDs, or tool arguments."""
from meter import here,work,sessions,events
from freeze import digest,copy_once
import json,re,sys
def clean(s):
    s='\n'.join(line.rstrip() for line in s.split('\n'))
    s=s.replace(str(work),'[scratch]')
    s=re.sub(r'/Users/[^/\s]+/', '~/',s)
    return re.sub(r'\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b','[ID]',s)
def gather():
    directory=here/'receipts'
    directory.mkdir(exist_ok=True)
    notes={}
    for trial,role,path in sessions():
        if trial.startswith('J'):continue
        if not (here/(trial+'.md')).is_file():continue
        for event in events(path):
            a=event['payload']
            if a.get('type')=='task_complete':
                msg=a.get('last_agent_message') or '(No final message)'
                notes.setdefault(trial,[]).append((event['timestamp'],role,clean(msg)))
    for trial,items in notes.items():
        lines=['Trial '+trial+' · Completed role reports in chronological order']
        for date,role,msg in sorted(items):
            lines.extend(['','='*56,role+' · '+date,'',msg])
        (directory/(trial+'.txt')).write_text('\n'.join(lines)+'\n')
        d=work/trial
        print(trial,len(items),sum(1 for _,r,_ in items if r=='writer'),'writer turns')
        if (d/'v1.md').exists():copy_once(d/'v1.md',directory/(trial+'-v1.txt'))
        copy_once(d/'request.txt',directory/('level'+trial[1]+'.txt'))
    for n,order in enumerate(['123','321','231','132','312','213'],1):
        name='J'+str(n)
        d=work/name
        if not (d/'ballot.json').exists(): continue
        folder=here/'ballots';folder.mkdir(exist_ok=True)
        hashes=[]
        for letter,l in zip('XYZ',order):
            h=digest(d/(letter+'.md'))
            assert h==digest(here/(str((n+1)//2)+l+'.md'))
            hashes.append(h)
        (folder/(name+'.txt')).write_text('\n'.join(hashes)+'\n')
        copy_once(d/'ballot.json',folder/(name+'.json'))
        copy_once(d/'request.txt',folder/'rubric.txt')
        assert len([e for e in events(d/'events.jsonl') if e.get('type')=='turn.completed'])==1
if __name__=='__main__':gather()
