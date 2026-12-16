"""Check captured runs and re-derive totals without reading private input files."""
import csv,hashlib,re
from pathlib import Path
from datetime import datetime
base=Path(__file__).resolve().parent
def records(name):
 with (base/name).open() as f:return list(csv.DictReader(f))
def check():
 runs=records('usage.csv')
 roles=records('roles.csv')
 frames=records('frames.csv')
 assert len(runs)==len(frames)==9 and len({r['agent'] for r in roles})==len(roles)==33
 assert len({(r['model'],r['effort']) for r in roles})==1
 assert set(x['review'] for x in frames)==set(r['review'] for r in runs)
 for r in runs:
  k=r['review']
  selected=[row for row in roles if row['agent'][2:4]==k]
  assert sorted(row['agent'][-1] for row in selected)==['a','p','r']
  for row in selected:
   assert row['start']<row['end']
   typ=row['agent'][-1]
   if typ in 'ra':
    assert {'plan','card','six'}<=set(row['markers'].split())
    assert int(row['images'])==(13 if typ=='a' else 0)
    if typ=='r' and r['condition']=='C':assert 'manual' in row['markers']
   else:
    assert ('B' if r['condition']=='B' else 'A') in row['markers'].split()
  for name in ('seconds','net','output','total','fresh','cached'):
   assert abs(sum(float(row[name]) for row in selected)-float(r[name]))<.005
  assert int(r['net'])==int(r['fresh'])+int(r['output'])
  assert int(r['total'])==int(r['net'])+int(r['cached'])
  wall=datetime.fromisoformat(max(x['end'] for x in selected))-datetime.fromisoformat(min(x['start'] for x in selected))
  assert abs(wall.total_seconds()-float(r['wall']))<.01
  assert r['withinBudget']=='True'
  f=next(x for x in frames if x['review']==k)
  assert sum(int(f[k]) for k in list(f)[1:-1])==int(f['total'])
  packet=(base/'reviews'/f'{k}.md').read_text()
  assert len(re.findall('^## ',packet,re.M))==6
  assert not re.search('creative-production|video-spec-builder|historical-story-editor|agent.world|/private/tmp/',packet,re.I)
  assert (base/'plans'/f'{k}.md').exists()
 for j in range(1,7):
  row=next(x for x in roles if x['agent']=='sqj'+str(j))
  assert int(row['images'])==13, row['agent']
 assert len(records('scores.csv'))==108
 assert len(records('votes.csv'))==6
 for line in (base/'checksums.txt').read_text().splitlines():
  sha,file=line.split('  ',1)
  assert hashlib.sha256((base/file).read_bytes()).hexdigest()==sha,file
 print('Verified 9 plans, 18 reviewer receipts, 9 review packets, 6 judges and 108 story scores.')
if __name__=='__main__':check()
