"""Exact finite checks for Coarse Cells."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def subsets(n):
    for size in range(1, n + 1):
        yield from combinations(range(1, n + 1), size)


def frequencies():
    # 90 grid points and all frequencies in [-40,40].
    modulus = 90
    indices = [d for d in range(1, modulus + 1) if modulus % d == 0]
    trace = {}
    for d in indices:
        for n in range(-80, 81):
            trace[d, n] = d * int(n % d == 0) - sum(
                trace[r, n] for r in indices if r < d and d % r == 0
            )
    totals = {n: sum(trace[d, n] for d in indices) for n in range(-80, 81)}
    tests = terms = multis = 0
    for M in subsets(5):
        for H in subsets(8):
            c = Counter()
            signed = Counter()
            for m, h, s in product(M, H, (-1, 1)):
                n = m * h * s
                c[n] += 1
                signed[n] += s * (-1) ** (m + h)
            upper = max(c.values()) * 2 * len(M) * len(H)
            norm = sum(z * z for z in signed.values())
            assert norm <= upper
            assert norm * modulus == sum(
                a * b * totals[n - k]
                for n, a in signed.items()
                for k, b in signed.items()
            )
            tests += 1
            terms += sum(c.values())
            multis += max(c.values()) > 1
    print("Bands, terms, bands with collisions", tests, terms, multis)


def denominator_cost():
    tests = members = centers = 0
    for H in subsets(11):
        V = max(H)
        tau = max(sum(h % d == 0 for d in range(1, h + 1)) for h in H)
        counts = Counter(d for h in H for d in range(1, h + 1) if h % d == 0)
        for g in range(1, len(H) + 1):
            good = [d for d, v in counts.items() if v >= g]
            assert len(good) * g <= tau * len(H)
            assert max(good) * g <= V
            assert g * g * sum(good) <= tau * len(H) * V
            tests += 1
            members += len(good)
            centers += sum(good)
    print("Thresholds, denominators, arcs with multiplicity", tests, members, centers)


def product_centers():
    primes = (5, 7, 11, 13, 17, 19)
    tests = singles = ambiguous = recovered = other = 0
    denoms = tuple(range(3, 19))
    pairs = [(p, d) for p in primes for d in denoms]
    for grid in (357, 715, 1716):
        for radius in (grid // 36, grid // 16, grid // 5):
            for j in range(grid):
                hits = {}
                for p, d in pairs:
                    v = p * d
                    n = (2 * v * j + grid) // (2 * grid)
                    if abs(v * j - n * grid) <= radius:
                        c = Fraction(n, v)
                        assert c.denominator == v // gcd(n, v)
                        hits.setdefault(c, []).append((p, d))
                if not hits:
                    continue
                tests += 1
                largest = max(hits, key=lambda c: len({p * d for p, d in hits[c]}))
                selected = hits[largest]
                singles += len(hits) == 1
                ambiguous += len({p * d for p, d in selected}) < len(selected)
                other += sum(
                    len({p * d for p, d in w}) for c, w in hits.items() if c != largest
                )
                b = largest.denominator
                if any(b % p for p, d in selected):
                    recovered += 1
                    for p, d in selected:
                        if b % p:
                            assert d % b == 0
                            assert abs(Fraction(j, grid) - largest) <= Fraction(
                                radius, grid * p * d
                            )
    print(
        "Products, single centers, repeated products, other hits, recovered",
        tests,
        singles,
        ambiguous,
        other,
        recovered,
    )


def coarse():
    cases = edges = cells = matched = 0
    for P in (3, 5, 7):
        for Q in range(19, 39):
            for W in (4, 7, 13, 17):
                bins = [b for b in range(P * Q) if b * b % 17 < 11]
                assignment = {b: b * W // Q for b in bins}
                occupancy = Counter(assignment.values())
                group = Counter()
                for q in range(P, 2 * P):
                    seen = set()
                    for b in bins:
                        z = q * b // P % Q
                        if z in seen:
                            continue
                        seen.add(z)
                        source = assignment[b]
                        target = z * W // Q
                        group[source, q, target] += 1
                        # center discrepancy at scale W, twice the denominator P.
                        difference = abs(
                            q * (2 * source + 1) - P * (2 * target + 1)
                        ) % (2 * P * W)
                        assert min(difference, 2 * P * W - difference) <= 5 * P
                        edges += 1
                targets = Counter(z * W // Q for z in range(Q))
                for (source, q, target), count in group.items():
                    assert count <= min(occupancy[source], targets[target])
                    cells += 1
                    matched += count == min(occupancy[source], targets[target])
                cases += 1
    print("Partitions, links, groups, saturated groups", cases, edges, cells, matched)


if __name__ == "__main__":
    frequencies()
    denominator_cost()
    product_centers()
    coarse()
