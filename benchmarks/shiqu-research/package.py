"""Pair the new reports, then mask all four approaches for each judging round."""
from pathlib import Path
import re,sys,shutil
base=Path(__file__).resolve().parent
work=Path(sys.argv[1])
blocks=['41 24 72 58','16 95 33 63','64 51 87 29']
titles='烛影斧声 东宫惊变 夺命红丸 刺马 帝后末日 刺宋'.split()
def freeze(source,dest):
 if not source.exists():return
 if dest.exists(): assert source.read_bytes()==dest.read_bytes(),source
 else:shutil.copyfile(source,dest)
def check(text):
 headings=re.findall(r'^## .+?$',text,re.M)
 assert len(headings)==6 and all(t in h for t,h in zip(titles,headings)),headings
 assert not re.search(r'agent.world|creative-production|video-spec|/private/tmp/|historical-story-editor|/Users/',text,re.I)
def pair(n):
 d=work/'lanes'/n
 for name in ['plan','sources']:
  if (d/(name+'.md')).exists():
   (base/'plans'/f'{n}-{name}.md').write_text((d/(name+'.md')).read_text().replace(str(Path.home()),'~'))
 parts=[]
 for name in ['text','art']:
  f=d/(name+'.md')
  if not f.exists():return
  s=f.read_text();check(s)
  parts.append(re.split('^## .+?$',s,flags=re.M)[1:])
 body='\n\n'.join(f'## {i} {title}\n\n{x.strip()}\n\n{y.strip()}' for i,(title,x,y) in enumerate(zip(titles,*parts),1))+'\n'
 out=base/'reviews'/f'{n}.md'
 if out.exists(): assert out.read_text()==body
 else:out.write_text(body)
for file in ['judge.md','coordinator.md']:freeze(base/file,work/file)
for n in ('24','63','51'):pair(n)
for block,line in enumerate(blocks):
 for n in line.split():
  folder=work/'lanes'/n;folder.mkdir(exist_ok=True)
  raw=(base if n in ['24','63','51'] else base.parent/'shiqu')/'reviews'/f'{n}.md'
  freeze(raw,folder/'pair.md')
  if (folder/'result.md').exists():
   check((folder/'result.md').read_text())
   freeze(folder/'result.md',base/'final'/f'{n}.md')
 for rev in (0,1):
  order=line.split()[::(-1 if rev else 1)]
  for stage,filename in [('r','pair.md'),('f','result.md')]:
   label=stage+str(2*block+1+rev)
   target=work/'blind'/label;target.mkdir(exist_ok=True,parents=True)
   for key,n in zip('XYZW',order):
    freeze(work/'lanes'/n/filename,target/(key+'.md'))
   freeze(target/'ballot.json',base/'ballots'/(label+'.json'))
print([len(list((base/i).glob('*'))) for i in ('plans','reviews','final','ballots')])
