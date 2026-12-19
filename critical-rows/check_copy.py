"""Test the preservation of existing marks while a second mark is copied."""

from collections import defaultdict
from itertools import combinations
from math import gcd


def rows():
    out = defaultdict(list)
    for y, dy in [(22, 2), (33, 3), (55, 5), (77, 7)]:
        for z in range(20, 70):
            if y == z:
                continue
            for a in range(dy, 22, dy):
                for x in range(7, 77):
                    if x in (y, z):
                        continue
                    for c in range(-28, 29):
                        if c == 0 or c % dy:
                            continue
                        b, r = divmod(-a * x - c * z, y)
                        dx = gcd(b, c)
                        if r or b == 0 or dx < 2 or gcd(a, dx) > 1:
                            continue
                        assert x % dx == 0 and gcd(dx, dy) == 1
                        out[y, z, a, dy].append((x, b, c, dx))
    return out


def test():
    groups = rows()
    count = loss = all_kept = divided = 0
    for (y, z, a, dy), entries in groups.items():
        for (x, b, c, dx), (u, B, C, du) in combinations(entries, 2):
            if x == u:
                continue
            J = gcd(y, z)
            A, r = divmod(J * (b * C - B * c), a)
            assert r == 0 and J * C * x - J * c * u + A * y == 0
            if not A:
                continue
            count += 1
            assert gcd(A, c) % dx == 0 and gcd(A, C) % du == 0 and gcd(c, C) % dy == 0
            G = gcd(A, J * C, J * c)
            loss += int(gcd(G, dx * du * dy) > 1)
            all_kept += int(gcd(G, dx * du * dy) == 1)

            # Primitive normalization and simultaneous label reduction.
            d = dx // gcd(dx, G)
            e = du // gcd(du, G)
            f = dy // gcd(dy, G)
            assert gcd(d, e) == gcd(d, f) == gcd(e, f) == 1
            assert x % d == u % e == y % f == 0
            X, U, Y = x // d, u // e, y // f
            assert J * C % (G * e * f) == J * c % (G * d * f) == A % (G * d * e) == 0
            alpha = J * C // (G * e * f)
            beta = -J * c // (G * d * f)
            gamma = A // (G * d * e)
            assert alpha * X + beta * U + gamma * Y == 0
            divided += int(len({X, U, Y}) == 3 and min(d, e, f) > 1)
    assert loss and all_kept and divided
    print("rows", len(groups), "projected pairs", count)
    print("some loss", loss, "marks preserved", all_kept, "three reductions", divided)


if __name__ == "__main__":
    test()
