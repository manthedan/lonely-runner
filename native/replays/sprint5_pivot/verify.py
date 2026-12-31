"""Exact finite controls for the Sprint 5 pivot proof.

Controls and the progression oracle adapt a script from the review of an earlier version.
The expected answers never call the finder. Only comparisons use its implementation.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import chain, combinations
from math import gcd
from pathlib import Path
import sys

import finder

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

C = 1 << 22


def need(condition, *context):
    if not condition:
        raise ValueError(context)


def numerators(q):
    return (b for b in range(q) if gcd(b, q) == 1)


def distance(v, b, q):
    a = v * b % q
    return min(a, q - a)


def profile(n, speeds):
    """Unhit P1, P2, S1, S3 (open hits) and ordinary (closed hits)."""
    counts = [0] * 5
    for q in range(1, 3*n):
        for b in numerators(q):
            gap = n * min(distance(v, b, q) for v in speeds)
            if q <= 2*n and gap >= q:
                counts[int(q > n)] += 1
            if q not in (n, 2*n) and gap > q:
                counts[4] += 1
            if q <= n:
                for j, slot in ((1, 2), (3, 3)):
                    if all(distance(v, b*j*n + 1, q*j*n) >= q*j for v in speeds):
                        counts[slot] += 1
    expected = oracle.exact_K(speeds, n, 3*n - 1)
    expected -= sum(oracle.exact_K_at_M(speeds, n, q) for q in (n, 2*n))
    need(counts[4] == expected, "ordinary count", n)
    return counts


def controls():
    need(oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact()
         and oracle.verify_239_240_exact(), "native profile controls")
    need(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "1347")
    for name, (V, n) in oracle.CANONICAL_SETS.items():
        if profile(n, V)[4]:
            need(oracle.exact_p_N(V, n) > 0, name)
    for n in range(3, 26):
        for g in (1, 2):
            V = list(range(g, g*n + 1, g))
            need(profile(n, V) == [0]*5 and oracle.exact_p_N(V, n) == 0, n, g)
        V = list(range(2, 2*n, 2))
        need(oracle.exact_L(V)[0] == F(1, n) and oracle.exact_p_N(V, n) == 0, n)
        need(min(distance(v, 1, 2*n) for v in V) == 2, "endpoint", n)
    V = [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)]
    scores = profile(22, V)
    need(scores == [0, 0, 0, 0, 4] and oracle.exact_L(V)[0] == F(4, 75), "n=22")
    for m in range(1, 11):
        p = profile(3*m, [*range(1, m), *range(4*m + 1, 6*m + 1)])
        need(p[:3] == [0]*3 and p[3] > 0, "3m", m, p)
    for D in ({70}, {72}, {70, 72}):
        V = (set(range(1, 74)) - D) | {2*y for y in D}
        need(oracle.exact_p_N(V, 74) == 0 and max(V) <= 9*74//4 < 2*max(V), D)
    need(gcd(9, 7) == 1 and 4*9 == 9*16//4, "failed gap can fit")
    print("Native controls", len(oracle.CANONICAL_SETS), "canonical, 1347, F_KILL incl. two-sided, G2, 239/240")
    print("Both grids and exception n=3..25, 3m m=1..10, tight n=74, n=22 P1 P2 S1 S3 ordinary", scores)


def prime_factors(x):
    d = 2
    while d*d <= x:
        if x % d == 0:
            yield d
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        yield x


def lower_count(n, y):
    """Count via all squarefree divisors of 2y, inclusive integer endpoints."""
    lo, hi = n + y, (127*n - 1)//64
    if hi <= lo:
        return 0
    terms = [(1, 1)]
    for p in prime_factors(2*y):
        terms += [(p*d, -a) for d, a in terms]
    return sum(a*(hi//d - lo//d) for d, a in terms)


def arithmetic():
    need(finder.CUTOFF == C > 12*512**2, "pivot comparison")
    need(F(5, 2)*F(17, 12)*3 < 12 and F(2, 5-2) == F(2, 3), "Euler tail")
    need(F(3, 128) - F(2, 512) == F(5, 256) > F(3, 512), "supply")
    least, phi = finder._sieve(4096)
    total = F(0)
    for y in range(1, 4097):
        v = oracle.euler_phi(y)
        factors = list(prime_factors(y))
        need(phi[y] == v and (y == 1 or least[y] == factors[0]), "sieve", y)
        total += F(y*y, v*v)
        need(total < 12*y and y <= v*y.bit_length(), "moment", y)
        if y % 2:
            need(y * 4**len(factors) < 4*v*v, "relative divisor error", y)
        if y <= 256:
            unit = finder._units(y, least)
            for x in range(4*y + 2):
                need(unit[finder._fold(x, 2*y)] == (gcd(x, 2*y) == 1), "unit", x, y)
                if y > 1 and gcd(x, y) == 1:
                    need(finder._inverse(x, y) == pow(x, -1, y), "inverse", x, y)
    print("Exact constants, sieve and moment prefixes through 4096, folded units and inverses through 256")


def predicted_labels(n, b, q):
    """All y<n for which Step 8 predicts a strict time. Solve the congruences."""
    g = gcd(2, q)
    a, h = 2*b//g, q//g
    if h <= n:
        return {h} if 2*h > n and h < n else set()
    inverse = pow(a, -1, h)
    labels = set()
    for k in (1, -1):
        y = k*inverse % h
        if y < n and ((h < 2*n and h > n+y) or
                      (h > 2*n and 2*y > n and h > n+2*y)):
            labels.add(y)
        y = 2*k*inverse % h
        if y < n and y % 2 and h > 2*n+y:
            labels.add(y)
    return labels


def spectrum():
    stats = Counter()
    for n in [*range(3, 81), 92, 122, 152]:
        orders = [set() for _ in range(n)]
        for q in range(1, 3*n):
            counts = Counter()
            for b in numerators(q):
                # A deletion clears iff its label is the sole full-grid hit.
                first = 0
                actual = set()
                for j in range(1, n+1):
                    if n*distance(2*j, b, q) <= q:
                        if first:
                            break
                        first = j
                else:
                    need(first, "full grid missed", n, b, q)
                    if first < n:
                        actual.add(first)
                        counts[first] += 1
                        orders[first].add(q)
                need(predicted_labels(n, b, q) == actual, "spectrum", n, b, q, actual)
                stats["rows"] += 1
            if n <= 20:
                for y in range(1, n):
                    V = [2*j for j in range(1, n+1) if j != y]
                    need(oracle.exact_K_at_M(V, n, q) == counts[y], "native K", n, y, q)
                    stats["native_counts"] += 1
        for y in range(n//2+1, n):
            if y % 2:
                continue
            expected = {2*y} | {q for q in range(1, 3*n, 2) if gcd(y, q) == 1
                                and (n+y < q < 2*n or n+2*y < q < 3*n)}
            need(expected == orders[y], "even deletion", n, y)
            stats["even_deletions"] += 1
        if n % 2:
            need(orders[n-1] == {2*n-2}, "sole denominator", n)
            stats["sharp"] += 1
        elif n >= 6:
            odd = {q for q in orders[n-2] if q % 2}
            need((not any(q < 2*n for q in odd)) == (n % 6 == 2), "mod 6", n)
            need((not odd) == (n % 30 == 2), "mod 30", n)
            stats["mod6"] += int(n % 6 == 2)
            stats["mod30"] += int(n % 30 == 2)
    print("All y<n, all reduced rows 0/1 through q<3n, n=3..80 and 92,122,152", dict(stats))


def candidates(n, y):
    """Reference order via gcd and built-in inverse, no sieve or blocking table."""
    if 16*y <= 15*n:
        for q in range(n+y+1, 2*n):
            if 64*q >= 127*n:
                break
            if q % 2 and gcd(q, y) == 1:
                yield pow(2*y, -1, q), q
    else:
        for z in range(1, y):
            if gcd(z, 2*y) == 1:
                yield pow(z, -1, 2*y), 2*y


def full_row(n, b, q):
    """All hits through H via progressions. Validated against direct rows below."""
    need(n < q < 2*n and 0 < b < q and gcd(b, q) == 1, "invalid row", n, b, q)
    z = pow(b, -1, q)
    return {v for r in (q, z, q-z) for v in range(r, 9*n//4+1, q)}


def small_search():
    # Stress the actual kernel below the cutoff, including possible exhaustion.
    least, _ = finder._sieve(257)
    stats = Counter()
    maxima = [0, 0, 0]
    for n in [*range(3, 65), 95, 96, 97, 127, 128, 129, 192, 257]:
        H = 9*n//4
        grid = set(range(2, 2*n+1, 2))
        outside = sorted(set(range(1, H+1)) - grid)
        for y in range(1, n):
            upper = 16*y > 15*n
            rows = []
            mult = Counter()
            for b, q in candidates(n, y):
                bad = {v for v in range(1, H+1) if n*distance(v, b, q) <= q}
                need(bad == full_row(n, b, q) and bad & grid == {2*y}, "full row", n, y, b, q)
                mult.update(bad - grid)
                rows.append((b, q, bad))
            stats["rows"] += len(rows)
            if upper:
                need(2*len(rows) == oracle.euler_phi(2*y), "unit pair count", n, y)
            else:
                t = y // (y & -y)
                need(len(rows) == lower_count(n, y), "truncated count", n, y)
                need(len(rows) >= F((63*n-64*y)*oracle.euler_phi(t), 128*t)
                     - 2**len(list(prime_factors(t))), "inclusion-exclusion", n, y)
            batches = [()]
            for w in outside:
                category = 1 + w % 2 if upper else 0
                maxima[category] = max(maxima[category], mult[w])
                need(mult[w] <= (3, 0, 1)[category], "blocking", n, y, w)
                if upper:
                    need(mult[w] == int(gcd(w, 2*y) == 1), "upper multiplicity", y, w)
                if n <= 64 or y in (1, 15*n//16, 15*n//16+1, n-1):
                    batches.append((w,))
            if n <= 17:
                batches.extend(combinations(outside, 2))
            if n == 192 and y == 1:
                batches.append(tuple(range(197, 245, 6)))
            if n == 257 and y == 256:
                batches.append(tuple(range(1, 17, 2)))
            for W in batches:
                expected = next(((b, q, y, i) for i, (b, q, bad) in enumerate(rows, 1)
                                 if bad.isdisjoint(W)), None)
                got = finder._search(n, y, W, least)
                need(got == expected, "kernel", n, y, W, got, expected)
                if got is None:
                    stats["exhausted"] += 1
                else:
                    need(got.rank <= 1 + (1 if upper else 3)*len(W), "rank", got)
                if len(W) == 8:
                    need(got.rank == (9 if upper else 25), "long rank", got)
                stats["batches"] += 1
    need(maxima == [3, 0, 1] and stats["exhausted"], maxima, stats)
    print("Below cutoff, direct full-height kernel comparisons", dict(stats), "max L/U-even/U-odd", maxima)


def expected_full(n, D, W, y):
    """Independent full-height check of every preceding candidate and the winner."""
    upper = 16*y > 15*n
    a = F(oracle.euler_phi(y), y)
    r = len(D - {n})
    need(12*n*a*a > r and n*a > 512*r >= 512*len(W), "pivot density", n, y)
    total = oracle.euler_phi(2*y)//2 if upper else lower_count(n, y)
    need(total > (1 if upper else 3)*len(W), "number of candidates", n, y)
    if not upper:
        need(total >= F(5*n, 256)*a, "lower count", n, y)
    for index, (b, q) in enumerate(candidates(n, y), 1):
        need(index <= 1 + (1 if upper else 3)*len(W), "rank", n, D, W)
        need(q <= 2*n-2, "upper endpoint", q)
        hits = full_row(n, b, q)
        need({v for v in hits if v % 2 == 0 and v <= 2*n} == {2*y}, "retained", n, b, q)
        if not hits & W:
            return b, q, y, index
    raise ValueError(("exhausted", n, D, W))


def rank_examples():
    # Compressed independent progression check, including all earlier blocked rows.
    for k in range(1, 17):
        n = C*(k+1)
        D = set(range(1, k+1)) | {n}
        W = {n+5+6*i for i in range(k)}
        need(max(W) <= 9*n//4 and len(W) < len(D), "lower construction", k)
        b, q, y, rank = expected_full(n, D, W, 1)
        need(q == n+6*k+3 and rank == 3*k+1, "lower sharp", k)
        Y = 1 << (n-1).bit_length()
        D = set(range(2, 2*k, 2)) | {Y, Y+1}
        W = set(range(1, 2*k, 2))
        need(Y >= n and len(W) < len(D), "upper construction", k)
        b, q, y, rank = expected_full(Y+1, D, W, Y)
        need(b*(2*k+1) % q == 1 and rank == k+1, "upper sharp", k)
    print("Progression oracle for sharp rank families k=1..16")


def full_cases():
    n = 3*C
    # (n, D, W, expected eligible rank, test the explicit speed stream too)
    samples = [
        (C, {C}, set(), 0, True),
        (C, {1}, set(), 1, True),
        (C, {255255}, set(), 1, False),
        (C, {15*C//16}, set(), 1, False),
        (C, {15*C//16+1}, set(), 1, False),
        (C+1, {C}, set(), 1, False),
        (C+28, {C+26}, set(), 1, False),
        (n, {1, n}, {n+5}, 4, False),
        (n, {1, n}, {2*(n+3)}, 2, False),
        (n, {1, 2, n}, {n+5, n+11}, 7, False),
        (n+1, {6, n, n+1}, {2*n-1, 2*n-5}, 3, False),
        (2*C, {2, 4}, set(), 1, False),
        (2*C, {1, 2*C}, {2*C+5}, 4, True),
        (2*C+1, {2*C, 2*C+1}, {1}, 2, False),
    ]
    print("Full inputs n, D, W, maximizing labels, result (b,q,pivot,rank) or exception")
    ties = 0
    for n, D, W, rank, stream in samples:
        need(C*len(D) <= n and len(W) < len(D) and all(1 <= y <= n for y in D), n, D)
        need(all(1 <= w <= 9*n//4 and (w % 2 or w > 2*n) for w in W), n, W)
        got = finder.find_sparse(n, sorted(D, reverse=True), sorted(W, reverse=True))
        if stream:
            V = (2*j for j in range(1, n+1) if j not in D)
            need(finder.find(n, chain(sorted(W), V)) == got, "speed stream", n, D)
            if W:
                b, q = got.b, got.q
                need(all(n*distance(2*j, b, q) > q for j in range(1, n+1) if j not in D)
                     and all(n*distance(w, b, q) > q for w in W), "direct full sweep", n)
        ratios = {y: F(oracle.euler_phi(y), y) for y in D - {n}}
        if ratios:
            best = sorted(y for y in ratios if ratios[y] == max(ratios.values()))
            ties += int(len(best) > 1)
            winners = [expected_full(n, D, W, y) for y in best]
            need(got == winners[-1] and got.rank == rank, "winner", n, D, W, got, winners)
            if n == C+1:
                need(got.q == 2*n-2, "sharp", n)
            if n == C+28:
                need(n % 30 == 2 and got.q == 2*n-4, "mod 30", n)
            result = tuple(got)
        else:
            need(D == {n} and not W and got is None and rank == 0, "exception", n)
            best, result = [], "EXCEPTION"
        print(n, sorted(D), sorted(W), best, result)
    need(ties == 2, "ties", ties)
    print("Full-size inputs", len(samples), "including streamed inputs", sum(s[-1] for s in samples),
          "ties", ties, "direct mixed sweep n=8388608")


def rejected_inputs():
    h = 9*C//4
    cases = [
        (finder.find_sparse, (C-1, [1])),
        (finder.find_sparse, (C, [])),
        (finder.find_sparse, (C, [1, 2])),
        (finder.find_sparse, (C, [1, 1])),
        (finder.find_sparse, (C, [1], [1])),
        (finder.find_sparse, (2*C, [1, 2], [2])),
        (finder.find_sparse, (2*C, [1, 2], [1, 1])),
        (finder.find_sparse, (C, [0])),
        (finder.find_sparse, (C, [C+1])),
        (finder.find_sparse, (C, [True])),
        (finder.find_sparse, (C, [F(1, 2)])),
        (finder.find, (C, [0])),
        (finder.find, (C, [1, 1])),
        (finder.find, (C, [2, 2])),
        (finder.find, (C, [h+1])),
    ]
    for function, args in cases:
        try:
            function(*args)
        except ValueError:
            continue
        raise ValueError(("invalid input accepted", args))
    print("Invalid inputs rejected", len(cases))


if __name__ == "__main__":
    controls()
    arithmetic()
    spectrum()
    small_search()
    rejected_inputs()
    rank_examples()
    full_cases()
    print("PASS finite checks")
