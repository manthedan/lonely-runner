"""Check the priority election and exact population loss on periodic grids."""

from collections import Counter
from itertools import combinations, permutations
from math import gcd, lcm, prod


def check_priority():
    elections = survivors = hidden = clipped = 0
    for speeds in [(2, 3, 4, 6, 12), (1, 5, 10, 25), (3, 6, 9, 15)]:
        period = lcm(*speeds)
        primes = [2, 3, 5, 7]
        for q in primes:
            other = [p for p in primes if p != q]
            d = prod(other)
            expected = []
            for j in range(period):
                roots = {v: v * j // period for v in speeds if v * j % period == 0}
                if roots:
                    expected.append(roots)
            for ordering in permutations(speeds):
                # A common integral translation allows a full q-fold period
                # to be represented by 0 <= j < q * period.
                observed = []
                surviving_bits = []
                projected = []
                missing = 0
                for j in range(q * period):
                    roots = {
                        v: v * j // period for v in ordering if v * j % period == 0
                    }
                    if not roots:
                        continue
                    elections += 1
                    v = next(iter(roots))
                    a = roots[v]
                    divided = {w: b // q for w, b in roots.items() if b % q == 0}
                    assert bool(divided) == (
                        j % q == 0 and any(w * (j // q) % period == 0 for w in ordering)
                    )
                    if divided:
                        observed.append(divided)
                        chosen = next(iter(divided))
                        projected.append(gcd(divided[chosen], d))
                        clipped += int(len(divided) < len(roots))
                    if a % q == 0:
                        survivors += 1
                        assert divided and v == next(iter(divided))
                        assert gcd(a, d) == gcd(divided[v], d)
                        surviving_bits.append(gcd(a, d))
                    elif divided:
                        hidden += 1
                        missing += 1
                assert observed == expected
                assert len(surviving_bits) + missing == len(projected)
                assert Counter(surviving_bits) <= Counter(projected)
    assert min(survivors, clipped, hidden) > 0
    print(
        f"{elections} elections, {survivors} chosen survivors, "
        f"{hidden} hidden survivors, {clipped} partially divided centers"
    )


def check_volume():
    tests = 0
    primes = [2, 3, 5, 7, 11]
    for n in range(1, len(primes) + 1):
        for selected in combinations(primes, n):
            d = prod(selected)
            counts = Counter(gcd(a, d) for a in range(d))
            assert len(counts) == 2**n
            for divisor, count in counts.items():
                # Uniform residues give exactly the product bit law.
                assert count == prod(q - 1 for q in selected if divisor % q)
                tests += 1
    print(f"{tests} squarefree divisor volumes")


if __name__ == "__main__":
    check_priority()
    check_volume()
