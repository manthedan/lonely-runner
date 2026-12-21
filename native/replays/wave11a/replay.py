import json,pathlib,re
from data import *
import query_graph
def validate():
 raw=pathlib.Path('delta_objects.yaml').read_text()
 ids=re.findall(r'^  - id: (\S+)$',raw,re.M)
 orig=query_graph.load_object_ids()
 assert not set(ids)&orig and len(set(ids))==len(ids)
 try:
  import yaml
 except ImportError:
  yaml=None
 if yaml:
  Y=yaml.safe_load(raw)
  assert list(Y)==['objects','counterexamples']
  assert [v['id'] for group in Y.values() for v in group]==ids
 claims=query_graph.load_claims()
 for s in open('delta_claims.jsonl'):
  row=json.loads(s)
  assert set(row)==set('id kind hypotheses conclusion status depends_on killed_by source'.split())
  assert row['id'] not in claims
  claims[row['id']]=row
 err=query_graph.validate(claims,orig|set(ids))
 assert not err,err
 print("Merged DAG valid",len(claims),"claims",len(orig|set(ids)),"objects")
def table():
 rows=[s.split('|')[1:-1] for s in open('blueprint.md') if s.startswith(('|EX_','|RANDOM'))]
 assert len(rows)==len(suite())
 for name,l,t,m,r in rows:
  key=name.split()[0]
  V=suite()[key]
  if key.startswith('RANDOM'):assert ','.join(map(str,V))==name.split()[-1]
  assert F(l)==clearance(V)[0]==min(o.dist_to_int(F(t)*v) for v in V)
  if r:
   assert m=='A('+key+')'
   z=json.load(open('certificates/'+key+'.json'))['z'][-1]
   assert all((z+i*10**38)*10**6//10**82==int(r.replace('−','-')) for i in [-1,1])
  else:
   assert F(m.replace('−','-'))==-F(1,dict(EX_CONSEC_12=12,EX_DOUBLES_12=12,EX_TRIPLES_PLUS1_12=11,EX_N12_CAP=5,EX_TWOGRID_ZERO=3,EX_ODDS_2N_12=1,EX_COPRIME_1347=3)[key])
 print("Table entries verified")
if __name__=='__main__':validate();table()

def merged_lint():
 import tempfile,shutil,subprocess,sys
 from pathlib import Path
 assert len(Path('blueprint_phase2.md').read_text().splitlines())<=150
 with tempfile.TemporaryDirectory(dir='.') as folder:
  root=Path(folder);N=root/'native';N.mkdir()
  for name in ['README.md','CATALOG.md']:shutil.copyfile(name,root/name)
  for name in ['query_graph.py','oracle.py','lint_repo.py','legacy_dirs.txt']:shutil.copyfile(Path('native')/name,N/name)
  for name in ['claims.jsonl','objects.yaml','query_graph.py','oracle.py']:
   assert Path(name).read_bytes()==(Path('native')/name).read_bytes()
  (N/'claims.jsonl').write_text(Path('claims.jsonl').read_text().rstrip()+'\n'+Path('delta_claims.jsonl').read_text())
  original,counters=Path('objects.yaml').read_text().split('\ncounterexamples:\n')
  add,extra=Path('delta_objects.yaml').read_text().split('\ncounterexamples:\n')
  (N/'objects.yaml').write_text(original.rstrip()+'\n'+add.removeprefix('objects:\n')+'\ncounterexamples:\n'+counters.rstrip()+'\n'+extra)
  subprocess.run([sys.executable,str(N/'query_graph.py'),'--validate'],check=True)
  subprocess.run([sys.executable,str(N/'lint_repo.py')],check=True)
if __name__=='__main__':merged_lint()
