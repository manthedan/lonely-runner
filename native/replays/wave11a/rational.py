from cert import *
from data import o
def exactpoly(A,w,C,D,divs):
 assert sum(w)==D and min(w)>=0
 b=[j.l//S for j in poly([I(v*S) for v in w],A,I(-C*S))]
 for g in divs:
  h=[0]*(len(b)-len(g)+1)
  for i in range(len(h)-1,-1,-1):
   assert b[-1]%g[-1]==0
   h[i]=b[-1]//g[-1]
   for j,t in enumerate(g):b[i+j]-=t*h[i]
   assert b.pop()==0
  assert not any(b)
  b=h
 positive([I(j*S) for j in b])
def rational():
 exactpoly(o.E12A_CAP,[303,154,576,427,308,208,213,154,414,24,51,168],600,3000,[[0,1],[1,2],[-3,0,4]]*2)
 exactpoly([1,3,4,7],[1,2,2,1],2,6,[[1,1],[-1,0,2],[-1,0,2]])
 for V,P,pts in [(o.E12A_CAP,12,[1,3,4,4,5]),([1,3,4,7],8,[1,3,4])]:
  # entries represent 2 cos(2 pi i/P) as integer pairs a+b sqrt(d)
  C={12:[(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0)],
     8:[(2,0),(0,1),(0,0),(0,-1),(-2,0)]}[P]
  for v in V:
   assert [sum(a) for a in zip(*(C[min((v*i)%P,(-v*i)%P)] for i in pts))]==[-2,0]
 print("rational certificates verified")
if __name__=='__main__':rational()
