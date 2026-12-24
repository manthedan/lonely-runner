"""Exact supporting calculations for Wave 70E. See the blueprint for limits."""
from collections import defaultdict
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


def check(test, *info):
    if not test:
        raise ValueError(info)


def gcd(x, y):
    while y:
        x, y = y, x % y
    return abs(x)


def prime(p):
    d = 2
    while d*d <= p:
        if p % d == 0:
            return False
        d += 1
    return p >= 2


def core(v):
    for p in (2, 3, 5, 7):
        while v % p == 0:
            v //= p
    return v


def smooth(T):
    S = [1]
    for p in (2, 3, 5, 7):
        for v in S:
            if p*v <= T:
                S.append(p*v)
    return sorted(S)


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    W = [2*q for q in range(1, 14) if q not in (11, 13)] + [136, 152]
    check(oracle.exact_L(W) == (F(1, 11), F(1, 22)))
    check(all(v <= 260 for v in W) and all(v % 2 == 0 for v in W))
    for c in {core(v) for v in W}:
        check(sum(core(v) == c for v in W) <= sum(core(j) == c for j in range(1, 29)))
    for c in (17, 19):
        check(8*c in W and 2*c not in W)
    for q in (11, 13):
        check(all(2*q*m not in W for m in range(1, 20)))
    for V, k in list(oracle.CANONICAL_SETS.values()) + [(W, 13)]:
        for G in (2, 4, 6, 12):
            holes = sum(G*i not in V for i in range(1, k+1))
            check(holes == sum(v % G != 0 or v > G*k for v in V))
    return len(oracle.CANONICAL_SETS)


def box_tests():
    # Symmetric box [-1,1]. Integrate full lift, projected centers and
    # inverse residues independently. Cut by denominator >= n/B.
    cases = strict = common = 0
    for n, g, steps, B in ((9, 12, (3, 4, 5), 3), (8, 5, (6, 7, 9), 4),
                           (10, 9, (2, 4, 7), 3)):
        centers = defaultdict(list)
        for u in steps:
            A, D = u//gcd(u, g), g//gcd(u, g)
            for m in range(1, 2*n+1):
                d = gcd(m, D)
                r, b = m//d, D//d
                a, v = A*r, u*m
                for j in range(a):
                    L = r//gcd(j, r)
                    if L*B >= n:
                        check(F(A*j, a).denominator == L)
                        check(min(F(1, b), F(n, a)) <= F(2*n, max(A,D)*r))
                        centers[F(j, a)].append((u, d, r))
                for q in range(2*n+1, 3*n):
                    for ell in range(1, q):
                        if gcd(ell, q) != 1:
                            continue
                        h = pow(ell, -1, q)
                        period = g*q*n*n
                        length = 0
                        for i in range(g):
                            middle = v*(i*q+ell)*n*n
                            for j in range((middle-v*q)//period-1, (middle+v*q)//period+2):
                                length += overlap(middle-j*period, v*q, period//n)
                        direct = F(length, 2*v*q*g)
                        full = cut = rows = 0
                        bound = (a*q + b*q*n)//(n*n)
                        for k in range(-bound, bound+1):
                            if (a-k*h) % q:
                                continue
                            j = (a*ell-k)//q
                            check(a*ell-j*q == k)
                            width = overlap(k*n*n, a*q, b*q*n)
                            full += width
                            if r*B >= n*gcd(j, r):
                                cut += width
                            if k and r*B >= n*gcd(k, r):
                                rows += width
                        check(direct == F(full, 2*a*q*b) and 0 <= rows <= cut <= full)
                        if prime(q):
                            check(rows == cut)
                        strict += rows < cut
                        cases += 1
        common += sum(len({u for u, d, r in entries}) > 1 for entries in centers.values())
    check(common and strict)
    return cases, strict, common


def overlap(middle, radius, threshold):
    return max(0, min(threshold, middle+radius)-max(-threshold, middle-radius))


def barrier():
    # Nonempty masks with distinct speeds and simultaneous zero rows.
    checked = 0
    for B in (12, 16):
        n = B**3
        R = n//(100*B)
        g = B
        for b in range(B, 2*B):
            g = g//gcd(g, b*B)*(b*B)
        speeds = set()
        for b in range(B, 2*B):
            u = g//(B*b)
            check(g//gcd(g, u) == B*b)
            for r in range(1, R+1):
                if gcd(r, b) == 1:
                    check(u*B*r not in speeds and F(u*B*r, g) == F(r, b))
                    speeds.add(u*B*r)
        check(8*len(speeds) >= B*R)
        for p in range(2*n+1, 3*n):
            if prime(p):
                support = {ell for r in range(1, R+1) for ell in range(1, p)
                           if min(r*ell % p, -r*ell % p)*n*n <= p*(2*B*n+R)}
                check(2*len(support) < p-1)
                checked += 1
                break
    check(checked == 2)
    return checked


def unit_tests():
    count = 0
    for G in (2, 4, 6, 12):
        check(2*(G-1) <= 6*oracle.euler_phi(G))
        for n in (11, 17, 29):
            for q in range(1, n+1):
                M = G*q
                units = [a for a in range(M) if gcd(a, M) == 1]
                for v in range(1, 20*(n-1)+1):
                    if v % M:
                        hits = sum(n*min(a*v % M, -a*v % M) < M for a in units)
                        check(hits <= (2*(G-1) if v % G else 0))
                    if G != 2 or 11*q > 10*n or (v % M == 0 and v < 11*M):
                        continue
                    period = 11*n*M
                    hits = 0
                    for a in units:
                        num = v*(11*n*a+1)
                        hits += min(num % period, -num % period) < 11*M
                    if v % 2:
                        check(hits <= (1 if 11*q <= n else 3))
                    else:
                        allowed = v >= 2*n and gcd(v//2, q) == 1 and 11*q > n
                        check(hits <= (2 if allowed else 0))
                    count += 1
    primes = (11, 13, 17, 19)
    check([d for d in range(2, 20) if core(d) > 1] == list(primes))
    for j in range(1, 10001):
        candidates = [j//p for p in primes if j % p == 0]
        check(sum(F(1, 1+sum(q % p == 0 for p in primes))
                  for q in candidates) <= 1)
    return count


def marks():
    # Tail majorant telescopes over all integers > L.
    L = 1000
    E = F(L, L-1)
    for p in range(11, L+1):
        if prime(p):
            E *= 1 + F(1, p*(p-1))
    check(E < F(207, 200))
    check(E*F(43, 42)*F(21, 20)*F(7, 6)*F(3, 2) < 2)
    check(2*F(35, 16) < F(50, 11))
    check(F(301, 240) == F(43, 42)*F(21, 20)*F(7, 6))
    check(F(301, 240)*(3*E-2) < F(3, 2))
    law = [F(1)]
    for p in (11, 13, 17, 19):
        prob = F(p, p*p-p+1)
        law = [a*(1-prob)+b*prob for a, b in zip(law+[0], [0]+law)]
    check(sum(law) == 1 and sum(F(x, j+1) for j, x in enumerate(law)) >= F(43, 50))


def price(t):
    mass = t
    for p in (3, 5, 7):
        if t % p == 0:
            mass = mass//p*(p-1)
    return F(mass, 2)


def envelope():
    for t in smooth(500):
        check(2*price(t) == oracle.euler_phi(2*t))
    T = 500000
    tail = F(35, 8)
    changes = [defaultdict(F) for _ in range(3)]
    counts = [0, 0, 0]
    for s in smooth(T):
        tail -= F(1, s)
        mass = F(0)
        for u in range(1, 10):
            t = s*u
            if t % 2 == 0 or u == 1:
                mass = max(mass, price(t))
            if u > 1:
                check(mass == max(price(s*i) for i in range(1, u+1) if s*i % 2 == 0))
            lo = F(1, s*(u+1))
            hi = min(F(10, 11*t), F(6 if t == 1 else 3, 11))
            if hi <= lo:
                continue
            group = 1 if u > 1 else (0 if s % 2 else 2)
            changes[group][lo*mass] += F(1, mass)
            changes[group][hi*mass] -= F(1, mass)
            counts[group] += 1
    check(counts == [178, 8559, 892] and tail > 0)
    for events, cap in zip(changes, (142, 192, 169)):
        value = last = slope = peak = F(0)
        for z, diff in sorted(events.items()):
            value += (z-last)*slope
            peak = max(peak, F(value, z))
            last, slope = z, slope+diff
        check(slope == 0 and peak+F(35, 8)*tail <= F(cap, 100), peak)
    return counts


def final_charge():
    charges = []
    a = F(63, 100)
    for e in (0, 1):
        rhs = F(8, 35)*F(207, 200)*(F(142, 100)*F(201, 200)
              + (F(192, 100)+F(169, 100)*(1-a*F(43, 50)))*(F(201, 200)-e))
        charges.append(rhs + a*e + F(3, 200))
    check(max(charges) == F(86905546653, 87500000000) < 1)
    return [str(r) for r in charges]


if __name__ == "__main__":
    print("PASS oracle controls", controls())
    print("PASS lift boxes, strict cuts, shared centers", box_tests())
    print("PASS square root examples", barrier())
    print("PASS shifted tests and collision discounts", unit_tests())
    marks()
    print("PASS marked envelopes", envelope())
    print("PASS affine endpoints", final_charge())
