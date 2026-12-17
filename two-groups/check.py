"""Exhaustive tests for the five groups of order eight, with identity 0."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def table(op):
    return [[op(x, y) for y in range(8)] for x in range(8)]


def groups():
    yield "cyclic", table(lambda x, y: (x + y) % 8)
    yield "Klein times two", table(lambda x, y: x ^ y)
    yield "four times two", table(lambda x, y: (x + y) % 4 + ((x ^ y) & 4))
    for q in (0, 2):

        def op(x, y, q=q):
            i, j = x % 4, x // 4
            r, s = y % 4, y // 4
            return (i + (-1) ** j * r + j * s * q) % 4 + 4 * (j ^ s)

        yield ("quaternion" if q else "dihedral"), table(op)


sets = [tuple(x for x in range(8) if mask >> x & 1) for mask in range(256)]
binary = table(lambda x, y: x ^ y)


def pair_profile(t, x, y):
    a = [0] * 8
    for i in x:
        for j in y:
            a[t[i][j]] += 1
    return sorted(a, reverse=True)


def all_pairs(t):
    upper = {
        (i, j): pair_profile(binary, range(i), range(j))
        for i in range(9)
        for j in range(9)
    }
    hit = set()
    for a, b in product(sets, repeat=2):
        key = len(a), len(b)
        r = pair_profile(t, a, b)
        best = upper[key]
        if r == best:
            hit.add(key)
        else:
            gap = 0
            for x, y in zip(r, best):
                gap += y - x
                assert gap >= 0
            assert gap == 0
    assert hit == set(upper)


def power(a):
    return 1 << max(a - 1, 0).bit_length()


def maximum(a, k):
    if not a:
        return 0
    h = power(a)
    return (a**k + (h - a) ** k) // h


def products(t, a, inv, k):
    choices = (a, tuple(inv[x] for x in a))
    counts = {}

    def walk(prefix, r):
        if len(prefix) == k:
            counts[prefix] = r[0]
            return
        for sign, source in enumerate(choices):
            s = [0] * 8
            for x in range(8):
                for y in source:
                    s[t[x][y]] += r[x]
            walk(prefix + (sign,), s)

    walk((), [1] + [0] * 7)
    return counts


def all_sets(name, t):
    assert t[0] == list(range(8)) and all(t[x][0] == x for x in range(8))
    assert all(
        t[t[x][y]][z] == t[x][t[y][z]] for x, y, z in product(range(8), repeat=3)
    )
    inv = [row.index(0) for row in t]
    for k in (3, 5):
        best = [
            (maximum(i, k), (i**k + (8 - i) ** k) // 8 - maximum(8 - i, k))
            for i in range(9)
        ]
        reached = {s: (set(), set()) for s in product(range(2), repeat=k)}
        for a in sets:
            size = len(a)
            top, bottom = best[size]
            generated = {0, *a}
            while True:
                more = {t[x][y] for x in generated for y in a} - generated
                if not more:
                    break
                generated.update(more)
            comp = products(t, tuple(generated.difference(a)), inv, k)
            for signs, value in products(t, a, inv, k).items():
                assert bottom <= value <= top
                if value == top:
                    reached[signs][0].add(size)
                if value == bottom:
                    reached[signs][1].add(size)
                if k >= 5 and a:
                    assert (value == top) == (
                        len(generated) == power(size) and not comp[signs]
                    )
        assert all(s == set(range(9)) for pair in reached.values() for s in pair)
    print(name, "passed")


if __name__ == "__main__":
    for name, t in groups():
        all_sets(name, t)
        all_pairs(t)
    print("All signed extrema and pair profiles passed.")
