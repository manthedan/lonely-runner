import oracle as o
from fractions import Fraction as F
from oracle import exact_L as clearance
from random import Random
def suite():
 d={name:list(V) for name,(V,N) in o.CANONICAL_SETS.items()}
 d['EX_COPRIME_1347']=[1,3,4,7]
 rng=Random(1157)
 for k in (3,5,7):d['RANDOM'+str(k)]=sorted(rng.sample(range(1,3*k+2),k))
 return d
def dist(a,p):
 return min(a%p,(-a)%p)
def gate():
 o.run_all_checks(False)
 from pathlib import Path
 ids=Path('objects.yaml').read_text()
 assert all('id: '+s in ids for s in ['EX_F_KILL','EX_239_240','EX_G2_BARRIER'])
 assert F(239,240)<1
 for name,V in suite().items():
  L,t=clearance(V);q=len(V)+1
  assert L>=F(1,q)
  assert (L>F(1,q))==(o.exact_p_N(V,q)>0)
  print(name,L,t,flush=True)
if __name__=='__main__':gate()
