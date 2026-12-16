"""Prepare blind copies and collect ballots without modifying the reviews."""
from pathlib import Path
import re,sys,shutil
base=Path(__file__).resolve().parent
def freeze(p,data):
 if p.exists(): assert p.read_bytes()==data,p
 else:p.write_bytes(data)
def clean(name):
 s=(base/name).read_text()
 s=re.sub(r'\[([^\]]+)\]\([^)]*\.html\)',r'\1',s)
 s=re.sub(r'^我按 Agent World 的 ChatGPT 版技能指令，.*?以下是编辑判断，','以下是编辑判断，',s,flags=re.M)
 assert not re.search(r'Agent World|/Users/|/private/tmp/|\.html',s)
 return s.strip().encode()
def choices():
 vals={k:clean(n) for k,n in zip('ABC',['original.md','draft.md','review.md'])}
 if vals['B']==vals['C']:del vals['B']
 return vals
def orders(vals):
 return ('BCA','CAB','ABC') if len(vals)==3 else ('AC','CA','AC')
if __name__=='__main__':
 work=Path(sys.argv[1])
 vals=choices()
 for i,order in enumerate(orders(vals),1):
  d=work/f'j{i}';d.mkdir(exist_ok=True)
  for label,condition in zip('XYZ',order):freeze(d/(label+'.md'),vals[condition])
  if (d/'ballot.json').exists():freeze(base/'ballots'/f'{i}.json',(d/'ballot.json').read_bytes())
 print('Trials',list(vals),'ballots',len(list((base/'ballots').glob('*.json'))))
