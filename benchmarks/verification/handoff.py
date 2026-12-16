"""Check receipts, version hashes and questions before advancing a run."""
from pathlib import Path
from hashlib import sha256
import sys,re,csv
from datetime import datetime, timezone
from build import audit
base=Path(__file__).resolve().parent
work=Path('/private/tmp/awt')
def put(path,raw):
    if isinstance(raw,str):raw=raw.encode()
    if path.exists():assert path.read_bytes()==raw,path
    else:path.write_bytes(raw)
def digest(p):return sha256(p.read_bytes()).hexdigest()
def roles():return list(csv.DictReader((base/'roles.csv').open()))
def stamp():return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')
def questions(d,names):
    lines=[]
    ids=set()
    for name in names:
        if not (d/name).exists():continue
        for row in (d/name).read_text().splitlines():
            if row.strip() in ('? NONE',''):continue
            if not row.lstrip().startswith('?'):continue
            fields=[p.strip() for p in row.strip()[1:].split('|')]
            assert len(fields)==5 and all(fields) and fields[0] not in ids,row
            ids.add(fields[0])
            lines.append(row)
    return ('\n'.join(lines) or '? NONE')+'\n',ids
def covered(ids,p):
    s=p.read_text()
    missing=[v for v in ids if not re.search(r'(?<![\w-])'+re.escape(v)+r'(?![\w-])',s)]
    assert not missing,(p,missing)
def run(l):
    d=work/l
    rs=[r for r in roles() if r['role'].startswith('tu'+l)]
    r=rs[-1]
    role=r['role'][-1]
    turn=int(r['turn'])
    assert (d/'engine.txt').read_bytes()==(base/(l[-1]+'.txt')).read_bytes()
    if role=='r':
        text,ids=questions(d,['wq.md','rq.md','extra.md'])
        put(d/'questions.md',text)
        print(l,'reconcile',len(ids))
        return
    if role=='w':
        file=['v1','frozen','revision'][turn-1]
        raw=(d/'draft.md').read_text()
        info=audit(raw)
        assert not info['errors'], info
        if turn>=2:
            text,ids=questions(d,['wq.md','rq.md','extra.md','new.md'])
            put(d/'checks.md',text)
            covered(ids,d/'changes.md')
            engine=(d/'engine.txt').read_text()
            if l[-1]=='a':
                rule=engine.split('Check facts including examples.')[1].split('## Patterns')[0]
                rule='Check facts including examples.'+rule+'\nPerform the final independent review against every test. Read the video-spec-builder information density section only if assigned below.'
            else:rule='### Independent verification'+engine.split('### Independent verification')[1].split('### Review loop')[0]
            if (d/'final-skill.md').exists():rule+='\n'+(d/'final-skill.md').read_text()
            put(d/'policy.md',rule)
        dest=d/(file+'.md')
        put(dest,raw)
        dest.chmod(0o444)
        h=digest(dest)
        record=d/(file+'.txt')
        if not record.exists():put(record,stamp()+' '+h+'\n')
        print(l,file,h,info['words'],info['peak'])
        return
    assert role=='v'
    file='frozen' if turn==1 else 'revision'
    verdict=d/('audit.md' if turn==1 else 'recheck.md')
    h=digest(d/(file+'.md'))
    s=verdict.read_text()
    assert h in s and s.splitlines()[0].strip() in ('PASS','FAIL')
    _,ids=questions(d,['checks.md'])
    covered(ids,verdict)
    print(l,s.splitlines()[0],len(ids))
    if s.startswith('PASS') or turn>1:
        out=base/l
        out.mkdir(exist_ok=True)
        for p in d.iterdir():
            if p.name in ('engine.txt','draft.md','rows.txt'):continue
            if p.suffix in ('.md','.txt'):put(out/p.name,p.read_bytes())
        put(base/(l+'.md'),(d/(file+'.md')).read_bytes())
if __name__=='__main__':
    for l in sys.argv[1:]:run(l)
