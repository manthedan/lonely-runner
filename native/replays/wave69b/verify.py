"""Wave 69B. Standalone exact checks for the numbered proof, including both recursions' local operations."""
from fractions import Fraction as F
from itertools import product
from math import lcm

HALF = F(1, 2)
THIRD = F(1, 3)


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def hit(x, q, n):
    y = x % q
    return y*n < q or (q-y)*n <= q


def raw(alpha, t, ell):
    return F((alpha*t*ell + HALF) // 1, t)


def adjusted(alpha, t, ell):
    return raw(alpha, t, ell) - (F(ell, 2) if t*ell == 1 and ell > 1 else 0)


def loss(alpha, t, p):
    return F((alpha*t // 1) + (alpha*p*t % 1) + HALF*(t < 1), t)


def diff(alpha, t, s):
    return 2*adjusted(alpha, t, s) - adjusted(alpha, t, 2*s)


def fibers():
    count = 0
    for b in (8, 16):
        for n in range(2*b+1, 4*b):
            alpha = F(2*b, n)
            for q in (4, 8, 2*b, 4*b, 8*b):
                t = F(q, 2*b)
                for unit in (1, 3, 11):
                    prev = [0]*(2*b)
                    for j in range(b.bit_length()-1):
                        ell = 1 << j
                        mod = 2*ell*q
                        lifts = lcm(4*b, mod)//(4*b)
                        total = entering = 0
                        for i, a in enumerate(range(1, 4*b, 2)):
                            actual = F(ell*sum(hit(unit*(a+4*b*h), mod, n)
                                               for h in range(lifts)), lifts)
                            signed = sum((a*unit-h) % (4*b) == 0
                                         for h in range(-(mod//n), mod//n+1) if h % 2)
                            check(actual == F(signed, t) and actual >= prev[i],
                                  ("fiber", b,n,q,unit,ell,a))
                            if t*ell == 1:
                                check(prev[i] == 0 and actual in (0, ell), "entry")
                                entering += int(actual == ell)
                            prev[i] = actual
                            total += actual
                            count += 1
                        check(total == 2*raw(alpha,t,ell), "shell normalization")
                        if t*ell == 1:
                            check(entering == 2, "unsigned entry count")
    for n in range(17, 128):
        for power in range(6, 12):
            q = 1 << power
            if q <= 2*n:
                continue
            check(pow(3, q//8, q) == q//2+1 and
                  hit(1,q,n) and not hit(1+q//2,q,n), "half turn")
    for n in (32, 64, 128):
        for d in range(1, 12):
            q = 2 << d
            found = sum(hit(5*a,q,n) for a in range(1,q,2))
            check(found == (q//n if q >= n else 0), "power endpoint")
    print(count, "conditional counts, entry classes, half turns and directed endpoints passed")


def charges():
    equalities = []
    cases = 0
    for b in (8,16,32,64,128,256):
        for n in range(2*b+1, 4*b):
            alpha = F(2*b,n)
            for w in (1,2):
                p = 2*b >> w
                shells = [1 << i for i in range(p.bit_length()-1)]
                g = F(w+1,2)
                m = F(n,2)-g
                s = next((i for i in shells[:-1] if 4*i*(1-alpha) > 1), None)
                if s is None:
                    check(m < b+1 or (w,n)==(2,21), ("short grid", b,n,w))
                    continue
                check(diff(alpha,F(1),s)==1, ("first change",b,n,w))
                f = p*alpha % 1
                lam = THIRD if f < HALF else F(0)
                lower = THIRD + min(f, F(1,12))
                extra = w == 2 and b >= 16 and n in (3*b,3*b+2)
                if extra:
                    lower = min(HALF, THIRD+f)
                    g, m = F(1), F(n,2)-1
                budget = b-p*alpha*g
                check(m*lower >= budget, ("budget", b,n,w,m,lower,budget))
                if m*lower == budget:
                    check(w == 2 and s == 1 and lam == THIRD and
                          (extra or abs(n-3*b) == 3), ("tie",b,n))
                    equalities.append(n)
                for i in range(2-p.bit_length(), 8):
                    t = F(2)**i
                    base = loss(alpha,t,p)
                    d = diff(alpha,t,s)
                    check(base + sum(adjusted(alpha,t,j) for j in shells) == p*alpha,
                          ("telescope",b,n,w,t))
                    check(d*t >= -1 and base+lam*d >= lower, ("loss",b,n,w,t))
                    if m*lower == budget and base+lam*d == lower:
                        check(t in (1,2), ("equality support",b,n,t))
                    cases += 1
    check({50,51,93}.issubset(equalities), "both signs and odd majority")
    print(cases, "exact telescoping and charge checks. Equality denominators", equalities)


def barriers():
    speeds = [pow(3,-i,64) for i in (0,2,4,6,8,9,11,13,15)]
    for n in range(17,22):
        v = speeds + [16*(2*i+1) for i in range(n-10)]
        check(len(set(v))==n-1 and all(u % 2 for u in speeds), "example sizes")
        check(all(not hit(5*u,29,17) for u in v), "continuous witness 5/29")
        for q in (32,64):
            check(all(any(hit(a*u,q,n) for u in speeds) for a in range(1,q,2)),
                  ("nine outsiders",n,q))
    # All unsigned transversals which can cover the first shell with eight t=1 speeds.
    for picks in product((0,1), repeat=8):
        exps = [i+8*j for i,j in enumerate(picks)]
        check(len(set(exps) | {(i+1)%16 for i in exps}) < 16, "two-shell transversal")
    for r in range(2,11):
        b = 4**r
        n = 3*b+3
        alpha = F(2*b,n)
        p = b//2
        for i in range(p.bit_length()-1):
            ell = 1 << i
            check(raw(alpha,F(1),ell)+2*raw(alpha,F(2),ell)==2*ell,
                  ("flat means",b,ell))
        for t in (F(1),F(2)):
            check(loss(alpha,t,p)+THIRD*diff(alpha,t,1)==THIRD+F(1,n), "sharp loss")
    print("Nine-speed covers, 256 transversals and flat families passed")


def reduction():
    # Carry recursion compared with signed direct products over complete bit prefixes.
    a = ((1,-2),(-5,3),(4,1),(-7,-8))
    for u,v in product(range(32), repeat=2):
        values = [x*u+y*v for x,y in a]
        carries = [0]*len(a)
        seen = [None]*len(a)
        for j in range(5):
            for i,(x,y) in enumerate(a):
                z = carries[i]+x*((u>>j)&1)+y*((v>>j)&1)
                carries[i], bit = divmod(z,2)
                if bit and seen[i] is None:
                    seen[i] = j
                check(carries[i] == (x*(u%(2 << j))+y*(v%(2 << j)))//(2 << j),
                      "signed carry")
        direct = [next((i for i in range(5) if (z>>i)&1),None) for z in values]
        check(seen == direct, "mark positions")
        if None not in seen:
            ages = [min(3,max(seen)-i) for i in seen]
            check(ages.count(3)==sum(i+2<max(direct) for i in direct), "band ages")
    # Every solution on the grid of order q admits a substitution on order pq's dyadic part.
    for p,h,m in product(range(1,8),range(-3,4),(2,4)):
        for x,y in product(range(16),repeat=2):
            if m*(p*x+h*y)%16:
                continue
            denom = 16*(p & -p)
            z = next(F(i,denom) for i in range(denom) if (F(p*i,denom)-F(y,16))%1==0)
            beta = (F(x,16)+h*z)%1
            check(m*p*beta % 1 == 0 and (beta-h*z)%1==F(x,16), "coset substitution")
    print("Signed carry prefixes and dyadic rank descent passed")


if __name__ == "__main__":
    fibers()
    charges()
    barriers()
    reduction()
