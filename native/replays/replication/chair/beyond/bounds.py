"""Integer and rational certificates for uniform prices over the odd multipliers."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

def check(ok,*why):
    if not ok: raise ArithmeticError(why)

@lru_cache(None)
def unit(z):
    check(1<=z<=2)
    r=F(z-1,z+1)
    lo=2*sum(F(r**j,j) for j in range(1,21,2))
    return lo,lo+F(2*r**21,21*(1-r*r))

def logs(z):
    check(z>=1)
    k=(z.numerator//z.denominator).bit_length()-1
    a,b=unit(F(z,1<<k))
    l,h=unit(F(2))
    return k*l+a,k*h+b

def inc(a,b):
    # Upper bound on the incoming price of the entire interval.
    return F(b,100)+sum(F(min(b-a,F(2*b,2*g-1))*(1-F(2*g*a,2*g+1)),2*g)
                     for g in range(1,101))

def costs():
    h=F(1,2)
    d=F(1,3)
    a=F(1,5)
    c=F(1,7)
    for l,r,cap in ((d,h,172),(a,d,148),(c,d,194),(F(0),h,446),(F(0),d,298),(F(1,4),h,243)):
        val=inc(l,r)
        check(val<F(cap,1000))
        print('Incoming',l,r,'upper bound in thousandths',cap)
    check(logs(F(3,2))[0]-h+d-inc(d,h)>F(6,100))
    check(logs(F(2))[0]-F(1,4)-inc(F(1,4),h)>F(19,100))
    check(logs(F(2))[0]-F(1,6)-inc(F(0),d)>F(19,100))
    check(logs(F(5,2))[0]-h+a-inc(d,h)-inc(a,d)>F(29,100))
    check(logs(F(7,2))[0]-h+c-inc(F(0),h)>F(29,100))
    check(logs(F(5,3))[0]-d+a-inc(a,d)>F(22,100))
    check(logs(F(7,3))[0]-d+c-inc(c,d)>F(46,100))

def rows(t):
    for s in range(1,t//2+1):
        g=gcd(s,t)
        yield t//g,s//g,F(2*s,t),F(2*s-1,t),F(2*s+1,t)

def screen():
    # Sum_v (1+log(v/2)) over v|t, v>1. Round logs upwards in dyadic blocks.
    limit=2**18
    sieve=[0]*limit
    check(2*(1+17*logs(F(2))[1])<F(512,19))
    for v in range(3,limit,2):
        h=10+7*(v.bit_length()-1)
        for t in range(v,limit,2*v): sieve[t]+=h
    candidates=[t for t in range(5,limit,2) if 19*sieve[t]>=10*t]
    fine=[]
    for t in candidates:
        high=F(0)
        low=F(0)
        for v,u,a,L,U in rows(t):
            high+=F(max(0,1-F(1,3*(1-a))),u*t)
            low+=F(2*max(0,U-max(L,F(1,2)))+max(0,U-max(L,F(1,3))),6*u)
        check(high<F(29,300),t,high)
        if low>=F(1,19): fine.append(t)
    print('Bounded odd cases after divisor test',len(candidates),'last',max(candidates))
    print('Low cases after interval test',fine)
    return fine

def area(y,a,L,U,R):
    # Area upper bound for a single (z,x) rectangle with these constraints.
    if U<=L or y>=R*(1-a): return F(0)
    if y==0:return R*max(0,min(U,a)-L)
    k=F(a*R,R-y)
    c=max(k,L)
    z=max(0,min(U,k)-L)*(R-F(y,1-a))
    if c<U:
        z+=a*y*(logs(F(U-a,c-a))[1]-F(U-c,1-a))
    return z

def credit(y):
    if not y: return F(1,6)
    return F(1-3*y,6)+F(2*y,3)*logs(F(1-y,2*y))[0]

def upper(t,typ,lo,hi):
    # The threshold credit G is concave so take the cheaper endpoint.
    payoff=F(1,2) if typ==0 else F(1,3)
    p=F(22,100) if t==5 else F(46,100)
    z=-min(p*x+payoff*credit(x) for x in (lo,hi))
    for v,u,a,L,U in rows(t):
        weight=F(1,2*u)
        if typ==1 and v%3==0:weight*=F(2,3)
        for low,top,R in ((F(1,2),F(1),F(1)),(F(1,3),F(1,2),F(1,3))):
            b,c=max(L,low),min(U,top)
            if c<=b:continue
            total=min(R*(c-b),area(hi,a,b,c,R)+F((c-b)*(hi-lo),1-a))
            if (t,v,u)==(5,5,1) or (t,v,u)==(15,5,1):
                if top==F(1,2):
                    # x>3y cancels outside a third of the target residues.
                    share=F(0) if typ==0 else F(1,3)
                    total=min(total,share*total+(1-share)*(c-b)*F(4*hi,3))
            z+=weight*total
    return z

def split(t,typ):
    stack=[(F(0),F(1,3),0)]
    leaves=depth=0
    worst=F(-1)
    while stack:
        l,r,k=stack.pop()
        val=upper(t,typ,l,r)
        if val<=-F(1,2000):
            leaves+=1
            depth=max(depth,k)
            worst=max(worst,val)
        else:
            check(k<16,t,typ,l,r,val,upper(t,typ,l,l))
            m=F(l+r,2)
            stack.extend(((l,m,k+1),(m,r,k+1)))
    print('Rows',t,typ,'leaves',leaves,'depth',depth,'guaranteed millionths',(-worst*10**6)//1)
    return leaves

def main():
    costs()
    fine=screen()
    print('Total certified leaves',sum(split(t,c) for t in fine for c in (0,1)))

if __name__=="__main__":main()
