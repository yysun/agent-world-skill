"""Set up isolated trials from the common folder created by the prior prepare.py."""
from pathlib import Path
import hashlib,shutil,sys
base=Path(__file__).resolve().parent
inputs,work=map(Path,sys.argv[1:])
for line in (base.parent/'shiqu/inputs/sha256.txt').read_text().splitlines():
 digest,file=line.split('  ',1)
 assert hashlib.sha256((inputs/file).read_bytes()).hexdigest()==digest,file
work.mkdir(parents=True,exist_ok=True)
shutil.copytree(inputs,work/'common')
for f in ['assignment.md','judge.md','coordinator.md']:shutil.copyfile(base/f,work/f)
for n in ('24','63','51'):
 lane=work/'lanes'/n;lane.mkdir(parents=True,exist_ok=False)
 shutil.copyfile(base/'agent-world/SKILL.md',lane/'engine.txt')
 (lane/'catalog.txt').write_text('No additional skill beyond the host catalog.\n')
