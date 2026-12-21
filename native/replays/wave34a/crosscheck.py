"""Exhaustive finite checks independent of Helium path recursion and column formulas."""
from repair import *
from math import prod
@lru_cache(None)
def laws(j,k,a,b,r,s,t,piv,p):
    def val(z):return 4 if not z else (z&-z).bit_length()-1
    two=Counter(val(((j*x+k*y)*u)%16) for x in range(a,16,4) for y in range(b,16,4) for u in range(1,16,2))
    three=Counter()
    for x,y in product(range(9),repeat=2):
        if (r,s)==(0,0):
            if (j//gcd(j,k)*x+k//gcd(j,k)*y)%3==0 and (x%3==y%3==0):continue
            # For triples condition a complementary coordinate to be a unit.
            if (j//gcd(j,k),k//gcd(j,k))!=(1,0) or y%3==0:continue
        elif (x%3,y%3) not in ((r,s),(-r%3,-s%3)):continue
        three[(j*x+k*y)%9]+=1
    check(three.total()>0 and len(set(three[x] for x in (0,3,6)))==1 and len(set(three[x] for x in (1,2,4,5,7,8)))==1,'3-adic uniformity')
    return two,Counter({0:three.total()-3*three[0],1:3*three[0]})
@lru_cache(None)
def prime(dirs,piv,p):
    ok=[(x,y) for x,y in product(range(p),repeat=2) if (x or y) and all(((j*x+k*y)%p==0)==(t==piv) for t,(j,k) in enumerate(dirs))]
    check(len(ok)==(p-1 if piv>=0 else (p-1)*(p+1-len(dirs))),'p size')
    for t,(j,k) in enumerate(dirs):
        hist=Counter((j*x+k*y)%p for x,y in ok)
        check(hist[0]==(len(ok) if t==piv else 0) and len(set(hist[x] for x in range(1,p)))==1,'p marginal')
for name,(p,b0,b1,target) in cases.items():
    n=0
    for l in Path(name+'.txt').read_text().splitlines():
        geo,*rest=l.rsplit(' ',6)
        a,b,r,s,piv,w=map(int,rest)
        dirs,seg=geometry(geo);prime(tuple(dirs),piv,p)
        v=Counter()
        for j,k,g,t,lo,hi in seg:
            two,three=laws(j,k,a,b,r,s,t,piv,p)
            for e,c2 in two.items():
                for z,c3 in three.items():
                    if c3:
                        for u in range(lo,hi):
                            index=abs(2*u+1)//2
                            if index<54:v[54*(4*e+2*z+(t==piv))+index]+=F(c2*c3,(hi-lo)*two.total()*three.total())
        check(v==row(geo,a,b,r,s,piv),l)
        n+=1
    print('independent residue marginals',name,n)
@lru_cache(None)
def chains(n):
    return [bits for bits in product((0,1),repeat=n+1) if all(a+b for a,b in zip(bits,bits[1:]))]
def budgets(A,s,K,w):
    L,R=-A,-F(7,15)
    for k in range(K):
        low=F(1,2**(k+1));high=2*low
        cuts=sorted(set([low,high,(1+A)*low,min(high,max(low,A))]))
        for l,h in zip(cuts,cuts[1:]):
            x=(l+h)/2;d=int(x<(1+A)*low)
            for m in range(15):
                H=[x<A]+[gcd(1+(m<<j),15)==1 for j in range(1,k+d+1)]
                P=gcd(s-(m<<(k+1)),15)==1
                def cost(bits):
                    ll=sum(i*j for i,j in zip(bits,H))
                    rr=sum(bits[1:k+1])+d*P*((1-bits[k]) if k else bits[1] if d else 0)
                    return ll+w*rr,ll,rr
                _,ll,rr=min(map(cost,chains(k+d)))
                L+=ll*(h-l)/15
                R+=rr*(h-l)/15
    return L/2,R/2
check(budgets(F(1,10),1,10,0)[0]==F(3313,307200),'L')
L,R=budgets(F(1,3),14,12,2)
check((L+F(15,8192),R+F(13,8192))==(-F(1067,30720),-F(9863,368640)),'neg')
print('exhaustive path checks passed')
