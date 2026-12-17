"""Integer sample checks of successor locations, congruences and collisions."""

from math import gcd


def split(n):
    assert n % 3 == 0
    c = n // 3
    H = 7 * c
    ni, nj, nk, n1, n2 = 0, 0, 0, 0, 0
    for q in range(2 * n - c + 1, 2 * n):
        if gcd(q, 6) != 1:
            continue
        targets = set()
        s = 2 * n - q
        for h in range(c + 1, c + s):
            if gcd(q, h) != 1:
                continue
            if h > n - 2 * s:
                nj += 1
                assert H < 2 * q - h < 3 * n
                if 2 * (q - h) < H:
                    assert n - 2 * s < q - 2 * h < c + s
            if gcd(q + h, 6) != 1:
                continue
            in_i = 5 * h > 2 * n - 3 * s and 12 * h < 5 * n - 6 * s
            in_k = 12 * h > 5 * n - 3 * s and 2 * h < n - s
            assert int(in_i) + int(in_k) + (h > n - 2 * s) <= 1
            if 12 * h > 5 * n - 3 * s and 2 * h > n - s and 2 * h < n and h < n - 2 * s:
                assert 3 * h < q and 6 * h < 5 * n - 6 * s
                assert 5 * (n + h) > 3 * (q + h) and 3 * (n + h) < 2 * (q + h)
                assert 2 * q - 2 * h > H
                assert min(2 * h, q - 2 * h) > c + s
                root = min(2 * h, q - 2 * h)
                assert root not in targets
                targets.add(root)
                if 4 * h < q:
                    n1 += 1
                    r = q - 3 * h
                    assert r % 2 and r > c and 2 * r < q and r not in targets
                    targets.add(r)
                    X, Y = 2 * h, r
                    assert 4 * Y + 3 * X < 5 * n and X + Y > n and 2 * X + 2 * Y > H
                    E = 2 * q - 4 * h
                    e1 = min(s, 6 * s - 2 * c, 2 * n - 6 * s)
                    assert 2 * n - e1 < E < 2 * n and E % 3 and (E - 2 * q) % 8 == 0
                else:
                    n2 += 1
                    assert 9 * 2 * h > 7 * n
                    E = 4 * h
                    e2 = max(0, 2 * c - 4 * s, 8 * s - 2 * n)
                    assert q < E < 2 * n - e2 and E % 8 == 0 and (E + q) % 3
            if in_i or in_k:
                ni += in_i
                nk += in_k
                assert H - h < 4 * (n - h)
                assert 2 * c < 2 * h and 4 * h < q
                assert c + s < q - 3 * h and 2 * (q - 3 * h) < q
                for row in (2 * h, q - 3 * h):
                    assert gcd(q, row) == 1
                    assert row not in targets
                    targets.add(row)
                    assert row > 2 * c or row % 2
                assert 2 * q - 3 * h > H
                assert 2 * (n + h) > q + h
                assert 3 * (n + h) < 2 * (q + h)
                X, Y = 2 * h, q - 3 * h
                assert gcd(X, Y) == 1
                assert 2 * X + 3 * Y < 4 * n
                if in_i:
                    assert X + 2 * Y > H
                else:
                    assert 2 * n < X + 2 * Y < H - s
                    assert 2 * X + 2 * Y > H and X + 3 * Y > H
    return ni, nj, nk, n1, n2


def partners(n):
    c = n // 3
    H = 7 * c
    lo = hi = triples = 0
    for q in range(2 * n - c + 1, 2 * n):
        if gcd(q, 210) != 1:
            continue
        s = 2 * n - q
        ell = max(0, min(s - n // 6, n // 2 - 2 * s))
        rp = max(min(12 * s, n - 3 * s), 8 * ell)
        assert 15 * rp <= 12 * n and rp <= 12 * s and rp <= 6 * (c - s)
        targets = set()
        for h in range(c + 1, c + s):
            if gcd(q, h) != 1 or gcd(q + h, 6) != 1 or h >= n - 2 * s:
                continue
            i = 5 * h > 2 * n - 3 * s and 12 * h < 5 * n - 6 * s
            belt = 12 * (h - c) > rp and 2 * h < n
            if i or (belt and 4 * h < q):
                root = q - 3 * h
                assert root > c and 2 * root < q and root % 2 and root not in targets
                targets.add(root)
                triples += 1
            if not i and not belt:
                if 2 * h < n:
                    lo += 1
                    r = h - c
                    assert 12 * r <= rp and 4 * r < c
                    assert 2 * n + 2 * r <= H - s
                elif 2 * h > n:
                    hi += 1
                    r = h - n // 2
                    assert r < ell and 2 * n - 4 * r >= q
                    assert 3 * r < n // 6 and 3 * h < q and 6 * h < 5 * n - 6 * s
                    assert 5 * (n + h) > 3 * (q + h) and 3 * (n + h) < 2 * (q + h)
            root = min(2 * h, q - 2 * h)
            assert root > c + s and root not in targets and (root > 2 * c or root % 2)
            targets.add(root)
    return lo, hi, triples


def uniform(n):
    c = n // 3
    H = 7 * c
    rows = 0
    for q in range(2 * n - c + 1, 2 * n):
        if gcd(q, 210) != 1:
            continue
        s = 2 * n - q
        t = min(s, 2 * c - 2 * s)
        targets = set()
        for h in range(c + 1, c + t):
            if gcd(q, h) != 1 or gcd(q + h, 6) != 1:
                continue
            rows += 1
            assert 3 * h < q and 6 * h < 5 * n - 6 * s
            assert 2 * (n + h) > q + h and 3 * (n + h) < 2 * (q + h)
            assert 2 * q - 3 * h > H or 5 * (n + h) > 3 * (q + h)
            assert 2 * q - 2 * h > H
            root = min(2 * h, q - 2 * h)
            assert root > c + s and root not in targets and (root > 2 * c or root % 2)
            targets.add(root)
            r = h - c
            if r * 17 > 6 * t:
                y = 17 * r - 6 * t
                assert 0 < y < 11 * s and 11 * (2 * r - c) < y < 11 * r
            else:
                assert 17 * (c - 2 * r) >= 3 * n
    assert 17 * 22 == 11 * (24 + 6 + 4)
    assert (816 - 11) * 24 * 34 == 23 * 35 * 816
    return rows


def odd(n):
    c = n // 3
    H = 7 * c
    triples = retained = exceptions = 0
    for q in range(2 * n - c + 1, 2 * n):
        if gcd(q, 6) != 1:
            continue
        s = 2 * n - q
        charges = set()
        targets = set()
        t = min(s, 2 * c - 2 * s)
        for h in range(c + 1, c + t):
            if gcd(q, h) == gcd(q + h, 6) == 1:
                targets.add(min(2 * h, q - 2 * h))
        for h in range(c + 1, c + s):
            if gcd(q, h) != 1:
                continue
            value = q + h if h <= n - 2 * s else 2 * (q - h)
            if value <= H:
                assert value > 2 * n and value not in charges
                charges.add(value)
            if gcd(q + h, 6) == 1 and 5 * n - 3 * s < 12 * h and 2 * h < n - s:
                value = 2 * q - 4 * h
                assert value > 2 * n and value not in charges
                charges.add(value)
        for u in range(1, s, 2):
            if (
                gcd(q, u) != 1
                or (q - u) % 4 == 0
                and 9 * u > 4 * n - 9 * s
                and 9 * u < 15 * s - 2 * n
            ):
                continue
            w = (q - u) // 2
            h = (q + u) // 2
            assert 2 * c < w < h < n and 9 * h > 7 * n
            hit = any(
                e * u < 4 * (c + t) - q and (u + e * q) % 8 == 0 and (u - e * q) % 3
                for e in [-1, 1]
            )
            assert bool(hit) == (w in targets)
            if hit:
                exceptions += 1
            else:
                retained += 1
            if 9 * w < 7 * n:
                assert 3 * w not in charges
                charges.add(3 * w)
                triples += 1
    return triples, retained, exceptions


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    n = 3000

    print("Split pairs in I, J, K and the two even ranges", split(n), "at N =", n)

    print(
        "Odd third positions, retained partner labels and exceptions",
        odd(n),
        "at N =",
        n,
    )
    print("Partner rows low, high and remaining triples", partners(n), "at N =", n)
    print("Uniform partner rows", uniform(n), "at N =", n)
