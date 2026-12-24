"""Wave 75E. Exact certificates for the finite bounds and examples."""
from fractions import Fraction as F
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def prime(p):
    d = 2
    while d*d <= p:
        if p % d == 0:
            return False
        d += 1
    return p >= 2


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)))
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(0 <= oracle.exact_p_N(speeds, n) <= 1)
    return len(oracle.CANONICAL_SETS)


def grid_checks():
    # Each numerator on a step A/D has the form A*r, r <= 2n.
    cases = 0
    for n in (12, 31, 80):
        for A in range(1, 2*n+5):
            for r in range(1, 2*n+1):
                a = A*r
                counts = {}
                for q in range(2*n+1, 3*n):
                    if a % q:
                        continue
                    h = gcd(A, q)
                    check(h > 1 and r % (q//h) == 0)
                    counts[h] = counts.get(h, 0)+1
                check(2*n*sum(counts.values()) <= a)
                for h, num in counts.items():
                    check(2*n*num <= r*h)
                cases += 1
    return cases


def windows():
    sizes = []
    for n in (16, 32, 48, 128, 512):
        I = set(range(2*n+1, (9*n+3)//4))
        primes = {q for q in I if prime(q)}
        small = [p for p in range(2, 2*n+1) if p*p < 3*n and prime(p)]
        full = {q for q in I if any(q % p == 0 for p in small)}
        far = {q for q in I if any(q % p == 0 and p > 3 and p*p <= n for p in small)}
        check(full == I-primes and far <= full)
        for q in I:
            for x in (F(-1, 3), F(1, 3)):
                check(oracle.dist_to_int(q*(F(q-1, q)+F(x, n*n))) < F(1, n))
        outer = set(range(5*n//2+1, (11*n+3)//4))
        check(all(v % q for v in outer for q in I))
        for block in (I, far, outer):
            speeds = sorted(block | set(range(1, n-len(block))))
            check(len(speeds) == n-1 and len(block) < F(n, 4))
            check(all(oracle.dist_to_int(F(v, n)) >= F(1, n) for v in speeds))
            if n == 32 and block == far:
                check(oracle.exact_L(speeds) == (F(1, 30), F(1, 30)))
            if n == 32 and block in (I, outer):
                check(oracle.exact_L(speeds) == (F(1, 25), F(1, 25)))
        sizes.append((len(I), len(primes), len(far)))
    return sizes


def law(ps):
    result = [(F(1), F(1))]
    for p in ps:
        result = [(x*z, w*t) for x, w in result
                  for z, t in ((1, F(p-1, p)), (F(p, p-1), F(1, p)))]
    check(sum(w for x, w in result) == 1)
    return result


SMALL = law((2, 3))
MARKS = law((5, 7, 11, 13, 17, 19, 23))
TAIL = F(9, 1000)


def tail():
    check(F(10001, 10000)**39 < 2)
    for j, bound in ((1, 1+TAIL), (40, 2)):
        moment = F(10000, 9999)**(1 if j == 1 else 2*j)
        for p in range(29, 10001):
            if prime(p):
                moment *= 1+F(F(p, p-1)**j-1, p)
        check(moment < bound)
    check(2*F(50, 51)**39 < 1)


# (upper y, max unit cost, lower endpoint in y or 1-y)
BANDS = [(F(1, 6), 11, F(1, 10)), (F(1, 4), 11, F(1, 6)),
         (F(1, 2), 15, F(1, 4)), (F(5, 9), 16, F(4, 9)),
         (F(5, 6), 19, F(1, 6))]


def prices():
    # Positive residues only, or a span crossing zero with zero removed.
    for h, price, _ in BANDS:
        cross = max(f*((72*h-1)//(3*f)) for f in range(1, 21) if f % 12)
        # Every multiple of 12 is excluded for an off-grid speed.
        pos = max(f*(m//f) for f in range(1, 21) if f % 12
                  for m in range(1, 21) if m < 10+12*h and m % f == 0 and m % 12)
        check(max(pos, cross) <= price, h, pos, cross)


def bound(r, a, b, c, d):
    # a,b enclose o/r and c,d enclose paired holes divided by r_count.
    def prob(w):
        return min(F(51, 50)*w, 2*w**40)

    low = high = free = F(0)
    for g, weight in SMALL:
        for x, mass in MARKS:
            pr = weight*mass
            A = r*(1-a-(c if g == 2 or g == 3 else 0))*g*x
            B = r*b*x
            low += pr*F(1, 10)*prob(5*A+F(27, 2)*B)
            free += pr*F(4, 9)*prob(6*B)
            for i, (_, cost, left) in enumerate(BANDS):
                w = (A if i else 0)+F(cost, 4)*B
                add = pr*(max(0, w-left)+TAIL*w)
                if i == 4:
                    high += add
                else:
                    low += add
    return low+free+min(high, r*d)


def sweep(m, limit):
    r = F(1, m)
    boxes = [(F(0), limit, F(0), F(1))]
    count = 0
    while boxes:
        a, b, c, d = boxes.pop()
        if a+c > 1:
            continue
        b, d = min(b, 1-c), min(d, 1-a)
        if bound(r, a, b, c, d) < r:
            count += 1
            continue
        check(max(b-a, d-c) >= F(1, 500), m, a, b, c, d)
        if b-a >= d-c:
            f = F(a+b, 2)
            boxes.extend([(a, f, c, d), (f, b, c, d)])
        else:
            f = F(c+d, 2)
            boxes.extend([(a, b, c, f), (a, b, f, d)])
    return count


def shifted_rows():
    cases = 0
    for n in (12, 17, 24):
        for q in range(1, n):
            M = 12*q
            y = F(q, n)
            units = [a for a in range(M) if gcd(a, M) == 1]
            if 2*q > n:
                good = {i % q for i in range(n-q, 2*(n-q))}
                units = [a for a in units if (-pow(a, -1, q)) % q in good]
            for v in range(1, 20*(n-1)+1):
                if v == M:
                    continue
                period = 2*n*M
                hits = 0
                for a in units:
                    x = v*(2*n*a+1)
                    hits += min(x % period, -x % period)*n < period
                if v % 12 == 0:
                    j = v//12
                    eligible = j >= n and gcd(j, q) == 1 and 6*q > n
                    check(hits*oracle.euler_phi(q) <= eligible*oracle.euler_phi(M), n, q, v)
                elif y <= F(5, 6):
                    check(hits <= next(cost for h, cost, _ in BANDS if y <= h), n, q, v)
                cases += 1
    return cases


def averaged_rows():
    # Integrate each signed residue exactly on the short-hole interval.
    cases = 0
    for n in (20, 31, 50):
        for q in range(1, n//10+1):
            M = 12*q
            y = F(q, n)
            for v in range(1, 20*(n-1)+1):
                if v == M:
                    continue
                f = gcd(M, v)
                units = F(0)
                for m in range(-1, 21):
                    if gcd(m, M) != f:
                        continue
                    lo = max(F(1, 2), F(n*m-M, v))
                    hi = min(1-y, F(n*m+M, v))
                    cost = F(oracle.euler_phi(M), oracle.euler_phi(M//f))
                    units += cost*F(max(0, hi-lo), F(1, 2)-y)
                if v % 12:
                    check(units <= 54*y, n, q, v)
                elif v < 12*n:
                    check(not units)
                else:
                    check(units*oracle.euler_phi(q) <= 5*y*oracle.euler_phi(M))
                cases += 1
    return cases


def examples():
    data = []
    for n, r, o in ((238, 17, 6), (128, 8, 4), (200, 8, 8)):
        high = list(range(2*n//3+1, 2*n//3+1+r-o))
        holes = high+list(range(3*n//10+1, 3*n//10+1+o))
        V = [12*j for j in range(1, n) if j not in holes]
        V += [24*q for q in high]+list(range(1, 2*o, 2))
        check(len(set(V)) == len(V) == n-1 and max(V) <= 20*(n-1))
        check([q for q in range(1, n) if 12*q not in V] == sorted(holes))
        check(sum(v % 12 != 0 for v in V) == o)
        check(all(24*q in V and oracle.euler_phi(12*q) > 22*o for q in holes))
        check(min(oracle.dist_to_int(F(13*v, 12*n)) for v in V) == F(1, n))
        data.append((n, r, o))
    return data


if __name__ == "__main__":
    print("PASS oracle controls", controls())
    print("PASS divisor charges and windows", grid_checks(), windows())
    tail()
    prices()
    print("PASS moments, prices, shifted rows and examples", shifted_rows(), averaged_rows(), examples())
    counts = [sweep(m, u) for m, u in ((14, F(6, 17)), (16, F(1, 2)), (25, F(1)))]
    check(counts == [17, 12, 4], counts)
    print("PASS envelope leaves", counts)
