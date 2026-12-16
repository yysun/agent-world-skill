"""Freeze the paired reviews and collect ballots from an isolated working folder."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
work=Path(sys.argv[1])
def freeze(file,data):
 if file.exists():assert file.read_bytes()==data,file
 else:file.write_bytes(data)
answers={'A':(base.parent/'yuanshi-discovery/review.md').read_bytes(),'B':(base/'review.md').read_bytes()}
for i,order in enumerate(['AB','BA','BA','AB'],1):
 d=work/f'j{i}';d.mkdir(exist_ok=True)
 for k,letter in zip('XY',order):
  freeze(d/(k+'.md'),answers[letter])
 if (d/'ballot.json').exists():
  freeze(base/'ballots'/f'{i}.json',(d/'ballot.json').read_bytes())
print('Verified 4 pairs and collected',len(list((base/'ballots').glob('*.json'))),'ballots')
