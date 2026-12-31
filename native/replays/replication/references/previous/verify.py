"""Exact finite checks of the independent-mark comparison. Standard Python only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod

def require(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)

def fact(b):
    ans = []
    p = 2
    while p*p <= b:
        if b % p == 0:
            e = 0
            while b % p == 0:
                e += 1
                b //= p
            ans.append((p,e))
        p += 1
    if b > 1:
        ans.append((b,1))
    return frozenset(ans)

def subsets(items):
    rows = sorted(items)
    for k in range(1, len(rows)+1):
        for t in combinations(rows,k):
            yield frozenset(t)

def number(s):
    return prod(p**e for p,e in s)

def price(s):
    return prod((F(p-1,p**(e+1)) for p,e in s), start=F(1))

def cover(rows):
    # Any chosen h can be replaced by the gcd of all the rows that it covers.
    # Dynamic programming tries every possible first payment for an uncovered row.
    choices = {gcd(*s) for s in subsets(rows)} - {1}
    @lru_cache(None)
    def opt(left):
        if not left:
            return F(0), ()
        b = min(left)
        candidates = []
        for h in choices:
            if b % h == 0:
                cost, cert = opt(frozenset(c for c in left if c % h != 0))
                candidates.append((cost + F(1,h), (h,)+cert))
        return min(candidates)
    return opt(frozenset(rows))

def residue_probability(rows):
    Q = lcm(*rows)
    if Q < 10000:
        return F(sum(all(x % b for b in rows) for x in range(Q)), Q)
    return 1 + sum(F((-1)**len(s), lcm(*s)) for s in subsets(rows))

def comparison(rows, reverse=False):
    rows = sorted(rows, reverse=reverse)
    actual = residue_probability(rows)
    K, cert = cover(rows)
    require(all(any(b % h == 0 for h in cert) for b in rows),rows,cert)
    require(sum(F(1,h) for h in cert)==K, cert)
    require(prod(1-F(1,h) for h in cert) <= actual,rows,actual)
    edges = [fact(b) for b in rows]
    r = max(map(len, edges))
    R = 2**r-1
    sf = [b for b,edge in zip(rows, edges) if all(a==1 for p,a in edge)]
    squares = {p*p for edge in edges for p,a in edge if a>1}
    Ks = cover(sf)[0]
    Ps = residue_probability(sf)
    sr = max((len(fact(b)) for b in sf),default=0)
    require(Ks<=K<=Ks+sum(F(1,t) for t in squares), rows, Ks, K)
    require(Ps*prod(1-F(1,t) for t in squares)<=actual<=Ps, rows)
    require(Ks*Ps<=(2**sr-1)**2,rows)
    if all(b%2 for b in rows):
        require(K <= F(1,2)+F((2**sr-1)**2)/actual,rows)
    loss = F(3,2)**r if all(b%2 for b in rows) else F(2)**r
    caps = {s:price(s) for edge in edges for s in subsets(edge)}
    w, gates = [], []
    for edge in edges:
        take = min(caps[s] for s in subsets(edge))
        for s in subsets(edge):
            caps[s] -= take
        w.append(take)
        gates.append(take * F(1,R) / price(edge))
    mu = sum(w)
    sat = {number(s) for s in caps if not caps[s]}
    require(all(any(b % h == 0 for h in sat) for b in rows), sat)
    require(K <= sum(F(1,h) for h in sat) <= loss*R*mu, rows,K)
    require(all(0<=t<=1 for t in gates) and min(caps.values())>=0, rows)
    # Exact distribution by enumeration of all independent level marks.
    marks = sorted(set().union(*edges))
    index = {m:i for i,m in enumerate(marks)}
    bits = [sum(1<<index[m] for m in edge) for edge in edges]
    laws = [F(1)]
    for p,e in marks:
        q = F(p-1,p**(e+1))
        laws = [x*(1-q) for x in laws]+[x*q for x in laws]
    require(sum(laws)==1,rows)
    independent = sum(x for mask,x in enumerate(laws)
                      if all(mask & z != z for z in bits))
    require(actual<=independent, rows,actual,independent)
    # Integrate the private gates exactly given each configuration of marks.
    mass = laws[:]
    hazards = []
    for i,edge in enumerate(edges):
        prev = sum(mass)
        for mask in range(len(laws)):
            if mask & bits[i] == bits[i]:
                mass[mask] *= 1-gates[i]
        here = gates[i]*price(edge)
        overlap = sum(gates[i]*gates[j]*price(edge|edges[j])
                      for j in range(i) if edge & edges[j])
        ell = here-overlap
        require(ell>=0 and sum(mass)<=prev*(1-ell), rows,i,ell)
        hazards.append(ell)
    require(independent<=sum(mass)<=prod(1-h for h in hazards), rows)
    require(sum(hazards)>=F(1,2*R)*mu>=K*F(1,2*R*R)/loss,rows)
    return K, actual

def small():
    for Q in [72,225,315]:
        count = 0
        for rows in subsets([b for b in range(2,Q+1) if Q%b==0]):
            comparison(rows)
            count += 1
        print("Q",Q,"nonempty families",count)
    K,P = comparison([15,63])
    wrong = F(14,15)*F(62,63)
    require(wrong<P and P==F(58,63),P,wrong)
    print("15 and 63: actual avoidance",P,"naive independent",wrong)
    for height in [8,64,256]:
        B = [p**a*q**(height+1-a) for p,q in combinations([3,5,7],2)
             for a in [1,height//2,height]]
        require(comparison(B)==comparison(B,True),height)
        print("max exponent",height,"three pairs, nine rows, both orders passed")

def copies():
    left = [15,21,35]
    right = [11*13,11*17,13*17]
    k1,p1 = comparison(left)
    k2,p2 = comparison(right)
    cost,prob = comparison(left+right)
    Q = lcm(*left,*right)
    direct = F(sum(all(x%b for b in left+right) for x in range(Q)),Q)
    require(cost==k1+k2 and prob==p1*p2==direct)
    print("disjoint copies",Q,"costs",k1,k2,"combined",cost,"avoidance",prob)
    require((1-F(2,7))**4>F(1,4), "lower construction")

def race():
    N,Q = 608,4725
    B = [75,45,27,21,35]
    W = (set(range(1,N-len(B)))-{2})|{N-1}
    added = {2*Q//b for b in B}
    V = {Q*w for w in W}|added
    require(len(V)==N-1 and gcd(*V)==1 and max(B)*8<N and Q==lcm(*B))
    K,P = comparison(B)
    for s in [-1,1]:
        # x=1/2 + s/(3N) = a/d. All Q choices give the same exterior.
        a,d = 3*N+2*s, 6*N
        require(all(d<N*(w*a%d)<(N-1)*d for w in W), s)
        passed=0
        for k in range(Q):
            num,den = d*k+a,d*Q
            ok = all(den<N*((v*num)%den)<(N-1)*den for v in added)
            require(ok==all((2*k+1)%b for b in B),s,k)
            passed += int(ok)
        require(F(passed,Q)==P,s)
        print("N",N,"Q",Q,"sign",s,"strict lifts",passed,"avoidance",P,"cost",K)
if __name__=='__main__':
    small()
    copies()
    race()
