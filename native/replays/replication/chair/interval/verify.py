"""Finite checks for the three separate claims. No approximate arithmetic."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from itertools import combinations, product

def require(ok,*why):
    if not ok:
        raise ArithmeticError(why)

def divisors(n):
    return [d for d in range(1,n+1) if n % d == 0]

def primes(n):
    return [p for p in divisors(n) if len(divisors(p))==2]

def valuation(n,p):
    e=0
    while n and n%p==0:
        n//=p
        e+=1
    return e

def log_bounds(x):
    # |(x-1)/(x+1)| < 1, positive x. Geometric majorant after 22 terms.
    z=F(x-1,x+1)
    a=2*sum((F(z**j,j) for j in range(1,44,2)),F(0))
    err=F(2*abs(z)**45,45*(1-z*z))
    return a-err,a+err

def entropy(t,u):
    v=t+u
    l,h=log_bounds(v)
    y,z=log_bounds(t)
    a,b=log_bounds(u)
    return v*l-t*z-u*b,v*h-t*y-u*a

def rate(x):
    a,b=log_bounds(x)
    return 1-x+x*a,1-x+x*b

def gamma():
    # On E(t,u)=1, u'(t)<-1 for t<u. Thus v decreases and
    # alpha + beta = (-log u)/(log v-log u) * (1+log v/(-log t)) increases.
    L,H=F(584469,10**6),F(584471,10**6)
    brackets=[]
    for t in (L,H):
        low,high=F(9,10),F(92,100)
        require(entropy(t,low)[1]<1 and entropy(t,high)[0]>1)
        for _ in range(24):
            m=F(low+high,2)
            a,b=entropy(t,m)
            if b<1: low=m
            elif a>1: high=m
            else: raise ArithmeticError('insufficient precision')
        brackets.append((low,high))
        def test(v,u):
            # sign of 3(-log u)(log v-log t) - (-log t)(log v-log u)
            ul,uh=log_bounds(u)
            tl,th=log_bounds(t)
            vl,vh=log_bounds(v)
            return -3*uh*(vl-th)+tl*(vh-ul),-3*ul*(vh-tl)+th*(vl-uh)
        for u,v in product((low,high),(t+low,t+high)):
            value=test(v,u)
            require(value[1]<0 if t==L else value[0]>0)
    a,b=brackets[1][0],brackets[0][1]
    lo=F(rate(L+a)[0],2)+rate(b)[0]
    hi=F(rate(H+b)[1],2)+rate(a)[1]
    require(F(5712,100000)<lo<hi<F(5714,100000))
    print("E1 gamma strictly between 5712/100000 and 5714/100000")

def mask(f,n):
    return sum(1<<j for j in range(n) if f(j))

def monotone_tests():
    checks=0
    for Q in (36,60,72,90,105):
        bs=divisors(Q)[1:]
        ps=primes(Q)
        full=(1<<Q)-1
        unions={0:()}
        for b in bs:
            s=mask(lambda k:k%b==0,Q)
            for m,rows in list(unions.items()):
                if (s|m) not in unions:
                    unions[s|m]=rows+(b,)
        weights={}
        for d in divisors(Q):
            w=F(1)
            for p in ps:
                e=valuation(d,p)
                a=valuation(Q,p)
                upper=F(1) if e==0 else F(p,(p-1)*p**e)
                lower=F(0) if e==a else F(1,(p-1)*p**e)
                w*=upper-lower
            weights[d]=w
        require(sum(weights.values())==1 and min(weights.values())>=0)
        for u in unions:
            bound=sum((w for d,w in weights.items() if u & (1<<(d%Q))),F(0))
            for j in range(Q):
                moved=((u<<j)|(u>>(Q-j)))&full
                for f in unions:
                    m=full^f
                    require((m&moved).bit_count()*bound.denominator<=m.bit_count()*bound.numerator,Q)
                    checks+=1
    print('G3 shifted unions vs conditional upper law',checks)

def geometric():
    tests=0
    for N,L in ((120,2),(500,5),(1008,2)):
        # N*s = L. Check every compatible class, including non-squarefree orders.
        for T in (15,27,42):
            for X in (F(1,7),F(1,2),F(59,241),F(7,19),F(17,35)):
                for b in range(2,T+1):
                    lines=set()
                    for a in range(1,T//L+1):
                        if gcd(a,b)!=1:
                            continue
                        j=(a*X+F(1,2))//1
                        if abs(a*X-j)*N<=b:
                            lines.add(F(j,a))
                    for d in divisors(b):
                        by={}
                        for z in lines:
                            residue=(-z.numerator*pow(z.denominator,-1,d))%d
                            by[residue]=by.get(residue,0)+1
                        # The two half quadrants each have length pi/2 and squared radius <= 2.
                        require((max(by.values(),default=0)-1)*N*L*d<=7*T*b)
                        tests+=d
    print('S3 projected classes',tests)

def reveal():
    # S4 with three coordinates, repeated powers and a deliberately excessive conditional risk.
    Q=4*9*5
    ps=(2,3,5)
    powers=(4,9,5)
    ban=[(12,1),(18,3),(20,7),(15,0),(45,8),(45,17),(45,26),(45,35),(45,44)]
    mu={0:F(1)}
    old=1
    bad=0
    trimmed=0
    for p,q in zip(ps,powers):
        nxt={}
        for k,w in mu.items():
            base=[x for x in range(k,old*q,old) if p!=2 or x%2]
            kept=[x for x in base if all(x%b!=c for b,c in ban if max(primes(b))==p)]
            if 3*len(kept)<2*len(base):
                kept=base
                bad+=1
            elif len(kept)<len(base):
                trimmed+=1
            for j in kept:
                nxt[j]=F(w,len(kept))
        old*=q
        mu=nxt
    require(old==Q and sum(mu.values())==1 and bad and trimmed)
    counts=0
    for d in divisors(Q):
        phi=sum(gcd(x,d)==1 for x in range(d))
        for k in range(d):
            require(sum(w for j,w in mu.items() if j%d==k)*phi<=F(3,2)**len(primes(d)))
            counts+=1
    print('S4 artificial cap 1/3, distorted prefixes, risky prefixes, marginal tests',trimmed,bad,counts)

def small_maxima():
    X=15
    rows=tuple(range(X,2*X+1))
    Q=lcm(*rows)
    # Finite inclusion-exclusion with the subset sum transform.
    terms=[0]*(1<<len(rows))
    for i in range(1,len(terms)):
        d=lcm(*(b for j,b in enumerate(rows) if (i>>j)&1))
        terms[i]=(Q//d) * (1 if i.bit_count()%2 else -1)
    for j in range(len(rows)):
        for i in range(len(terms)):
            if (i>>j)&1: terms[i]+=terms[i^(1<<j)]
    opt=[0]*(len(rows)+1)
    for i,v in enumerate(terms):
        require(0<=v<=Q)
        opt[i.bit_count()]=max(v,opt[i.bit_count()])
    require(all(a<=b for a,b in zip(opt,opt[1:])))
    for i in (1,7,91,117,265):
        bs=[b for j,b in enumerate(rows) if (i>>j)&1]
        h=lcm(*bs)
        require(terms[i]*h==Q*sum(any(k%b==0 for b in bs) for k in range(h)))
    print('D1 all subsets of [15,30], optimum for 1,4,8,16 labels',*(F(opt[j],Q) for j in (1,4,8,16)))

def race():
    J=384
    N=J*J
    ps=(53,59,61)
    Q=prod(ps)
    bs=[p*q for p,q in combinations(ps,2)]
    vec=[(A*J+B,A) for A,B in ((1,1),(1,2),(2,1))]
    require(all(8*J<=b<=16*J and 2*b<N for b in bs))
    extras=[Q//b*a for a,_ in vec for b in bs]
    W=[]
    for w in range(1,2*N):
        if J//4<=w%J<=3*J//4:
            W.append(w)
            if len(W)==N-1-len(extras): break
    require(len(set([Q*w for w in W]+extras))==N-1)
    require(gcd(Q,*extras)==gcd(*W)==1)
    for a,A in vec:
        require(gcd(a,Q)==1)
        for sign in (-1,1):
            require(abs(a*(16*J+sign)-16*N*A)<16*min(bs))
    for w in W:
        require(min(w%J,J-w%J)*16*J-w>16)
    # Count directly on lifts. Endpoint distances are at least the whole-window
    # bound on the good side; fixed nearest contact for each row by C3.
    total=0
    for k in range(Q):
        hit=any((a*k+A)%b==0 for a,A in vec for b in bs)
        for sign in (-1,1):
            lifted=k*16*N+16*J+sign
            direct=False
            for v in extras:
                r=v*lifted%(16*N*Q)
                if min(r,16*N*Q-r)<=16*Q: direct=True
            require(direct==hit)
        if k==0: require(not hit)
        total+=int(not hit)
    one=sum(any(k%b==0 for b in bs) for k in range(Q))
    require(total*Q**2<(Q-one)**3)
    joint=0
    # Independent competition per prime, three different directions.
    for cells in product(range(4),repeat=3):
        if all(cells.count(j)<2 for j in range(1,4)):
            joint+=prod(p-3 if z==0 else 1 for p,z in zip(ps,cells))
    require(joint==total)
    print('C2-C6 N, Q, surviving per base, hit count for one direction',N,Q,total,one)
    count=0
    for n in range(5,202,2):
        require(all(min(w,n-1-w)*n>n-1 for w in range(1,n-2)))
        for k,a in enumerate((1,n-2)):
            r=(a*(k*(n-1)+1))%(2*(n-1))
            require(min(r,2*(n-1)-r)*n<2*(n-1))
        require(all(v%n for v in [1,n-2]+[2*i for i in range(1,n-2)]))
        count+=1
    print('C10 prescribed base demand, odd counts tested',count)

def reuse():
    J,R,p=192,4,1543
    require(all(p%d for d in range(2,40)))
    N=J*J
    vec=[(A*J+B,A) for A,B in product(range(1,R+1),repeat=2) if gcd(A,B)==1]
    ds=(2,3)
    Q=p*6
    rows=[(a,A,d*p) for a,A in vec for d in ds if gcd(a,d)==1]
    for a,A,b in rows:
        require(gcd(a,b)==1 and 4*J*R<=b<=8*J*R and b*2<N)
        require(all(abs(a*(16*J+z)-16*N*A)<16*b for z in (-1,1)))
    counts=[]
    for x in range(6):
        active=[(a,A) for a,A,b in rows if (x*a+A)%(b//p)==0]
        leaders={(-pow(a,-1,p)*A)%p for a,A in active}
        require(len(leaders)==len(set(active)) and 0 not in leaders)
        u=sum(all((a*k+A)%b for a,A,b in rows) for k in range(x,Q,6))
        require(u+len(leaders)==p and u<p)
        counts.append(u)
    tests=0
    for d in (1,2,3,5,6,10,15,30):
        for x in range(d):
            expected=sum(gcd(d,i)==1 for i in range(d))
            classes=[(A,B) for A,B in product(range(d),repeat=2)
                     if gcd(A,B,d)==1 and ((J*x+1)*A+x*B)%d==0]
            require(len(classes)==expected)
            require(all(gcd(J*A+B,d)==1 for A,B in classes))
            tests+=1
    print('F11-12 small classes tested and lift counts by k mod 6',tests,counts)

if __name__=='__main__':
    gamma()
    monotone_tests()
    geometric()
    reveal()
    small_maxima()
    race()
    reuse()
