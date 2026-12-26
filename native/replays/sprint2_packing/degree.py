from math import gcd
def check_degs(bound):
 d=[]
 minslack=bound
 for i in range(1,bound+1):
  q=2*i-1
  c=0
  for j in range(i-1):
   if gcd(2*j+1,q)==1:
    d[j]+=1
    c+=1
  d.append(c+(1 if i==1 else 0))
  for j,g in enumerate(sorted(d)):
   if g<=j:raise ValueError(i,j,g)
 print('degree sequence OK',bound)
check_degs(4095)
