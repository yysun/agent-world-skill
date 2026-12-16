"""Summarize paired six-story reviews, retaining differences between blind assessors."""
from pathlib import Path
import csv, statistics, itertools
here=Path(__file__).resolve().parent
def read(name):
 with (here/name).open() as f: return list(csv.DictReader(f))
votes=read('votes.csv')
ratings=read('scores.csv')
issues=read('issues.csv') if (here/'issues.csv').exists() else []
for stage in ('raw','joined'):
 rows=[row for row in votes if row['stage']==stage]
 print(stage,'ballots',len(rows))
 for x,y in itertools.combinations('ABCD',2):
  h=[float(row[x+'over'+y]) for row in rows]
  print(x,y,h.count(1),h.count(.5),h.count(0),end=' / ')
 print()
 flagged=[r for r in issues if r['stage']==stage]
 for typ in ['conflicts','flags']:
  counts={}
  for r in flagged:
   if r['type']==typ:
    k=(r['review'],r['story'])
    counts[k]=counts.get(k,0)+1
  print(typ,len(counts),'both judges',sum(v==2 for v in counts.values()))
 if rows:print('quality',round(statistics.mean(int(r['total']) for r in ratings if r['stage']==stage)*4,2))
if len(votes)==12:
 with (here/'deltas.csv').open('w') as f:
  cols=['method','review','raw','joined','change','rawConflicts','joinedConflicts']
  wr=csv.DictWriter(f,cols,lineterminator='\n');wr.writeheader()
  for c in 'ABCD':
   for k in sorted({r['review'] for r in ratings if r['method']==c}):
    state=dict(method=c,review=k)
    for stage in ('raw','joined'):
     state[stage]=round(statistics.mean(int(r['total']) for r in ratings if r['review']==k and r['stage']==stage)*4,2)
     state[stage+'Conflicts']=len({r['story'] for r in issues if r['review']==k and r['stage']==stage and r['type']=='conflicts'})
    state['change']=round(state['joined']-state['raw'],2)
    wr.writerow(state)
