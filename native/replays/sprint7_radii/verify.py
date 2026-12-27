"""Exact supplementary checks for the radius classification. Run from the pinned root."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, dist_to_int, exact_L, exact_p_N


def need(x, *details):
    if not x:
        raise ValueError(details)


def linear(*terms):
    return tuple(sum(r * row[j] for r, row in terms) for j in range(5))


def geometry():
    # Every row is an affine nonnegative slack in (1, a, z, c, w).
    cap = (4, -6, -1, 0, 0)  # middle begins at or before 2/3
    later = (0, 12, -13, 0, 0)  # target of a starts after cell plus z/12
    start = (-1, 0, 0, 2, 0)
    end = (0, 1, F(5, 6), -2, F(-1, 3))
    next_start = (0, -1, -1, 2, F(5, 3) - F(1, 12))
    balance = linear((12, end), (12, next_start))
    need(balance == (0, 0, -2, 0, 15))
    upper = linear((1, end), (1, start))
    a_bound = linear((3, upper), (F(5, 2), cap))
    a_lower = linear((39, upper), (F(5, 2), later))
    need(a_bound == (7, -12, 0, 0, -1))
    need(a_lower == (-39, 69, 0, 0, -13))
    w_bound = linear((23, a_bound), (4, a_lower))
    need(w_bound == (5, 0, 0, 0, -75))
    z_bound = linear((1, balance), (F(1, 5), w_bound))
    need(z_bound == (1, 0, -2, 0, 0))
    contradiction = linear((12, upper), (1, a_bound), (5, z_bound))
    need(contradiction == (0, 0, 0, 0, -5))
    # With a=1/2 the two containment slacks are (1-z)/6 and (z-1)/2.
    need(F(2, 3) - F(1, 2) == F(1, 6) and F(5, 6) - F(1, 3) == F(1, 2))
    print("Step 3 nonnegative combination of slacks =", contradiction, "in (1,a,z,c,w)")


def tilings(L, s, prune):
    """No symmetry. Consecutive sums determine every length from the initial one."""
    word = [0] * L

    def extend(i):
        x = word[i]
        if x + word[0] == 2 * s * (L - i):
            yield tuple(word)
        for j in range(i + 1 + x // (2 * s), L):
            y = 2 * s * (j - i) - x
            if y + word[0] > 2 * s * (L - j):
                break
            if prune and any(r and y + r > 2 * s * gcd(j - k, L)
                             for k, r in enumerate(word[:i+1])):
                continue
            word[j] = y
            yield from extend(j)
            word[j] = 0

    for z in range(1, L * s + 1):
        word[0] = z
        yield from extend(0)


def unit_tiles(word, s, units):
    L = len(word)
    for u in units:
        indices = [i for i in range(L) if word[i*u % L]] + [L]
        for i, j in zip(indices, indices[1:]):
            if word[i*u % L] + word[j*u % L] != 2 * s * (j - i):
                return False
    return True


def covered(word, s, units, local):
    # x in [0,L], coordinates in units 1/(6s). Include all relevant period copies.
    L = len(word)
    left, right = (2 * word[0], 4 * word[0]) if local else (0, 6 * s * L)
    for u in units:
        intervals = []
        for j in range(-L, 3 * L + 1):
            r = word[j*u % L]
            if r:
                k = 3 * s * j
                intervals.extend(((k - r, k + r), (2*k - 2*r, 2*k + 2*r)))
        end = left
        for a, b in sorted(intervals):
            if a > end:
                break
            end = max(end, b)
            if end >= right:
                break
        if end < right:
            return False
    return True


def finite_words():
    # Short scan without gcd pruning. Longer scan also includes the exceptional period 60.
    for bound, s, prune in ((16, 3, False), (64, 2, True)):
        total = valid = passed = asymmetric = fractional = 0
        for L in range(1, bound + 1):
            units = [u for u in range(1, L+1) if gcd(u, L) == 1]
            accepted = set()
            for word in tilings(L, s, prune):
                total += 1
                if not unit_tiles(word, s, units):
                    need(not prune, L, word)
                    continue
                valid += 1
                asymmetric += any(word[i] != word[-i] for i in range(1, L))
                fractional += any(r % s for r in word)
                if covered(word, s, units, True):
                    need(covered(word, s, units, False), L, word)
                    accepted.add(word)
            expected = set()
            for g in range(1, L + 1):
                if L % g == 0:
                    expected.add(tuple(s*g if i % g == 0 else 0 for i in range(L)))
                if L % (6*g) == 0:
                    w = (1, 1, 0, 3, 0, 1)
                    expected.add(tuple(s*g*w[i//g % 6] if i % g == 0 else 0 for i in range(L)))
            need(accepted == expected, L, accepted ^ expected)
            passed += len(accepted)
        need(asymmetric and fractional and valid > passed)
        print("Periods 1..", bound, "denominator", s, "G pruning", prune,
              "scanned", total, "all steps", valid, "asymmetric", asymmetric,
              "nonintegral", fractional, "local = full = list", passed)


def arithmetic():
    checks = 0
    for L in range(1, 151):
        units = [j for j in range(1, L+1) if gcd(j, L) == 1]
        for g in range(1, L+1):
            if L % g:
                continue
            for i in range(1, L+1):
                h = gcd(i, g)
                closest = min(gcd(i-g*u, L) for u in units)
                need((2*h) % closest == 0, L, g, i)
                if (i & -i) != (g & -g):
                    need(h % closest == 0, L, g, i)
                if 2*closest > g:
                    need(g//h in (1, 3), L, g, i)
                checks += 1
    for residue in (1, 2):
        offsets = {0} | {j for j in range(-4, 5) if j % 3 == residue}
        need(len(offsets) == 4)
        for p in (5, 7, 11, 13):
            for fixed_center in range(p):
                need(len({(fixed_center+j) % p for j in offsets}) < p)
    masks = []
    for bits in range(1 << 12):
        h = tuple((bits >> j) & 1 for j in range(12))
        if any(h[j] and (j % 2 == 0 or gcd(j, 12) == 1) for j in range(12)):
            continue
        if all(h[i-1] + h[(i+1) % 12] == h[i-5] + h[(i+5) % 12] <= 1-h[i]
               for i in range(12)):
            masks.append(tuple(i for i, flag in enumerate(h) if flag))
    need(masks == [(), (3, 9)], masks)
    print("CRT unit choices", checks, "four-offset obstruction checked, high masks", masks)


def transfer():
    for cap in (3, 4, 48, 137):
        N = 2 * (cap + 5) + 1
        primes = [p for p in range(2, N+1) if all(p % j for j in range(2, p))]
        L = lcm(*range(1, N+1))
        for p in primes:
            L *= p
        need(all(L % (p*d) == 0 for p in primes for d in range(1, N)))
        need(1 + F(N*N-1, N) > N-1)
    # CRT conditioning test on two primes. Exact off-translate products and bounds.
    N = 17
    p, q = 19, 23
    M = p*q
    count = 0
    for shift in (0, 1, 17, 38):
        for X, Y in ((range(0, M, p), range(0, M, q)), (range(0, M, 2), range(50, M)),
                     (range(0, M, p), range(0, M, p)), (range(0, M, 3), range(0, M, 4))):
            n = sum(gcd(y-x-shift, M) == 1 for x in X for y in Y)
            joint = F(n, M*(p-1)*(q-1))
            a, b = F(len(X), M), F(len(Y), M)
            need(N*N*(joint-a*b)**2 <= a*(1-a)*b*(1-b), n, shift)
            count += 1
    print("Four conductor checks and", count, "conditional product tests")


def W(n):
    return [v for v in range(1, 3*n+1) if v % 6 == 3 or (v <= n and v % 6 in (0, 1, 5))]


def cost(V, a, q):
    return min(min(a*v % q, -a*v % q) for v in V)


def controls():
    examples = dict(CANONICAL_SETS)
    examples["1347"] = ([1, 3, 4, 7], 5)
    examples["n22"] = ([1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)], 22)
    need(exact_L([1, 3, 4, 7])[0] == F(1, 5))
    total = misses = 0
    for tag, (V, n) in examples.items():
        for q in range(1, 3*n+1):
            residues = {v % q for v in V}
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                hit = n * cost(V, a, q) <= q
                h = pow(a, -1, q)
                k = q//n
                need(hit == any(j*h % q in residues for j in range(-k, k+1)), tag, a, q)
                if n <= 5:
                    need(hit == any(n*dist_to_int(F(a*v, q)) <= 1 for v in V))
                total += 1
                misses += int(not hit)
    print("Oracle controls", len(examples), "weak tests incl. endpoints", total, "misses", misses)


def examples():
    counts = [0, 0, 0]
    for n in range(4, 28):
        w = W(n)
        need(len(w) == n + (0, 1, 0, 0, -1, 0)[n % 6])
        if n <= 10:
            need(0 < exact_p_N(w, n) == exact_p_N([16*v for v in w], n))
        for q in range(1, 3*n+1):
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                for g in (1, 2, 3, 5, 48):
                    need(n * cost(range(1, n+1), a*g, q) < q, n, g, a, q)
                    counts[0] += 1
                    if gcd(q, 6*g) == 1:
                        need(n * cost(w, a*g, q) < q, n, g, a, q)
                        if 3*n < 2*q < 4*n:
                            need(all(g*v % q for v in w))
                        counts[1] += 1
                for g in (16, 32, 48, 80):
                    need(n * cost(w, a*g, q) < q, n, g, a, q)
                    counts[2] += 1
    print("Strict hits including endpoints: grids, prime-filtered dilations, full dilations", *counts)


def exclusions():
    # Direct witnesses in narrow left bands. Test each reduction separately.
    n = 563
    w = W(n)
    counts = [0] * 6
    for g in range(1, 97):
        d = g & -g
        m = 3 if d >= 4 else 2
        if d == 1 and g % 3:
            # q even divisible by 3, gcd(q,g)=1. Pick a primitive inverse.
            for q in range(3*n-1, 3*n-n//8, -1):
                if q % 6 or gcd(q, g) != 1:
                    continue
                h = next(h for h in range(n+1, q-n) if h % 6 == 1 and gcd(q, h) == 1)
                a = pow(g*h, -1, q)
                need(n * cost(w, g*a, q) > q, g, q, h)
                counts[0] += 1
                break
            else:
                raise ValueError(("no denominator", g))
        elif d <= 8:
            div = 3 if d == 1 else d
            for q in range(m*n-1, m*n-n//8, -1):
                if q % div:
                    continue
                Q = q//div
                if Q % 2 or gcd(Q, 3*(g//d)) != 1:
                    continue
                need(gcd(q, g) == div and n < 3*Q and Q < n and all(v % Q for v in w))
                need(n * cost(w, g, q) > q, g, q)
                counts[{1: 1, 2: 2, 4: 3, 8: 4}[d]] += 1
                break
            else:
                raise ValueError(("no reduction", g))
        h = next(i for i in range(n+1, n+7) if i % 6 == 1)
        q = next(j for j in range(3*h+1, 4*n) if j % 6 == 1 and gcd(j, g*h) == 1)
        need(n * cost(w, g*pow(g*h, -1, q), q) > q, g, h, q)
        counts[5] += 1
    need(counts == [32, 16, 24, 12, 6, 96], counts)
    print("Left exclusions for odd g prime to 3, odd g divisible by 3, d=2,4,8 and right exclusions", *counts)


def edits():
    n = 13
    count = 0
    for v in range(1, 48*n+1):
        for q in range(n+1, 3*n):
            if v % q == 0:
                continue
            keys = [a*v % q for a in range(q) if gcd(a, q) == 1]
            for k in range(1, q//n+1):
                need(keys.count(k) <= k and keys.count(q-k) <= k, v, q, k)
                count += 1
    print("Nonmultiple edited label residue bounds", count)


if __name__ == "__main__":
    geometry()
    finite_words()
    arithmetic()
    transfer()
    controls()
    examples()
    exclusions()
    edits()
    print("PASS sprint7_radii")
