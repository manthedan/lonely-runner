"""Exact finite checks. Run from repo root at fd415a45 with python3 -OB."""
from fractions import Fraction as F
from math import gcd, prod, isqrt
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O


def check(ok, *args):
    if not ok:
        raise ValueError(args)


def contraction():
    primes = [p for p in range(3, 402, 2) if all(p % d for d in range(3, isqrt(p) + 1, 2))]
    ex = prod(1 + F(1, p * (p - 1)) for p in primes)
    check(ex * F(401, 400) < F(13, 10))
    law = []
    for bits in product(range(2), repeat=3):
        r = F(1)
        a = F(1)
        for p, included in zip((3, 5, 7), bits):
            if included:
                r *= F(p, p - 1)
                a *= F(1, p)
            else:
                a *= F(p - 1, p)
        law.append((r, a))
    check(sum(a for r, a in law) == 1)
    K = F(312, 301)
    check(sum(a * r for r, a in law) * K == F(13, 10))
    # Direct intersections of the uncapped two lines and the horizontal cap.
    s = F(3, 2) * (K - 1)
    first = F(2, 3) + s
    second = F(3, 2) + s
    limit = F(7, 24)
    check(first * F(1, 4) == second * F(1, 4) - F(5, 24) < limit)
    check(F(1, 4) < F(1, 3) / K < F(1, 3))
    check(second * F(1, 3) / K - F(5, 24) == limit)
    def term(t):
        # Count the two disjoint intervals where min(x,2-2x)<=2t.
        low = F(1, 3) * min(2*t, F(1, 2))
        middle = max(0, min(F(2, 3), 2*t) - F(1, 2))
        right = max(0, F(3, 4) - max(F(2, 3), 1-t))
        y = min(limit, low + F(1, 2) * (middle + right) + s*t)
        check(y == min(limit, max(t*first, t*second - F(5, 24))))
        return y
    tests = [F(t, r) for r, a in law for t in (F(1, 4), F(1, 3) / K)]
    check(term(F(0)) == 0)
    best = max((F(sum(a * term(w*r) for r, a in law), w), w) for w in tests)
    check(best == (F(62149, 63210), F(301, 1404)))
    print("contraction", len(law), "prime patterns", len(tests), "tests", len(set(tests)),
          "distinct, maximum", best[0], "at", best[1])
    for m in range(1, 15):
        got = max(sum(bits) for bits in product((0, 1), repeat=m)
                  if not any(x and y for x, y in zip(bits, bits[1:])))
        check(got == len(range(1, m+1, 2)))
    print("alternating chain count checked for lengths 1 through 14")


def hits(n, q, a, third=False, strict=False):
    check(0 <= a < q and gcd(a, q) == 1)
    if third:
        check(q <= n and strict)
        a, q = 3*n*a + 1, 3*n*q
    out = set()
    for v in range(1, 9*n//4+1):
        d = min((v*a) % q, (-v*a) % q)
        if n*d < q or (n*d == q and not strict):
            out.add(v)
    if n <= 9:
        check(out == {v for v in range(1, 9*n//4+1)
                      if n*O.dist_to_int(F(v*a, q)) < 1
                      or (not strict and n*O.dist_to_int(F(v*a, q)) == 1)})
    return out


def trial_rows():
    counts = [0]*8
    for n in range(3, 76):
        H = 9*n//4
        for x in range(1, n//4+1):
            for a in range(x):
                if gcd(a, x) == 1:
                    check(hits(n, x, a, True, True) == {x, 2*x})
                    counts[0] += 1
            for q in range(H+2*x+1, 3*n):
                if gcd(x, q) == 1:
                    check(hits(n, q, pow(x, -1, q)) == {x, 2*x})
                    counts[1] += 1
        for x in range(3*n//4+1, n):
            for a in range(x):
                if gcd(a, x) == 1:
                    check(hits(n, x, a) == hits(n, x, a, False, True) == {x, 2*x})
                    counts[2] += 1
        short = set()
        for x in range(1, n):
            seen = set()
            for q in range(max(n+x, 2*n-x)+1, 2*n):
                if gcd(x, q) != 1:
                    continue
                a = pow(x, -1, q)
                r = hits(n, q, a)
                check(r == hits(n, q, a, False, True))
                check(r == {v for v in (x, q, q-x, q+x) if v <= H})
                check(not (seen & r) and (q, a) not in short)
                if x % 2 == 0:
                    check(all(v > n and v % 2 for v in r-{x}))
                short.add((q, a))
                seen.update(r-{x})
                counts[3] += 1
        third, ordinary, by_sum = set(), set(), {}
        for x in range(n//2+1, (3*n+3)//4):
            seen = set()
            for h in range(max(n, 3*n-3*x)+1, 3*n-2*x):
                if gcd(h, x) > 1:
                    continue
                q = h + 2*x
                a, b = pow(x, -1, q), pow(-h, -1, x)
                check(H < q < 3*n and (x, b) not in third and (q, a) not in ordinary)
                third.add((x, b))
                ordinary.add((q, a))
                r = hits(n, q, a)
                check(r == hits(n, x, b, True, True) == {v for v in (x, 2*x, h, h+x) if v <= H})
                by_sum[q, x] = r
                if x % 2 == 0:
                    check(not (seen & (r-{x, 2*x})))
                    check(all(v > n and v % 2 for v in r-{x, 2*x}))
                    seen.update(r-{x, 2*x})
                if x % 2 and q-x > H:
                    check(r == {x, 2*x, h} and h % 4 == (q-2) % 4)
                    counts[5] += 1
                counts[4] += 1
        for k in range(1, 3*n//2+1, 2):
            if not 23*n < 16*k < 24*n:
                continue
            charged = set()
            for x in range(1, n, 2):
                if not (x > 2*n-k and 4*x < 8*k-9*n and gcd(x, k) == 1):
                    continue
                y = k-x
                check(3*n < 4*y < 4*n and y % 2 == 0)
                check(by_sum[2*k, x] == {x, 2*x, 2*y})
                a = pow(x, -1, k)
                check(hits(n, k, a) == hits(n, k, a, False, True) == {x, y, k, k+x})
                check(2*y <= 2*n < k+x <= H and not (charged & {2*y, k+x}))
                charged.update({2*y, k+x})
                counts[6] += 1
                for present_y, present_k, double, tail in product([False, True], repeat=4):
                    if double and (present_y or present_k or tail):
                        reserved = not present_y
                        collision = not present_y and present_k and not tail
                        check(not reserved or tail or collision)
                        counts[7] += 1
    print("rows n=3..75 low S3, low ordinary, pure, terminal, T, clipped, paired, payments", *counts)


def controls():
    check(O.verify_f_kill_mass() and O.verify_g2_barrier_exact())
    O.verify_239_240_exact()
    check(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    check(O.unit_charges() == (97, 25, 7376, 83))
    check(O.unit_geometry() == (2680, 2493, 5173, 258, 2461))
    print("oracle barriers, 1347, near-unit pressures and saturation data passed")
    examples = dict(O.CANONICAL_SETS)
    examples["n22"] = ([1,4,5,6,7,16,25,29,*range(34,48)],22)
    for m in (1,2,3,4,6):
        examples["3m-" + str(m)] = ([*range(1,m),*range(4*m+1,6*m+1)],3*m)
    for i, d in enumerate([set(),{70},{72},{70,72}]):
        examples["tight-" + str(i)] = (sorted((set(range(1,74))-d) | {2*x for x in d}),74)
    print("control n size fits A_o A_e U_o U_e D O indexed ordinary p")
    for name,(v,n) in examples.items():
        actual = set(v)
        a = set(range(1,n//2+1))-actual
        u = {x for x in range(n//2+1,n+1) if x not in actual and 2*x not in actual}
        d = {x for x in range(3*n//4+1,n+1) if x % 2 == 0 and x not in actual}
        o = {x for x in actual if x > n and x % 2}
        p = O.exact_p_N(v,n)
        indexed = 0
        for j in (0,1,3):
            for q in range(1, (n if j else 2*n)+1):
                for b in range(q):
                    if gcd(b,q) > 1:
                        continue
                    s,t = (b*j*n+1, q*j*n) if j else (b,q)
                    indexed += int(all(n*min(s*x%t,-s*x%t) >= t for x in actual))
        ordinary = O.exact_K(v,n,3*n-1)-sum(O.exact_K_at_M(v,n,q) for q in (n,2*n))
        if name in ("EX_CONSEC_12","EX_DOUBLES_12"):
            check(indexed == ordinary == p == 0)
        if name.startswith("tight"):
            check(ordinary == p == 0)
        if name == "n22":
            check(indexed == 0 and len(u) > 0)
        pop = [sum(x % 2 == r for x in subset) for subset in (a,u) for r in (1,0)]
        print(name,n,len(v),int(max(v)<=9*n//4),*pop,len(d),len(o),indexed,ordinary,p)


if __name__ == "__main__":
    controls()
    trial_rows()
    contraction()
