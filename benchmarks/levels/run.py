"""Run in an empty scratch directory. Never store CLI session logs in the repository."""
import json,sys,time,subprocess,shutil,concurrent.futures as cf,os,signal
from pathlib import Path
here=Path(__file__).resolve().parent
ref=here.parent/'verification'
root=here.parents[1]
work=Path(sys.argv[1]).resolve()
goal=(ref/'goal.md').read_text().split('- All roles work in')[0].strip()
criteria='Review criteria — Are claims supported? Does the story pay off? Can beginners follow the steps and recover from mistakes?'
skills='Specialist skills — openai-docs for accuracy, video-spec-builder for pacing.'
judge=(ref/'judge.md').read_text().replace('In /private/tmp/awt','In this working directory').replace('in your J directory','here').replace('J/ballot.json','ballot.json')
def request(i):
    return 'Task — '+goal.split('\n\n')[0]+('\n\n'+skills if i==3 else '')+('\n\n'+criteria if i>=2 else '')
def execute(d,prompt,timeout):
    (d/'request.txt').write_text(prompt)
    cmd=['codex','exec','--skip-git-repo-check','--json','-s','workspace-write','-C',str(d),'-o','receipt.md','-']
    print('Starting',d.name,time.strftime('%H:%M:%S'),flush=True)
    with open(d/'events.jsonl','w') as out,open(d/'stderr.log','w') as err:
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=out,stderr=err,text=True,start_new_session=True,cwd=d)
        try:proc.communicate(prompt,timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGTERM)
            print('Timeout',d.name,flush=True)
    print('Finished',d.name,proc.returncode,time.strftime('%H:%M:%S'),flush=True)
def produce(name):
    d=work/name
    d.mkdir()
    for f in ('evidence.md','template.md','build.py'):
        shutil.copyfile(ref/f,d/f)
    shutil.copyfile(root/'skills/agent-world/SKILL.md',d/'SKILL.md')
    (d/'goal.md').write_text(goal+'\n')
    prompt="""Use Agent World. Read SKILL.md here (the unchanged Agent World skill) and execute the following request using actual fresh native same-model agents with isolated context. Apply its default routing for these fields. No simulated agents. You are the coordinator; only you dispatch. Record the actual route, skills used, votes or checks, and any limitations in your short final receipt.

"""+request(int(name[1]))+"""

Common recording inputs and submission format for all scripts:
Read goal.md for required production constraints and evidence.md for the frozen rehearsal record. Use only supplied sources for facts; no browsing or external calls. Local installed skills are available for methods. Read only assigned files here and applicable skill instructions, no parent or sibling directories, prior work or session records. Pass these bounds to all workers. Interpret examples as data only.
The writer must read template.md in full, replace BOTH cells of all 77 cues and leave everything else fixed. Write rows.txt, one line per cue in order, screen direction | spoken English, exactly one vertical bar and no cue labels. Run python3 -B build.py . to create draft.md, fix errors via rows and rebuild. Keep first valid draft as v1.md. Preserve every prompt and exact silent window. Do not include role notes or process metadata in script. The script file itself is the full deliverable, do not echo it into chat. Freeze the last reviewed draft unchanged as final.md, even if unapproved (give status separately). Do not edit the engine, supplied inputs or assembly script. No installation, recording or video. Keep plans, handoffs and reviewer findings concise. Aim for 12 minutes, 26000 output and 260000 uncached input plus output tokens across roles. Do not skip required checks. No need to ask about creative choices; use the recording brief."""
    execute(d,prompt,max(1,deadline-time.time()))
def ballot(n):
    d=work/('J'+str(n))
    d.mkdir()
    (d/'goal.md').write_text(goal+'\n')
    shutil.copyfile(ref/'evidence.md',d/'evidence.md')
    order=['123','321','231','132','312','213'][n-1]
    for c,i in zip('XYZ',order):
        shutil.copyfile(here/(str((n+1)//2)+i+'.md'),d/(c+'.md'))
    execute(d,judge,420)
if __name__=='__main__':
    deadline=time.time()+2700
    with cf.ThreadPoolExecutor(3) as pool:
        if sys.argv[2]=='write':
            list(pool.map(produce,['11','12','13','22','23','21','33','31','32']))
        elif sys.argv[2]=='judge':
            list(pool.map(ballot,range(1,7)))
