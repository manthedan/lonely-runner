"""Finite exact checks of the two-factor split and mixed projection."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm, prod


def factors(n):
    original = n
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    assert prod(out) == original
    return out


def splits():
    cases = Counter()
    chains = 0
    for n in range(2, 20001):
        f = factors(n)
        if f[-1] ** 2 > n:
            d = n // f[-1]
            cases["largest"] += 1
        elif f[-1] ** 3 >= n:
            d = f[-1]
            cases["middle"] += 1
        else:
            d = 1
            for p in f:
                d *= p
                if d**3 >= n:
                    break
            d = min(d, n // d)
            cases["product"] += 1
        assert d * d <= n and n % d == 0
        assert n // d == f[-1] or (n // d) ** 3 <= n**2
        for j in range(n.bit_length()):
            target = 2**j
            d = 1
            for p in f:
                if d * p > target:
                    break
                d *= p
            assert n % d == 0 and d <= target <= d * f[-1]
            chains += 1
    print(
        "Largest prime, middle prime, product, divisor chains",
        cases["largest"],
        cases["middle"],
        cases["product"],
        chains,
    )


def hits(V, u, r, ratio):
    # Angle u/r, radius 1/ratio.
    out = {}
    for v in V:
        first = -((-u * v * ratio + r) // (r * ratio))
        last = (u * v * ratio + r) // (r * ratio)
        for n in range(first, last + 1):
            assert abs(u * v - r * n) * ratio <= r
            out[v, n] = Fraction(n, v)
        assert abs(u * v - r * (first - 1)) * ratio > r
        assert abs(u * v - r * (last + 1)) * ratio > r
    return out


def remaining(H):
    c = Counter(H.values())
    to_delete = max(c, key=c.get) if c else None
    return {k for k, v in H.items() if v != to_delete}


def projection():
    V = [4, 6, 7, 14, 19, 21, 25]
    W = [3, 5, 10, 12, 16, 18, 23, 27]
    r = 67
    counts = Counter()
    for D in range(2, 9):
        ds = range(D, 2 * D)
        jac = lcm(*ds)
        for ratio in [1, 2, 3]:
            for u in range(r):
                P = 2 * ratio * D
                projected = hits(V, u, r, ratio)
                projected3 = hits(W, u, r, ratio)
                eligible = remaining(projected3)
                aliases = defaultdict(list)
                lhs = 0
                for d in ds:
                    for b in range(d):
                        pre = u + b * r
                        H = hits(V, pre, d * r, P)
                        H3 = hits(W, pre, d * r, P)
                        J = remaining(H3)
                        if (
                            not H
                            or not J
                            or not set(H.values()).isdisjoint(H3.values())
                        ):
                            continue
                        counts["pre"] += 1
                        projected2 = {(v, d * n - b * v) for v, n in H}
                        K = {(v, d * n - b * v) for v, n in H3}
                        assert projected2 <= projected.keys() and K <= projected3.keys()

                        # Deleting the largest projected center may
                        # change the remaining set of labels.
                        retained = K & eligible
                        assert len(retained) >= len(J)
                        old = {(w, d * l - b * w) for w, l in J}
                        counts["changes"] += retained != old
                        for left in projected2:
                            for right in retained:
                                aliases[left, right].append((d, b))
                        lhs += jac // d * len(H) * len(J)
                bound = 0
                for ((v, n), (w, l)), choices in aliases.items():
                    counts["pairs"] += 1
                    counts["aliases"] += len(choices)
                    J = abs(v * l - w * n)
                    assert J > 0
                    assert len(choices) == len(set(choices))
                    for d, b in choices:
                        assert J % d == 0 and (n + b * v) % d == (l + b * w) % d == 0
                    choices_by_d = Counter(d for d, b in choices)
                    for d, size in choices_by_d.items():
                        assert size <= gcd(d, v, w)
                        counts["nonunit"] += size > 1
                    counts["several"] += len(choices_by_d) > 1
                    bound = max(bound, sum(gcd(d, v, w) for d in ds if J % d == 0))
                assert D * lhs <= jac * bound * len(projected) * len(eligible)
                counts["integrals"] += 1
    assert all(counts.values())
    print(
        "Preimages, changed center selections, projected pairs, preimage pairs",
        counts["pre"],
        counts["changes"],
        counts["pairs"],
        counts["aliases"],
    )
    print(
        "Several branches, several divisors, change of variables",
        counts["nonunit"],
        counts["several"],
        counts["integrals"],
    )


if __name__ == "__main__":
    splits()
    projection()
