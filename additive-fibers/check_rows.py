"""Check both row projections on small integral equations."""

from itertools import permutations
from math import gcd


def check():
    pairs = forced = changed = 0
    for x in range(17, 24):
        for z in range(7, 15):
            if z == x:
                continue
            common = gcd(x, z)
            for b in range(1, 10):
                rows = {}
                for a in range(-9, 10):
                    for c in range(-9, 10):
                        if not a * c or gcd(a, b, c) > 1:
                            continue
                        n = -a * x - c * z
                        if n % b:
                            continue
                        y = n // b
                        if 5 <= y <= 85 and y not in (x, z):
                            rows.setdefault(y, (a, c))
                for (y1, (a1, c1)), (y2, (a2, c2)) in permutations(rows.items(), 2):
                    if max(y1, y2) <= 12 * gcd(y1, y2):
                        continue
                    u = a2 * c1 - a1 * c2
                    assert u
                    assert (x * u) % b == 0 and (z * u) % b == 0
                    assert common * u % b == 0
                    C = common * u // b
                    assert common * (a2 * y1 - a1 * y2) + C * z == 0
                    assert common * (c2 * y1 - c1 * y2) - C * x == 0
                    pairs += 1
                    changed += int(u % b != 0)
                    for p in (2, 3, 5, 7, 11):
                        if not common * a1 * a2 * y1 * y2 * b % p or u % p:
                            continue
                        assert (c1 * pow(a1, -1, p) - c2 * pow(a2, -1, p)) % p == 0
                        g = gcd(C, common * a1, common * a2)
                        assert (C // g) % p == 0 and g % p
                        forced += 1
    assert min(pairs, forced, changed) > 0
    print("pairs", pairs, "forced primes", forced, "gcd restorations", changed)


check()
