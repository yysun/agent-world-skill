"""Recalculate the reconciled draft from the transcribed panel operations."""
import csv,re
from pathlib import Path
base=Path(__file__).resolve().parent
with (base/'edits.csv').open() as h:rows=list(csv.DictReader(h))
for row in rows:
 original=int(row['original'])
 pool=set(range(1,original+1))
 dropped=list(map(int,row['removed'].split()))
 merged=[tuple(map(int,x.split('>'))) for x in row['merged_into'].split()]
 for i in [*dropped,*[s for s,t in merged]]:pool.remove(i)
 assert all(t in pool for s,t in merged)
 n=len(pool)+int(row['added'])
 assert n==int(row['draft'])
 print(row['story'],n)
assert sum(int(r['original']) for r in rows)==104
assert sum(int(r['archived']) for r in rows)==80
for name in ('draft','review'):
 p=base/(name+'.md')
 if not p.exists():continue
 counts=re.findall(r'^## .*?(\d+)\s*幅\s*→\s*(\d+)\s*幅',p.read_text(),re.M)
 assert counts==[(row['original'],row['draft']) for row in rows],counts
