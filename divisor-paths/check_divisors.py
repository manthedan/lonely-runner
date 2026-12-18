"""Exact parameter and integer divisor checks for the extended path bound."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from random import Random

beta = (
    8
    + F(8528094367435635, 3010511040874706)
    + F(1019577625654783815, 372499488388604182)
) / 5


def identities():
    assert F(271397957871768, 10**14) < beta < F(271397957871769, 10**14)
    cutoff = (2 * beta - 3) / (3 * beta - 5)
    assert F(77275827485, 10**11) < cutoff < F(77275827486, 10**11) < F(773, 1000)
    for b in (F(261, 100), F(27, 10), beta, F(29, 10), F(299, 100)):
        d = (b - 2) / (3 * b - 5) - F(1, 1000000)
        gamma = b - 2
        assert d < (b - 1) / (3 * b - 1)
        assert (b - 1) * (1 - d) > 2 * b * d
        assert (b - 1) > 4 * (3 - b)
        assert (
            (1 - 2 * b * d) * (1 - gamma) + (2 * gamma - 1) * (1 - (1 + b) * d)
            == gamma - (3 * b - 5) * d
            > 0
        )
        assert (2 * gamma - 1) * b + 2 * b * (1 - gamma) == b
    print("Cutoff lies strictly between 0.77275827485 and 0.77275827486")


def anchors():
    rng = Random(973199)
    indices = range(3)
    changed = 0
    for b in (F(261, 100), beta, F(299, 100)):
        d = (b - 2) / (3 * b - 5) - F(1, 1000000)
        count = 0
        while count < 3000:
            D = [F(rng.randrange(41), 40) for _ in indices]
            U = [v if rng.random() < 0.7 else v * F(rng.randrange(21), 20) for v in D]
            C = sum(U)
            if any(D[i] + D[j] > 1 + d * C for i, j in combinations(indices, 2)):
                continue
            f = {}
            for i, j in combinations(indices, 2):
                a = 1 + d * C - D[i] - D[j]
                f[i, j] = min(1 - D[j], a) * F(rng.randrange(11), 10)
                f[j, i] = min(1 - D[i], a - f[i, j]) * F(rng.randrange(11), 10)
            l = D.copy()
            l[rng.randrange(3)] -= F(rng.randrange(81), 40)
            m = max(l)
            l = [v - m for v in l]

            if count < 100:
                D = U = [F(count + 1, 100), F(0), F(0)]
                C = D[0]
                l = [F(0)] * 3
                f = {
                    (i, j): 1 - D[0] + d * C if i == 0 else F(0)
                    for i in indices
                    for j in indices
                    if i != j
                }
            assert all(
                f[i, j] + f[j, i] + D[i] + D[j] <= 1 + d * C
                for i, j in combinations(indices, 2)
            )

            def gap(i, f=f, D=D, l=l, b=b, d=d, C=C):
                cols = [j for j in indices if j != i]
                A = 1 - sum(f[i, j] for j in cols) / 2
                B = sum(D[j] for j in cols) / 2
                R = sum(max(F(0), f[i, j] + l[j] - l[i]) for j in cols) / 2
                return b * (1 - R - d * C) - 2 * A + B

            x = l.index(0)
            if gap(x) <= 0:
                y = max((j for j in indices if j != x), key=lambda j: f[x, j])
                assert gap(y) > 0 or C == 0 and any(gap(i) > 0 for i in indices)
                changed += 1
            assert max(map(gap, indices)) > 0
            count += 1
    assert changed >= 100
    print("Checked", 3 * count, "admissible data sets with", changed, "anchor changes")


def divisors():
    p = 7

    def small(n):
        ans = 1
        for q in (2, 3, 5, 7):
            while n % q == 0:
                n //= q
                ans *= q
        return ans

    cases = 0
    for n in range(1, 2001):
        all_divisors = {
            v for s in range(1, isqrt(n) + 1) if n % s == 0 for v in (s, n // s)
        }
        primes = {
            q
            for q in all_divisors
            if q > p and all(q % i for i in range(2, isqrt(q) + 1))
        }
        for H in (4, 17, 95, 400):
            cap = isqrt(H)
            smooth = {s for s in all_divisors if s <= cap and small(s) == s}
            rough = {1}
            for q in sorted(primes):
                for s in sorted(rough):
                    while s <= H // q and n % (s * q) == 0:
                        s *= q
                        rough.add(s)
            actual = {v for v in all_divisors if v <= H and small(v) <= cap}
            assert actual == {
                u * v for u in smooth for v in rough if u * v <= H and gcd(u, v) == 1
            }
            cases += 1
    print("Compared", cases, "restricted divisor counts")


if __name__ == "__main__":
    identities()
    anchors()
    divisors()
