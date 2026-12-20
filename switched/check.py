"""Check the arithmetic of the change of displacement on finite systems."""

from collections import Counter
from itertools import product
from math import gcd


def systems():
    for G, ub, uc, h in product((1, 2, 3, 5), (1, 2, 3), (1, 2, 3), (5, 7, 11)):
        if gcd(ub, uc) > 1:
            continue
        x = G * ub * uc * h
        for Y, beta, B, kappa in product((1, 2, 3, 4), (1, 2), (13, 17), (1, -2)):
            y = G * uc * Y
            b = ub * beta * B
            c0 = uc * kappa
            if gcd(x, y) != G * uc or gcd(x, B) > 1:
                continue
            records = []
            for M, Z in product((19, 23, 29, 31), range(1, uc * h)):
                c = c0 * M
                z = G * ub * Z
                if gcd(z, B) > 1 or gcd(x, z) != G * ub:
                    continue
                a, r = divmod(-b * y - c * z, x)
                if r or not a or gcd(a, b, c) > 1:
                    continue
                assert gcd(x, y, z) == G and a * x + b * y + c * z == 0
                records.append((a, c, z))
            if len(records) >= 2:
                yield x, y, b, B, c0, records


def lifting(x, y, b, B, c0, first, second, d, stats):
    a, c, z = first
    aa, cc, zz = second
    delta = a - aa
    gamma = gcd(x, z)
    assert gamma == gcd(x, zz)
    X, Z, ZZ = x // gamma, z // gamma, zz // gamma
    G = gcd(x, y, z)
    ub = gamma // G
    M = cc // c0
    if not delta or gcd(M, x * z) > 1:
        return
    assert delta * x + c * z - cc * zz == 0
    assert delta % gcd(Z, ZZ) == 0
    Q = pow(X, -1, Z)
    P = (Q * X - 1) // Z
    beta = b // ub // B
    J = -beta * B * d
    Jnew = -beta * cc * d
    assert Jnew * B == cc * J
    images = Counter()

    for l in range(gamma):
        oi = P * J + X * l
        oj = Q * J + Z * l
        assert X * oj - Z * oi == J
        ny, r = divmod(-a * oi - c * oj, b)
        if r:
            continue
        assert (x * ny - y * oi) == G * c * d
        ll = (cc * pow(B, -1, gamma) * l) % gamma
        images[ll] += 1
        ni = P * Jnew + X * ll
        nj = Q * Jnew + Z * ll
        nk, r = divmod(delta * ni + c * nj, cc)
        assert not r
        assert X * nj - Z * ni == Jnew
        assert cc * (X * nk - ZZ * ni) == c * Jnew
        assert cc * (Z * nk - ZZ * nj) == -delta * Jnew
        assert gcd(x, z, zz) == gamma
        stats["lifts"] += 1
        stats["shared"] += gamma > 1
        stats["negative"] += Jnew < 0
        for old, new, label in ((oi, ni, x), (oj, nj, z)):
            assert (B * new - cc * old) % label == 0
            denold = label // gcd(old, label)
            dennew = label // gcd(new, label)
            assert denold % dennew == 0
            assert c0 % (denold // dennew) == 0
            stats["rank"] += dennew < denold
    assert max(images.values(), default=0) <= abs(c0)
    stats["multiple"] += max(images.values(), default=0) > 1


def main():
    stats = Counter()
    for x, y, b, B, c0, records in systems():
        stats["systems"] += 1
        for first, second in product(records, repeat=2):
            if first == second:
                continue
            for d in (-3, 1, 2):
                lifting(x, y, b, B, c0, first, second, d, stats)
        for q in (5, 7, 11):
            if any(c % q == 0 for _, c, _ in records):
                continue
            eligible = [(i, r) for i, r in enumerate(records, 1) if r[2] % q]
            weight = sum(i for i, _ in eligible)
            matches = 0
            for (i, (a, c, z)), (j, (aa, cc, zz)) in product(eligible, repeat=2):
                if (a - aa) % q:
                    continue
                matches += i * j
                if a == aa:
                    continue
                U = gcd(z, zz) // gcd(x, z, zz)
                reduced = abs(a - aa) // gcd(a - aa, c, cc)
                assert reduced % (q * U) == 0
                stats["divisors"] += 1
            assert q * matches >= weight * weight
            stats["cauchy"] += 1
    for key in (
        "systems",
        "lifts",
        "shared",
        "negative",
        "rank",
        "multiple",
        "cauchy",
        "divisors",
    ):
        assert stats[key] > 0, key
        print(key, stats[key])


if __name__ == "__main__":
    main()
