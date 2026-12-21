import subprocess as sp,json,yaml,sys
from pathlib import Path
sys.path.insert(0,'repo_merge/native')
from query_graph import CardLoader
def need(cond,n):
 if not cond:raise ValueError(n)
def load(ref,which):
 if ref=='34':s=Path('w34b_replay/delta_'+which).read_text()
 else:s=sp.check_output(['git','-C','repo_merge','show',ref+':native/'+which]).decode()
 if which.endswith('yaml'): rows=[row for sec in yaml.load(s,Loader=CardLoader).values() for row in sec]
 else:rows=[json.loads(r) for r in s.splitlines()]
 d={row['id']:row for row in rows}
 need(len(d)==len(rows),'duplicates')
 return d
for name in ['claims.jsonl','objects.yaml']:
 orig,old,base,new,w34=[load(ref,name) for ref in ['58f5b3a^','58f5b3a','HEAD^','HEAD','34']]
 need(all(new[k]==v for k,v in w34.items()),'W34')
 def delta(a,b):
  need(a.keys()<=b.keys(),'deletions')
  return {k:v for k,v in b.items() if a.get(k)!=v}
 need(delta(orig,old)==delta(base,new),'integration delta')
 need(delta(orig,base)==delta(old,new),'upstream delta')
 print(name,'upstream additions/changes preserved',len(delta(orig,base)),'integration delta identical',len(delta(base,new)),'W34B exact matches',len(w34))
