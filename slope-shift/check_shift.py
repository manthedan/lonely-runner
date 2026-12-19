"""Exact arithmetic checks for the change of reference speed."""

from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def congruences():
    # Loss, private moduli and norm exponents in units 1/n.
    # A level of each prime may occur at a single slot, a pair or all three.
    n = 9
    patterns = checks = axes = tied = 0
    for H in range((2 * n + 2) // 3, n + 1):
        for a in product(range(H + 1), repeat=3):
            A = max(a)
            budget = 3 * H - 2 * n - sum(a) + A
            if budget < 0:
                continue
            for common in range(budget // 2 + 1):
                rem = budget - 2 * common
                for u in product(range(rem + 1), repeat=3):
                    if sum(u) > rem:
                        continue
                    # u[i] belongs to the pair missing slot i.
                    b = [a[i] + common + sum(u) - u[i] for i in range(3)]
                    if max(b) > H:
                        continue
                    B = sum(a) - A + 2 * common + sum(u)
                    e = 3 * H - 2 * n - B
                    assert 0 <= e <= H - B
                    assert sum(b) <= 2 * B + A
                    patterns += 1
                    target = 2 * n + B + A

                    def doubled_norm(i, b=b, H=H, e=e):
                        # Three alternatives in (6), including the rank
                        # improvement in the zero-exponent box.
                        loss = b[i]
                        top = 2 * n + 2 * loss - (H - loss)
                        if not e:
                            top = min(top, 2 * (n - 2 * (H - loss) + loss))
                        return max(
                            2 * (e + n - H + 2 * loss),
                            e + n + 2 * loss,
                            top,
                        )

                    for i, l in combinations(range(3), 2):
                        k = 3 - i - l
                        if max(b[i], b[l]) > b[k]:
                            continue
                        assert max(b[i], b[l]) <= B
                        val = doubled_norm(i) + doubled_norm(l)
                        assert val <= 2 * target
                        if val == 2 * target:
                            assert H == n and A == B and b == [B] * 3
                            if B:
                                short = a.index(A)
                                assert sum(a) == A
                                assert not common and u[short] == B
                                assert 2 * n + B < 2 * (target - n - B)
                                tied += 1
                        checks += 1
                    # Pick a first-axis slot among a permissible tied pair.
                    for i in range(3):
                        if b[i] > sorted(b)[1]:
                            continue
                        k, l = sorted(
                            (j for j in range(3) if j != i),
                            key=lambda j: -a[j],
                        )
                        bnew = a[l] + common + u[i]
                        assert bnew <= B
                        assert b[i] + bnew == B + A - a[k]
                        for t1 in range(n + 1):
                            t2 = min(t1, n - t1)
                            val = e + t1 + b[i] + max(t2 + bnew, n - H + 2 * bnew)
                            assert val <= target
                            if val == target:
                                assert H == n
                                if B:
                                    assert t1 == n and a[k] == 0
                                    assert b[i] == A and u[i] == B
                                    assert e + 2 * B < target
                                else:
                                    assert A == 0
                            axes += 1
    assert min(checks, axes, tied) > 0
    print(
        "loss patterns, two-slot norms, overlap ties, axis tests",
        patterns,
        checks,
        tied,
        axes,
    )


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def moving():
    projections = transported = cleared = large = 0
    for b in [(2, 3), (1, -1, 2), (1, 2, 2, 3)]:
        # b primitive, C = v/gamma. The first coordinate gives a
        # fixed triangular presentation if b[0] = 1.
        d = len(b)
        for C in range(2, 11):
            for u in product(range(-1, 2), repeat=d):
                new = C + dot(b, u)
                if new <= 0:
                    continue
                for j in product(range(-2, 3), repeat=d):
                    h = dot(b, j)
                    if h % C == 0:
                        k = h // C
                        image = tuple(x + k * y for x, y in zip(j, u))
                        assert dot(b, image) == k * new
                        assert tuple(x - k * y for x, y in zip(image, u)) == j
                        projections += 1
                    # Dual pullback of j + b*i/new. Work after
                    # multiplying by C*new to avoid any rounding.
                    for i in (0, 1):
                        x = tuple(new * s + i * z for s, z in zip(j, b))
                        left = tuple(C * s + dot(u, x) * z for s, z in zip(x, b))
                        right = tuple(
                            new * (C * s + (i + dot(u, j)) * z) for s, z in zip(j, b)
                        )
                        assert left == right
                        transported += 1
                    if gcd(*j) != 1:
                        continue
                    # Test j/L in Z^d + Z*b/C. Primitivity forces L|C.
                    for L in (2, 3, 4, 6):
                        ok = any(
                            all(
                                (C * s - L * t * z) % (L * C) == 0 for s, z in zip(j, b)
                            )
                            for t in range(C)
                        )
                        if ok:
                            assert C % L == 0
                            assert all(
                                (j[p] * b[q] - j[q] * b[p]) % L == 0
                                for p, q in combinations(range(d), 2)
                            )
                            large += 1
                        cleared += 1
    assert min(projections, transported, cleared, large) > 0
    print(
        "primal, dual, divisor tests, surviving",
        projections,
        transported,
        cleared,
        large,
    )


def incidences():
    # For weighted points, draw all projected lines for normals of
    # bounded height, and recover the multiplicity-layer count.
    tests = largest = 0
    pts = [(i, j) for i, j in product(range(-4, 5), repeat=2)]
    for radius in range(1, 9):
        lines = {}
        direct = 0
        for x, y in product(range(-radius, radius + 1), repeat=2):
            if not x and not y:
                continue
            z = gcd(x, y) * (-1 if x < 0 or x == 0 and y < 0 else 1)
            for b in range(-2 * radius, 2 * radius + 1):
                if b % z:
                    continue
                line = x // z, y // z, b // z
                lines[line] = lines.get(line, 0) + 1
                direct += sum((1 + abs(i)) for i, j in pts if x * i + y * j == b)
        count = {
            l: sum(1 + abs(i) for i, j in pts if l[0] * i + l[1] * j == l[2])
            for l in lines
        }
        layered = sum(
            count[l]
            for k in range(1, max(lines.values()) + 1)
            for l in lines
            if lines[l] >= k
        )
        assert direct == layered
        assert max(lines.values()) == 2 * radius
        tests += len(lines)
        largest = max(largest, direct)
    print("distinct lines across tests, largest incidence weight", tests, largest)


congruences()
moving()
incidences()
