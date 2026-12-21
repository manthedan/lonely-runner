from data import *
def winding(V,q):
 A=[(j,v) for v in V for j in range(v)]
 val={}
 for s in range(len(A)):
  if s in val:continue
  val[s]=0;Q=[s]
  for i in Q:
   x,r=A[i]
   for j,(y,t) in enumerate(A):
    b=(2*(x*t-y*r)+r*t)//(2*r*t)
    if q*abs(x*t-y*r-b*r*t)>=r+t:continue
    if j in val:
     if val[j]!=val[i]+b:return True
    else:val[j]=val[i]+b;Q.append(j)
 return False
if __name__=='__main__':
 for name,V in suite().items():
  L=clearance(V)[0]
  for q in {len(V),len(V)+1}:
   assert winding(V,q)==(q*L<1)
 print('nerve checks passed')
