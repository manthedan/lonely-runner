from fractions import Fraction as F
from math import gcd
def require(b):
 if not b:raise ValueError('joint')
def calc(M,N):
 b,a,L=F(1,4),F(1,3),F(7,12)
 cut=b/2**N
 pts={z/2**j for z in (a,b,2*b,L) for j in range(N+3) if z/2**j>=cut}
 R,H=0,0
 for t,u in zip(sorted(pts),sorted(pts)[1:]):
  x=(t+u)/2; rs=hs=0
  for m in range(M):
   state=[(0,0),(0,int(x<a))]
   v,j=x*2,1
   while v<=L:
    p=int(gcd(1+(m<<j),M)==1)
    c=int(v<=b) if v<=b else p if v<=2*b else (0 if j==1 else p)
    c0=c if v<=2*b else (0 if j==1 else prev*p)
    state=[state[1],min((r+w,h+p) for (r,h),w in zip(state,[c0,c]))]
    v*=2;j+=1;prev=p
   r,h=min(state)
   rs+=r;hs+=h
  R+=rs*(u-t)/(2*M)
  H+=hs*(u-t)/(2*M)
 r=F(sum(gcd(i,M)==1 for i in range(M)),M)
 R-=(1-r)*b/2
 H-=a/2
 # tail m in (b/2^(j+1),b/2^j] has <=j+3 labels incl m, all 1
 tail=cut*(N+4)/2
 print(M,N,R,H,tail,R+tail,H+tail)
 return R+tail,H+tail
for M in (165,105):
 for N in (10,14,18):calc(M,N)
for M,want in [(165,(F(-3731,21626880),F(-1067243,14417920))),(105,(F(-1997,393216),F(-2109193,27525120)))]:
 actual=calc(M,14)
 require(actual==want and max(actual)<0)
