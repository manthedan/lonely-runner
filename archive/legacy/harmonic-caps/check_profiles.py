"""Rational checks for the sieve, critical exponents and reciprocal test."""

from fractions import Fraction as F
from math import comb, factorial, prod


def minus_log_bounds(x):
    t = (1 - x) / (1 + x)
    assert 0 < t < 1
    v = 2 * sum(t**j / j for j in range(1, 27, 2))
    return v, v + 2 * t**27 / (27 * (1 - t**2))


def threshold(s):
    a, b = F(1, 2), F(1)
    for _ in range(32):
        m = (a + b) / 2
        if m + m**s < 1:
            a = m
        else:
            b = m
    assert a + a**s < 1 < b + b**s
    assert a > 1 - F(1, s)
    lower = a**s + s * a - s + s * minus_log_bounds(b)[0]
    upper = b**s + s * b - s + s * minus_log_bounds(a)[1]
    digits = {2: 58045, 3: 51139}[s]
    assert F(digits, 100000) < lower < upper < F(digits + 1, 100000)
    if s == 2:
        assert lower > F(11, 20)
    else:
        assert upper < F(11, 20)
    return digits


def profiles():
    checks = 0
    for s in (2, 3):
        for i in range(1, 65):
            for m in range(i + 1):
                n = 17

                def main(j, s=s, m=m, n=n):
                    return comb(j, m) * F(n ** (j - m), factorial(j - m)) ** (s - 1)

                assert main(i + 1) / main(i) == F(i + 1, i + 1 - m) * F(
                    n, i + 1 - m
                ) ** (s - 1)
                checks += 1
    print(
        "thresholds x 10^5 rounded down", threshold(2), threshold(3), "ratios", checks
    )


def sieves():
    local = joint = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        for s in (2, 3):
            failures = sum(
                (a * b * (a - b if s == 3 else 1)) % p == 0
                for a in range(p)
                for b in range(p)
            )
            assert failures == s * p - (s - 1)
            for a in range(p):
                for sign in (-1, 1):
                    assigned = unassigned = 0
                    for b in range(p**2):
                        forms = (b, b + sign * a)[: s - 1]
                        unassigned += int(all(x % p for x in forms))
                        assigned += int(
                            b % p == 0
                            and b % (p * p) != 0
                            and all(x % p for x in forms[1:])
                        )
                        local += 1
                    roots = 1 if a == 0 else s - 1
                    assert unassigned == p * (p - roots)
                    if a:
                        assert assigned == p - 1
    for primes in ((2, 3), (2, 5), (3, 7), (2, 3, 5)):
        d = prod(primes)
        for s in (2, 3):
            for mask in range(1 << len(primes)):
                select = [p for j, p in enumerate(primes) if (mask >> j) & 1]
                predicted = F(d * d) * prod(F(s * p - (s - 1), p * p) for p in select)
                actual = sum(
                    (a * b * (a - b if s == 3 else 1)) % prod(select) == 0
                    for a in range(d)
                    for b in range(d)
                )
                assert actual == predicted
                joint += d * d
    print("local and product sieve cases", local, joint)


def reciprocal():
    def majorant(j, x):
        return F(x * x - (2 * j + 2) * x + j * (j + 1) + 2 * j + 1, j * (j + 1))

    for j in (3, 4):
        assert F(2, 3) * majorant(j, 1) + F(1, 3) * majorant(j, 4) == F(3, 4)
        assert majorant(j, 0) > 0
    for x in range(1, 8193):
        gaps = [majorant(j, x) - F(1, x) for j in (3, 4)]
        assert min(gaps) >= 0
        assert (sum(gaps) / 2 >= F(1, 30)) == (x not in (1, 4))
    print("positive counts in reciprocal check", x)


if __name__ == "__main__":
    profiles()
    sieves()
    reciprocal()
