"""Exact finite controls for the translated cylinder blueprint."""
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import dist_to_int


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def tiny_families():
    Q = 12
    sample = ((2, 0), (4, 0), (4, 1), (3, 0), (3, 1), (6, 0), (6, 1), (12, 0), (12, 7))

    @lru_cache(None)
    def optimum(rows, split):
        if not rows:
            return 0
        b, a = min(rows)
        candidates = []
        for h in range(2, b + 1):
            if b % h or (split and gcd(h, Q // h) != 1):
                continue
            left = frozenset((c, t) for c, t in rows if c % h or (a - t) % h)
            candidates.append(Q // h + optimum(left, split))
        return min(candidates)

    def labels(b, a):
        return frozenset((p, a % p) for p in (4, 3) if b % p == 0)

    marks = []
    for x, y in product(range(16), range(8)):
        selected = {(p, j) for p, bits in ((4, x), (3, y)) for j in range(p) if bits >> j & 1}
        weight = 3 ** (4 - x.bit_count()) * 2 ** (3 - y.bit_count())
        marks.append((selected, weight))
    denom = 4 ** 4 * 3 ** 3
    check(sum(w for _, w in marks) == denom, "mark law")
    slack_count = strict_gap = 0
    for mask in range(1 << len(sample)):
        rows = frozenset(row for i, row in enumerate(sample) if mask >> i & 1)
        atoms = set()
        for b, a in rows:
            B = prod(p for p in (4, 3) if gcd(b, p) > 1)
            atoms.update((B, t) for t in range(a, B, b))
        A = optimum(frozenset(atoms), True)
        K = optimum(rows, False)
        check(A <= K <= 3 * A, "chain comparison")
        strict_gap += int(A < K)
        count = sum(all(k % b != a for b, a in rows) for k in range(Q))
        events = sorted(labels(b, a) for b, a in sorted(atoms))
        check(count == sum(all(k % b != a for b, a in atoms) for k in range(Q)), "refinement")
        safe = sum(w for m, w in marks if not any(e <= m for e in events))
        check(F(count, Q) <= F(safe, denom), "independent replacement")
        union = set().union(*events)
        if all(sum(t == p for t, j in union) < p for p in (4, 3)):
            slack_count += 1
            check(F(count, Q) ** 9 * 4 ** A >= 1, "slack lower bound")
        capacity = {}
        weights = []
        for e in events:
            projections = [frozenset(s) for j in range(1, len(e) + 1) for s in combinations(sorted(e), j)]
            for s in projections:
                capacity.setdefault(s, Q // prod(p for p, _ in s))
            w = min(capacity[s] for s in projections)
            for s in projections:
                capacity[s] -= w
            weights.append(w)
        mu = sum(weights)
        pair = sum(weights[i] * weights[j] * prod(p for p, _ in e & f)
                   for i, e in enumerate(events) for j, f in enumerate(events[:i]) if e & f)
        check(A <= 3 * mu and 2 * pair <= 3 * Q * mu, "packing and shared labels")
        check(safe * (18 * Q + A) <= denom * 18 * Q, "rational consequence of upper bound")
    print("Q=12 families", 1 << len(sample), "slack", slack_count, "strict split gain", strict_gap)


def low(j):
    return j & -j


def walk(d):
    n = 1 << d
    alive = [0] + [1] * (n - 1)
    for j in range(1, n):
        alive = [alive[a] + alive[a ^ low(j)] for a in range(n)]
        alive[0] = 0
    return 1 - F(sum(alive), n * (1 << (n - 1)))


def walk_controls():
    prev = F(1)
    for d in range(10):
        n = 1 << d
        for i in range(1, n):
            span = 0
            for j in range(i, n):
                span |= low(j)
                check(1 << span.bit_count() >= j - i + 2, "gap rank")
        u = walk(d)
        check(F(1, 1 + 2*d) <= u <= F(4, d + 4), "walk bounds")
        if d:
            check(u <= prev - F(1, 4) * prev ** 2, "midpoint")
        prev = u
        if d <= 3:
            hits = 0
            for word in product(range(2), repeat=2 * (n - 1)):
                for i in range(n):
                    state = 0
                    for j in range(1, n):
                        if word[j-1 if j <= i else n+j-2]:
                            state ^= low(j)
                    if state == 0:
                        hits += 1
                        break
            check(F(hits, 1 << (2 * (n - 1))) == u, "direct bit sweep")
        if d <= 6:
            print("fair walk", d, "hit", u)
    print("all contiguous gaps and midpoint inequalities through d=9")


def block(p, q, d):
    n = 1 << d
    Q = (p*q) ** (n+1)
    theta = F(isqrt(p) * isqrt(q), p*q)
    rows = []
    load = Counter()
    covered = set()
    for i in range(n):
        b = p ** (i+2) * q ** (n+1-i)
        divisors = [p**u * q**v for u in range(i+3) for v in range(n+2-i) if u+v]
        before = len(rows)
        for a in range(b):
            if a % p >= isqrt(p) or a % q >= isqrt(q):
                continue
            state = 0
            for j in range(1, n):
                prime, layer = (p, j+1) if j <= i else (q, n+1-j)
                digit = (a // prime**layer) % prime
                if digit == prime-1:
                    break
                if digit & 1:
                    state ^= low(j)
            else:
                if state == 0:
                    rows.append((b, a))
                    check(gcd(2*a+1, b) == 1, "unit at center")
                    covered.update(range(a, Q, b))
                    for h in divisors:
                        load[h, a % h] += Q // b
        expected = theta * b * F(p-1, p)**i * F(q-1, q)**(n-1-i) * F(1, n)
        check(len(rows)-before == expected, "shape count")
    check(all(h * value <= Q for (h, _), value in load.items()), "all cylinder capacities")
    K = F(sum(Q // b for b, _ in rows), Q)
    hit = F(len(covered), Q)
    check(theta * F(p-1, p)**(n-1) * F(q-1, q)**(n-1) * walk(d) <= hit <= theta*walk(d), "tags")
    check(hit < K <= theta, "splitting gap")
    if p >= 4*n:
        check(K * 2 >= theta, "block cost")
    print("block", p, q, d, "Q", Q, "rows", len(rows), "priced cylinders", len(load), "K", K, "hit=split", hit)
    return rows


def race(rows):
    Q = lcm(*(b for b, _ in rows))
    N = 10 * Q
    m = len(rows)
    W = (set(range(1, N-m)) - {2}) | {N-1}
    added = []
    for b, a in rows:
        g = gcd(2*a+1, b)
        c = next(j for j in range(1, b) if gcd(j, b) == 1 and ((2*a+1)*j + g) % b == 0)
        num = 3*N*g + 2*c
        check(gcd(num, b) == 1 and num > 3*N, "numerator")
        added.append((Q // b) * num)
    V = {Q*w for w in W} | set(added)
    check(len(V) == N-1 and gcd(*V) == 1, "runner count and primitivity")
    counts = []
    for sign in (1, -1):
        x = F(1, 2) + F(sign, 3*N)
        check(all(N * dist_to_int(w*x) > 1 for w in W), "base speeds")
        alive = 0
        for k in range(Q):
            num = k*x.denominator + x.numerator
            den = Q*x.denominator
            safe = True
            for (b, a), speed in zip(rows, added, strict=True):
                rem = (num * speed) % den
                fail = N * min(rem, den-rem) <= den
                check(fail == ((k if sign == 1 else -1-k) % b == a), "actual forbidden lift")
                safe &= not fail
            alive += safe
        counts.append(alive)
    check(counts[0] == counts[1], "reflection")
    print("race N", N, "moving", len(V), "Q", Q, "survive +/-", *counts)


def fresh_prime_control():
    b = 101 * 103
    groups = [[], []]
    totals = [0, 0]
    for ell in range(3, 50000, 2):
        if b % ell == 0 or any(ell % j == 0 for j in range(3, isqrt(ell)+1, 2)):
            continue
        s = int(totals[1] < totals[0])
        units = 10**6 // ell
        groups[s].append((ell, units))
        totals[s] += units
        if min(totals) >= 10**6:
            break
    check(min(totals) >= 10**6, "fresh prime mass")
    load = Counter()
    seen = set()
    for s, group in enumerate(groups):
        for ell, units in group:
            a = ell * ((s * pow(ell, -1, b)) % b)
            check(a % ell == 0 and a % b == s and b*ell not in seen, "fresh modulus")
            seen.add(b*ell)
            w = F(units, b * totals[s])
            for h in (101, 103, b, ell, 101*ell, 103*ell, b*ell):
                load[h, a % h] += w
    check(all(h*w <= 1 for (h, _), w in load.items()), "fresh packing")
    check(load[b, 0] + load[b, 1] == F(2, b), "exact fresh cost")
    # Same two batches for the full parity gate. Count survivor fractions as products.
    probs = [F(prod(ell-1 for ell, _ in group), prod(ell for ell, _ in group)) for group in groups]
    check(all(0 < u < F(1, 2) for u in probs), "parity gate")
    print("fresh rank-three distinct rows", len(seen), "K", F(2, b), "parity gate K=1 and 0<P<1/2")


if __name__ == "__main__":
    tiny_families()
    walk_controls()
    race(block(3, 5, 1))
    block(3, 5, 2)
    block(11, 13, 1)
    race([(b, a) for b in (3, 5, 15) for a in range(b)])
    fresh_prime_control()
