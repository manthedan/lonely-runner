from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
from data import suite
import oracle as o

def graph(V):
 return [(i,i+v) for v in V for i in range(4*max(V)+1-v)]
def branches(f,V):
 assert len(f)==4*max(V)+1 and all(f[i]!=f[j] for i,j in graph(V))
 return {(i,j):int(f[j]<f[i]) for i,j in graph(V)}
def winding(B,u,v):
 g=gcd(u,v);n=u+v
 return sum(B[i,i+u] if i<v else -B[i-v,i] for i in range(0,n,g))
def curl(B,V):
 return {(i,u,v):B[i,i+u]+B[i+u,i+u+v]-B[i,i+v]-B[i+v,i+u+v] for u,v in combinations(V,2) for i in range(4*max(V)+1-u-v)}
def allowed(B,V,q):
 for u,v in combinations(V,2):
  w=winding(B,u,v)*gcd(u,v)
  if min(w+u,v-w)*q<u+v:return False
 return True
def sectors(V,q):
 # Evaluate the branch labels at the left endpoints of all possible sectors
 return sorted({tuple(int(t*v) for v in V)
   for u in V for i in range(u) for t in [F(q*i+1,q*u)]
   if all(1<=q*((t*v)%1)<=q-1 for v in V)})
def project(B,V,b):
 b=dict(zip(V,b));return {(i,j):c+b[j-i] for (i,j),c in B.items()}
def flow(z):
 # Integral cycle improvement, followed by primal-dual equality verification.
 n=max(j for i,j in z)+1
 y={e:0 for e in z}
 while True:
  arcs=[(i,j,z[i,j]) for i,j in z if y[i,j]<1]+[(j,i,-z[i,j]) for i,j in z if y[i,j]>-1]
  p=[0]*n;par=[None]*n
  for _ in range(n):
   w=None
   for i,j,c in arcs:
    if p[i]+c>p[j]:
     p[j]=p[i]+c;par[j]=i;w=j
   if w is None:break
  if w is None:break
  for _ in range(n):w=par[w]
  start=w;gain=0
  while True:
   i=par[w];e=(min(i,w),max(i,w));a=1 if i<w else -1
   y[e]+=a;gain+=a*z[e]
   w=i
   if w==start:break
  assert gain>0
 J={(i,j):c+p[i]-p[j] for (i,j),c in z.items()}
 cost=sum(map(abs,J.values()))
 net=[0]*n
 for (i,j),t in y.items():
  assert abs(t)<=1
  net[i]-=t;net[j]+=t
 assert not any(net) and cost==sum(y[e]*z[e] for e in z)
 return cost,J,y
def gate():
 o.run_all_checks(False)
 for name,U in suite().items():
  V=sorted(v//gcd(*U) for v in U);q=len(V)+1
  S=sectors(V,q)
  L,t=o.exact_L(V)
  assert bool(S)==(q*L>=1)
  assert tuple(int(t*v) for v in V) in S
  P,f=o.greedy_periodic_coloring(V)
  B=branches([f[i%P] for i in range(4*max(V)+1)],V)
  for b in S:
   A=project({e:0 for e in B},V,b)
   assert allowed({e:-x for e,x in A.items()},V,q)
  if max(V)<=13:
   c,J,y=flow(project(B,V,S[0]))
   C={e:B[e]-J[e] for e in B}
   assert not any(curl(C,V).values()) and allowed(C,V,q)
  print(name,len(S),'sectors')

def costs(f,V):
 B=branches(f,V); q=len(V)+1
 ans=[]
 for b in sectors(V,q):
  c,J,y=flow(project(B,V,b))
  C={e:B[e]-J[e] for e in B}
  assert curl(J,V)==curl(B,V)
  assert not any(curl(C,V).values()) and allowed(C,V,q)
  ans.append(c)
 return ans
def examples():
 V=[1,4,5];f=list(map(int,'121023021013032021013'))
 B=branches(f,V)
 assert sectors(V,4)==[(0,1,1),(0,2,3)]
 assert costs(f,V)==[8,9]
 assert [[sum(B[i,i+1] for i in range(j,j+v))-B[j,j+v] for j in range(0,20,v)] for v in [4,5]]==[[2,1,1,2,2],[2,2,2,2]]
 T=[]
 for x in range(1,4):
  row=[]
  for y in range(1,4):
   val,J,_=flow(project(B,V,[0,x,y]))
   assert curl(J,V)==curl(B,V)
   if val==7:assert not allowed({e:B[e]-J[e] for e in B},V,4)
   row.append(val)
  T.append(row)
 assert T==[[8,11,26],[23,7,9],[40,24,14]]
 print('V=145, curvature-only vs admissible optimum',min(map(min,T)),min(costs(f,V)))
 V=[1,2,3,4,5]
 f,g=[list(map(int,x*4))[:21] for x in ['031542','013524']]
 A=branches(f,V);B=branches(g,V)
 assert curl(A,V)==curl(B,V)
 assert sectors(V,6)==[(0,0,0,0,0),(0,1,2,3,4)]
 assert [winding(A,1,v) for v in V[1:]]==[1,1,2,3]
 assert [winding(B,1,v) for v in V[1:]]==[0,0,1,1]
 assert costs(f,V)==[24,19] and costs(g,V)==[16,24]
 print('Identical signed curvature, different minimum slip counts',min(costs(f,V)),min(costs(g,V)))
def families():
 for k in range(3,14):
  q=k+1;V=sorted([3]+[1+i*q for i in range(k-1)])
  f=[2]+[i%q for i in range(1,4*max(V)+1)]
  B=branches(f,V)
  assert sum(map(abs,curl(B,V).values()))==k-1
  # Increase the color at 0 from 2/q to 1, all others fixed.
  assert sum(abs(B[i,j]+(j-i)//q-j//q+i//q-int(i==0)) for i,j in B)==1
 for r in range(1,21):
  H=4*r+1;V=[1,2,H]
  for s in range(1,r+1):
   a=H-2*s-1
   u=[1]*a+[2]+[3]*(2*s-1)+[2]
   j=[int(i>a and (i-a)%2) for i in range(H)]
   z=[x-4*y for x,y in zip(u,j)]
   assert sum(z)==H and sum(j)==s
   assert all(1<=x+y<=3 for x,y in zip(z,z[1:]+z[:1]))
   f=[0]
   for x in z*4:f.append((f[-1]+x)%4)
   B=branches(f,V)
   assert sum(map(abs,curl(B,V).values()))==7
   for start in (0,a):
    E=set()
    for n in range(4):
     for t in range(s):
      i=n*H+start+2*t
      assert B[i,i+1]+B[i+1,i+2]-B[i,i+2]==int(start==a)
      E.update([(i,i+1),(i+1,i+2),(i,i+2)])
    assert len(E)==12*s
   if r<=3:assert min(costs(f,V))==4*s
 print('Sharp k-1 curvature and constant-energy families verified')
if __name__=='__main__':
 gate();examples();families()
