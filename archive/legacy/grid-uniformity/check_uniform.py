"""Finite diagnostics for the marked-grid uniformity arguments."""

from fractions import Fraction as F
from itertools import product
from math import factorial, gcd


def cube_total(values, steps):
    if not steps:
        return sum(values)
    size = len(values)
    return sum(
        cube_total(
            [v * values[(j + h) % size] for j, v in enumerate(values)], steps[1:]
        )
        for h in range(0, size, steps[0])
    )


def check_cubes():
    count = 0
    for size in range(2, 15):
        for base in (2, 3):
            values = [((j * j + base * j + size) % 7) - 3 for j in range(size)]
            for r in range(1, 4):
                raw = cube_total(values, [1] * r)
                assert raw >= 0
                for step in range(2, size + 1):
                    if size % step:
                        continue
                    last = raw
                    for pos in range(1, r + 1):
                        axes = [step] * pos + [1] * (r - pos)
                        new = cube_total(values, axes) * step**pos
                        assert new >= last
                        last = new
                        count += 1
    return count


def check_arcs():
    count = 0
    for d in range(1, 37):
        for s in range(d):
            g = gcd(d, s)
            c = pow(s // g, -1, d // g)
            for start in range(d):
                steps = {
                    t: ((c * (t - start)) % d) // g
                    for t in range(d)
                    if (t - start) % g == 0
                }
                for length in range(1, d // g + 1):
                    actual = {x for x, n in steps.items() if n < length}
                    required = {(start + j * s) % d for j in range(length)}
                    assert actual == required
                    count += 1
    return count


def check_differences():
    count = 0
    for d in range(2, 14):
        for r in range(1, 5):
            values = [(n**r + 7 * n ** (r - 1) + 2) % d for n in range(d)]
            for hs in product(range(d), repeat=r - 1):
                f = values
                coeff = factorial(r)
                for h in hs:
                    f = [(f[(n + h) % d] - f[n]) % d for n in range(d)]
                    coeff *= h
                assert all((f[n] - f[0] - coeff * n) % d == 0 for n in range(d))
                count += 1
    return count


def check_projection():
    count = 0
    for d in range(1, 49):
        for g in range(1, 11):
            for scale in (1, 2, 7, 30):
                q = d // gcd(d, g)
                period = 17 * d
                for phase in (0, 1, d, 3 * d + 1):
                    dist = []
                    for h in range(d):
                        z = (phase + 17 * h * g * scale) % period
                        dist.append(min(z, period - z))
                    for radius in (0, d // 2, 2 * d):
                        n = sum(int(v <= radius) for v in dist)
                        assert n * period * q <= d * (
                            2 * radius * q + gcd(q, scale) * period
                        )
                        count += 1
    return count


def check_masks():
    total = 0
    groups = (
        ((1, 0), (1, 3, 5)),
        ((0, 1), (2, 3, 6)),
        ((1, 1), (1, 5, 10)),
        ((-2, 1), (2, 4, 5)),
    )
    for a in range(5, 113):
        scales = [x + a * y for (x, y), _ in groups]
        entries = [
            (b * scale, idx, b)
            for idx, (scale, (_, multipliers)) in enumerate(zip(scales, groups))
            for b in multipliers
        ]
        if len({v for v, _, _ in entries}) < len(entries):
            continue
        for v, i, b in entries:
            local = [c for c in groups[i][1] if c < b]
            old = [w for w, j, _ in entries if w < v and j == i]
            other = [w for w, j, _ in entries if w < v and j != i]
            losses = 0
            for n in range(v):
                kept = all(n * c % b for c in local)
                assert kept == all(n * w % v for w in old)
                losses += kept and any(n * w % v == 0 for w in other)
                total += 1
            assert losses <= sum(gcd(v, w) for w in other)
    return total


def check_columns():
    count = 0
    for step, shift, shear in product(
        range(1, 7), (F(0), F(-1, 3), F(5, 7)), (F(0), F(3, 2))
    ):
        for j, n in product(range(-7, 8), range(-2, 3)):
            N = 13
            theta = F(13, 41)
            x = F(step * j, N)
            z = N * (step * j * theta + n + shift * j)
            expected = F(j, N), N * ((step * theta + shift + shear / N**2) * j + n)
            assert (x / step, z + shear * x / step) == expected
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization for assertion checks")
    for title, run in (
        ("cube subgroup comparisons", check_cubes),
        ("cyclic progressions", check_arcs),
        ("finite differences", check_differences),
        ("translated subgroup bounds", check_projection),
        ("specialized numerator masks", check_masks),
        ("column identities", check_columns),
    ):
        print(title, run())
