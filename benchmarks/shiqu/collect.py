"""Pair raw reviews and create anonymized judging copies from isolated trial folders."""
from pathlib import Path
import re,sys,shutil
base=Path(__file__).resolve().parent
work=Path(sys.argv[1])
# Each condition occupies each position twice. Two opposite orders per block.
orders=['41 72 58','58 72 41','16 95 33','33 95 16','64 87 29','29 87 64']
titles='烛影斧声 东宫惊变 夺命红丸 刺马 帝后末日 刺宋'.split()
def pair(n):
 lane=work/'lanes'/n
 dest=base/'reviews'/f'{n}.md'
 parts=[]
 for role in ['text','art']:
  s=(lane/(role+'.md')).read_text()
  rows=re.split(r'^## .+?$',s,flags=re.M)
  assert len(rows)==7 and not rows[0].strip(),(n,role,len(rows))
  assert all(title in h for title,h in zip(titles,re.findall(r'^## .+?$',s,re.M))),(role,n)
  parts.append(rows[1:])
 body='\n\n'.join('## '+str(i)+' '+title+'\n\n'+text.strip()+'\n\n'+art.strip() for i,(title,text,art) in enumerate(zip(titles,*parts),1))+'\n'
 if dest.exists():assert dest.read_text()==body
 else:dest.write_text(body)
 (base/'plans'/f'{n}.md').write_text((lane/'plan.md').read_text().replace(str(Path.home()),'~'))
 return dest
for j,order in enumerate(orders,1):
 d=work/'blind'/str(j)
 d.mkdir(parents=True,exist_ok=True)
 for k,n in zip('XYZ',order.split()):
  if not (work/'lanes'/n/'art.md').exists() or not (work/'lanes'/n/'text.md').exists():continue
  f=pair(n)
  shutil.copyfile(f,d/f'{k}.md')
 if (d/'ballot.json').exists():
  shutil.copyfile(d/'ballot.json',base/'ballots'/f'{j}.json')
print('Reviews',len(list((base/'reviews').glob('*.md'))))
print('Ballots',len(list((base/'ballots').glob('*.json'))))
