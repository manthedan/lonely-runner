"""Exact arithmetic checks accompanying the conditioned pair estimate."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def fractions():
    pairs = zeros = groups = 0
    for h in range(1, 9):
        for cap in range(1, 2 * h):
            slopes = [
                (a, b)
                for a in range(-cap, cap + 1)
                if a
                for b in range(1, 2 * h)
                if max(abs(a), b) >= h and gcd(a, b) == 1
            ]
            counts = Counter()
            for (a, b), (c, d) in product(slopes, repeat=2):
                g = gcd(b, d)
                x, y = b // g, d // g
                z = a * y + c * x
                t = Fraction(a, b) + Fraction(c, d)
                pairs += 1
                if not z:
                    assert t == 0
                    zeros += 1
                    continue
                u = gcd(z, g)
                assert t.numerator == z // u
                assert t.denominator == (g // u) * x * y
                counts[t, u, x, y] += 1
            for (_, _, x, y), n in counts.items():
                assert n <= 1 + (2 * cap) // max(x, y)
            groups += len(counts)
    print("Ordered ratio pairs", pairs, "zero sums", zeros, "sum groups", groups)


def roots():
    # For each V use an exact primitive V-th root in a prime field.
    def is_prime(p):
        return all(p % d for d in range(2, p) if d * d <= p)

    for v in range(2, 32):
        modulus = v + 1
        while not is_prime(modulus):
            modulus += v
        for base in range(2, modulus):
            root = pow(base, (modulus - 1) // v, modulus)
            if all(pow(root, d, modulus) != 1 for d in divisors(v) if d < v):
                assert pow(root, v, modulus) == 1
                yield v, modulus, root
                break
        else:
            raise AssertionError(v)


def lifts():
    tests = nonzero = reductions = 0
    for v, prime, root in roots():
        for g, gamma in product(divisors(v), repeat=2):
            a, c = v // g, v // gamma
            for ell in divisors(g):
                if gcd(ell, a) != 1:
                    continue
                for d in range(1, 7):
                    if gcd(d, a) != 1:
                        continue
                    inv = pow(ell * d, -1, a)
                    for w in range(1, min(a, 5) + 1):
                        if gcd(w, a) != 1:
                            continue
                        rs = [r for r in range(0, v, ell) if (r * d - w) % a == 0]
                        assert len(rs) == g // ell
                        for eta, u in product(range(min(c, 3)), range(-3, 4)):
                            if u == 0:
                                continue
                            t = ell * gamma * eta * u
                            vals = [(gamma * eta * u * r) % v for r in rs]
                            total = sum(pow(root, y, prime) for y in vals) % prime
                            tests += 1
                            if t % g:
                                assert total == 0
                                continue
                            j = (t // g) * inv % a
                            assert set(vals) == {(g * j * w) % v}
                            assert (
                                total == len(rs) * pow(root, g * j * w, prime) % prime
                            )
                            nonzero += 1
                            # Multiplying a character sum by g twice, then
                            # cancelling gamma, gives the reduced congruence.
                            t0 = Fraction(u, d)
                            assert (
                                g * j * t0.denominator - gamma * eta * t0.numerator
                            ) % a == 0
                            reductions += int(t0.denominator < d)
    print("Lift terms", tests, "survivors", nonzero, "strict reductions", reductions)


def centered():
    tests = shared = 0
    for v, w in product(range(2, 35), repeat=2):
        for m in range(v):
            j = gcd(m, v)
            v0, m0 = v // j, m // j
            g = gcd(w, v0)
            a = v0 // g
            r = pow(m0, -1, v0)
            for n in range(w):
                delta = m * w - n * v
                if not delta:
                    continue
                assert delta % (j * g) == 0
                d = delta // (j * g)
                assert gcd(d, a) == 1
                assert (d * r - w // g) % a == 0
                assert Fraction(m, v) - Fraction(n, w) == Fraction(delta, v * w)
                tests += 1
                shared += int(g > 1 and j > 1)
    print("Distinct centers", tests, "both gcds above one", shared)


if __name__ == "__main__":
    fractions()
    lifts()
    centered()
