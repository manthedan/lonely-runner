"""Preliminary exact check on the troublesome parity and specified difference."""
from math import gcd
def check(b,d):
    n=b+d
    A={(-pow(f,-1,b))%b for f in range(d,n//14+1) if gcd(f,b)==1}
    pairs=sum(1 for a in A if (a+2)%b in A)
    return len(A),pairs
for B in (100,300,1000,3000,9000):
    examples=[]
    narrow=[]
    ranges=0
    for b in range(B,B+B//10):
        for d in sorted({1, (b-1)//99}):
            r=check(b,d)
            if r[1]==0: examples.append((b,d,r))
            narrow.append((r[1],b,d))
            ranges+=1
    print('b from',B,'tests',ranges,'no -2 pair',len(examples),'first',examples[:2],'min',min(narrow))
