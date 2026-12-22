"""Exact replay for Wave 52C."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, factorial, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, label):
    if not ok:
        raise ValueError(label)


def logarithms(p, degree):
    # Cycle X in a monic polynomial quotient over F_p.
    one = (1,) + (0,) * (degree - 1)
    for c in product(range(p), repeat=degree):
        if not c[0] or len({pow((-1)**degree*c[0], i, p) for i in range(p-1)}) != p-1:
            continue
        v, logs = one, {}
        while v not in logs and any(v):
            logs[v] = len(logs)
            v = tuple((b - v[-1]*a) % p for a, b in zip(c, (0,) + v[:-1]))
        if v == one and len(logs) == p**degree-1:
            return logs
    raise ValueError("no generator")


def families():
    for q in range(2, 33):
        p = next(i for i in range(2, q+1) if q % i == 0)
        power, exponent = p, 1
        while power < q:
            power *= p
            exponent += 1
        if power != q:
            continue
        for d in (3, 2):
            n = d * exponent
            logs = logarithms(p, n)
            theta = list(logs)[1]
            base = [(0,)*n] + list(logs)[::len(logs)//(q-1)]
            line = [logs[tuple((a+b) % p for a,b in zip(theta,x))] for x in base]
            if d == 3:
                yield "Singer", q, q*q+q+1, [0]+line
            else:
                yield "Bose", q, q*q-1, line
        if q == p and p > 2:
            g = next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)}) == p-1)
            m = p*(p-1)
            yield "Ruzsa", q, m, [x for x in range(m) if x % p == pow(g,x,p)]


def orbits(w,m):
    reps = Counter()
    for a in range(1,m):
        if gcd(a,m) == 1:
            v = [a*x % m for x in w]
            key = min(tuple(sorted((x-y) % m for x in v)) for y in v)
            reps[key] += 1
    return reps


def clearance(v, t):
    return min(oracle.dist_to_int(t*x) for x in v)


def direction(v, q, h, a, c):
    """0 fails, 1 upper contact, 2 permits a positive nudge."""
    d = (len(v)+1)*h
    b = a*(d//q)+c
    hi = d-h
    upper = False
    for x in v:
        r = x*b % d
        if r < h or r > hi:
            return 0
        upper |= r == hi
    return 1 if upper else 2


def level(v):
    # Empty, strict after a positive nudge, weak only, outright failure.
    k = len(v)
    occupied = {}
    for q in range(k-1,1,-1):
        h = min((x for x in v if x % q == 0), default=0)
        if not h:
            return 0
        occupied[q] = h
    best = 3
    for q,h in occupied.items():
        for a in range(1,q):
            if gcd(a,q) != 1:
                continue
            result = direction(v,q,h,a,1)
            if result == 2:
                return 1
            if result:
                best = 2
    return best


def extended(v):
    k = len(v)
    for q in range(2,k+1):
        h = min((x for x in v if x % q == 0), default=0)
        if not h:
            return True
        for a in range(1,q):
            if gcd(a,q) != 1:
                continue
            for c in (1,2):
                if direction(v,q,h,a,c) == 2:
                    d = (k+1)*h
                    t = Fraction(a,q)+Fraction(c,d)+Fraction(1,2*d*max(v))
                    check(clearance(v,t) > Fraction(1,k+1), (v,t))
                    return True
    return False


def sweep():
    totals, weighted, sizes = Counter(), Counter(), Counter()
    tight = []
    for name,order,m,w in families():
        k = len(w)
        sizes[name] += 1
        check(k == order+{"Singer":1,"Bose":0,"Ruzsa":-1}[name], name)
        check(len({(x-y)%m for x in w for y in w if x != y}-{0}) == k*(k-1), w)
        reps = orbits(w,m)
        check(sum(reps.values()) == sum(gcd(x,m)==1 for x in range(m)), name)
        row = Counter()
        for s,mult in reps.items():
            for j in range(m):
                v = tuple((x+j)%m+1 for x in s)
                t = level(v)
                row[t] += 1
                weighted[t] += mult
                if t >= 2:
                    check(order <= 5, (name,order,v))
                    if order >= 4:
                        check(extended(v), (name,order,v))
                    bound = oracle.exact_L(sorted(v))[0]
                    check(bound >= Fraction(1,k+1), v)
                    if bound == Fraction(1,k+1):
                        tight.append((name,order,sorted(v)))
        totals.update(row)
        print(name,order,*(row[j] for j in range(4)))
    check(sizes == {"Singer":18,"Bose":18,"Ruzsa":10}, sizes)
    check(tight == [("Bose",2,[1,2]),("Ruzsa",3,[1,2])], tight)
    check(totals == {0:1182459,1:42099,2:12,3:35}, totals)
    check(weighted == {0:5692511,1:189318,2:38,3:89}, weighted)
    print("Distinct",totals,"with multiplicity",weighted)


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_g2_barrier_exact()
          and oracle.verify_f_kill_mass(), "oracle controls")
    for v,_ in list(oracle.CANONICAL_SETS.values()) + [([1,3,4,7],5)]:
        n = len(v)+1
        for q in range(2,n):
            h = min((x for x in v if x%q == 0),default=0)
            if not h:
                check(clearance(v,Fraction(1,q)) > Fraction(1,n), v)
                continue
            d = n*h
            for a in range(1,q):
                if gcd(a,q) != 1:
                    continue
                for c in (1,2):
                    t = Fraction(a,q)+Fraction(c,d)
                    r = direction(v,q,h,a,c)
                    check(bool(r) == (clearance(v,t) >= Fraction(1,n)), (v,t))
                    check((r == 2) == (clearance(v,t+Fraction(1,2*d*max(v))) >
                                       Fraction(1,n)), (v,t))
    for v,t in [([6,8,9,14,26,30],Fraction(11,21)),([2,11,15,16,18],Fraction(7,12)),
                ([3,14,16,17],Fraction(18,35))]:
        n = len(v)+1
        h = min(x for x in v if x%2 == 0)
        check(t == Fraction(1,2)+Fraction(1,n*h) and clearance(v,t) == Fraction(1,n),v)
        check(clearance(v,t+Fraction(1,2*max(v)*n*h)) > Fraction(1,n), v)
    v = [5,8,9,23,28,30]
    w = next(w for name,r,m,w in families() if name == "Singer" and r == 5)
    check(sorted((3*x+4)%31+1 for x in w) == v and level(v) == 3, w)
    check(oracle.exact_L(v) == (Fraction(2,7),Fraction(2,35)),v)
    for c,target in enumerate((Fraction(1,9),Fraction(4,35),Fraction(6,35)),1):
        for least in (True,False):
            values = []
            for q in range(2,6):
                hits = [x for x in v if x%q == 0]
                check(hits, q)
                for h in hits[:1] if least else hits:
                    for a in range(1,q):
                        if gcd(a,q) == 1:
                            values.append(clearance(v,Fraction(a,q)+Fraction(c,7*h)))
            check(max(values) == target,(least,c,max(values)))


def bh(v,h):
    return len({sum(t) for t in combinations_with_replacement(v,h)}) == comb(len(v)+h-1,h)


def paired(k,h):
    n = k+1
    scale = 100*h*n*k**(2*h)
    v = [scale**2//4,scale**2//4+1]
    upper = list(range(k//2+1,n))
    groups = [upper[j]*upper[j+1] if j+1<len(upper) else upper[j]
              for j in range(0,len(upper),2)]
    for d in groups + [1]*(k-2-2*len(groups)):
        check(scale//(12*d)-1 > 4*h*k**(2*h-1), "choice budget")
        for x in range((scale//(4*d)+1)*d,scale//3+1,d):
            trial = v+([x,scale*x] if d>1 else [scale*x])
            if bh(trial,h):
                v = trial
                break
        else:
            raise ValueError("greedy extension")
    check(len(v)==k and gcd(*v)==1 and bh(v,h), v)
    check(clearance(v,Fraction(1,scale-1)) >= Fraction(1,4),v)
    for q in range(2,n):
        hits = [x for x in v if x%q==0]
        check(hits and min(hits) <= scale//3,q)
        for anchor in hits:
            for c in (*range(1,n),scale//2):
                for a in range(1,q):
                    t = Fraction(a,q)+Fraction(c,n*anchor)
                    check(clearance(v,t) < Fraction(1,n), (v,t))


def windows():
    """Finite checks of the moving windows and the two gap charges."""
    for order, m, w in [(0,7,[1,2,5,7])] + [
            (r,m,w) for _,r,m,w in families() if 5 <= r <= 13]:
        s = {x%m for x in w}
        k = len(s)
        for q in range(2,k):
            length = m//(k-q)
            if length*q > m:
                continue
            counts = [sum((c+j*q)%m in s for j in range(1,length+1)) for c in range(m)]
            check(sum(counts) == k*length, (order,q))
            change = sum((counts[c]==0) != (counts[(c+q)%m]==0) for c in range(m))
            check(change <= 2*k, (order,q,change))
            for c,b in enumerate(counts):
                v = [(x-c-1)%m+1 for x in s]
                hits = [x for x in v if x%q == 0]
                check(b == sum(x*(k-q) <= q*m for x in hits), (v,q))
                if b == 0:
                    t = Fraction(1,q)
                    if hits:
                        t += Fraction(2*q*m+1,2*q*m*k*min(hits))
                    check(clearance(v,t) > Fraction(1,k), (v,t))
            period = m//gcd(m,q)
            u = max(1,k//5)
            if period <= length+u or u >= length:
                continue
            near = 0
            charges = Counter()
            for x in s:
                gap = next(i for i in range(1,period+1) if (x+i*q)%m in s)
                if abs(gap-length) <= u:
                    near += 1
                else:
                    sign = 1 if gap>length else -1
                    for j in range(1,u+1):
                        c = (x+sign*j*q)%m
                        check(counts[c]==0 if sign==1 else counts[c]>=2, (x,c))
                        charges[c] += 1
            check(near <= 2*(2*u+1), (near,u))
            check(all(z <= 2*abs(counts[c]-1) for c,z in charges.items()), charges)
    # Sieve truncation error relative to a band product, using e < 3.
    check(2*3**8*4**41 < factorial(41)//2, "sieve tail")
    check(41*2+2*2 == 86 and 86 < 128 and 16*128 == 2048, "sieve support")
    # R exponents for smoothing, interval endpoints and the repeated fractions.
    check(8-4 == 4 and 8-1 == 7 and 16-3-4 > 8, "transfer exponents")


if __name__ == "__main__":
    windows()
    controls()
    for k in range(6,10):
        for h in (2,3,4):
            paired(k,h)
    sweep()
