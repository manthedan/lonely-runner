"""Exact checks for relative gcds, projected centers, and the lower bound."""

from itertools import combinations, permutations, product
from math import gcd, lcm


def relative():
    tested = nontrivial = extra = rareeq = 0
    for root in [15, 42, 120, 180, 240]:
        for x, y, z in permutations(range(1, 30), 3):
            B, C, D = (root // gcd(root, v) for v in [x, y, z])
            u = gcd(x, y) // gcd(x, y, z)
            g = lcm(gcd(B, D), gcd(C, D))
            assert D % g == 0 and u % (D // g) == 0
            tested += 1
            nontrivial += D > g
            extra += u > D // g
            # At most one changed label at every prime.
            xyz = [(v // gcd(v, root)) * (root // gcd(v, root)) for v in (x, y, z)]
            if all(gcd(r, s) == 1 for r, s in combinations(xyz, 2)):
                assert gcd(B * C, D) == 1 and D == u
                rareeq += 1
    print("Menus, excess, slack, disjoint primes", tested, nontrivial, extra, rareeq)


def projection():
    tests = passing = common = width = 0
    for D in [15, 20, 24, 30]:
        for v in range(1, 41):
            a = v // gcd(D, v)
            b = D // gcd(D, v)
            for m in range(-15, 16):
                c = gcd(a, m)
                l = m // c
                q = a // c
                for k in range(D):
                    tests += 1
                    assert ((l + q * k) % b == 0) == ((m + a * k) % b == 0)
                    if (l + q * k) % b:
                        continue
                    n = (m + a * k) // b
                    assert gcd(a, n) == c and D * n * q == v * (l + q * k)
                    passing += 1
                    common += c > 1
                    # Compare narrow windows at theta=3/17, radius 1/5.
                    x = abs(5 * (v * (3 + k * 17) - 17 * D * n))
                    y = abs(5 * (3 * a - m * 17))
                    assert (x <= 17 * D) == (y <= 17 * b)
                    width += y <= 17 * b and b > 5 * a
    print("Projected tests, active, gcd, long flags", tests, passing, common, width)


def conditioned():
    rows = pairs = exact = strict = dropped = 0
    for D in (42, 60, 72, 120, 210):
        divs = [j for j in range(2, D + 1) if D % j == 0]
        for q, h in product(range(1, 14), range(1, 5)):
            if gcd(q, h) > 1:
                continue
            M = [j for j in divs if gcd(j, q) == 1 and j % 4 != q % 4]
            if not M:
                continue
            raw = sum(any(k % j == 0 for j in M) for k in range(D))
            assert raw == sum(any((k * q + h) % j == 0 for j in M) for k in range(D))
            rows += 1
            for g in divs:
                R = [j for j in M if gcd(j, g) == 1]
                clean = sum(any(k % j == 0 for j in R) for k in range(D))
                dropped += len(R) < len(M)
                for t in range(g):
                    count = sum(
                        any((k * q + h) % j == 0 for j in R) for k in range(t, D, g)
                    )
                    assert count * g == clean <= raw
                    pairs += 1
                    exact += clean == raw
                    strict += 0 < clean < raw
    print(
        "Conditional rows, classes, equal, strict positive, filtered",
        rows,
        pairs,
        exact,
        strict,
        dropped,
    )


def example():
    primes = (5, 7, 11, 13)
    L = 5 * 7 * 11 * 13
    cells = hits = eligible = blocked = 0
    for p, q in permutations(primes, 2):
        g = L // (p * q)
        for u, v in combinations(range(2, 24), 2):
            w = u + v
            if gcd(L, u * v * w) > 1 or gcd(u, v) > 1:
                continue
            x, y = L * u // p, L * v // q
            X, Y = x // g, y // g
            assert gcd(x, y) == g
            for D in [1, 3, 5, 7, 11, 13, 23]:
                if gcd(D, X * Y) > 1:
                    continue
                cells += 1
                j = (D * pow(X, -1, Y)) % Y
                i = (X * j - D) // Y
                remaining = [r for r in primes if r not in (p, q)]
                eligible += sum(D % r != 0 for r in remaining)
                blocked += any(D % r == 0 for r in remaining)
                lower = sum((g // r - 3) for r in remaining if D % r)
                found = 0
                for k in range(g):
                    s, t = i + k * X, j + k * Y
                    if gcd(s, x) > 1 or gcd(t, y) > 1:
                        continue
                    Z = p * s + q * t
                    roots = [r for r in remaining if Z % r == 0]
                    if len(roots) != 1:
                        continue
                    r = roots[0]
                    z = L * w // r
                    m = Z // r
                    G = gcd(x, y, z)
                    assert p * x + q * y == r * z and G * r == g
                    for a, b, c, f, h in [
                        (x, y, s, t, r),
                        (y, z, t, m, p),
                        (z, x, m, s, q),
                    ]:
                        assert gcd(a, b) == G * h
                        assert abs(a * f - b * c) == G * h * D
                    found += 1
                assert found >= lower
                hits += found
    print(
        "Prime example pairs, branches, eligible, restricted",
        cells,
        hits,
        eligible,
        blocked,
    )


if __name__ == "__main__":
    relative()
    projection()
    conditioned()
    example()
