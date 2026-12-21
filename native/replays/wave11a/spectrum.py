from testgate import *
def checkspec(V,f,q):
 n=len(f);d={v:[(f[(i+v)%n]-f[i])%q for i in range(n)] for v in V}
 K=curls(f,V,q)
 S=0;B=0
 for u,v in combinations(V,2):
  a=d[u];b=d[v]
  # Parseval expansion: ||(T^u-I)b||^2+||(T^v-I)a||^2-2 Re <(T^u-I)b,(T^v-I)a>
  S+=sum(2*(b[i]*b[i]-b[(i+u)%n]*b[i]+a[i]*a[i]-a[(i+v)%n]*a[i]-(b[(i+u)%n]-b[i])*(a[(i+v)%n]-a[i])) for i in range(n))
  B+=sum(t*t for t in K[u,v])
 assert S==q*q*B
 return B
if __name__=='__main__':
 for name,V in suite().items():
  V=sorted(V);q=len(V)+1;L,t=clearance(V)
  assert checkspec(V,[int(q*((t*i)%1)) for i in range(t.denominator)],q)==0
 assert checkspec([1,3,4],[0,1,0,1,2,3,2,3],4)==4
 assert checkspec([1,3,4,7],[0,1,0,1,2,3,2,3],5)>0
 print('edge spectrum identities checked')
if __name__=='__main__':
 f=[0,1,2,3];g=[0,1,3,2];V=[1,2,3]
 assert proper(f,V,4) and proper(g,V,4)
 assert all((f[i]==f[j])==(g[i]==g[j]) for i in range(4) for j in range(4))
 assert checkspec(V,f,4)==0 and checkspec(V,g,4)==4
