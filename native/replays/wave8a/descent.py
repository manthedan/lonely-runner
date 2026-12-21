from math import gcd,lcm
from itertools import combinations
from collections import Counter
def conductor():
    possible=[]
    for p in (2,3,5,7,11,13):
        d=p
        while d<=200:
            count=sum(all((1-k*r)%p for k in (1,2,3)) for r in range(d))
            if count<=3*sum(gcd(d,k) for k in (1,2,3)):possible.append(d)
            d*=p
    print(possible,lcm(*possible))
    return lcm(*possible)
L=conductor()
assert L==166320
def var(i,j):
    if j<0:return var(-i,-1-j)
    assert 0<=j<8 and abs(i)<=39
    return 8*(i+39)+j+1
def system(R,opposite=True):
    f=var
    yield [-f(1,3)]
    for i in range(-R,R+1):
        for j in range(4):
            row=[f(i+k,j+4*k) for k in range(-2,2)]
            yield row
            for a,b in combinations(row,2):yield [-a,-b]
        for j in range(-8,8):
            for k in range(j+2,8):yield [-f(i,j),-f(i,k),f(i,j+1)]
        yield [f(i,1),f(2*i,3),f(3*i,5)]
        yield [f(i,0),f(2*i,0),f(3*i,0)]
        if opposite and gcd(i,L)==1:yield [f(i,3),f(-i,3)]
    for c in range(-R,R+1):
        for h in range(-R,R+1):
            if gcd(c,h,L)==1:
                for j in range(4):
                    yield [f(c,3)]+[f(h+k*c,j+4*k) for k in range(-2,2)]
nodes=0
def sat(rows):
    global nodes
    nodes+=1
    while rows:
        if any(not row for row in rows):return False
        units={next(iter(row)) for row in rows if len(row)==1}
        if not units:break
        neg={-v for v in units}
        if neg & units:return False
        rows=[row-neg for row in rows if not row & units]
    if not rows:return True
    a=Counter(abs(v) for row in rows for v in row).most_common(1)[0][0]
    return sat(rows+[{a}]) or sat(rows+[{-a}])
if __name__=='__main__':
    for R in (12,13):
        rows=[set(x) for x in system(R)]
        nodes=0
        ans=sat(rows)
        print('window',R,'clauses',len(rows),'nodes',nodes,'SAT',ans)
        assert ans==(R==12)
    for d in (1,2,3):
        def present(v):
            i,j=divmod(abs(v)-1,8)
            return (i-39)%d==0 and j<2*d
        assert all(any(present(v)==(v>0) for v in row) for row in system(13,False))
