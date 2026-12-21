"""Independent exact checks for the ray-colors review. No external dependencies."""

from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Checks require assertions")


def prime_factors(n):
    n = abs(n)
    p = 2
    while p * p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def check_sieve():
    count = Counter()
    for L0, L in [(1, 3), (2, 2), (1, 5)]:
        for a in product(range(-L0, L0 + 1), repeat=3):
            if not any(a):
                continue
            i = next(j for j, v in enumerate(a) if v)
            j, k = [h for h in range(3) if h != i]
            for b in product(range(-L, L + 1), repeat=3):
                z = tuple(
                    a[h] * b[l] - a[l] * b[h] for h, l in combinations(range(3), 2)
                )
                g = gcd(*z)
                if not g:
                    assert a[i] * b[j] - a[j] * b[i] == 0
                    count["zero"] += 1
                    continue
                count["active"] += 1
                d1 = a[i] * b[j] - a[j] * b[i]
                d2 = a[i] * b[k] - a[k] * b[i]
                for p in prime_factors(g):
                    if gcd(*a) % p == 0:
                        count["first"] += 1
                    elif p <= L:
                        p0 = next(h for h in range(3) if a[h] % p)
                        h = b[p0] * pow(a[p0], -1, p)
                        assert all((h * x - y) % p == 0 for x, y in zip(a, b))
                        count["small"] += 1
                    elif d1 == 0:
                        count["unselected"] += 1
                    else:
                        assert d1 % p == d2 % p == 0
                        assert pow(a[i], -1, p) * a[k] * b[i] % p == b[k] % p
                        count["large"] += 1
    assert count["large"] > 0
    print("Sieve", count)


def check_embedding():
    # Compare the full field sum and an integer-matrix sum with rough weights.
    # There are three columns and two components per column.
    p = 53

    def enc(a):
        return (a[0] + 7 * a[1]) % p

    def box(r):
        return tuple(product(range(-r, r + 1), repeat=2))

    def weight(a):
        x, y = a
        return ((x * x - 2 * x * y + 3 * y * y - 5) % 11) - 5

    boxes = [box(i) for i in (2, 1, 1)]
    assert len({enc(x) for x in box(3)}) == 49
    other = {enc(x): weight(x) + 1 for x in box(3)}
    total = 0
    for v in [(1, 0, 0), (-1, 0, 0), (1, 1, 0), (0, -1, 1)]:
        absorb = v[1:] == (0, 0)
        r = {}
        for x in box(1):
            if absorb and tuple(2 * v[0] * y for y in x) not in boxes[0]:
                continue
            r[enc(x)] = weight(x)
        weighted = 0
        count = 0
        for a, b, c in product(*boxes):
            y = tuple(sum(u * w for u, w in zip(col, v)) for col in zip(a, b, c))
            if any(abs(z) > 2 or z % 2 for z in y):
                continue
            x = tuple(z // 2 for z in y)
            weighted += (
                weight(x)
                * (weight((a[0] - c[0], a[1] - c[1])) + 1)
                * (weight((b[0] + c[0], b[1] + c[1])) + 1)
            )
            count += 1
        fw = fc = 0
        field_boxes = [set(map(enc, z)) for z in boxes]
        for a, b, c in product(range(p), repeat=3):
            total += 1
            if not absorb and a not in field_boxes[0]:
                continue
            if b not in field_boxes[1] or c not in field_boxes[2]:
                continue
            x = pow(2, -1, p) * (a * v[0] + b * v[1] + c * v[2]) % p
            if x in r:
                fc += 1
                fw += r[x] * other[(a - c) % p] * other[(b + c) % p]
        assert (weighted, count) == (fw, fc)
    print("Full encoded tuples", total)


def check_collisions():
    # Ordinary source lattice has column frame
    # ((2,0,0),(0,1/2,1/4),(0,0,1)), with one offset.
    # J_p expands vertical positions. Cutoff radius 3/2.
    # A primitive new column v/p has v=(a,b,p*l). Its squared
    # physical norm is (2a/p)^2 + (b/2+p*l/4)^2 + l^2.
    samples = {}
    primitive = old = 0
    for p in (7, 11, 13, 17):
        profiles = [set() for _ in range(p + 1)]
        for a, b, l in product(range(-p, p + 1), range(-p, p + 1), range(-1, 2)):
            if not (a or b or l):
                continue
            if a % p == b % p == 0:
                old += 1
                assert (
                    64 * a * a + p**2 * ((2 * b + p * l) ** 2 + 16 * l * l) > 36 * p**2
                )
                continue
            if 64 * a * a + p**2 * ((2 * b + p * l) ** 2 + 16 * l * l) > 36 * p**2:
                continue
            # Primitive in the target iff primitive in the source.
            g = gcd(a, b, p * l)
            if g != 1:
                assert g % p and l % g == 0
                continue
            v = (a, b, p * l)
            if v < (0, 0, 0):
                continue
            line = b * pow(a, -1, p) % p if a % p else p
            assert all(v not in z for z in profiles)
            profiles[line].add(v)
            primitive += 1
        samples[p] = profiles

    # Test star, path and disconnected two-edge forest conditions.
    total = bridges = 0
    edge_counts = [0, 0, 0]
    for i, (p, left) in enumerate(samples.items()):
        for q, right in list(samples.items())[i + 1 :]:
            for a in left:
                hits = sum(bool(a & b) for b in right)
                assert hits <= len(a)
                bridges += 1
    for a, b, c, d in product(*samples.values()):
        total += 1
        ab, ac, ad, bc, cd = map(bool, (a & b, a & c, a & d, b & c, c & d))
        edge_counts[0] += ab and ac and ad
        edge_counts[1] += ab and bc and cd
        edge_counts[2] += ab and cd
        for v in a & (b | c | d):
            assert not v[2]
    maxima = [max(map(len, x)) for x in samples.values()]
    assert edge_counts[0] <= (7 + 1) * maxima[0] ** 3
    assert edge_counts[1] <= (7 + 1) * maxima[0] * maxima[1] * maxima[2]
    assert edge_counts[2] <= (7 + 1) * (13 + 1) * maxima[0] * maxima[2]
    print(
        "Old exclusions, primitive candidates, bridge checks, samples, forests",
        old,
        primitive,
        bridges,
        total,
        edge_counts,
    )


def check_valuations():
    # Test a spanning family of shifts under transvections of the linear
    # block, with arbitrary offsets. Conditional row distribution is uniform.
    total = 0
    for p in (2, 3, 5, 7):
        rows = Counter()
        for a, b, c, d in product(range(p), repeat=4):
            if (a * d - b * c) % p != 1:
                continue
            for x, y in product(range(p), repeat=2):
                rows[(a, b, (x + 1) % p)] += 1
        assert len(rows) == p * (p**2 - 1) and len(set(rows.values())) == 1
        for u in product(range(-3, 4), repeat=3):
            if gcd(*u) != 1:
                continue
            exceptions = 0
            for coeffs in rows:
                x = sum(a * b for a, b in zip(u, coeffs))
                for m in range(1, p):
                    total += 1
                    adjusted = u[1] * p - m * x
                    assert (adjusted % p == 0) == (x % p == 0)
                exceptions += x % p == 0
            assert exceptions * p <= len(rows)
    print("Shifted integrality checks", total)


if __name__ == "__main__":
    check_sieve()
    check_embedding()
    check_collisions()
    check_valuations()
