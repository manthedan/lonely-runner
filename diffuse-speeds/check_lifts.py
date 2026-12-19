"""Exact checks of the congruences, caps and integrated lift inequality."""

from collections import Counter
from fractions import Fraction as Q
from itertools import pairwise, permutations
from math import gcd


def valuation(v, p):
    r = 0
    while v % p == 0:
        r += 1
        v //= p
    return r


def raw_hits(t, labels, budget, q=1):
    hits = {}
    for v in labels:
        n = (2 * t.numerator * v + t.denominator) // (2 * t.denominator)
        x = t.numerator * v - n * t.denominator
        if q * budget * abs(x) <= t.denominator:
            hits[v] = (n, x)
    return hits


def winners(labels, hits, p=None):
    result = {}
    for v, (n, x) in hits.items():
        for u in labels:
            if u < v:
                d = v // gcd(v, u)
                if (p is None or d % p) and n % d == 0:
                    break
        else:
            result[v] = (n, x)
    return result


def distinct_count(hits, power):
    return len({Q(n, v) % 1 for v, (n, _) in hits.items() if v % power == 0})


def pairs(hit_table, signed):
    for v, w in permutations(hit_table, 2):
        n, x = hit_table[v]
        m, y = hit_table[w]
        if n * w == m * v or (signed and (x < 0 or y > 0)):
            continue
        g = gcd(v, w)
        yield (v, w), abs(n * w - m * v) // g


def endpoints(labels, budget):
    return sorted(
        {Q(0), Q(1)}
        | {
            Q(n * budget + b, budget * v) % 1
            for v in labels
            for n in range(v)
            for b in (-1, 0, 1)
        }
    )


def check(labels, budget, p, h, cap, signed, counts):
    assert len(labels) <= budget
    missed = [p**h, 2 * p**h]
    thresholds = {v: valuation(v, p) for v in labels}
    steps = {p**r for r in thresholds.values()}
    steps.add(1)
    cuts = endpoints(labels + missed, budget)

    target, source, relaxed = Counter(), Counter(), Counter()
    for left, right in pairwise(cuts):
        # Every source breakpoint maps to a target breakpoint in the cuts.
        t = (left + right) / 2
        length = right - left
        hits = raw_hits(t, labels, budget)
        true = winners(labels, hits)
        assert len(true) == distinct_count(hits, 1)
        test = winners(labels, hits, p)
        void = not raw_hits(t, missed, budget)
        counts["arcs"] += 1

        narrow = []
        for j in range(p):
            a = (t + j) / p
            small = raw_hits(a, labels, budget, p)
            for power in steps:
                assert distinct_count(small, power) <= distinct_count(hits, power)
            narrow_true = winners(labels, small)
            narrow_relaxed = winners(labels, small, p)
            win_pairs = dict(pairs(narrow_true, signed))
            relaxed_pairs = dict(pairs(narrow_relaxed, signed))
            narrow.append(win_pairs)
            assert win_pairs.keys() <= relaxed_pairs.keys()
            survived = []
            for pair in relaxed_pairs:
                v, w = pair
                r = min(thresholds[v], thresholds[w])
                if distinct_count(small, p**r) > cap:
                    continue
                if pair in win_pairs:
                    survived.append(pair)
                if r <= h and void:
                    # The outer factor p cancels the Jacobian 1/p.
                    relaxed[pair] += length
                    if pair in win_pairs:
                        source[pair] += length
            assert len(survived) <= cap * (cap - 1)
            if survived:
                counts["surviving source pairs"] += len(survived)

        target_pairs = dict(pairs(true, signed))
        for pair, d in pairs(test, signed):
            v, w = pair
            r = min(thresholds[v], thresholds[w])
            n, m = test[v][0], test[w][0]
            count = 0
            for a in range(p**r if r else p):
                shift = Q(a, p**r if r else 1)
                n1 = n + shift * v
                m1 = m + shift * w
                assert n1.denominator == m1.denominator == 1
                if n1 % p == m1 % p == 0:
                    count += 1
                    if not r and pair in target_pairs:
                        assert pair in narrow[a]
                if r:
                    shifted = raw_hits(t + shift, labels, budget)
                    check_win = winners(labels, shifted, p)
                    assert check_win[v][0] == n1 and check_win[w][0] == m1
                    assert distinct_count(shifted, p**r) == distinct_count(hits, p**r)
                    if r <= h:
                        assert (not raw_hits(t + shift, missed, budget)) == void
            assert count == (p ** max(0, r - 1) if d % p == 0 else 0)
            counts[f"congruence, r={r}"] += 1
            if (
                pair in target_pairs
                and d % p == 0
                and r <= h
                and len(true) <= cap
                and void
            ):
                target[pair] += length
                counts["target pairs"] += 1

    for pair in permutations(labels, 2):
        assert target[pair] <= relaxed[pair]
        assert relaxed[pair] - source[pair] <= Q(8, p**2 * budget**2)
        assert target[pair] <= source[pair] + Q(8, p**2 * budget**2)
        counts["integrated pair tests"] += 1
        counts["nonzero mask changes"] += relaxed[pair] != source[pair]


def main():
    counts = Counter()
    for labels, budget in [
        ([1, 2, 3, 4, 6, 8, 12, 15, 20], 9),
        ([2, 5, 7, 9, 14, 18, 25, 27, 35], 11),
        ([3, 4, 8, 12, 16, 20, 27, 28, 36, 40], 10),
    ]:
        for p, h in [(2, 0), (2, 1), (2, 3), (3, 2), (5, 1)]:
            for cap, signed in [(2, False), (3, True)]:
                check(labels, budget, p, h, cap, signed, counts)
    check([4, 8, 12, 16, 32, 72, 88, 144], 8, 2, 4, 3, False, counts)
    assert counts["nonzero mask changes"] and counts["target pairs"]
    assert counts["congruence, r=4"]
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
