"""Wave 21B.3. Only exact arithmetic in replay. Phase 2 supplies shared box and dual checks."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import base64, hashlib, json, sys, zlib
import verify_phase2 as ph
from verify_phase2 import check, dual, cover
sys.path.insert(0,str(Path(__file__).resolve().parent/'base_native'))
import oracle
def avrows(n,p,j):
 a=2*p+j
 for x in range(0,2*n,2):
  yield 2,[(x,x+2,2),(2*x,2*x+4,1)]
 for x in range(0,4*n,2):
  yield 2,[(x,x+2,2),(8*n+x,8*n+x+2,2),(8*n-x-2,8*n-x,2)]
 if p<n-1:
  for z in range(6*n,12*n-2*p-2,2):
   yield 2,[(z,z+2,2),(z-a,z-a+2,2),(z+a,z+a+2,2)]
 yield 4*n,[(12*n,12*n+1,4),(6*n,10*n,2)]
def avbounds(n,p,j):
 return [int(x<2*p+j or 6*n<=x<8*n) for x in range(12*n)]
def big(n,m,e,A):
 a,c=A;t=2*n-e-1 if e>0 else 0
 for x in range(n//2,n):
  yield 1,[(k*x,k*x+k,12//k,0) for k in range(1,(m-1)//x+1)]
 for z in range(m,3*n+1):
  for x in range(z//2):
   yield 1,[(x,x+1,12,0),(2*x,2*x+2,6,0),(z-x-1,z-x,12,0),(z-2*x-2,z-2*x,6,0)]
 if t:
  for x in range(t):
   yield 1,[(x,x+1,12,0),(t-x-1,t-x,12,1),(t+x,t+x+1,12,1),(2*t-x-1,2*t-x,12,2)]
 yield 0,[(0,c,60,0),(m+1,m+2,-48,0)]
 for l in range(n,2*n,n//12):
  for h in range(l+n//12,2*n+1,n//12):
   if h<=3*n//2:yield h-l,[(l,h,24,0),(2*l,2*h,18,0),(m+1,m+2,12,0)]
   if 2*l>=m:yield h-l,[(l,h,36,0),(m+1,m+2,24,0)]
 if c<n//2:
  for l in range((m+c+1)//2,2*n):
   for h in range(l+1,2*n+1):
    if (h-l) not in (1,n//12,n//6,n//4):continue
    yield h-l,[(l,h,12,0),(l-c,h-a,12,0),(l+a,h+c,12,0)]
def bbounds(n,m,e,A,j):
 a,c=A;t=2*n-e-1 if e>0 else 0
 return [int(x<2*a or (2*t+j if t else 4*n+2*e)<=x<4*n) for x in range(2*m)]
def zrows(n,m,A,t):
 for v,terms in ph.macro3(n,m,A,t,2):
  if len(terms)>2 and terms[1][3]==6 and terms[2][3]==4:
   terms[2]=(0,terms[2][1],terms[2][2],12,0)
  yield v,terms
def micro6(n,A):
 q=len(A)
 for i,(a,c) in enumerate(A):
  for x in range(n):
   yield 1,[(i,x,x+1,2),(2*i%q,2*x,2*x+2,1)]
  for x in range(2*n):
   yield 1,[(i,x,x+1,2),(q+(1-i)%q,2*n+x,2*n+x+1,2),(q+(1+i)%q,2*n-x-1,2*n-x,2)]
  yield 2*n,[(2*q+i,0,1,4),(q+2*i%q,n,3*n,2)]
  yield n,[(2*q+i,0,1,2),(2*q+(1-i)%q,0,1,2)]
  for j in range(q):
   if gcd(i,j,q)>1:continue
   for l in (2*n,3*n):
    for h in range(l+n,4*n+1,n):
     yield h-l,[(i,0,min(c,(h-l)//2),4),(q+j,l,h,2),(q+(j+i)%q,l,h,2),(q+(j-i)%q,l,h,2)]
   yield n,[(q+j,n,2*n,2),(q+(j+i)%q,0,n,2),(q+(j-i)%q,2*n,3*n,2),(i,n//2,n,4)]
   if c<n:
    for z in range(n,4*n-c,n//2):
     h=min(4*n-c,z+n//2)
     yield h-z,[(q+j,z,h,2),(q+(j+i)%q,z-c,h-a,2),(q+(j-i)%q,z+a,h+c,2)]
def m6params(n,A):
 q=len(A)
 o=[2*n*i for i in range(q)]+[2*n*q+4*n*i for i in range(q)]+[6*n*q+i for i in range(q)]
 bounds=[(int(x<A[r][0]),1) for r in range(q) for x in range(2*n)]+[(int(gcd(r,q)==1 and n<=x<2*n),1) for r in range(q) for x in range(4*n)]+[(0,n)]*q
 return o,bounds
def local(wts):
 n=12
 check(len(wts)==n,'scalar prefix partition')
 for p,w in enumerate(wts):
  for j in range(3):
   def rr():
    for v,terms in avrows(n,p,j):
     yield v,[(x,u*24) for l,h,u in terms for x in range(l,h)]
   b=[(F(4*x,5),1) for x in avbounds(n,p,j)]+[(n,2*n)]
   yield dual(w,rr(),b,[1]*(12*n+1))/(2*n)
def scalar(n,e,certs):
 m=9*n//4
 cover([[(a,c)] for a,c,w in certs],n//2,1)
 for a,c,w in certs:
  for j in range(3 if e>0 else 1):
   def rr():
    for v,terms in big(n,m,e,(a,c)):
     out=[]
     for l,h,u,d in terms:
      if l==m+1 and h==m+2 and d==0 and terms[0][2] in (60,24,36):
       out.append((2*m,4*u)) # scalar initial length, same doubled units as x
      else:out.extend((x,4*u) for x in range(2*l+j*d,min(2*m,2*h+j*d)))
     yield 2*v,out
   b=[(F(4*x,5),1) for x in bbounds(n,m,e,(a,c),j)]+[(2*a,2*c)]
   yield dual(w,rr(),b,[1]*(2*m)+[0])/(2*n)
def ternary(n,e,certs):
 m=9*n//4
 t=2*n-e-1 if e>0 else 0
 cover([A for A,w in certs],n//2,3)
 for A,w in certs:
  for j in (range(3) if t else [0]):
   def rr():
    for v,tt in zrows(n,m,A,t):
     yield 2*v,[(2*m*r+x,u*4) for r,l,h,u,d in tt for x in range(2*l+j*d,min(2*m,2*h+j*d))]
   b=[(int(x<2*A[r][0] or r and (2*t+j if t else 4*n+2*e)<=x<4*n),1) for r in range(3) for x in range(2*m)]
   yield dual(w,rr(),b,[1]*(6*m))/(2*n)
def verify(data):
 small,large,z3=data
 check(sorted((n,e) for n,e,_ in large)==[(24,k) for k in [-12,7,8,9,10,11]]+[(48,12),(48,13)],'scalar widths')
 check(sorted((n,e) for n,e,_ in z3)==[(24,k) for k in [-12,8,9,10,11]]+[(36,k) for k in [9,10,11]],'ternary widths')
 L=min(local(small))
 check(L==F(282859,93750)>3,'local')
 print('scalar W/e',L)
 for cert,fn,threshold in [(large,scalar,1),(z3,ternary,3)]:
  bound=min(v for n,e,cc in cert for v in fn(n,e,cc))
  check(bound=={1:F(40072573,40000000),3:F(108063127,36000000)}[threshold]>threshold,'mass')
  print(fn.__name__,bound,'boxes',sum(len(cc) for _,_,cc in cert))
# Entries in sixths. The first cell for 0 and 3 is dyadic and handled below.
LOW=[[0,2,4,4],[3,3,0,5],[3,3,3,3],[0,2,4,0],[3,3,5,5],[3,1,0,0]]
HIGH=[[0,0,3,3,1,1,2,1],[0,0,6,6,3,3,2,2],[0,4,5,5,3,3,6,6],
      [0,0,0,0,0,0,1,1],[4,0,3,3,3,3,2,2],[0,0,6,6,3,3,3,3]]
MID=[[3,5],[1,3],[3,3],[3,5],[1,3],[3,3]]
def barrier():
 A=[(0,0)]*6;off,bounds=m6params(2,A)
 dyadic=F(5,9)
 check(dyadic==F(2,3)/2+F(1,3)/4+dyadic/4,'dyadic average')
 def low(i,x,avg=False):
  if i in (0,3) and x==0:return dyadic if avg else F(1,3)
  return F(LOW[i][x],6)
 def high(i,x):return F(HIGH[i%6][x],6)
 def mid(i,x):return F(MID[i%6][x],6)
 for i in range(6):
  for x in range(4):
   check(low(i,x)+high(1-i,4+x)+high(1+i,3-x)>=1,'reflection')
  for x in range(2):
   for k in (0,1):
    if i%3 or x:
     check(low(i,x)+low(2*i%6,2*x+k)>=1,'doubling')
    check(mid(i,x)+high(2*i,2+2*x+k)>=1,'V doubling')
   check(mid(i,x)+mid(1-i,1-x)>=1,'V reflection')
  for j in range(6):
   if gcd(i,j,6)>1:continue
   for z in range(2,8):
    check(high(j,z)+high(j+i,z)+high(j-i,z)>=1,'zero center')
 x=[low(i,k,True) for i in range(6) for k in range(4)]+[high(i,k) for i in range(6) for k in range(8)]+[sum(mid(i,k) for k in range(2)) for i in range(6)]
 check(all(a<=z<=b for (a,b),z in zip(bounds,x)) and sum(x)/2==F(319,18),'primal')
 # Integral over each half-window is a true integral, not a point sample.
 w={0:'1/3',1:'1/3',4:'1/3',5:'1/3',6:'1/2',16:'1/18',17:'1/18',28:'1',29:'5/6',32:'1',33:'1',34:'1/2',76:'1/12',79:'1/12',96:'1/3',100:'1/2',101:'1/2',102:'11/24',103:'1/12',104:'1/3',105:'1/2',117:'1/6',134:'1',135:'1',138:'1',139:'1',140:'1/2',182:'1/3',183:'1/6',186:'1/2',187:'1/2',188:'1/2',203:'1/12',220:'1',221:'1',224:'1',225:'1',226:'11/24'}
 matrix=[];rhs=[];weights=[]
 for k,(v,terms) in enumerate(micro6(2,A)):
  row=[0]*len(x)
  for r,l,h,u in terms:
   for j in range(l,h):row[off[r]+j]+=F(u,2)
  check(sum(a*b for a,b in zip(row,x))>=v,'integrated primal')
  if k in w:matrix.append(row);rhs.append(v);weights.append(F(w[k]))
 for idx in [34,35,66,67]:
  row=[0]*len(x);row[idx]=1;matrix.append(row);rhs.append(1);weights.append(1)
 check(oracle.verify_lp_dual_exact(matrix,rhs,[1]*len(x),weights)==F(319,9),'sharp Q6 dual')
 print('sharp restricted W/(6e)',sum(x)/12)
 check(low(0,2)==F(4,6) and high(1,4)==F(3,6) and high(1,1)==0 and high(1,6)==F(2,6),'displaced star')
 d,z=F(9,8),F(33,16)
 check([int(2*u) for u in (d,z,z-d,z+d)]==[2,4,1,6] and 1-(z-d)>F(1,100),'open images')
 check(F(2,3)+F(1,3)*F(5,6)==F(17,18)<1 and 4-(2*(z-1)+d)/4>F(9,4),'star')
 check(F(319,108)+F(1,100)<3,'mass')
 check(F(13,9)+F(1,3)+F(13,18)+F(1,2)==3,'critical density')
 check(F(1,3)+F(2,3)*F(1,6)+1==F(13,9),'dyadic optimum')
 check(F(1,3)+F(1,2)*F(2,3)==F(2,3),'dyadic weights')
 r=F(9999,10000)
 for q,large,small in [(2,F(57644963,28800000),min(F(384149399,64000000),6+F(1,12))),(3,F(108063127,36000000),F(288235619,32000000))]:
  check(r*large>q and r*small>3*q,'product margins')
 for filename,expected in [('blueprint.md','cfd423b4e4ca87c0b1cf27db3fb20aeeb1fd1cf7bf7204f164841387c0bd69da'),('blueprint_phase2.md','a6bc9a2dc49c3f9386d65399a84e41f890874e5e409f8cdd84b7bec7371675c4')]:
  check(hashlib.sha256(Path(filename).read_bytes()).hexdigest()==expected,'prior phase integrity')
 check(len(Path('blueprint_phase3.md').read_text().splitlines())<=120,'line count')
 for name,sha in [('blueprint.md','cfd423b4e4ca87c0b1cf27db3fb20aeeb1fd1cf7bf7204f164841387c0bd69da'),('blueprint_phase2.md','a6bc9a2dc49c3f9386d65399a84e41f890874e5e409f8cdd84b7bec7371675c4')]:
  check(hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha,'previous blueprint')
payload="""
eNrsfenSJLet7AvNjSgu4PIsDr//a1wkEiDB0Ui2ZfksEWd+SMyvq7urq1gAEuvf/va3v30/qsjY9e8//lZ+rFmLdF3WHzLark2X
7S77j1nW17Yu5S7HXc67XD9G//Yqutx3Wb60Lndde1pLWo+0nmmtHz+3lA/rfdftS+uS1jWtW1r3tJYfa7cyse7rR7N/WO+7li+t
S1rXtG5p3dNa0nqk9Uzr9L2Svnd8P0rZY9q6pHVN65bW/Uf5xmr4LUPSeqT1TOuV1vuu5xdrBbpBBv5N2yBn2e6y36Xc5bjLeZfr
Lvdd6gbp9o8bpLa1ZOD76o9q/7BuP3qdq8TGOeeUvrOmL63pW2v62pq+FxvnrNPv1I0z8W9x49x1/7HWJ7P6xok1Nk4dY32+cWpr
Ehun781LU9K6pmPafS82zllLOmak98601u8tY34fN06xf7FxYl3SuqZ1S+ue1pLWI61nWq+0Pt+LzaIf+tk/2xd3LWk9fkgs512u
u9x3qTvjrvWXSJ/Dd0ProhuFu2GKH6O74a5HWs+0Xmm971p3w12XtK5p3dK6/9i1jrK5G85ad0Pd09d4nHddg7uhf37+uhvuut7j
dTfUVkt3MXL/rrthtG8Ld8N970zr9L26G87n6G6Ys63YDHPJ5D2XLbX7LZ9+8rjlZz3vG5cv/9M3WW/sXf/33dj7Q1r+VZLeIfky
yHMdRNVrXIeW1j2tzzG4or9/Fe96pvU/9bCc79LreK+ppHW6SbiO9oa/9jquKecynjUekFjue5rypXW5p6YX/a7bPU1J20PSz4K0
jK/S5+N+5v1aPAdnXf+pu3WPH7H+j925/AT8M3furv/EnfsdRbenK96WnjzcOT8Ed86XuHGxLHdZ77LZkuue1pLWI61nWq9rA0Cq
xVql2l2XtE42A27nWfdzOkPuUmUpfyhu5j93A+96p/UjxP7123bXaVu09JktbYs/IbiSSJJ0FpLOQtJZSDqLkc5ilOeh8L//9trJ
n710P+3+35P//+nLeNeq2P+ii3gvXL6Ir/Qp35U+6eKO5yrO0ec3fnsREygJ/MFuTAflGwV7ueBb3F6O9R9cyLtOCrylb24/SehV
3bb913fgXafvHe33Lti+F+wvvkgJ5FsBWnEuWUnrf/Ey9f7ssXvJ/vRlMj73pevx0yVIID/Pf/IiJJC/B7T8XJKW1r+3W1b66f/w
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
qV9rhpLuQSuhndBJ6L7ooienuKuF5l/1YWHAKDida/nLWnB60EhoJgTt1Omul9sJnYTug3Tb6EE1oZZQT2gkhD4hOqMp6XrANkDK
dT0R99r/rYlJVhnXjPn8IaxqGtv4YLUui70aRGvZPvevEa07vBdkf4+19LMGhcyra6NC6e6NV1nc1R0Ne8juTlIk8CX+s+4y20NM
MjIKXe9Ykq+reowshE86+yBWEKLsZpGy0NgY0H2aHSlU8RbEm3xHZi+TrGmnPYdxvDJOwzz2bH3B1ib/fhlK1ZmlWamfHlyYV3hA
y+BI43bo8r5jqOVeHANUDP429nNovaCw685N2ecazsUwIp8VXAzbkF8XFCo/EWIFVdocTrhe1BMaCc2EVkI7IY0BYz6YEq4Hoajy
IMSKHbezg05GBocThOtFI6GZ0EoIYpm9LU1W9067fS+aZXv7tBzfqdmUxiAn9p2vP3NecB8gY/cD1IqmRn/UA/oLxgvmC9YL9gsg
Wa3mogi/WAcsS5XPhkIG9nnOP3G8YQVhcrwHQQi3KatnR9XsdG2jVZ9cL+2z6sM6g7dxVfc4r+fCTX40OiShBVodkkZYVMisxqo2
maIcmPssHVv3wzwBVHTYTM3Kfit8YqtgFe006EEii5W2jtI0tju0id2G3tirDc2szN2bVebNC5wNV1hOxcs0cGExnEZY2vrec9CM
HUAJJUfEhg2aBjdvPYlznttfyaaMapRcds2j9ud6VT/jzmVvU9nD4aCkbVTxlFI9NEDdoHp2HqRpcUDtZSr1nDCBh+nbl83V3FBa
w7laL9O45NJq+ApHPqxsWS5TRlc+WoVKb2PTiNKxF+2ETkL3RTCDflBNCL057akXvUh1rpYzpXTsQSuhndABKp/x+7nw8PE6kKyz
Cmtli2lEJTzv6uhfeaeC9YfnXQdnirgquEF/HT8NBUgeRKdIm9U6pid09/NtV6Wfi6UqbQ1q1vmvbuoY6I+TGf/FtU0IPCu6hNrt
9H+h/K5dbl/Ir68NsVzyDFRLZHm26tdAdNjQYvlXQmj2V2Uy76ShKxCInKOb6MrczZoTDBrklrSgLFXTUxaqJafWLTNi6FgBNbRF
+q44IutRtXJrV+58LQuUrxx1zSSsLN3PNOt2bTi0I4D/COEq5oCBzZNmK1Wo9hruIVIjeFrCY4SspmjXhcv20CpiajQ1cp/mmgHy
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
"""
if __name__=='__main__':
 def reject(x):raise ValueError(x)
 verify(json.loads(zlib.decompress(base64.b64decode(payload)),parse_float=reject,parse_constant=reject))
 barrier()
