"""Exact finite checks of the split, inner frequencies and center costs."""

from collections import Counter
from math import gcd, prod


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        while not n % p:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def splits():
    totals = Counter()
    for n in range(2, 8193):
        facts = factor(n)
        assert prod(facts) == n
        for cut in (2, 3, 5, 13):
            rough = prod(p for p in facts if p > cut)
            for j in range(n.bit_length()):
                target = 2**j
                if rough > target:
                    continue
                totals["split"] += 1
                inner = n
                for p in facts:
                    if inner <= target:
                        break
                    assert p <= cut
                    inner //= p
                assert target <= cut * inner and inner <= target
                d = n // inner
                assert n == d * inner and not inner % rough
                totals["rough"] += rough > 1
                totals["mixed"] += rough > 1 and rough < inner and d > 1
    print(
        "Splits, nontrivial rough part, mixed inner band",
        totals["split"],
        totals["rough"],
        totals["mixed"],
    )


def coeffs(V, m):
    return Counter(x * b for x in V for b in range(-m, m + 1) if m < 2 * abs(b))


def frequencies():
    checks = diag = energy = collisions = 0
    X = [23, 27, 29, 30, 33, 35, 37, 39]
    Y = [21, 22, 25, 31, 32, 37]
    Z = [15, 20, 26, 32, 33]
    for E in ([1], [2, 3], [4, 5, 6, 7], [8, 9, 10, 12, 14, 15]):
        for L in range(2, 10):
            P = L * max(E)
            inner = coeffs(X, L)
            expanded = Counter()
            for d in E:
                for t, k in inner.items():
                    expanded[d * t] += k

            # Ordered double dilations, tested against direct products.
            direct = Counter(
                d * b * x
                for d in E
                for b in range(-L, L + 1)
                if L < 2 * abs(b)
                for x in X
            )
            assert expanded == direct
            for t, k in direct.items():
                f = Counter(factor(abs(t)))
                divisor_triples = prod((r + 1) * (r + 2) // 2 for r in f.values())
                assert 1 <= k <= divisor_triples
                energy += k * k
                collisions += k > 1
            left = coeffs(Y, P)
            right = coeffs(Z, P)
            a = sum(
                k * j * right[-s - t]
                for t, k in expanded.items()
                for s, j in left.items()
            )
            allowed = {d * b for d in E for b in range(-L, L + 1) if L < 2 * abs(b)}
            single = Counter(x * r for r in allowed for x in X)
            b = sum(
                k * j * single[-s - t]
                for s, j in left.items()
                for t, k in right.items()
            )
            assert a >= b > 0
            checks += a
            diag += b
    print(
        "All ordered records, one per coefficient, equal frequencies, collisions",
        checks,
        diag,
        energy,
        collisions,
    )


def centers():
    V = [35, 36, 38, 40, 42, 45, 48, 54, 55, 56, 60, 61, 63]
    Y = 64
    Q = Counter(q for v in V for q in range(1, Y + 1) if not v % q)
    tests = shared = neighbors = 0
    for q in Q:
        assert q * Q[q] <= Y
        for d in range(1, 30):
            q0 = q // gcd(q, d)
            assert sum(v * d % q == 0 for v in V) == Q[q0]
            assert q * Q[q0] * Y <= d * Y * q0 * Q[q0]
            tests += 1
            shared += q0 < q and Q[q0] > Q[q]

        # Nonzero differences on the two rational grids.
        for r in Q:
            order = q * r // gcd(q, r)
            C = Counter(((i * r - j * q) % (q * r)) for i in range(q) for j in range(r))
            assert len(C) == order and set(C.values()) == {gcd(q, r)}
            for x in [13, 55, 107, 379]:
                n = sum(k for a, k in C.items() if a and x * min(a, q * r - a) <= q * r)
                assert x * n <= 2 * q * r
                neighbors += 1
    print(
        "Pruning, increased mass, unequal-neighbor comparisons",
        tests,
        shared,
        neighbors,
    )


if __name__ == "__main__":
    splits()
    frequencies()
    centers()
