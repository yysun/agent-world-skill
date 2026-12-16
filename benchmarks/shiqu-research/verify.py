"""Check the saved run receipts, report structure, input and baseline integrity."""
import csv, re, hashlib, sys, json
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parent
past=base.parent/'shiqu'
def data(name):
 with (base/name).open() as f:return list(csv.DictReader(f))
def hashcheck(folder,manifest):
 for line in manifest.read_text().splitlines():
  digest,name=line.split('  ',1)
  assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest,name
hashcheck(past,past/'checksums.txt')
if len(sys.argv)>1:
 hashcheck(Path(sys.argv[1])/'common',past/'inputs/sha256.txt')
full=(base/'agent-world/SKILL.md').read_text().split('---\n',2)[2].strip()
assert full==(base/'Agent-World.txt').read_text().strip() and len(full)<=8000
assert full.split('## Reconcile\n')[1].split('## Patterns')[0].strip() in (base/'coordinator.md').read_text()
roles=data('roles.csv')
assert len(roles)==len(set(x['agent'] for x in roles))==33
assert len({(r['model'],r['effort']) for r in roles+data('../shiqu/roles.csv')})==1
for row in roles:
 name=row['agent']
 marks=row['markers'].split()
 assert int(row['net'])==int(row['output'])+int(row['fresh'])
 assert int(row['total'])==int(row['net'])+int(row['cached'])
 if name.endswith('p'):
  assert 'research' in marks and 'source' in marks and 1<=int(row['web'])<=4
  plan=(base/'plans'/(name[2:4]+'-plan.md')).read_text()
  assert len(re.findall('https?://',plan))>=2
  assert len(re.sub(r'https?://[^)]+','',plan))<=550
 else:assert int(row['web'])==0
 if name.endswith(('a','r')):assert {'plan','six','card'}<=set(marks),name
 if name.endswith('c'):assert 'join' in marks,name
 if not name.endswith(('p','r')):assert int(row['images'])==13,name
runs=data('usage.csv')
assert len(runs)==24 and len(data('scores.csv'))==288 and len(data('votes.csv'))==12
assert Counter((r['method'],r['stage']) for r in runs)==Counter({(m,s):3 for m in 'ABCD' for s in ('raw','joined')})
for r in runs:
 n=r['review']
 f=(base/'final' if r['stage']=='joined' else (base if r['method']=='D' else past)/'reviews')/(n+'.md')
 s=f.read_text()
 assert len(re.findall(r'^## ',s,re.M))==6
 assert not re.search(r'agent.world|creative-production|video-spec|/private/tmp/|historical-story-editor|/Users/',s,re.I)
for b in data('votes.csv'):
 order=b['order'].split();assert len(set(order))==4
 tag=('f' if b['stage']=='joined' else 'r')+b['judge']
 if len(sys.argv)>1:
  for letter,n in zip('XYZW',order):
   source=(base/'final' if b['stage']=='joined' else (base if n in ['24','63','51'] else past)/'reviews')/(n+'.md')
   assert source.read_bytes()==(Path(sys.argv[1])/'blind'/tag/(letter+'.md')).read_bytes()
if (base/'checksums.txt').exists():hashcheck(base,base/'checksums.txt')
print('Verified 3 research plans, 6 reviewers, 12 coordinator reports, 12 blind ballots and 288 story scores.')
