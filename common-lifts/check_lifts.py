"""Exact checks of signed integrals, prime switches, and corrected numerators."""

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, permutations
from math import gcd, isqrt, lcm


def primes(m):
    return [p for p in range(2, m + 1) if all(p % j for j in range(2, isqrt(p) + 1))]


def winner(v, m, speeds):
    # Check through the definition at the reduced center.
    u = v // gcd(v, m)
    return v == min(w for w in speeds if w % u == 0)


def cross(v, m):
    x, y, z = v
    i, j, k = m
    g = gcd(*v)
    return ((y * k - z * j) // g, (z * i - x * k) // g, (x * j - y * i) // g)


def lifted(v, m, q):
    x, y, z = v
    a, b, c = m
    assert gcd(q, x * y) == 1
    # Use the second speed for the inverse, with no inverse at the third.
    j = (-b * pow(y, -1, q)) % q
    assert (a + j * x) % q == (b + j * y) % q == 0
    return (a + j * x) // q, (b + j * y) // q, c + j * z


def switches(v, m, displacement, common, e0, speeds, stats):
    x, y, z = v
    candidates = [p for p in primes(e0) if not e0 % p]
    if not candidates:
        return
    p = max(candidates)
    if not displacement % (p * p) or not x * y % p:
        return
    assert common % p
    # Before the switch, p has an exact pair lift.
    i, j, l = lifted(v, m, p)
    assert l % p and winner(y, j, speeds)
    stats["old prime lifts"] += 1
    stats["third speed divisible by p before switch"] += z % p == 0
    for r in primes(common):
        if common % r or not x * y * z % r:
            continue
        ii, jj, ll = lifted(v, m, r)
        assert ll % r == 0
        for new in primes(r):
            if new == p or not x * y * z % new:
                continue
            target = (ii * new, jj * new, (ll // r) * new)
            after = cross(v, target)
            assert all(r * a == new * b for a, b in zip(after, cross(v, m)))
            assert gcd(*after) == common * new // r and gcd(*after) % p
            assert all(gcd(a, w) == gcd(b, w) for a, b, w in zip(target, m, v))
            i, j, l = lifted(v, target, p)
            assert l % p
            assert winner(y, j, speeds) and winner(z, l, speeds)
            assert abs(x * j - y * i) * p * r == displacement * gcd(x, y) * new
            stats["switch and pair lift"] += 1
            stats["strictly smaller replacement"] += new != r
            stats["third speed divisible by p after switch"] += z % p == 0


def relations(v, m, speeds, stats):
    x, y, z = v
    mx, my, mz = m
    g = gcd(x, y)
    X, Y = x // g, y // g
    signed = X * my - Y * mx
    sign = 1 if signed > 0 else -1
    d = abs(signed)
    c = cross(v, m)
    k = gcd(*c)
    a, b, ne = (-sign * t // k for t in c)
    e = -ne
    G = gcd(*v)
    u = g // G
    assert e % u == 0 and (e // u) * k == d
    assert a * x + b * y == e * z and a * mx + b * my == e * mz
    assert a * b * e != 0
    # Solve the affine relations on three different adjacent representatives.
    n0 = (-sign * pow(Y, -1, X)) % X
    for shift in (-2, 0, 1):
        nx = n0 + shift * X
        ny = (sign + Y * nx) // X
        assert X * ny - Y * nx == sign
        j = (mx - d * nx) // X
        assert (mx, my) == (d * nx + j * X, d * ny + j * Y)
        ell = a * nx + b * ny
        frac = F(g * mz - j * z, g * d)
        q = frac.denominator
        assert F(ell, e) == frac and gcd(ell, e // u) == 1
        assert q % (e // u) == 0 and e % q == 0 and u % (e // q) == 0
        assert ell == (e // q) * frac.numerator
        stats["affine primitive relations"] += 1
        stats["nonintegral translate at z"] += bool((j * z) % g)
        stats["cofactor above one"] += e > q
        stats["reduced denominator not dividing d"] += bool(d % q)
    switches(v, m, d, k, e // u, speeds, stats)
    for q in range(2, d + 1):
        if (
            d % q
            or gcd(q, k * x * y) > 1
            or any(q % (p * p) == 0 for p in primes(isqrt(q)))
        ):
            continue
        nx, ny, mz1 = lifted(v, m, q)
        assert gcd(q, mz1) == 1 and e % q == 0
        assert a * nx + b * ny == (e // q) * mz1
        assert abs(X * ny - Y * nx) * g == (e // q) * G * k
        assert winner(y, ny, speeds) and winner(z, mz1, speeds)
        stats["mixed lifts"] += 1
        stats["mixed composite lifts"] += q not in primes(q)
        stats["mixed discarded raw lifts"] += not winner(x, mx, speeds)


def hit_cells(n, speeds, stats):
    """Directly sweep original target times, using a bounded signed polynomial test."""
    unit = n * lcm(*speeds)
    endpoints = {0, unit}
    for v in speeds:
        for m in range(v):
            for sign in (-1, 1):
                endpoints.add(((n * m + sign) * (unit // (n * v))) % unit)
    totals = Counter()
    seen = set()
    for left, right in pairwise(sorted(endpoints)):
        raw = {}
        winners = set()
        for v in speeds:
            a = (v * (left + right) + unit) // (2 * unit)
            if abs(v * (left + right) - 2 * unit * a) * n > 2 * unit:
                continue
            raw[v] = a
            # Direct slower-speed check. Keep the numerator from the real lift.
            if not any(w < v and w * a % v == 0 for w in speeds):
                winners.add(v)
        if len(raw) < 2:
            continue
        val = F(2 * (right**3 - left**3) - 3 * unit**2 * (right - left), 3 * unit**3)
        stats["raw target cells"] += 1
        for x, y in permutations(raw, 2):
            g = gcd(x, y)
            sd = (x * raw[y] - y * raw[x]) // g
            if y not in winners or not sd:
                continue
            assert abs(sd) * n <= 2 * max(x, y) // g
            # F = 1_{y wins, distinct pair} (2*1_{x wins}-1)(2 {t}^2-1).
            totals[x, y, sd] += (1 if x in winners else -1) * n**2 * val
            for z in winners - {y}:
                if x * raw[z] == z * raw[x]:
                    continue
                v = (x, y, z)
                m = tuple(raw[w] for w in v)
                if (v, m) in seen:
                    continue
                seen.add((v, m))
                relations(v, m, speeds, stats)
    stats["original triple centers"] += len(seen)
    return totals


def affine(n, speeds, stats):
    assert n >= len(speeds)
    direct = hit_cells(n, speeds, stats)
    for x, y in permutations(speeds, 2):
        g = gcd(x, y)
        X, Y = x // g, y // g
        H = max(X, Y)
        R = F(H, n)
        ratio = F(min(X, Y), H)
        for sd in range(-int(2 * R), int(2 * R) + 1):
            if not sd:
                continue
            d = abs(sd)
            sign = sd // d
            v0 = max(x, y)
            level = sign if x > y else -sign
            lo = max(-R / d, (level - R / d) / ratio)
            hi = min(R / d, (level + R / d) / ratio)
            if lo >= hi:
                assert not direct[x, y, sd]
                continue
            expected = direct[x, y, sd]
            stats["positive signed integrals"] += expected > 0
            stats["negative signed integrals"] += expected < 0
            # At equal signed displacement compare three choices of adjacent lift.
            wy = (-sign * pow(Y, -1, X)) % X
            base = {}
            for shift in (0, 1, -3):
                nx = wy + shift * X
                ny = (sign + Y * nx) // X
                num0 = nx if x == v0 else ny
                transformed = F()
                slope = F(d, g * H**2)
                for j in range(g):
                    mx, my = d * nx + j * X, d * ny + j * Y
                    assert X * my - Y * mx == sd
                    alpha = F(d * num0, v0) + F(j, g)
                    tleft = alpha + slope * lo
                    tright = alpha + slope * hi
                    assert all(
                        n * abs(v * t - m) <= 1
                        for t in (tleft, tright)
                        for v, m in ((x, mx), (y, my))
                    )
                    offset = tleft // 1
                    assert tright <= offset + 1
                    alpha -= offset
                    # Integrate the quadratic in xi, including the sign and Jacobian.
                    integral = (
                        (2 * alpha**2 - 1) * (hi - lo)
                        + 2 * alpha * slope * (hi**2 - lo**2)
                        + F(2, 3) * slope**2 * (hi**3 - lo**3)
                    )
                    weight = int(winner(y, my, speeds)) * (
                        2 * int(winner(x, mx, speeds)) - 1
                    )
                    assert (weight != 0) == (
                        y == min(w for w in speeds if w * my % y == 0)
                    )
                    part = weight * integral * F(d, g) / R**2
                    transformed += part
                    if shift == 0:
                        base[j] = part
                    else:
                        assert base[(j + d * shift) % g] == part
                        stats["permuted translates"] += 1
                        stats["nonidentity translates"] += bool(d * shift % g)
                assert transformed == expected, (
                    n,
                    speeds,
                    x,
                    y,
                    sd,
                    expected,
                    transformed,
                )
                stats["affine signed identities"] += 1


def point_examples(stats):
    """Stay in P <= sqrt(N), including primes of the interval dividing r."""
    B, ratio = F(13, 2), F(10001, 10000)
    # Product intervals use limsup variance factor at most exp(10^-6)-1.
    assert 32 * B**2 / 999999 < (F(8, 17) - F(1, 3)) ** 2
    assert 1 / (4 * ratio**2) - 4 * B * (ratio - ratio**-2) > F(1, 5)

    def hit_map(speeds, step, den, threshold):
        result = {}
        for v in speeds:
            m = (2 * v * step + den) // (2 * den)
            if threshold * abs(v * step - den * m) <= den and winner(v, m, speeds):
                result[v] = m
        return result

    for n, p0, qmax, r in [
        (121, 11, 13, 121),
        (289, 17, 23, 323),
        (961, 31, 31, 961),
        (1681, 41, 17, 1763),
        (2500, 50, 5, 3127),
    ]:
        assert p0**2 <= n and n <= r <= 2 * n + 1 and r % 2
        den = 2 * p0 * n * qmax * r + 2
        x, y = den + r, den - r
        considered = [p for p in primes(2 * p0 - 1) if p >= p0 and (x * y) % p]
        labels = {}
        for p in considered:
            if not r % p:
                assert y % p and not 2 * r % p
                stats["excluded divisors of r"] += 1
                continue
            (a,) = [
                a
                for a in range(1 - (p - 1) // 2, (p + 1) // 2 + 1)
                if not (y + 2 * r * a) % p
            ]
            labels[p] = (y + 2 * r * a) // p
        assert labels and len(labels) == len(set(labels.values()))
        speeds = [x, y, *labels.values()]
        for q in range(1, qmax + 1):
            assert hit_map(speeds, 1, den, p0 * q * n) == {x: 1, y: 1}
            for p, z in labels.items():
                assert hit_map(speeds, p, den, q * n) == {x: p, y: p, z: 1}
                stats["local prime winner lists"] += 1


def main():
    stats = Counter()
    point_examples(stats)
    for n, speeds in [
        (11, (7, 14, 17, 39, 42, 55, 79, 91, 115, 136, 208)),
        (13, (11, 14, 25, 31, 45, 71, 92, 111, 152, 173, 245, 276, 305)),
        (13, (5, 17, 34, 53, 75, 111, 143, 219, 323, 340, 368, 397, 506)),
    ]:
        affine(n, speeds, stats)
    print("\n".join(f"{name} {stats[name]}" for name in sorted(stats)))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
