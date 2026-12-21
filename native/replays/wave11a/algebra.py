from data import suite,dist,clearance
from math import gcd,isqrt
from itertools import combinations
def primecheck(V,p):
 q=len(V)+1;h=p//2;b=(p-1)//q
 A={pow(v,-2,p) for v in V}
 d=b*len(A)
 assert d<2*h
 c=[1]
 for a in sorted(A):
  for j in range(1,b+1):
   c.append(0)
   for i in range(len(c)-1,0,-1):c[i]=(c[i]-a*j*j*c[i-1])%p
 r=[0]*h
 for i,y in enumerate(c):r[(d-i)%h]=(r[(d-i)%h]+y)%p
 good=sum(all(q*dist(i*v,p)>=p for v in V) for i in range(1,h+1))
 assert bool(good)==any(r)
 if good:assert good>=h-max(i for i,t in enumerate(r) if t)
 if d<h:assert good>=h-d
 else:
  s=d-h
  assert (not good)==(not any(c[s+1:h]) and all((x+y)%p==0 for x,y in zip(c,c[h:])))
  if s+1<h and c[s+1]:assert good
 return d-h,c,good
def sharp(M):
 q=(M-1)//2
 U=[v for v in range(1,q+1) if gcd(v,M)==1]
 cycles=[];seen=set()
 for a in U:
  if a in seen:continue
  t=[];x=a
  while x not in seen:
   seen.add(x);t.append(x);x=dist(2*x,M)
  assert x==a
  cycles.append(t)
 assert len({len(t) for t in cycles})==1
 d=len(cycles[0]);c=len(cycles);h=len(U)
 assert c*d==h
 order=[x for t in cycles for x in t[:d-d%2:2]]
 if d%2:order.extend(t[-1] for t in cycles)
 order.extend(x for t in cycles for x in t[1::2])
 def count(m):return h-min(h,2*m,m+c*(d//2))
 covered=set()
 for m,x in enumerate(order,1):
  covered.update([x,dist(2*x,M)])
  assert h-len(covered)==count(m)
 if M<=29:
  for m in range(h+1):
   assert min(h-len({dist(a*b,M) for a in A for b in [1,2]}) for A in combinations(U,m))==count(m)
 if M in [2**i-1 for i in range(5,16,2)]:
  assert 2**d-1==M and count((h+1)//2)>0
  m=(h+1)//2
  V=[pow(x,-1,M) for x in order[:m]]+[1+j*M for j in range(1,q-m)]
  assert len(set(V))==q-1 and all(v%M for v in V)
  a=min(set(U)-{dist(j*x,M) for j in (1,2) for x in order[:m]})
  assert min(q*dist(a*v,M) for v in V)>=M
def algebra():
 for name,V in suite().items():
  for p in range(3,111,2):
   if any(p%j==0 for j in range(2,isqrt(p)+1)) or any(v%p==0 for v in V):continue
   s,c,g=primecheck(V,p)
   if name=='EX_N32_OUTLIER' and p==97:
    print('W32, p=97, surplus, first gap coefficient, witness classes',s,c[s+1],g)
    assert s==14 and c[15]
 for M in list(range(7,151,2))+[2**d-1 for d in range(9,16,2)]:sharp(M)
 for p in [5,7,11,13,17,19,23,29,31]:
  q=p-1;h=p//2
  for V,ok in [(list(range(1,p-1)),False),([1+i*p for i in range(q-1)],True)]:
   assert bool(primecheck(V,p)[2])==ok
 print("algebra verified")
if __name__=='__main__':algebra()
