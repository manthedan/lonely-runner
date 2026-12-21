"""Integer interval proof checker for Chebyshev saddle point certificates."""
import json
from math import comb,factorial,isqrt
from data import suite
S=10**82
R=10**38
class I:
 def __init__(self,a,b=None):
  self.l=a;self.u=a if b is None else b
  assert isinstance(a,int) and isinstance(self.u,int) and a<=self.u
 def __neg__(self):return I(-self.u,-self.l)
 def __add__(self,b):
  if isinstance(b,int):b=I(b*S)
  return I(self.l+b.l,self.u+b.u)
 __radd__=__add__
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return b+(-self)
 def __mul__(self,b):
  if isinstance(b,int):return I(min(b*self.l,b*self.u),max(b*self.l,b*self.u))
  p=(self.l*b.l,self.l*b.u,self.u*b.l,self.u*b.u)
  return I(min(p)//S,-(-max(p)//S))
 __rmul__=__mul__
 def mag(self):return max(abs(self.l),abs(self.u))
 def __repr__(self):return f'[{self.l},{self.u}]/S'
def dot(a,b):
 assert len(a)==len(b)
 return sum(u*v for u,v in zip(a,b))
def cheb(t,N):
 b=[I(S),t];d=[I(0),I(S)];dd=[I(0),I(0)]
 for i in range(2,N+1):
  b.append(2*t*b[-1]-b[-2]);d.append(2*b[-2]+2*t*d[-1]-d[-2]);dd.append(4*d[-2]+2*t*dd[-1]-dd[-2])
 return b,d,dd
def system(z,V,A,n,e):
 s=len(A)
 a=z[:s];m=z[s:s+n];x=z[s+n:-1]+([I(-S)] if e else []);c=z[-1]
 row=lambda:[I(0)]*len(z)
 y=[];J=[]
 T,D,DD=zip(*(cheb(t,max(V)) for t in x))
 for i in range(n):
  r=row();r[:s]=[T[i][v] for v in A];r[-1]=I(-S)
  y.append(dot(r[:s],a)-c)
  if i<n-e:r[s+n+i]=dot([D[i][v] for v in A],a)
  J.append(r)
 for i in range(n-e):
  r=row();r[:s]=[D[i][v] for v in A]
  y.append(dot(r[:s],a))
  r[s+n+i]=dot([DD[i][v] for v in A],a);J.append(r)
 for v in A:
  r=row();r[s:s+n]=[T[i][v] for i in range(n)]
  y.append(dot(r[s:s+n],m)-c)
  r[s+n:-1]=[m[i]*D[i][v] for i in range(n-e)]
  r[-1]=I(-S);J.append(r)
 r=row();r[:s]=[I(S)]*s;J.append(r);y.append(sum(a)-1)
 return y,J,[dot([b[v] for b in T],m)-c for v in V if v not in A]
def poly(a,A,c):
 t=[[1],[0,1]]
 for i in range(2,max(A)+1):
  t.append([x-y for x,y in zip([0]+[2*v for v in t[-1]],t[-2]+[0,0])])
 b=[-c]+[I(0)]*max(A)
 for v,w in zip(A,a):
  for j,h in enumerate(t[v]):b[j]+=h*w
 return b
def divide(b,x):
 r=[b[-1]]
 for a in b[-2:0:-1]:r.append(a+x*r[-1])
 assert (b[0]+x*r[-1]).l<=0<=(b[0]+x*r[-1]).u
 return r[::-1]
def positive(b):
 # factorial(d) times Bernstein coefficients on [-1,1]
 d=len(b)-1
 h=[sum(b[j]*(comb(j,i)*2**i*(-1)**(j-i)) for j in range(i,d+1)) for i in range(d+1)]
 coeff=[sum(h[i]*(comb(j,i)*factorial(i)*factorial(d-i)) for i in range(j+1)) for j in range(d+1)]
 def sub(r,k):
  if min(r)>=0:return
  assert k>0 and r[0]>=0 and r[-1]>=0,(r[0],r[-1])
  l=[];u=[]
  for i in range(d+1):
   l.append(r[0]<<(d-i));u.append(r[-1]<<(d-i))
   r=[x+y for x,y in zip(r,r[1:])]
  sub(l,k-1);sub(u[::-1],k-1)
 sub([t.l for t in coeff],24)
def certify(name):
 V=suite()[name];w=json.load(open('certificates/'+name+'.json'))
 A,n,e,h,z,B=[w[k] for k in ('A','n','e','h','z','B')]
 assert e in (0,1) and h==(2 if name.startswith('RANDOM') else 1)
 U=[v//h for v in V if v%h==0]
 s=len(A);N=len(z)
 assert set(A)<=set(U) and len(set(A))==s and N==s+2*n-e+1 and len(B)==N
 box=[I(j-R,j+R) for j in z]
 y=system(list(map(I,z)),U,A,n,e)[0]
 _,J,off=system(box,U,A,n,e)
 for i,r in enumerate(B):
  r=list(map(I,r))
  err=sum((dot(r,t)-int(i==j)).mag() for j,t in enumerate(zip(*J)))
  assert 2*err<S and 2*dot(r,y).mag()<R,(i,err,dot(r,y))
 a=box[:s];m=box[s:s+n];x=box[s+n:-1];c=box[-1]
 assert min(t.l for t in a+m)>0 and c.u<0
 assert all(-S<t.l<=t.u<S for t in x) and all(t.l>u.u for t,u in zip(x,x[1:]))
 assert all(t.u<0 for t in off)
 b=poly(a,A,c)
 for t in x:b=divide(divide(b,t),t)
 if e:b=divide(b,I(-S))
 positive(b)
 if h==2:
  odd=[v for v in V if v%2]
  assert len(odd)==1 and not e
  if name=='RANDOM5':
   assert odd==[3] and A==[4,5,6,7] and n==2 # exact lift identity in blueprint
  else:
   gain=[I(isqrt(max(0,(S+cheb(t,odd[0])[0][-1].l)*S//2))) for t in x]
   assert (dot(gain,m)+c).l>0
 print(name,'isolated value in',c)
if __name__=='__main__':
 for name in ['EX_N32_OUTLIER','EX_V6PP_12','EX_COPRIME_POWERS_12','EX_SQRT_GRIDS_4x4','RANDOM3','RANDOM5','RANDOM7']:certify(name)
