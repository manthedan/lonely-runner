"""Exact examples for the prime charges, growth records and angle identities."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions.")


def count_prime_steps(stats, p, d, terminal=1):
    # Each speed type occurs with a prescribed integral multiplicity.
    # We include a type of denominator d_i at each step, and persist one
    # final type whose denominator drops at all steps. The i-th operation
    # must remove d_i from the gcd and include every remaining speed with
    # denominator divisible by p_i. No speed values are needed for this test.
    assert len(d) == len(p)
    end = len(p)
    current = [a * prod(p[:i]) for i, a in enumerate(d)] + [prod(p) * terminal]
    mult = [a + 3 for a in d] + [1]
    limit = 10**4 * max(max(current), 4 * sum(mult))
    l0 = 1 + (limit - 1).bit_length()
    h = (100 * l0) ** 2
    assert isqrt(h) ** 2 == h and 4 * l0 <= isqrt(h)
    groups = []
    for i, (prime, den) in enumerate(zip(p, d, strict=True)):
        assert den % prime == 0 and current[i] == den
        group = {w: a for w, a in enumerate(current) if a % prime == 0}
        assert min(group.values()) == den
        groups.append(group)
        current = [a // gcd(a, den) for a in current]
        assert current[i] == 1
        stats["prime steps"] += 1
        stats["memberships"] += len(group)
    alloc = {}
    for i, group in enumerate(groups):
        raw = {w: F(mult[w] * d[i], a) for w, a in group.items()}
        # Choose common a=1 in the allocation formula by the multiplicities.
        factor = F(d[i], sum(raw.values()))
        assert 0 < factor <= 1
        for w, cost in raw.items():
            alloc[i, w] = factor * cost
        assert sum(alloc[i, w] for w in group) == d[i]
    bad, losses = set(), Counter()
    for i, group in enumerate(groups):
        counts = Counter()
        for j in range(i + 1, end):
            common = group.keys() & groups[j].keys()
            if not common:
                continue
            counts[p[j]] += 1
            assert counts[p[j]] <= l0
            if d[j] * max(h, p[j] ** 2) <= d[i]:
                for w in common:
                    bad.add((j, w))
                    losses[i] += alloc[j, w]
        assert 2 * losses[i] <= d[i]
    stats["discarded weights"] += len(bad)
    assert 2 * sum(alloc[t] for t in bad) <= sum(d)
    for w in range(end + 1):
        js = [j for j, g in enumerate(groups) if w in g]
        if not js:
            continue
        i = max(js, key=lambda k: d[k])
        assert sum(alloc[j, w] for j in js if j < i) <= mult[w]
        last = None
        for j in js:
            if j <= i or (j, w) in bad or groups[j][w] * h >= d[i]:
                continue
            x = F(d[i], groups[j][w])
            assert p[j] ** 2 > x > h
            if last is not None:
                assert x**2 >= last**3
                stats["power growth comparisons"] += 1
            stats["surviving tail weights"] += 1
            last = x


def prime_steps(stats):
    # The very same prime can be charged repeatedly while decreasing
    # denominators have additional pairwise coprime factors. Choose them
    # backwards so that the prescribed minimum holds at every step.
    for p, terminal in (
        ([2] * 48, 101),
        ([2] * 72, 103),
        ([2] * 110, 107),
        ([2, 2**31 - 1, 2**61 - 1, 2**127 - 1], 1),
    ):
        excluded = prod(p) * terminal
        d = []
        upper = terminal
        for prime in reversed(p):
            while gcd(upper, excluded) != 1:
                upper -= 1
            assert upper >= 1
            excluded *= upper
            d.append(prime * upper)
            upper = d[-1]
        count_prime_steps(stats, p, list(reversed(d)), terminal)


def fast_records(stats):
    rng = Random(611379)
    for size in (4, 10, 15):
        for _ in range(30):
            maxima = [1]
            for j in range(size):
                maxima.append(maxima[-1] * rng.randint(3, 5))
            weights = [1 << rng.randint(0, 35) for _ in range(size)]
            chosen = []
            pending = set(range(size))
            ratios = defaultdict(list)
            previous = -1
            record_sum = 0
            total = 0
            for t in range(size):
                if not pending:
                    break
                top = maxima[previous + 1]
                fresh = {w for w in pending if w > previous}
                if not fresh:
                    break
                costs = {w: F(weights[w] * maxima[w + 1], top) for w in fresh}
                v = min(costs, key=costs.get)
                pending.remove(v)
                previous = v
                q = costs[v]
                total += q
                key = (2**t) * q**2
                if not chosen or max(chosen) < key:
                    for w in fresh:
                        ratio = q / costs[w]
                        if ratios[w]:
                            j, old = ratios[w][-1]
                            assert ratio**2 > (2 ** (t - j)) * old**2
                            stats["record comparisons"] += 1
                        ratios[w].append((t, ratio))
                    record_sum += q
                    stats["records"] += 1
                else:
                    stats["skipped fast steps"] += 1
                chosen.append(key)
                for w in pending:
                    weights[w] = max(1, weights[w] // rng.randint(1, 4))
            assert all(sum(y for _, y in row) < 4 for row in ratios.values())
            assert total < 4 * record_sum
            stats["growth paths"] += 1


def angle_tests(stats):
    for n in range(4, 18):
        for g in range(1, 9):
            speeds = [g * j for j in range(1, n)]
            top = speeds[-1]
            for denom in (151, 500):
                rho = F(1, n * denom)
                for j in range(top):
                    # The whole simultaneous return lies in a top-speed arc.
                    # Either its center belongs to the common grid, or some
                    # label must miss throughout that arc.
                    if j % (n - 1) == 0:
                        assert all(j * v % top == 0 for v in speeds)
                        assert all(v * rho / top <= rho for v in speeds)
                        stats["grid arcs"] += 1
                    else:
                        assert any(
                            min(j * v % top, -j * v % top) > rho * (top + v)
                            for v in speeds
                        )
                        stats["excluded arcs"] += 1


if __name__ == "__main__":
    stats = Counter()
    prime_steps(stats)
    fast_records(stats)
    angle_tests(stats)
    assert stats["discarded weights"] and stats["power growth comparisons"]
    for key in sorted(stats):
        print(key, stats[key])
