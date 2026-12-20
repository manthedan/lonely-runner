"""Finite diagnostics for the shared point and the residue classes."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def line(x, p):
    return p, x[1] * pow(x[0], -1, p) % p if x[0] % p else p


def step(x, h, i):
    return x[0] + i * h[0], x[1] + i * h[1]


def neighbors():
    n = 12
    primes = 19, 23, 29, 31, 37, 41, 43
    assert min(primes) ** 2 > 2 * n * n
    shell = {
        (u, v)
        for u, v in product(range(1, n + 1), range(-n, n + 1))
        if max(abs(u), abs(v)) >= n // 2 and gcd(u, v) == 1
    }
    lattices = defaultdict(set)
    for x, p in product(shell, primes):
        lattices[line(x, p)].add(x)
    assert all(
        len(lattices[L] & lattices[M]) <= 1
        for L, M in product(lattices, repeat=2)
        if M != L
    )
    counts = Counter()
    for T, A in lattices.items():
        if len(A) < 3:
            continue
        c = {
            x: {
                z: line(x, p)
                for p in primes
                if p != T[0]
                for z in lattices[line(x, p)]
                if z != x
            }
            for x in A
        }
        assert all(not (values.keys() & A) for values in c.values())
        for B in (1, 2, 3):
            bad = set()
            for Z in range(B, 2 * B + 1):
                cells = defaultdict(list)
                for x in A:
                    cells[x[0] % Z, x[1] % Z].append(x)
                assert (
                    sum(len(E) ** 2 for E in cells.values()) * len(cells) >= len(A) ** 2
                )
                for E in cells.values():
                    overlap = sum(
                        len(c[x].keys() & c[y].keys()) for x, y in product(E, repeat=2)
                    )
                    assert overlap * len(shell) >= sum(len(c[x]) for x in E) ** 2
                    counts["classes"] += 1

                    # Test all starts and steps in the residue class.
                    for x, y in product(E, repeat=2):
                        if x == y:
                            continue
                        h = ((y[0] - x[0]) // Z, (y[1] - x[1]) // Z)
                        assert (
                            step(x, h, Z) == y
                            and (x[0] * h[1] - x[1] * h[0]) % T[0] == 0
                        )
                        witnesses = c[x].keys() & c[y].keys()
                        counts["neighbors"] += len(witnesses)
                        options = [
                            t
                            for t in range(-2 * B, 2 * B + 1)
                            if t not in (0, Z) and step(x, h, t) in A
                        ]
                        if not options:
                            assert (x, h) not in bad
                            bad.add((x, h))
                            continue
                        t = options[0]
                        u = step(x, h, t)
                        counts["negative"] += t < 0
                        for z in witnesses:
                            i, j = c[x][z], c[y][z]
                            assert i[0] != j[0] and lattices[i] & lattices[j] == {z}
                            for p in primes:
                                if p in (T[0], i[0], j[0]):
                                    continue
                                L = line(u, p)
                                assert u in lattices[L]
                                counts["records"] += 1
                                counts["large"] += B > 1
            counts["bad"] += len(bad)
    assert min(counts[k] for k in ("records", "negative", "bad", "large")) > 0
    print("classes", len(shell), len(lattices), counts["classes"], counts["neighbors"])
    print(
        "progressions",
        counts["bad"],
        counts["negative"],
        counts["records"],
        counts["large"],
    )


def exponents():
    a = F(40, 107)
    b = 3 - 1 / a
    assert b == F(13, 40) and a + 1 == F(147, 107)
    assert 2 * a < F(3, 4) and 1 / a > F(26, 10)
    assert 2 + F(11, 4) * a < F(303, 100)
    graph = steps = 0
    for i in range(21):
        beta0 = (i * b + (20 - i) * F(8, 25)) / 20
        omega = 5 * beta0 - 1
        for j in range(21):
            beta = (j * beta0 + (20 - j) * F(1, 4)) / 20
            k = 2 + (3 - beta) / (3 - beta0)
            tmax = 2 * beta - F(1, 2)
            threshold = F(67, 100)
            assert k + 3 * beta < 4 and tmax <= F(15, 100)
            assert 1 - beta > threshold > 2 * (7 * beta0 - 2)
            assert 2 * (1 - threshold) + 2 * tmax < 1
            psi = (1 + 2 * beta) / 3
            assert psi <= F(55, 100)
            g = 5 - 3 * beta - k - psi
            assert g > max(0, 3 + beta - k)
            assert 5 - k + beta - 2 * g <= F(11, 8)
            assert 2 - beta - psi > 1 > 2 * F(3, 8)
            graph += 1
        for j, l in product(range(11), repeat=2):
            J = 1 + (2 * omega - 1) * j / 10
            tau = (J / 2 * l + omega * (10 - l)) / 10
            zeta = omega - tau
            lam = J - tau
            assert 2 * lam - tau - 2 * zeta > 0 and tau / 2 > zeta
            assert J + 2 * tau + 3 * lam - zeta == 4 * J - omega
            assert 2 * J - 3 * omega - zeta >= 2 + F(1, 2) - 4 * omega >= 0
            steps += 1
    print("exponents", graph, steps)


if __name__ == "__main__":
    neighbors()
    exponents()
