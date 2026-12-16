"""Recalculate the six anonymized scorecards, head-to-head points and resource medians."""
import json,csv,itertools,statistics
from pathlib import Path
from collections import Counter,defaultdict
here=Path(__file__).resolve().parent
orders=['41 72 58','58 72 41','16 95 33','33 95 16','64 87 29','29 87 64']
with (here/'usage.csv').open() as stream:
 runs={r['review']:r for r in csv.DictReader(stream)}
assert len(runs)==9
metrics='accuracy narrative engagement pacing actionable'.split()
def save(name,data):
 with (here/name).open('w') as f:
  w=csv.DictWriter(f,list(data[0]),lineterminator='\n')
  w.writeheader();w.writerows(data)
points=Counter(); by=defaultdict(list); flags=[]; scores=[]; ballots=[]
for j,order in enumerate(orders,1):
 ballot=json.loads((here/'ballots'/f'{j}.json').read_text())
 assert set(ballot)==set('XYZ')
 sums={}
 for key,n in zip('XYZ',order.split()):
  b=ballot[key]; c=runs[n]['condition']; a=b['scores']
  assert len(a)==6 and all(len(row)==5 and all(type(i)==int and 1<=i<=5 for i in row) for row in a)
  for i,row in enumerate(a,1):
   scores.append(dict(judge=j,label=key,condition=c,review=n,story=i,**dict(zip(metrics,row)),total=sum(row)))
  by[c]+=a
  sums[c]=sum(map(sum,a))
  for flag in b['flags']:flags.append((j,n,flag))
 record=dict(judge=j,order=order,**{c:sums[c] for c in 'ABC'})
 for l,r in itertools.combinations('ABC',2):
  pts=1 if sums[l]>sums[r] else 0 if sums[l]<sums[r] else .5
  points[l+r]+=pts;points[r+l]+=1-pts
  record[l+'over'+r]=pts
 ballots.append(record)
save('scores.csv',scores)
save('votes.csv',ballots)
summary=[]
for c in 'ABC':
 a=by[c];t=[r for r in runs.values() if r['condition']==c]
 assert len(a)==36 and len(t)==3
 result=dict(condition=c,**{k:round(statistics.mean(z),3) for k,z in zip(metrics,zip(*a))},quality=round(sum(map(sum,a))/9,2))
 for k in ['seconds','wall','parallelEstimate','fresh','cached','output','net','total']:
  result[k]=statistics.median(float(r[k]) for r in t)
 summary.append(result)
save('summary.csv',summary)
for x in summary:print(x)
print('Points',dict(points))
print('Flags',flags)
print('B vs A change', {k:round(100*(summary[1][k]/summary[0][k]-1),2) for k in ['seconds','parallelEstimate','output','net','total']})
