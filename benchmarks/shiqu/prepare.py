from pathlib import Path
import hashlib,shutil,sys
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]); out=Path(sys.argv[2]);common=out/'common'
common.mkdir(exist_ok=True,parents=True)
for name in ['assignment.md','judge.md']:shutil.copy(here/name,out/name)
shutil.copy(here/'inputs/evidence.md',common/'evidence.md')
for stem in ['captions','source']:
 data=[]
 for i in range(1,7):
  story=src/str(i)
  data.append('## '+str(i)+' '+(story/(stem+('.txt' if stem=='captions' else '.md'))).read_text().strip())
  if stem=='source':
   for j in range(1,4 if i==6 else 3):shutil.copy(story/f'sheet{j}.jpg',common/f'{i}-{j}.jpg')
 (common/('captions.md' if stem=='captions' else 'manuscripts.md')).write_text('\n\n'.join(data)+'\n')
for lane in 'A41 B72 C58 B16 C95 A33 C64 A87 B29'.split():
 d=out/'lanes'/lane[1:];d.mkdir(exist_ok=True,parents=True)
 shutil.copy(here/('candidate/agent-world/SKILL.md' if lane[0]=='B' else 'baseline.txt'),d/'engine.txt')
 if lane[0]=='C':
  shutil.copy(here/'manual/SKILL.md',d/'editor.md')
  (d/'catalog.txt').write_text('Additional skill historical-story-editor at editor.md in your lane. Assign to Reader for this review and read its instructions.\n')
 else:(d/'catalog.txt').write_text('No additional skill beyond the host catalog.\n')
print('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name for p in sorted(common.iterdir())))
