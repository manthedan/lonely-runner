"""Finite pairing identities, with arbitrary common divisors in the tag."""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import gcd


@cache
def divisors(n):
    return [d for d in range(1, abs(n) + 1) if n % d == 0]


def run():
    pairs = shared = enlarged = total = 0
    cap_tests = 0
    for seed in range(3):
        left = Counter()
        right = Counter()
        groups = defaultdict(list)
        for x, y, z in product(range(1, 8), repeat=3):
            for b, c in product(range(-5, 0), range(1, 6)):
                a, r = divmod(-b * y - c * z, x)
                if r or abs(a) > 6:
                    continue
                ds = divisors(c)
                d = ds[(seed * (x + z) + y + b) % len(ds)]
                groups[x, y, d].append((a, b, c, z))
                for j in ds:
                    left[x, y, j] += 1
                for j in divisors(b):
                    right[x, z, j] += 1
                total += 1
        L = max(n * w for (_, _, n), w in left.items())
        R = max(n * w for (_, _, n), w in right.items())
        projected = Counter()
        projected_cleared = Counter()
        for (x, y, d), entries in groups.items():
            assert d * len(entries) <= L
            F = gcd(*(e[1] for e in entries))
            m = gcd(d, x)
            for (a, b, c, z), (A, B, C, u) in product(entries, repeat=2):
                r, t, s, h = b // F, B // F, c // d, C // d
                assert r * F == b and t * F == B
                assert d * s == c and d * h == C
                k = a * t - A * r
                assert m * k % d == 0
                assert (m * k // d) * x + m * t * s * z - m * r * h * u == 0
                assert gcd(t * s, r * h) <= gcd(r, t) * gcd(r, s) * gcd(t, h) * gcd(
                    s, h
                )
                for n in divisors(r * h):
                    assert any(r % j == 0 and h % (n // j) == 0 for j in divisors(n))
                    projected[x, z, n] += d
                for n in divisors(m * r * h):
                    j = n // gcd(m, n)
                    assert r * h % j == 0
                    projected_cleared[x, z, n, m] += d
                pairs += 1
                shared += m > 1
                enlarged += k % d != 0
        for (_, _, n), mass in projected.items():
            assert mass * n <= len(divisors(n)) * L * R
            cap_tests += 1
        for (x, z, n, m), mass in projected_cleared.items():
            assert mass <= projected[x, z, n // gcd(m, n)]
            cap_tests += 1
    assert 0 < enlarged <= shared < pairs
    print(
        "edges, paired equations, shared factors, required clearings",
        total,
        pairs,
        shared,
        enlarged,
    )
    print("projected cap tests", cap_tests)


if __name__ == "__main__":
    run()
