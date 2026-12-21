from testgate import *
def extract(f,V,q):
 H=max(V)
 assert gcd(*V)==1 and len(f)==4*H+1
 paths={0:[]}
 queue=[0]
 for i in queue:
  for v in V:
   j=(i+v)%H
   if j not in paths:
    paths[j]=paths[i]+[v]+([-H] if i+v>=H else [])
    queue.append(j)
 W=paths[1] if H>1 else [1]
 def edge(i,u):return (f[i+u]-f[i])%q
 def D(i):
  c=0
  for v in W:
   c+=edge(i,v) if v>0 else -edge(i+v,-v)
   i+=v
  return c
 b=[D(i) for i in range(2*H)]
 lo=[];hi=[]
 for v in V:
  C={edge(i,v)-sum(b[i:i+v]) for i in range(2*H-v+1)}
  assert len(C)==1
  c=C.pop();assert c%q==0
  lo.append(F(1-c,v));hi.append(F(q-1-c,v))
 assert max(lo)<=min(hi)
 t=max(lo)/q
 assert all(F(1,q)<=(v*t)%1<=1-F(1,q) for v in V)
 return t%1
def finite(V,q):
 H=max(V);f=[0]
 def go():
  i=len(f)
  if i==4*H+1:
   extract(f,V,q)
   return 1
  n=0
  for x in range(q):
   if any(i>=v and f[i-v]==x for v in V):continue
   if any(i>=u+v and (x-f[i-v])%q+(f[i-v]-f[i-v-u])%q!=(x-f[i-u])%q+(f[i-u]-f[i-v-u])%q for u,v in combinations(V,2)):continue
   f.append(x);n+=go();f.pop()
  return n
 assert bool(go())==(q*clearance(V)[0]>=1)
def check():
 for name,U in suite().items():
  V=sorted(v//gcd(*U) for v in U);H=max(V);q=len(V)+1;t=clearance(V)[1]
  extract([int(q*((n*t)%1)) for n in range(4*H+1)],V,q)
  D={x-y for x in V for y in V if x>y}-set(V)
  assert bool(D)==(H!=len(V))
  if D:
   u,v=next((x,y) for x in V for y in V if x-y in D)
   f={H-u:0,H-v:0}
   for i in range(H):
    if i not in f:f[i]=min(set(range(q))-{f[j] for j in f if abs(i-j) in V})
   assert len({f[H-v] for v in V})<q-1
 for V,q in [([1,2],3),([2,3],3),([1,3],3),([1,2,3],3),([1,2,3],4),([1,3,4],4)]:finite(V,q)
 for q in range(4,100):
  p=4*(q//2);V=sorted(set(range(1,q+1))-{2})
  f=[2*(i//4)+i%2 for i in range(p)]
  assert proper(f,V,q) and not grid(V,p,q)
 f=[0,1,0,1,2,3,2,3]
 assert proper(f,[1,3,4,7],5) and not grid([1,3,4,7],8,5)
 assert all(min(dist(v*a,p) for v in [1,3,4,7])*5<p for a,p in [(1,8),(3,8),(1,2),(1,6)])
 assert clearance([1,3,4,5,7,9,11,12])[0]==F(2,15)
 assert proper(f,[1,3,4,5,7,9,11,12],4)
 print("flatness checks passed")
if __name__=='__main__':check()
