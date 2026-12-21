"""Exact finite diagnostics for the squarefree plane sieve. Run with assertions."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def directions(p, k=3):
    return [
        (0,) * i + (1,) + t
        for i in range(k)
        for t in product(range(p), repeat=k - i - 1)
    ]


def reduce_point(x, p):
    a = next((v for v in x if v % p), None)
    if a is None:
        return None
    return tuple(v * pow(a, -1, p) % p for v in x)


def kernel(p, x, v):
    return p * int(dot(x, v) % p == 0) - 1


def local(p):
    dirs = directions(p)
    rows = {x: [kernel(p, x, v) for v in dirs] for x in dirs}
    for x in dirs:
        assert sum(rows[x]) == -1
        for y in dirs:
            assert dot(rows[x], rows[y]) == p**3 * int(x == y) + 1 - p
    for n in dirs:
        plane = [x for x in dirs if dot(x, n) % p == 0]
        assert len(plane) == p + 1
        for v in dirs:
            assert sum(kernel(p, x, v) for x in plane) == (p * p - 1 if n == v else -1)
    return len(dirs) ** 2


def crt(x, y, p, q):
    return tuple(
        (a + p * ((b - a) * pow(p, -1, q) % q)) % (p * q)
        for a, b in zip(x, y, strict=True)
    )


def composite(p, q):
    r = p * q
    dirs = list(product(directions(p), directions(q)))
    weights = {
        (v, w): ((i * i + i // 3 + 2 * i) % 13) - 6 for i, (v, w) in enumerate(dirs)
    }
    sums = {
        (x, y): sum(
            kernel(p, x, v) * kernel(q, y, w) * a for (v, w), a in weights.items()
        )
        for x, y in dirs
    }
    assert sum(t * t for t in sums.values()) <= r**3 * sum(
        t * t for t in weights.values()
    )
    frequency = set()
    for x, y in dirs:
        z = crt(x, y, p, q)
        for h in range(r):
            if gcd(h, r) == 1:
                key = tuple(h * a % r for a in z)
                assert key not in frequency and gcd(*key, r) == 1
                frequency.add(key)
    assert len(frequency) == (p**3 - 1) * (q**3 - 1)

    cases = 0
    for i in range(5):
        n = (1, i, 1 + i * i)
        first = [x for x in directions(p) if dot(n, x) % p == 0]
        second = [y for y in directions(q) if dot(n, y) % q == 0]
        a, b = len(first), len(second)
        vals = {(x, y): sums[x, y] for x in first for y in second}
        total = sum(vals.values())
        mean = F(total, a * b)
        assert total == sum(
            w
            * (p * p - 1 if v == reduce_point(n, p) else -1)
            * (q * q - 1 if z == reduce_point(n, q) else -1)
            for (v, z), w in weights.items()
        )
        px = {x: F(sum(vals[x, y] for y in second), b) - mean for x in first}
        py = {y: F(sum(vals[x, y] for x in first), a) - mean for y in second}
        both = {(x, y): t - mean - px[x] - py[y] for (x, y), t in vals.items()}
        assert sum(px.values()) == sum(py.values()) == 0
        assert all(sum(both[x, y] for y in second) == 0 for x in first)
        assert all(sum(both[x, y] for x in first) == 0 for y in second)
        assert sum(t * t for t in vals.values()) == (
            a * b * mean * mean
            + b * sum(t * t for t in px.values())
            + a * sum(t * t for t in py.values())
            + sum(t * t for t in both.values())
        )
        cases += len(both)
    return len(frequency), cases


def charges(p, q):
    # Project a single unit mass on the modular line before charging points.
    r = p * q
    line = list(product(directions(p, 2), directions(q, 2)))
    points = [x for x in product(range(-8, 9), range(-7, 8)) if gcd(*x) == 1]
    hist = {v: 0 for v in line}
    for x in points:
        hist[reduce_point(x, p), reduce_point(x, q)] += 1
    tests = 0
    for v, w in line:
        for a in (1, p, q, r):
            l1 = F(0)
            upper = F(0)
            for (x, y), n in hist.items():
                cx = F(1, p + 1)
                cy = F(1, q + 1)
                t = (int(v == x) - cx if a % p == 0 else cx) * (
                    int(w == y) - cy if a % q == 0 else cy
                )
                major = sum(
                    F(c, r)
                    for c in (1, p, q, r)
                    if a % c == 0 and (c % p or v == x) and (c % q or w == y)
                )
                assert abs(t) <= major
                l1 += n * abs(t)
                upper += n * major
                tests += 1
            assert l1 <= upper
    return tests


def thinning(p):
    dirs = directions(p)
    count = 0
    for x in dirs:
        choices = [a for a in dirs if dot(x, a) % p == 0]
        assert len(choices) == p + 1
        for y in dirs:
            assert sum(dot(a, y) % p == 0 for a in choices) == (p + 1 if x == y else 1)
            assert sum(a == y for a in choices) == int(dot(x, y) % p == 0)
            count += 1
    return count


def shear():
    count = 0
    for x in product(range(-6, 7), repeat=3):
        if not x[2] or gcd(*x) != 1:
            continue
        for p in (2, 3, 5):
            if x[2] % p == 0:
                continue
            ds = (p, p**2)
            a = tuple(x[i] * pow(x[2], -1, d) % d for i, d in enumerate(ds))
            u = tuple((x[i] - a[i] * x[2]) // d for i, d in enumerate(ds)) + (x[2],)
            assert gcd(*u) == 1
            assert all(u[i] * d + a[i] * u[2] == x[i] for i, d in enumerate(ds))
            for v in ((1, 3, 5), (0, 1, 2), (3, 7, 1)):
                w = (v[0] * ds[0], v[1] * ds[1], v[2] + v[0] * a[0] + v[1] * a[1])
                assert dot(u, w) == dot(x, v)
                assert gcd(*v, 77) == gcd(*w, 77)
                count += 1
    return count


if __name__ == "__main__":
    primes = (2, 3, 5, 7, 11)
    pairs = ((2, 3), (2, 5), (3, 5))
    print("local incidence pairs", sum(local(p) for p in primes))
    total = [composite(p, q) for p, q in pairs]
    print(
        "frequencies, projected entries",
        sum(t[0] for t in total),
        sum(t[1] for t in total),
    )
    print("deletion charges", sum(charges(p, q) for p, q in pairs))
    print("conditional choices", sum(thinning(p) for p in primes))
    print("shear tests", shear())
