from data import *
from itertools import combinations_with_replacement as cr
def covers(W,q):
 J={0}
 for v in W:
  A={sum(1<<j for j in range(q) if dist(x+2*j*v,2*q)<2) for x in range(2*q)}
  J={s|t for s in J for t in A}
  if (1<<q)-1 in J:return True
 return False
def test():
 for q in range(3,10):
  for W in cr(range(1,q//2+1),q-2):
   assert covers(W,q)==(q>=5 or q==4 and W!=(1,2)),(W,q)
 for name,V in suite().items():
  q=len(V)+1
  print(name,'grid',any(all(dist(v*j,2*q)>=2 for v in V) for j in range(2*q)))
if __name__=='__main__':test()
