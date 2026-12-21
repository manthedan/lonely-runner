"""Small divisor lifts and exact exponent checks for single.md."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def divisors(n):
    return [v for v in range(1, n + 1) if n % v == 0]


def reductions():
    count = lifts = 0
    for q in range(1, 81):
        for m in range(1, 65):
            g = gcd(m, q)
            s = q // g
            for b in divisors(m):
                for a in (1, 4, 6, 9, 25, 28):
                    # It suffices to take the least possible terminal
                    # denominator for fixed data at the start.
                    qj = q // gcd(a * b, q)
                    assert (a * b * qj) % q == 0
                    assert (a * qj) % s == 0
                    assert (gcd(a, q) * qj) % s == 0
                    assert g % gcd(b, q) == 0
                    count += 1
            for d in divisors(q):
                if d % g:
                    continue
                for k in divisors(q // d):
                    for r in divisors(q // (d * k)):
                        assert s % (k * r) == 0
                        lifts += 1
    return count, lifts


def lengths(p, b, w, tau):
    if 2 * w > p + tau:
        return 2
    if 3 * w > b + tau:
        return 3
    return max(4, (b + tau) // w + 1)


def exponents():
    # Exponents multiplied by base. Use nu=3+2.99 tau, the worst
    # value for these comparisons as lambda=1+tau.
    base = 10_000_000
    step = base // 40
    counts = [0] * 3
    for tau in (1_000, 10_000, 300_000, 600_000):
        nu = 3 * base + 299 * tau // 100
        eps = tau // 1000
        for p in range(0, base + 1, step):
            for b in range(0, p + 1, step):
                for w in range(step, base - b + 1, step):
                    j = lengths(p, b, w, tau)
                    x = j * w
                    e = (3 - j) * (p - b) + b
                    if j == 2:
                        assert e + x + 2 * b <= 2 * base + p
                    else:
                        assert e + x <= 2 * base + tau
                    for z, rho in product(
                        (0, min(base - p, base - b - w)), (-tau, base + tau)
                    ):
                        v = nu + 2 * base - rho - z
                        k = 3 * p - z - rho
                        gain = x - e + z + rho
                        d = b + 2 * x - gain
                        cap = 3 * base + tau - rho - z + eps
                        assert gain > 0 and 2 * x + b < v and x + d < v and d < cap
                        if j == 2:
                            loss = d + cap - v
                            assert loss <= p - b - 98 * tau // 100
                            assert k + v - 2 * (d + b + loss) >= tau
                        else:
                            loss = max(0, 2 * d - v - b)
                            assert 100 * loss <= tau
                            assert 2 * (k + v - 2 * (d + b + loss)) > tau
                        counts[min(j - 2, 2)] += 1
    return counts


if __name__ == "__main__":
    n, m = reductions()
    print(f"Divisor assignments {n}, projected lifts {m}")
    print("Exponent tests at lengths 2, 3 and above 3", *exponents())
