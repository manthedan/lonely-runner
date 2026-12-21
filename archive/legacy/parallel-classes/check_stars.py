"""Finite diagnostics for Stars and Application. Run with assertions enabled."""

from cmath import exp, pi
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, log2


def primes(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def discrepancy():
    """(S5), (S6), including repeated residues in the second distribution."""
    bands = short = tests = collisions = 0
    for p in primes(101)[2:]:
        inv = [0] + [pow(i, -1, p) for i in range(1, p)]

        # Radius squared of the shortest lattice vector. Compare against a
        # complete search with |b| at most 2 isqrt(p)+2.
        def shortest(t, bound, p=p):
            return min(
                [p * p]
                + [
                    b * b + min(t * b % p, (-t * b) % p) ** 2
                    for b in range(1, bound + 1)
                ]
            )

        length = {t: shortest(t, p) for t in range(1, p)}
        for t, dist in length.items():
            assert shortest(t, 2 * isqrt(p) + 2) == dist
        R = [q % p for q in primes(173) if q != p]
        size = len(R)
        freq = Counter(R)
        collisions += size - len(freq)

        def centered(hist, mass, p=p):
            return (p - 1) * sum(v * v for v in hist.values()) - mass**2

        E_R = centered(Counter(r * inv[s] % p for r in R for s in R), size**2)
        assert 0 <= E_R <= (p - 1) * max(freq.values()) * size**3
        ratios, U = Counter(), Counter()
        for D in range(1, p):
            # Extend both indices to D by adding the new row and column.
            for b in range(1, D + 1):
                ratios[D * inv[b] % p] += 1
            for a in range(1, D):
                ratios[a * inv[D] % p] += 1
            for r in R:
                U[D * inv[r] % p] += 1
            assert sum(ratios.values()) == D * D and sum(U.values()) == D * size
            E_A = centered(ratios, D**2)
            V = centered(U, D * size)
            assert V >= 0 and V * V <= E_A * E_R
            assert E_A <= 8 * (p - 1) * D**2 * (1 + int(log2(p)))
            bands += 1
            if D * D < p:
                short += 1
                assert sum(v * v for v in ratios.values()) == sum(
                    v * v
                    for v in Counter(
                        F(a, b) for a in range(1, D + 1) for b in range(1, D + 1)
                    ).values()
                )
            else:
                for t, h in length.items():
                    # D/lambda >= 1/sqrt(2) in this range.
                    assert (p * ratios[t] - D * D) ** 2 * h <= (8 * p * D) ** 2
                    tests += 1
    print("ratios", bands, short, tests, collisions)


def phases():
    """Paired center counts, CRT phases and the Fejer average in (S7)-(S8)."""
    bands = checks = raw = aliased = 0
    ps = [p for p in primes(97) if p >= 43]
    S = {p: sorted({0, 1, p - 2, p // 3, p // 4, p // 5}) for p in ps}
    for p, q in combinations(ps, 2):
        Q, P = pow(q, -1, p), pow(p, -1, q)
        m = p * q

        def phase(h, m=m):
            return exp((2j * pi / m) * (h % m))

        def f(A, c):
            return abs(sum(phase(c * r) for r in A) / len(A)) ** 2

        for k, H in ((2, 3), (3, 4), (5, 6), (7, 5)):
            D = k * H
            assert D < p
            A, B = S[p], S[q]
            N = len(A) * len(B)
            hits = events = 0
            mass = 0.0
            for r in A:
                for s in B:
                    u = (r * q * Q + s * p * P) % m
                    ok = False
                    for b in range(1, H + 1):
                        w = (u * b) % m
                        assert w % p == b * r % p and w % q == b * s % q
                        # Reversing b conjugates the phase.
                        value = abs(sum(phase(n * w) for n in range(1, k + 1)) / k) ** 2
                        assert (
                            abs(
                                value
                                - abs(sum(phase(-n * w) for n in range(1, k + 1)) / k)
                                ** 2
                            )
                            < 1e-10
                        )
                        mass += value
                        if 4 * k * min(w, m - w) <= m:
                            assert 2 * value >= 1 - 1e-10
                            hits += 1
                            ok = True
                        checks += 1
                    events += int(ok)
            multiplicity = Counter(n * b for n in range(1, k) for b in range(1, H + 1))
            aliased += sum(v - 1 for v in multiplicity.values())
            raw += events
            assert events <= hits <= 2 * mass + 1e-9
            # AM-GM, then replace multiplicities by the maximum.
            h = [0] + [f(A, j * Q * q) + f(B, j * P * p) for j in range(1, D + 1)]
            upper = H / k + sum(t * h[j] / k for j, t in multiplicity.items())
            assert (
                mass / N
                <= upper + 1e-9
                <= H / k + max(multiplicity.values()) * sum(h) / k + 1e-8
            )
            bands += 1
    print("phases", bands, checks, raw, aliased)


def strips():
    """Exact lengths for the distinct prime covariance in Stars section 2."""
    n = positive = negative = 0
    for p, q in combinations(primes(89), 2):
        for w, h in ((1, 4), (1, 12), (2, 11), (3, 23), (4, 13)):
            # Scale the circle by pqh. Intersect the p windows with the q
            # windows, splitting those that wrap across zero.
            M = p * q * h

            def endpoints(a, b, h=h, w=w, M=M):
                for i in range(a + 1):
                    yield max(0, b * (i * h - w)), min(M, b * (i * h + w))

            size = sum(
                max(0, min(y, v) - max(x, u))
                for x, y in endpoints(p, q)
                for u, v in endpoints(q, p)
            )
            cov = F(size, M) - F(2 * w, h) ** 2
            assert 3 * p * q * abs(cov) <= 1
            positive += cov > 0
            negative += cov < 0
            n += 1
    print("strips", n, positive, negative)


def interpolation(lo, hi, n=4):
    if lo > hi:
        return ()
    return tuple(sorted({lo + i * (hi - lo) / n for i in range(n + 1)}))


def margins():
    """Rational comparison tests up to the limiting boundary omega=2/3."""
    graph = stars = st = groups = 0
    for b0 in interpolation(F(13, 40), F(1, 3), 12):
        alpha = 1 / (3 - b0)
        assert alpha <= F(3, 8) and 2 - 3 * alpha - F(3, 4) > 0
        for b in interpolation(F(1, 4), b0, 8):
            k = 2 + (3 - b) * alpha
            assert k < F(3032, 1000)
            for c in (1, 3, 5, 7):
                assert k + c * b <= 3 + c * b0
            t = 2 * b - F(1, 2)
            rho = 1 - b
            assert 2 * t + F(2, 3) <= 1 and 3 * t < 1
            assert rho >= 2 * (7 * b0 - 2)
            assert 4 - 3 * b - k >= 0 and 2 - 4 * b > 0
            psi = (1 + 2 * b) / 3
            assert psi <= F(5, 9) and 5 - 3 * b - k - psi > max(0, 3 + b - k)
            assert 7 * b0 - 2 + 2 * psi <= F(13, 9) and 2 - b - psi > 1
            graph += 1
    for w in interpolation(F(1, 2), F(2, 3), 8):
        for J in interpolation(F(1), 2 * w):
            for r in interpolation(F(0), w - J / 2):
                O = w - 2 * r
                for e in interpolation(max(F(0), J / 2 - O), r):
                    for a in interpolation(J / 2 - e, O):
                        z = O - a
                        assert 0 <= z < a / 2 and J > a + e
                        M = J + 2 * a - 3 * O - F(5, 2) * e
                        assert (
                            M >= 0
                            and J + 1 - 3 * O - 3 * e >= 0
                            and 2 * J - 3 * O - F(9, 2) * e >= 0
                        )
                        stars += 1
                        for s in interpolation(O / 2, O):
                            for sig in interpolation(max(F(0), J - s), a + e):
                                assert min(1 - O, s + sig - O) >= e
                                assert J + sig - 2 * O >= 4 * e
                                groups += 1
                                if 2 * s <= a + 2 * e + 2 * O - J:
                                    assert s < O and sig + s - J < M
                                    assert J + 2 * sig - O <= 2 * a + 4 * e + 2 * (
                                        J - O
                                    )
                                    assert (
                                        J + 3 * sig + 3 * s - 4 * O
                                        <= 2 * a + 4 * e + 2 * (J - O)
                                    )
                                    st += 1
    assert st > 0 and groups > st
    print("margins", graph, stars, groups, st)


if __name__ == "__main__":
    discrepancy()
    phases()
    strips()
    margins()
