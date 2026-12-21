from fractions import Fraction as Q
from itertools import product
import runpy
inp=runpy.run_path('compile_inputs.py')
laws=inp['read_laws']()
offers,atom,line=inp['options'](laws)
R=list(product(range(5),range(7)))
def cl(u):
 x,y=u
 return 2*int(y==0)+int(x==0)
P=[(0,0,-1),(0,-5,4),(-7,0,6),(28,30,-24)]
checks=0
def evalw(w):
 global checks
 checks+=1
 assert len(w)==35 and min(w)>=0 and sum(w)==1
 assert sum(s for s,u in zip(w,R)if not cl(u))>=Q(12,25)
 return tuple(sum(s*P[cl(u)][i]for s,u in zip(w,R))for i in range(3))
def direct(p,a,b,e):
 q=35//p
 def per(x,y):
  if p==7:x,y=y,x
  s=a if e==0 or y==0 else b
  z=Q(1,q)if e else (Q(1,q-1)if y else Q(0))
  return z*(s if not x else (1-s)/(p-1))
 return evalw([per(*u)for u in R])
for p in (5,7):
 for z,h,k in product(range(2),range(2),range(1,p)):
  exp=set()
  for (r,M),v in laws.items():
   if r!=p or M%2!=h or M.bit_count()!=k+h:continue
   exp.add(tuple(sorted(set(direct(p,a,b,1-z)for a,b in v if not z or a==b))))
  f=line[p,z,h,k]
  assert (f&(-f))==f
  assert set(offers[f.bit_length()-1])==exp
for c in range(4):
 ok=[cl(u)&c==0 for u in R]
 v=evalw([Q(int(t),sum(ok))for t in ok])
 assert offers[atom[c].bit_length()-1]==((v,),)
for w in [(5,9,12,22),(10,19,23,44)]:
 total=sum(w[cl(u)]for u in R)
 assert evalw([Q(w[cl(u)],total)for u in R]) == inp['dense_price'](w)
print('exact price checks',checks)
# Independently enumerate every parameter pattern, ensuring unpruned coverage.
retained=inp['patterns'](atom,line)
count=0
for e,f,o in product(range(5),range(7),range(2)):
 for ca,cb,ra,rb in product(*[range(1 if empty else sz+1)for empty,sz in ((f==6,4),(f==0,4),(e==4,6),(e==0,6))]):
  K=min((4-e)*ra+e*rb, (6-f)*ca+f*cb,
        (4-e)*ra+(6-f)*min(ca,e)+f*min(cb,e),
        e*rb+(6-f)*min(ca,4-e)+f*min(cb,4-e))
  if not e+f+o+K: continue
  mask=0
  for c,val in enumerate([K,f,e,o]):
   if val:mask|=atom[c]
  for p,z,h,val in [(5,0,0,ca),(5,0,1,cb),(7,0,0,ra),(7,0,1,rb),(5,1,o,e),(7,1,o,f)]:
   if val:mask|=line[p,z,h,val]
  assert any(t>=K+e+f+o and not m&~mask for m,t in retained.items())
  count+=1
print('covered parameter choices',count)
