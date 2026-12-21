from data import *
from itertools import product,combinations
from math import gcd
def curls(f,V,q):
 p=len(f)
 def d(n,v):return (f[(n+v)%p]-f[n%p])%q
 return {(u,v):tuple((d(i+u,v)-d(i,v)-d(i+v,u)+d(i,u))//q for i in range(p)) for u,v in combinations(V,2)}
def proper(f,V,q):
 return all(f[n]!=f[(n+v)%len(f)] for n in range(len(f)) for v in V)
def grid(V,p,q):
 return [a for a in range(1,p) if min(dist(a*v,p)*q for v in V)>=p]
def checks():
 gate()
 for name,V in suite().items():
  V=sorted(V);q=len(V)+1; L,t=clearance(V); p=t.denominator
  f=[int(q*((t*i)%1)) for i in range(p)]
  assert proper(f,V,q) and not any(map(any,curls(f,V,q).values()))
  for m in range(2,2*max(V)+1):
   D=set(range(m))
   for v in V:
    D-={a for a in range(m) if dist(v*a,m)*q<m}
   assert sorted(D)==grid(V,m,q)
 for p in range(3,9):
  for V in combinations(range(1,p),2):
   if gcd(*V,p)>1:continue
   q=3
   for tail in product(range(q),repeat=p-1):
    f=(0,)+tail
    if proper(f,V,q) and not any(map(any,curls(f,V,q).values())):assert grid(V,p,q)
 V=[1,3,4];f=[0,1,0,1,2,3,2,3]
 assert proper(f,V,4) and not grid(V,8,4)
 print(curls(f,V,4))
if __name__=='__main__':checks()
