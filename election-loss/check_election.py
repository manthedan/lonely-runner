"""Exact checks of center exchanges, narrowing and loss after re-election."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def next_prime(n):
    while not all(n % d for d in range(2, isqrt(n) + 1)):
        n += 1
    return n


def prime_bands(h, m):
    """One prime per band. Use compressed scales to keep integer checks small."""
    length = m * (h - m)
    p = [next_prime(60_000 * 4**i) for i in range(h)]
    r = [next_prime(100 * 4**i) for i in range(h)]
    q = {
        k: next_prime(-(-(2 * 600**m * 4 ** max(k, 0)) // 4 ** max(-k, 0)))
        for k in range(-length, length + 1)
    }
    primes = p + r + list(q.values())
    assert len(set(primes)) == len(primes)
    for k, a in q.items():
        x = Fraction(2 * 600**m) * Fraction(4) ** k
        assert x <= a <= (1 + Fraction(1, 10 * m)) * x
    return p, r, q


def exchange(h, m, size):
    p, r, q = prime_bands(h, m)
    primes = p + r + list(q.values())
    total = prod(primes)
    modulus = prod(q.values())

    def take(pool, indices):
        return prod(pool[i] for i in indices)

    def divisors(a, b):
        return {
            take(p, i) * take(r, j): (i, j)
            for i in combinations(range(h), a)
            for j in combinations(range(h), b)
        }

    zero = divisors(size, size - m)
    one = {a * b for a in divisors(size - m, size) for b in q.values()}
    assert not zero.keys() & one
    kept = skipped = centers = comparisons = 0
    for c, (i, j) in zero.items():
        scale = 1 << (c.bit_length() - 1)
        candidates = {d for d in zero if scale <= d < 2 * scale}
        outside = {d for d in one if scale <= d < 5 * scale}
        speed = total // c
        assert speed % modulus == 0
        witnesses = {sum(u): take(p, u) for u in combinations(i, m)}
        used = set()
        mass = lower = Fraction(0)
        for fresh in combinations(sorted(set(range(h)) - set(j)), m):
            if any(
                {sum(a) for a in combinations(fresh, t)}
                & {sum(a) for a in combinations(j, t)}
                for t in range(1, m + 1)
            ):
                skipped += 1
                continue
            kept += 1
            new = take(r, fresh)
            for u, old in witnesses.items():
                a = q[u - sum(fresh)]
                n = new * a
                assert n not in used and speed % n == 0
                used.add(n)
                d = c * n // old
                assert d in outside and c < d and 2 * d < 5 * c
                assert modulus // gcd(total // d, modulus) == a
                denom = speed // gcd(n, speed)
                matches = {x for x in candidates | outside if (total // x) % denom == 0}
                assert matches == {x for x in candidates | outside if n * c % x == 0}
                assert matches & candidates == {c}
                assert d in matches and min(total // x for x in matches) < speed
                centers += 1
                comparisons += len(candidates | outside)
                exact = Fraction(prod(b - 1 for b in primes if denom % b == 0), speed)
                crt = prod(
                    Fraction(1 if n % b == 0 else b - 1, b)
                    for b in primes
                    if speed % b == 0
                )
                assert crt == exact
                mass += crt
                lower += Fraction(1, n)
        assert 0 < lower * prod(Fraction(a - 1, a) for a in primes) <= mass <= 1
    return len(zero), kept, skipped, centers, comparisons


def election(labels, common):
    owners = {}
    for v in sorted(labels, reverse=True):
        for n in range(v):
            owners[n * (common // v)] = v
    return owners


def timeline(cases, common, budget, scale):
    """Sweep the exact endpoints in units of 1/(2 N lcm(labels))."""
    period = 2 * budget * common
    data = {0: [0] * len(cases), period: [0] * len(cases)}
    current = [0] * len(cases)
    for i, owners in enumerate(cases):
        for center, speed in owners.items():
            pos = 2 * budget * center
            radius = scale * (common // speed)
            left = (pos - radius) % period
            right = (pos + radius) % period
            if left > right:
                current[i] += 1
            data.setdefault(left, [0] * len(cases))[i] += 1
            data.setdefault(right, [0] * len(cases))[i] -= 1
    start = gain = product = square = 0
    for end in sorted(data):
        x, y, old = current
        assert x >= old >= 0 and y >= 0
        gain += (end - start) * (x > 0 and old == 0)
        product += (end - start) * x * y
        square += (end - start) * x * x
        start = end
        for i, change in enumerate(data[end]):
            current[i] += change
    return len(data) - 1, *(
        Fraction(value, period) for value in (gain, product, square)
    )


def scalar(labels, q, budget):
    common = lcm(*labels)
    first = {v for v in labels if v % q == 0}
    second = set(labels) - first
    zero, one, full = (election(part, common) for part in (first, second, labels))
    old = {x: v for x, v in full.items() if v in first}
    for center, v in zero.items():
        assert zero[(center + common // q) % common] == v
    loss = sum(
        (Fraction(2, budget * v) for x, v in zero.items() if x not in old), Fraction(0)
    )
    assert loss <= Fraction(2 * len(second), budget)
    cells = positive = overlap = 0
    for scale in (1, 2):
        n, gain, product, square = timeline((zero, one, old), common, budget, scale)
        eps = Fraction(scale, 2)
        expected = eps * loss
        assert 0 <= gain <= expected <= product
        assert expected - gain <= (2 * eps * len(first) / budget) ** 2
        assert square <= 2 * eps + 4 * eps**2
        cells += n
        positive += gain > 0
        overlap += expected > gain
    return cells, positive, overlap


def main():
    exchanges = [exchange(h, m, k) for h in (4, 5) for m in (1, 2) for k in range(m, h)]
    totals = tuple(map(sum, zip(*exchanges)))
    assert all(totals)
    print(
        "Exchange divisors, fresh choices, exclusions, centers, comparisons:", *totals
    )
    scalars = [
        scalar(labels, q, budget)
        for k in range(3, 10)
        for labels in combinations(range(1, 10), k)
        for q in (2, 3, 4, 6)
        if any(v % q == 0 for v in labels) and any(v % q for v in labels)
        for budget in (max(6, k), 3 * k + 5)
    ]
    totals = tuple(map(sum, zip(*scalars)))
    assert all(totals)
    print(
        "Scalar instances, cells, gains, strict overlap losses:", len(scalars), *totals
    )


if __name__ == "__main__":
    main()
