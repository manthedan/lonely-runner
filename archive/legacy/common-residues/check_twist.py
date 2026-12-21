"""Independent checks of the product formulas and composite modulus fibers."""

from collections import Counter
from math import gcd


def omega(n):
    count = 0
    for d in range(2, n + 1):
        if n % d == 0:
            count += 1
            while n % d == 0:
                n //= d
    return count


def verify(q):
    factor = 2 ** omega(q)
    units = [a for a in range(q) if gcd(a, q) == 1]
    inv = {a: pow(a, -1, q) for a in units}
    cases = fibers = 0
    for c in range(q):
        residues = [a for a in units if (a - c) % q in inv]
        maps = [(n, (1 - c * inv[n]) % q) for n in residues]
        rows = []
        for n, lam_n in maps:
            for m, lam_m in maps:
                v = (m - n) * inv[n] * inv[(m - c) % q] % q
                lam = inv[lam_m] * lam_n % q
                assert lam == (1 - c * v) % q
                assert v == (inv[n] - lam * inv[m]) % q
                p = m * n % q
                assert (lam * n * n + v * p * n - p) % q == 0
                der = (2 * lam * n + v * p) % q
                g = gcd(m + n - 2 * c, q)
                assert gcd(der, q) == g
                r = inv[lam_m] * (n - m) % q
                assert r == (-p * v) % q
                assert gcd(v, q) == gcd(n - m, q)
                rows.append((v, r, g))
        # In each (V,R) fiber group by gcd of the derivative, then check
        # all possible gcd thresholds in increasing order.
        for C in range(q):
            buckets = Counter((v, C * r % q, g) for v, r, g in rows)
            cases += len(rows)
            cumulative = Counter()
            for v, R, g in sorted(buckets):
                cumulative[v, R] += buckets[v, R, g]
                assert cumulative[v, R] <= factor * g * gcd(C * v, q)
                fibers += 1
    return cases, fibers


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    tests = [verify(q) for q in list(range(2, 35)) + [35, 36, 40, 45, 48, 49, 54, 64]]
    print(
        "moduli",
        len(tests),
        "products",
        sum(t[0] for t in tests),
        "fiber bounds",
        sum(t[1] for t in tests),
    )
