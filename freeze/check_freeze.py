"""Finite checks of the valuation partitions and path arithmetic.

Run with Python 3.10 or later, assertions enabled. Only the standard library
is required. The limiting arguments are separate.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import gcd, prod


def check_offsets():
    checks = 0
    for delta in range(1, 129):
        block = 1 << (2 * delta - 1).bit_length()
        assert 2 * delta <= block < 4 * delta
        for exponent in (delta, delta + 1, delta + 13, 10**10 + delta):
            for lo in {0, (exponent - delta) // 2, exponent - delta}:
                hi = lo + delta
                together = 0
                for offset in range(block):
                    base = (lo + offset) // block * block - offset
                    if base <= hi < base + block:
                        together += 1
                        width = min(exponent, base + block - 1) - max(0, base)
                        assert delta <= width <= min(exponent, block)
                assert together == block - delta
                checks += 1
    print(f"Checked {checks} offset counts")


def check_retention():
    # rho = 1/8. Index zero is the inactive outcome. For positive
    # indices first average the uniform offset, then the dyadic length.
    H, J = 16, 4
    checks = nontrivial = 0
    for primes, exponents in [
        ((2, 3, 5), (32, 16, 32)),
        ((2, 5, 17), (32, 20, 16)),
        ((2, 3, 47), (2, 9, 67)),
    ]:
        anchor = prod(p**e for p, e in zip(primes, exponents))
        budget = H**32 * anchor  # Compare the fourth powers of the costs.
        choices = []
        for p, e in zip(primes, exponents):
            by_delta = {}
            for delta in range(min(e, 8) + 1):
                table = [(1, Fraction(7, 8))] if delta == 0 else []
                for j in range(1, J + 1):
                    block = 2**j
                    if delta < block:
                        table.append(
                            (p ** min(block, e), Fraction(block - delta, 8 * J * block))
                        )
                by_delta[delta] = table
            choices.append(by_delta)

        for deltas in product(*choices):
            if prod(p**d for p, d in zip(primes, deltas)) > H**2:
                continue
            passes = Fraction()
            failures = Fraction()
            for outcome in product(*(t[d] for t, d in zip(choices, deltas))):
                cost = prod(c for c, _ in outcome)
                probability = prod(prob for _, prob in outcome)
                if cost**4 <= budget:
                    passes += probability
                else:
                    failures += probability
            positive = sum(d > 0 for d in deltas)
            assert passes >= Fraction(1, 2) * Fraction(1, 16 * J) ** positive
            assert passes + failures <= 1
            checks += 1
            nontrivial += int(failures > 0)
    assert nontrivial
    print(f"Checked {checks} partition laws, {nontrivial} with actual cost deletions")


@dataclass(frozen=True)
class Copy:
    v: int
    factor: int


@dataclass(frozen=True)
class Step:
    target: Copy
    departing: int
    arriving: int
    weight: Fraction


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def build_graph(left, right):
    # v = B t + Q u gives an explicit primitive relation on each edge.
    B, Q = 630, 2**127 - 1
    x = B * Q
    adj = defaultdict(list)
    loads = defaultdict(Fraction)
    gcd_patterns = set()
    for (t, u), (s, v) in product(left, right):
        y = B * t + Q * u
        z = B * s + Q * v
        a, b, c = t * v - s * u, B * s, -B * t
        common = gcd(a, b, c)
        a, b, c = a // common, b // common, c // common
        assert a * x + b * y + c * z == 0 and a * b * c
        G = gcd(x, y, z)
        U, V, W = gcd(y, z) // G, gcd(x, z) // G, gcd(x, y) // G
        gcd_patterns.add((U, V, W))
        assert gcd(U, V) == gcd(V, W) == gcd(W, U) == 1
        assert a % U == b % V == c % W == 0
        ap, bp, cp = a // U, b // V, c // W
        X, Y, Z = x // (G * V * W), y // (G * U * W), z // (G * U * V)
        assert ap * X + bp * Y + cp * Z == 0
        assert X % Q == 0
        assert X % gcd(bp, cp) == 0
        assert (bp * (y // gcd(y, x)) + cp * (z // gcd(z, x))) % X == 0

        wt = Fraction(1, max(abs(a), abs(b), abs(c)))
        cy, cz = Copy(y, gcd(bp, 6)), Copy(z, gcd(cp, 6))
        ry, rz = bp // cy.factor, cp // cz.factor
        adj[cy].append(Step(cz, ry, rz, wt))
        adj[cz].append(Step(cy, rz, ry, wt))
        for vertex, opposite in [(y, cp), (z, bp)]:
            for d in divisors(abs(opposite)):
                loads[vertex, d] += wt
    assert len(gcd_patterns) > 1
    cap = max(d * load for (_, d), load in loads.items())
    return x, adj, cap


def check_paths():
    graphs = [
        ([(1, 2), (3, 4), (5, 6), (7, 10)], [(2, 3), (4, 5), (6, 7), (8, 9)]),
        ([(1, 6), (2, 14), (3, 35), (5, 18)], [(1, 45), (2, 27), (4, 8), (7, 21)]),
        ([(1, 2), (2, 8), (4, 12), (8, 6)], [(1, 1), (2, 3), (4, 5), (8, 7)]),
    ]
    paths = repeated = lists = collisions = 0
    for left, right in graphs:
        x, adj, cap = build_graph(left, right)
        modulus = gcd(*(x // gcd(x, c.v) for c in adj))

        def num(c, anchor=x):
            return c.v // gcd(anchor, c.v)

        for start in adj:
            by_end = {}
            totals = defaultdict(Fraction)
            for edge1 in adj[start]:
                for edge2 in adj[edge1.target]:
                    for edge3 in adj[edge2.target]:
                        for edge4 in adj[edge3.target]:
                            edges = edge1, edge2, edge3, edge4
                            end = edge4.target
                            interior = prod(e.target.factor for e in edges[:-1])
                            S, R, bound = 1, 1, 1
                            for step in edges:
                                d, a = step.departing, step.arriving
                                bound *= gcd(d, a) * gcd(d, S * R) * gcd(a, S * R)
                                S *= d
                                R *= a
                                assert bound % gcd(S, R) == 0
                            diff = S * start.factor * num(start) - R * end.factor * num(
                                end
                            )
                            assert (diff * interior) % modulus == 0
                            if end in by_end:
                                s, r, other = by_end[end]
                                det = S * r - s * R
                                residual = modulus // gcd(
                                    modulus, interior * other * start.factor
                                )
                                assert det % residual == 0
                                assert abs(S * r) + abs(s * R) < residual
                                assert Fraction(S, R) == Fraction(s, r)
                                repeated += 1
                            by_end[end] = S, R, interior
                            arrivals = tuple(e.arriving for e in edges)
                            collisions += int(arrivals in totals)
                            totals[arrivals] += prod(e.weight for e in edges)
                            paths += 1
            for arrivals, total in totals.items():
                assert total <= prod(cap / abs(a) for a in arrivals)
                lists += 1
    assert repeated and collisions
    print(f"Checked {paths} length-four paths, {repeated} repeated endpoints")
    print(f"Checked {lists} arrival lists with {collisions} extra histories")


if __name__ == "__main__":
    check_offsets()
    check_retention()
    check_paths()
