"""Integer and rational checks for the wider interval argument."""

from fractions import Fraction
from itertools import product
from math import gcd, prod

DIRECTIONS = ((1, 1, 1), (2, 3, 5), (6, 10, 9), (15, 6, 10), (4, 8, 5))


def bezout(x, y):
    if not y:
        return 1, 0
    b, a = bezout(y, x % y)
    return a, b - (x // y) * a


def parameters(u):
    d = gcd(u[0], u[1])
    a, b = bezout(u[0], u[1])
    s, t = bezout(d, u[2])
    assert a * u[0] + b * u[1] == d and s * d + t * u[2] == 1
    return d, a, b, s, t


def transform(u, coeff, point):
    d, a, b, s, t = coeff
    x, y, z = point
    nu = a * x + b * y
    q = (u[0] * y - u[1] * x) // d
    w = s * nu + t * z
    r = d * z - u[2] * nu
    assert x == u[0] // d * nu - b * q
    assert y == u[1] // d * nu + a * q
    assert nu == d * w - t * r and z == s * r + u[2] * w
    return w, q, r


def cross_product(x, y):
    return tuple(x[i] * y[j] - y[i] * x[j] for i, j in [(1, 2), (2, 0), (0, 1)])


def check_transform():
    cases = ordered = 0
    for u in DIRECTIONS:
        coeff = parameters(u)
        d, a, b, _, _ = coeff
        assert transform(u, coeff, u) == (1, 0, 0)
        for offsets in product(range(-4, 5), repeat=3):
            v = tuple(43 * s + r for s, r in zip(u, offsets, strict=True))
            w, q, r = transform(u, coeff, v)
            assert gcd(*v) == gcd(w, q, r)
            if q > 0:
                condition = v[0] * u[2] <= v[2] * u[0] and v[2] * u[1] <= v[1] * u[2]
                by_interval = (
                    -d * b * q * u[2] <= r * u[0] and r * u[1] <= d * a * q * u[2]
                )
                assert condition == by_interval
                ordered += condition
            for step in range(1, 22):
                nums = tuple((step * speed + 11) // 23 for speed in v)
                _, n_q, n_r = transform(u, coeff, nums)
                det = sum(x * y for x, y in zip(u, cross_product(v, nums), strict=True))
                assert det == q * n_r - r * n_q
                cases += 1
    return cases, ordered


def check_trace():
    cases = kept = 0
    for modulus in range(1, 24):
        tau = sum(modulus % i == 0 for i in range(1, modulus + 1))
        for b in range(modulus):
            total = 0
            for j in range(modulus):
                units = [u for u in range(modulus) if gcd(u * (u + j), modulus) == 1]
                common = gcd(b * j, modulus)
                small = modulus // common
                surviving = 0
                for u, v in product(units, repeat=2):
                    coef = b * (
                        pow(u, -1, modulus)
                        - pow(u + j, -1, modulus)
                        - pow(v, -1, modulus)
                        + pow(v + j, -1, modulus)
                    )
                    test = (u - v) * (u + v + j) % small == 0
                    assert (coef % modulus == 0) == test
                    surviving += test
                    cases += 1
                assert surviving <= 2 * modulus * tau * common
                total += surviving
            assert total <= 2 * modulus**2 * tau**2 * gcd(b, modulus)
            kept += total
    return cases, kept


def check_crt():
    cases = split = 0
    for u in DIRECTIONS:
        d, _, _, s, t = parameters(u)
        for q, nu, z in product(range(1, 91), range(13, 27), range(5, 19)):
            w = s * nu + t * z
            r = d * z - u[2] * nu
            c = gcd(r, q)
            if gcd(w, c) != 1:
                continue
            modulus = q // c
            h = r // c
            good = modulus
            while (factor := gcd(good, d * u[2])) > 1:
                good //= factor
            bad = modulus // good
            nu0, z0 = nu % (c * bad), z % (c * bad)
            y = u[2] * ((nu - nu0) // c)
            z_new = (d * z0 - u[2] * nu0) // c + d * ((z - z0) // c)
            assert z_new - y == h
            coeff = (z - nu) * q + z + 3
            whole = coeff * w * pow(h, -1, modulus)
            part_bad = coeff * w * pow(h * good, -1, bad)
            affine = nu0 + c * pow(u[2], -1, good) * y
            part_good = (
                coeff
                * pow(bad * d, -1, good)
                * (affine * pow(z_new - y, -1, good) + t * c)
            )
            assert (whole - good * part_bad - bad * part_good) % modulus == 0
            split += bad > 1 and good > 1
            cases += 1
    return cases, split


def check_mesh():
    periods = lifts = 0
    for q, r in product(range(1, 19), range(-8, 10)):
        c = gcd(q, r)
        modulus = q // c
        h = r // c
        n = 11
        for w, ell, error in product(
            range(19, 26), (-2, -1, 1, 2), (Fraction(-15, 4), Fraction(1, 2))
        ):
            if gcd(w, c) != 1:
                continue
            m0 = -ell * pow(h, -1, modulus) % modulus
            branches = {}
            for j in range(-2, c + 2):
                n_q = m0 + j * modulus
                time = (n_q + error / n) / q
                if not 0 <= time < 1:
                    continue
                n_r, rem = divmod(ell + h * n_q, modulus)
                assert rem == 0 and q * n_r - r * n_q == c * ell
                assert n * (r * time - n_r) == (r * error - n * c * ell) / q
                branches[w * j % c] = (j, time)
            assert len(branches) == c
            periods += 1
            for i in range(-3, 4):
                j, time = branches[i % c]
                n_w = (w * j - i) // c
                scaled = n * (w * time - n_w)
                assert c * scaled * modulus == n * (i * modulus + w * m0) + w * error
                lifts += 1
    return periods, lifts


def check_lifts():
    cases = 0
    for v, w in product(range(1, 34), repeat=2):
        div = gcd(v, w)
        for r in range(-6, 7):
            choices = [i for i in range(v) if (w * i - div * r) % v == 0]
            assert len(choices) == div
            for factor in range(1, v + 1):
                if v % factor:
                    continue
                e = gcd(factor, v // div)
                actual = sum(i % factor == 0 for i in choices)
                assert actual == (0 if r % e else div * e // factor)
                cases += 1
    return cases


def check_anchor():
    cases = 0
    for anchor, x, y, z in product(range(1, 16), repeat=4):
        common = gcd(x, y, z)
        denominators = tuple(anchor // gcd(anchor, v) for v in (x, y, z))
        sx, sy, sz = (prod(denominators) * v // anchor for v in (x, y, z))
        assert all(prod(denominators) * v % anchor == 0 for v in (x, y, z))
        assert gcd(sx, sy, sz) * anchor == prod(denominators) * common
        wx = gcd(y, z) // common
        first, second, third = denominators
        for modulus in (1, 4, 6, 15):
            outside = first // gcd(first, modulus)
            pair_y = gcd(first, second)
            pair_z = gcd(first, third)
            outside_y = pair_y // gcd(pair_y, modulus)
            outside_z = pair_z // gcd(pair_z, modulus)
            assert outside <= wx * outside_y * outside_z
            cases += 1
    return cases


def check_multiplier():
    cases = 0
    # Any common divisor s of the first component of the primitive
    # normal must divide the pair displacement times the shared factor.
    for x, y, z in product(range(2, 19), repeat=3):
        common = gcd(x, y, z)
        pair_div = gcd(y, z)
        shared = pair_div // common
        for i in range(1, 10):
            nums = tuple((s * i + 5) // 11 for s in (x, y, z))
            normal = cross_product((x, y, z), nums)
            if 0 in normal:
                continue
            content = gcd(*normal)
            first = abs(normal[0]) // content
            displacement = -normal[0] // pair_div
            assert shared * abs(displacement) == (content // common) * first
            for divisor in range(1, first + 1):
                if first % divisor == 0:
                    reduced = divisor // gcd(divisor, shared)
                    assert displacement % reduced == 0
                    assert abs(displacement) >= reduced
                    cases += 1
    return cases


def check_powers():
    delta = Fraction(1, 100)
    margin = Fraction(1, 200)
    bad_pairs = delta - Fraction(1, 20)
    phase = -Fraction(1, 4) + Fraction(1, 20) + Fraction(25, 4) * delta
    assert max(-delta, delta + bad_pairs, delta + phase) < -margin
    assert 3 * Fraction(1, 10000) < margin
    upper = Fraction(12, 1000)
    assert (
        max(
            upper - Fraction(1, 20),
            -Fraction(1, 4) + Fraction(1, 20) + Fraction(25, 4) * upper,
        )
        + delta
        < -margin
    )
    return bad_pairs, phase


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print("Transforms and ordered triples", check_transform())
    print("Trace congruences and surviving terms", check_trace())
    print("Inverse phases and nontrivial CRT splits", check_crt())
    print("Mesh periods and lifted points", check_mesh())
    print("Pair restrictions", check_lifts())
    print("Anchor denominator checks", check_anchor())
    print("Opposite multiplier tests", check_multiplier())
    print("Exceptional pair and phase exponents", check_powers())
