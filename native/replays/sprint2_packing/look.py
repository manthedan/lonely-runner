from math import gcd
def gen(n,shift=True):
 H=9*n//4
 for q in range(n+1,2*n+1):
  for x in range(1,(q+1)//2):
   if gcd(q,x)!=1: continue
   r=sorted(v for y in (x,q-x,q) for v in range(y,H+1,q))
   yield ('P',q,x), tuple(v for v in r if v<=n), tuple(v for v in r if v>n)
 if shift:
  for q in range(1,n+1):
   for x in range(1,q+1):
    if gcd(q,x)!=1:continue
    r=sorted(v for i in range(1,4) for v in range(i*n-q+(i*x-i*n-1)%q+1,min(i*n+q,H+1),q))
    yield ('S',q,x),tuple(v for v in r if v<=n), tuple(v for v in r if v>n)
def get(n,s,rows=None):
 f={2*x for x in s if 2*x>n}
 if rows==None:rows=gen(n)
 t={}
 for tag,a,b in rows:
  if s.issuperset(a) and f.isdisjoint(b):
   t.setdefault(b,[]).append((tag,a))
 return t
def greedy(t):
 u=set()
 for b in sorted(t,key=lambda b:(len(b),b)):
  if u.isdisjoint(b):
   u.update(b)
   yield b
if __name__=='__main__':
 for n in (40,):
  for s in (set(range(1,n+1,2)),set(range(1,n//2+1,2)),set(range(n//2+1,n+1,2))):
   t=get(n,s)
   print(n,s)
   for b in greedy(t):print(b,t[b][:2])
