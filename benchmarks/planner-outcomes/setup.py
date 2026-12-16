from pathlib import Path
from hashlib import sha256
import shutil,sys
base=Path(__file__).resolve().parent
root=Path(sys.argv[1])
for n,origin,manifest in [(5,Path('/private/tmp/awyr5/inputs'),base.parent/'yuanshi-lean/inputs.sha256'),(6,Path('/private/tmp/awsixv/common'),base.parent/'shiqu/inputs/sha256.txt')]:
 d=root/str(n)
 d.mkdir(exist_ok=True)
 for row in manifest.read_text().splitlines():
    h,file=row.split('  ')
    if file.endswith('.html'):continue
    assert sha256((origin/file).read_bytes()).hexdigest()==h
    shutil.copyfile(origin/file,d/file)
 if n==5:
    for file in origin.glob('*-*.md'):shutil.copyfile(file,d/file.name)
 goal=(base.parent/'yuanshi/goal.txt').read_text() if n==5 else (base.parent/'shiqu-full/assignment.md').read_text().splitlines()[2]
 (d/'goal.txt').write_text(goal.strip()+'\n')
 for b in '123':
    for m in 'abc':
        lane=root/(str(n)+b+m)
        lane.mkdir(exist_ok=True)
        shutil.copyfile(base/('control.txt' if m=='a' else 'candidate.txt'),lane/'engine.txt')
        fixed=('Use five independent specialists, each owning one entire story (text, art, source) in input order.' if n==5 else 'Use two independent specialists. First covers text, manuscripts and editorial length for all six. Second covers art and captions for all six.')
        (lane/'route.txt').write_text(fixed if m!='c' else 'Choose the specialist roles, workflow and division of work freely within the mandatory stages and budget.')
