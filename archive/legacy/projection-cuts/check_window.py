"""Finite checks of the thin divisor window argument, using integer arithmetic."""

from math import gcd, lcm, prod


def powers(n):
    """Return the positive prime powers in the factorization as (p,e)."""
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


def count_big(n, cut):
    return sum(e for p, e in powers(n) if p > cut)


def deleted_prime_counts():
    # Remove one large prime occurrence, including repeated prime factors.
    # Compare the two counts with a common finite denominator.
    windows = positions = 0
    for low in range(3, 11):
        for high in range(low, 11):
            modulus = lcm(*range(low, high + 1))
            factors = tuple(powers(modulus))
            for cut in (2, 3, 5):
                eligible = {
                    d: {p for p, _ in powers(d) if p > cut}
                    for d in range(low, high + 1)
                }
                for cap in (1, 2, 3):
                    source = target = union = 0
                    for j in range(modulus):
                        if count_big(gcd(j, modulus), cut) > cap:
                            continue
                        choices = set()
                        for d, primes in eligible.items():
                            if j % d == 0:
                                choices.update(primes)
                        source += len(choices)
                        union += bool(choices)
                    for p, _ in factors:
                        if p <= cut:
                            continue
                        reduced = modulus // p
                        for b in range(reduced):
                            if count_big(gcd(b, reduced), cut) >= cap:
                                continue
                            target += any(
                                p in primes and b % (d // p) == 0
                                for d, primes in eligible.items()
                            )
                    assert union <= source == target
                    windows += 1
                    positions += modulus
    return windows, positions


def moment_counts():
    # Compare exact finite gcd moments against the independent geometric law.
    counts = 0
    for a in range(1, 321):
        for k in (1, 2, 3):
            direct = sum(gcd(n, a) ** k for n in range(a))
            factored = prod(
                p**e
                + sum(
                    (p ** (i * k) - p ** ((i - 1) * k)) * p ** (e - i)
                    for i in range(1, e + 1)
                )
                for p, e in powers(a)
            )
            assert direct == factored
            counts += a
    return counts


def projected_counts():
    # Test localization at b=1/4. Speed bands are L<v/G<=2L with rational L.
    tested = retained = 0
    for G in range(2, 121):
        for v in range(1, 129):
            g = gcd(v, G)
            d = G // g
            if d == 1:
                continue
            a = v // g
            endpoint = 1 << (v - 1).bit_length()
            for n in range(v):
                h = gcd(n, a)
                q = v // gcd(G * n, v)
                assert q * h == a
                tested += 1
                if h**4 > d:
                    continue
                # Y=qG/endpoint <= d <= (2Y)^(4/3)
                assert q * G <= d * endpoint
                assert d**3 * endpoint**4 <= (2 * q * G) ** 4
                retained += 1
    return tested, retained


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    windows, positions = deleted_prime_counts()
    print(f"{windows} prime deletions across {positions} residues")
    print(f"{moment_counts()} residues in gcd moments")
    tested, retained = projected_counts()
    print(f"{tested} projected centers, {retained} in restricted windows")
