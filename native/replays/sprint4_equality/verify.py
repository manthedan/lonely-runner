"""All sizes are proved in the note. These are independent finite controls."""
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import sys
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import exact_L, dist_to_int

def check(ok,*args):
    if not ok:raise ArithmeticError(args)

def gap(n,y):
    return all(gcd(y,z)>1 for z in range(n-y,2*(n-y)))

def witness(n,D):
    odd=[y for y in D if y%2]
    if odd:
        y=max(odd)
        z=1<<(n-y-1).bit_length()
        if z==2 and y+1 in D:y,z=y+1,1
    else:
        for y in D:
            for z in range(n-y,2*(n-y)):
                if gcd(z,y)==1:break
            else:continue
            break
        else:return None
    q=2*y+z
    check(n<q<2*n and gcd(y,q)==1 and (q%2 or q//2 not in D),n,D,y,z)
    check(q-y==n or (q-y)%2,n,D,y,z)
    return F(pow(y,-1,q),q)

def run():
    total=weak=strict=exact=0
    for n in range(3,29):
        choices=list(range(n//2+1,n))
        legal={y for y in choices if gap(n,y)}
        for size in range(1+len(choices)):
            for tup in combinations(choices,size):
                total+=1
                D=set(tup)
                V=(set(range(1,n))-D)|{2*y for y in D}
                w=witness(n,D)
                check((w is None)==(D<=legal))
                check(min(min(v%n,n-v%n) for v in V)==1,n,D)
                if w is not None:
                    check(all(n*dist_to_int(v*w)>1 for v in V),n,D,w)
                    strict+=1
                else:weak+=1
                if n<=12:
                    val=exact_L(sorted(V))
                    if type(val) is tuple:val=val[0]
                    check((val==F(1,n))==(w is None) and val>=F(1,n),n,D,w,val)
                    exact+=1
    print('lists',total,'strict witnesses',strict,'gap lists',weak,'exact oracle',exact)
    multi=[]
    for n in range(3,1201):
        good=[y for y in range(n//2+1,n) if gap(n,y)]
        check(all(y%2==0 and y>2*(n-y) for y in good),n,good)
        if len(good)>=2:multi.append((n,good))
    print('multiple simultaneous gaps through 1200',len(multi),'first examples',multi[:3])
if __name__=='__main__':run()
