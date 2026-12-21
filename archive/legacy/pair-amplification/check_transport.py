"""Exact recognition of transported pairs, including lost denominator powers."""

from fractions import Fraction
from random import Random


def valuation(n, p):
    assert n
    a = 0
    while not n % p:
        n //= p
        a += 1
    return a


def source(z, speeds, p):
    if not z or z.numerator % p == 0:
        return None
    d = z.denominator
    b = valuation(d, p)
    if any(v % d == 0 and (v // d) % p for v in speeds):
        return b
    return None


def describe(z, speeds, p, j):
    present = [v for v in speeds if not v % z.denominator]
    if not present:
        return None
    values = {valuation(v, p) for v in present}
    m = min(values)
    v0 = min(v for v in present if valuation(v, p) == m)
    unit = v0 // p**m
    y = int(v0 * z) * pow(unit, -1, p ** (j + 1)) % p ** (j + 1)
    bits = tuple(m + c in values for c in range(j + 1))
    return m, y, bits


def read(first, second, p, j):
    """Use only the two finite descriptions to recover possible images."""
    b, y, _ = first
    m, y2, bits = second
    q = p**j
    r = y % q
    if not y % p or y == r:
        return set()
    out = set()
    for c in range(j + 1):
        b2 = m + c
        if not bits[c] or b2 < b or b2 == b + j:
            continue
        t = (p**c * y2 - r * p ** (b2 - b)) % (q * p)
        if t and not t % q:
            out.add((b, b2, r))
    return out


def brute(z1, z2, speeds, p, j):
    """Invert every candidate time change without using target descriptions."""
    q = p**j
    out = set()
    for b in {valuation(v, p) for v in speeds}:
        for r in range(1, q):
            if not r % p:
                continue
            shift = Fraction(r, p**b)
            y1 = (z1 - shift) / q
            if source(y1, speeds, p) != b:
                continue
            y2 = (z2 - shift) / q
            b2 = source(y2, speeds, p)
            if b2 is not None and b2 >= b and b2 != b + j:
                out.add((b, b2, r))
    return out


def main():
    rng = Random(20261219)
    tests = successful = cancellation = 0
    for p, j in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        q = p**j
        units = [a for a in range(1, 13) if a % p]
        for _ in range(8):
            speeds = sorted(
                {
                    p ** (j + 1 + rng.randrange(2 * j + 3)) * rng.choice(units)
                    for _ in range(11)
                }
            )
            for _ in range(125):
                v, w = rng.choices(speeds, k=2)
                z1 = Fraction(rng.randrange(-v, 2 * v), v)
                z2 = Fraction(rng.randrange(-w, 2 * w), w)
                if z1 == z2:
                    continue
                x = read(describe(z1, speeds, p, j), describe(z2, speeds, p, j), p, j)
                assert x == brute(z1, z2, speeds, p, j)
                assert len(x) <= 1
                tests += 1
                successful += len(x)

                v, w = sorted([v, w], key=lambda n: valuation(n, p))
                b1, b2 = valuation(v, p), valuation(w, p)
                l1 = rng.choice(units) + p * rng.randrange(-10, 10)
                l2 = rng.choice(units) + p * rng.randrange(-10, 10)
                r = rng.choice([a for a in range(1, q) if a % p])
                delta = Fraction(r, p**b1)
                z1 = q * Fraction(l1, v) + delta
                z2 = q * Fraction(l2, w) + delta
                inputs = (describe(z1, speeds, p, j), describe(z2, speeds, p, j))
                x = read(*inputs, p, j)
                expected = {(b1, b2, r)} if b2 != b1 + j else set()
                assert x == expected
                assert inputs == (
                    describe(z1 + 1, speeds, p, j),
                    describe(z2 + 1, speeds, p, j),
                )
                tests += 1
                successful += len(x)

        # In the excluded gap the second image can even be the center zero.
        b = 3 * j + 2
        speeds = [p ** (j + 1), p**b, p ** (b + j)]
        y1, y2 = Fraction(1, p**b), Fraction(-1, p ** (b + j))
        assert source(y1, speeds, p) == b
        assert source(y2, speeds, p) == b + j
        z2 = q * y2 + Fraction(1, p**b)
        m, _, _ = describe(z2, speeds, p, j)
        assert m + j < b + j
        cancellation += 1
    print(
        "target pairs",
        tests,
        "recognized",
        successful,
        "deep cancellations",
        cancellation,
    )


if __name__ == "__main__":
    main()
