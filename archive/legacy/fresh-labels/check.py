"""Finite tests for the two choices of labels at a repeated path."""

from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random


def paths(n, p, rng):
    # Nonuniform menus in exact systems modulo n. All labels are units.
    labels = (2, 3, 5, 7)
    tags = (29, 31, 37, 41, 43, 47)
    rows = range(1, n)
    first = {p * u % n: rng.sample(labels, rng.choice((3, 4, 4, 4))) for u in rows}
    menus = {
        (r, u): tuple(q for q in first[p * u % n] if rng.randrange(5))
        for r in tags
        for u in rows
    }
    out = []
    for u in rows:
        for q, h, a, b in permutations(labels):
            # h and b are endpoint labels, q and a are middle labels.
            x = q * u * pow(h, -1, n) % n
            y = a * u * pow(b, -1, n) % n
            assert q * u % n == h * x % n and a * u % n == b * y % n
            path = (x, u, y, h, q, a, b)
            occurrences = tuple(
                r
                for r in tags
                if q in menus[r, u]
                and a in menus[r, u]
                and h in menus[r, x]
                and b in menus[r, y]
            )
            if len(occurrences) < 2:
                continue
            for r, v in product(occurrences, (x, u, y)):
                assert r * (p * v % n) % n == p * (r * v % n) % n
            out.append((path, occurrences))
    return out, menus, first


def samples(n, p, rng):
    classes, menus, first = paths(n, p, rng)
    actual, fresh = [], []
    total, rich, lone = 0, 0, 0
    for path, tags in classes:
        x, u, y, _h, q, a, _b = path
        for r, s in permutations(tags, 2):
            actual.append((p, r, s, path, u, q, u, a))
        groups = defaultdict(list)
        for r in tags:
            for c, d in product(menus[r, x], menus[r, y]):
                groups[c, d].append(r)
                total += 1
        assert len(groups) <= len(first[p * x % n]) * len(first[p * y % n])
        for (c, d), members in groups.items():
            if len(members) == 1:
                lone += 1
            else:
                rich += 1
            for r, s in permutations(members, 2):
                assert c in menus[r, x] and c in menus[s, x]
                assert d in menus[r, y] and d in menus[s, y]
                fresh.append((p, r, s, path, x, c, y, d))
    return (len(classes), total, rich, lone), actual, fresh


def projections(n, occ):
    p, r, s, _, u, q, w, d = occ
    triple = (p, r, s)
    # For a fixed triple the representative of the lifted row prescribes
    # both original rows and all digits. Use the representative as its key.
    return (
        triple,
        (triple, u),
        (triple, u, q),
        (triple, u * q % n),
        (triple, w),
        (triple, w, d),
        (triple, w * d % n),
    )


def band_test(n, occs, actual):
    indexed = [(o, projections(n, o)) for o in occs]
    counts = [Counter(keys[i] for _, keys in indexed) for i in range(7)]
    slices = defaultdict(list)

    for o, keys in indexed:
        bands = tuple(
            1 << (count[key].bit_length() - 1) for count, key in zip(counts, keys)
        )
        slices[bands].append((o, keys))
    whole = Counter()
    for (p, r, _, _, x, q, y, a), _ in indexed:
        whole[0, p, r, x, q] += 1
        whole[1, p, r, y, a] += 1
    tests = totals = 0
    for bands, group in slices.items():
        supports = [{keys[i] for _, keys in group} for i in range(7)]
        for base, items in zip(bands, supports):
            assert len(group) <= 2 * base * len(items)
            assert base * len(items) <= len(occs)
        deg = []
        for side in (0, 1):
            i = 1 + side * 3
            cnt = Counter()
            left = Counter()
            right = Counter()
            for tr, u, q in supports[i + 1]:
                p, r, _ = tr
                left[tr, u] += 1
                right[tr, u * q % n] += 1
                cnt[side, p, r, u, q] += 1
            assert max(left.values()) * bands[i + 1] < 2 * bands[i]
            assert max(right.values()) * bands[i + 1] < 2 * bands[i + 2]
            assert all(v * bands[i + 1] <= whole[key] for key, v in cnt.items())
            deg.append((left, right))
            tests += len(left) + len(right) + len(cnt)
        # The exact retained labels control the extensions of a path.
        if actual:
            for side in (0, 1):
                extensions = Counter()
                for (p, r, s, path, *_), _ in group:
                    row, h = (path[0], path[3]) if side == 0 else (path[2], path[6])
                    extensions[(p, r, s), row, h] += 1

                for (tr, row, h), m in extensions.items():
                    # At any right residue each label has just one inverse row.
                    assert (
                        m
                        <= deg[side][1][tr, row * h % n]
                        * max(deg[1 - side][0].values())
                        * 4
                    )
                    totals += 1
        else:
            extensions = Counter(o[:4] for o, _ in group)
            for (p, r, s, path), m in extensions.items():
                tr = (p, r, s)
                assert m <= deg[0][0][tr, path[0]] * deg[1][0][tr, path[2]]
                totals += 1
    return len(occs), len(slices), tests, totals


def finite():
    rng = Random(88025)
    sums = [Counter() for _ in range(3)]
    for n, p in product((11, 13, 17), (19, 23)):
        base, actual, fresh = samples(n, p, rng)
        rows = (base, band_test(n, actual, True), band_test(n, fresh, False))
        for row, stats in zip(rows, sums):
            stats.update(dict(enumerate(row)))
    for title, stats in zip(("Classes", "Actual", "Fresh"), sums):
        print(title, *(stats[i] for i in range(4)))


def margins():
    # All exponents below are scaled by an integer denominator.
    base = 198
    fresh = actual = second = 0
    best = 3 * base
    for t in range(base // 8 + 1):
        z = base // 3 - 2 * t
        for d in range(z + 1):
            if d <= 8 * t and 9 * d <= 8 * z:
                best = min(best, 3 * base - d)
            if d > 8 * t:
                # Enumerate all values of c and the least possible
                # value of L-3l at the more favorable endpoint.
                for delta in range(d - 2 * t, d + 1):
                    for c in range(delta, 2 * z - delta + 1):
                        low = (c + 4 * delta - 3 * d + 1) // 2
                        upper = min(z, c - (z + 2) // 3) - low
                        if upper < 0:
                            continue
                        assert 2 * low > c and 3 * upper < z and 9 * upper <= base
                        fresh += 1
            if 9 * d > 8 * z:
                for b1 in range(z - d + 1):
                    for b2 in range(z - d + 1):
                        for l1 in range(z - d - b2 + 1):
                            for l2 in range(z - d - b1 + 1):
                                l, b = min((l1, b1), (l2, b2))
                                assert 9 * (l + b) <= base and 3 * (3 * l + b) < z
                                actual += 1
        for loss in range(base // 9 + 1):
            assert 2 * (base - z - loss) > base + 2 * t and 3 * t + loss < base
            for k in range(8 * base // 3 + 2 * t, 3 * base + 1):
                g = 10 * base // 3 - k
                assert g > 0 and 10 * (5 * base + base // 3 - k - 2 * g) < 17 * base
                # 5 g' >= 18 base - 5(k + l + b).
                num = 18 * base - 5 * (k + loss)
                assert 4 * num > 69 * base - 20 * k
                assert 20 * (4 * base + base // 3 - k) - 8 * num < 9 * base
                second += 1
    assert 33 * best == 91 * base
    print("Margins", fresh, actual, second, best, base)


if __name__ == "__main__":
    finite()
    margins()
