"""Exact checks for assigned cycles, moves, shifted counts and degree bounds."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import gcd, prod

LABELS = (7, 11, 13, 17, 19, 23, 29, 31)


def numerators(a, d, labels):
    b = [a]
    for q, h in zip(labels[::2], labels[1::2], strict=True):
        b.append(b[-1] * q * pow(h, -1, d) % d)
    assert b[4] == a
    return b[:-1]


def determinant(labels):
    return abs(prod(labels[::2]) - prod(labels[1::2]))


def records(u, d, e):
    # Compute the two equations from the four leg branches.
    c = []
    for i, (q, h) in enumerate(zip(e[::2], e[1::2], strict=True)):
        z = u[(i + 1) % 4]
        t, rem = divmod(q * u[i] - h * z, d)
        assert rem == 0
        c.append(t)
    a, b = e[0] * e[2], e[1] * e[3]
    aa, bb = e[7] * e[5], e[6] * e[4]
    w, ww = e[2] * c[0] + e[1] * c[1], -e[5] * c[3] - e[6] * c[2]
    det = a * bb - aa * b
    i, j = bb * w - b * ww, aa * w - a * ww
    assert i * d == u[0] * det and j * d == u[2] * det
    assert abs(det) == determinant(e) == d * gcd(det, i, j)
    return c


def verify_move(e, d, r, p, a, noise):
    # Represent actual coordinates over d*scale, assigned ones over d.
    scale = 10**7
    den = d * scale
    u = numerators(a, d, e)
    c = records(u, d, e)
    actual = [z * scale + eps for z, eps in zip(u, noise, strict=True)]
    changed = 0
    for m, other in ((p, r), (r, p)):
        x = [m * z % d for z in u]
        k = records(x, d, e)
        L = [m * z // d for z in u]
        for i, (q, h) in enumerate(zip(e[::2], e[1::2], strict=True)):
            j = (i + 1) % 4
            assert m * actual[i] // den == L[i]
            xx = m * actual[i] % den
            xj = m * actual[j] % den
            y = other * actual[i] % den
            assert other * xx % den == m * y % den
            # The two digits are reconstructed by CRT from the common bin.
            K, KK = other * xx // den, m * y // den
            M = K + other * ((KK - K) * pow(other, -1, m) % m)
            assert (M - K) // other == L[i]
            assert other * x[i] - m * (other * u[i] % d) == (K - KK) * d
            assert x[i] * pow(m, -1, d) % d == u[i]
            assert m * c[i] == k[i] + q * L[i] - h * L[j]
            assert q * xx // den - h * xj // den == k[i]
            assert abs(q * xx - h * xj - k[i] * den) < scale
            changed += L[i] != L[j]
    return changed


def moves():
    cases = strict = proper = skipped = changed = 0
    for even in combinations(LABELS, 4):
        odd = sorted(set(LABELS) - set(even))
        labels = tuple(z for pair in zip(even, odd, strict=True) for z in pair)
        determinant_size = determinant(labels)
        for m in (1, 2, 3, 4, 5, 6, 8):
            d, rem = divmod(determinant_size, m)
            if rem or d < 2:
                continue
            for r, p in ((37, 41), (43, 47)):
                if gcd(r * p, determinant_size) > 1:
                    skipped += 1
                    continue
                for a in (1, d // 3, d - 1):
                    if gcd(a, d) > 1:
                        continue
                    for eps in ((0, 0, 0, 0), (0, 1, -1, 0), (-1, 3, -2, 5)):
                        changed += verify_move(labels, d, r, p, a, eps)
                        cases += 1
                        strict += all(eps)
                        proper += m > 1
    assert strict > 0 and proper > 0 and changed > 0 and skipped > 0
    print("cycles", cases, strict, proper, changed, skipped)


def shift():
    cases = keys = products = checks = multiple = 0
    for d in (5, 8, 15):
        groups = defaultdict(lambda: defaultdict(set))
        for e in permutations(LABELS):
            if determinant(e) % d:
                continue
            u = numerators(1, d, e)
            c = records(u, d, e)
            group_keys = []
            for i, (q, h) in enumerate(zip(e[::2], e[1::2], strict=True)):
                z = c[i] * pow(q, -1, h) % h
                assert (u[i] - z * d) % h == 0
                group_keys.append((h, z))
            # At index zero record the forward leg, the group of the
            # backward leg and the group of the next forward leg.
            prev = (e[6], -c[3] * pow(e[7], -1, e[6]) % e[6])
            assert (u[0] - d * prev[1]) % prev[0] == 0
            key = (e[0], e[1], prev, group_keys[1])
            b1 = u[1] * pow(e[3], -1, d) % d
            b2 = u[0] * pow(e[6], -1, d) % d
            left, right = e[4] * e[2], e[5] * e[7]
            assert (left * b1 - right * b2) % d == 0
            groups[key][left, right].add(e)
            cases += 1
        for vals in groups.values():
            keys += 1
            multiple += len(vals) > 1
            products += len(vals)
            assert all(len(v) <= 4 for v in vals.values())
            for (x, y), (xx, yy) in combinations(vals, 2):
                assert x * yy != xx * y and (x * yy - xx * y) % d == 0
                checks += 1
    print("groups", cases, keys, multiple, products, checks)


def rectangles():
    transfers = pairs = distinct = total = 0
    for d in (5, 8, 15):
        choices = Counter()
        by_cycle = {}
        # Allow only a menu of moves depending on two of the rows.
        for e in permutations(LABELS):
            if determinant(e) % d:
                continue
            u = numerators(1, d, e)
            menu = set()
            for r, p in permutations((37, 41, 43, 47), 2):
                a = r * pow(p, -1, d) % d
                if (r * u[2] + p * u[1]) % 5 < 2:
                    continue
                menu.add((r, p))
                v = numerators(a, d, e)
                assert all((a * x - y) % d == 0 for x, y in zip(u, v, strict=True))
            by_cycle[e] = len(menu)
            transfers += len(menu)
            for x, y in permutations(menu, 2):
                choices[x, y, e[:2], e[:5:-1]] += 1
        n = sum(by_cycle.values())
        c = sum(t * (t - 1) for t in by_cycle.values())
        assert len(by_cycle) * (c + n) >= n * n
        assert c == sum(choices.values())
        assert c <= 24 * len(choices)
        total += len(by_cycle)
        pairs += c
        distinct += len(choices)
    print("rectangles", total, transfers, pairs, distinct)


def degrees():
    unit = 60
    J = 5 * unit // 3
    threshold = 2 * unit // 3
    tests = intersection = ok = boundary = 0
    for H in range(J + 1):
        for a, b in product(range(min(H, unit) + 1), repeat=2):
            if H > threshold and min(a, b) < threshold:
                continue
            tests += 1
            for size in (a, b):
                c = H - size
                # At least this many candidate assignments at one row,
                # using the smallest allowed g and largest opposite degree.
                M = 2 * J + unit // 3 - 2 * H
                assert M + c > J - size
            if 2 * (H - a) > J - a or 2 * (H - b) > J - b:
                continue
            intersection += 1
            if a + b > H:
                continue
            assert H <= threshold
            ok += 1
            boundary += H == threshold
    assert boundary > 0
    print("degrees", tests, intersection, ok, boundary)


if __name__ == "__main__":
    moves()
    shift()
    rectangles()
    degrees()
