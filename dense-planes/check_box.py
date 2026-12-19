"""Finite determinant, density, basis and kernel estimates."""

from itertools import combinations, product
from math import gcd, isqrt


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def norm(x):
    return dot(x, x)


def check_strips():
    anchors = checks = 0
    for x in product(range(-12, 13), repeat=2):
        if norm(x) == 0:
            continue
        anchors += 1
        r = isqrt(norm(x))
        bins = [0] * (norm(x) + 1)
        for y in product(range(-r, r + 1), repeat=2):
            if norm(y) <= norm(x):
                bins[abs(det(x, y))] += 1
        seen = 0
        for t, k in enumerate(bins[1:], start=1):
            seen += k
            assert seen <= 6 * t
            checks += 1
    print("longer vectors, strip cutoffs", anchors, checks)


def check_density():
    masks = common = 0
    for mask in range(256):
        edges = [
            label
            for i, label in enumerate(product(range(2), repeat=3))
            if mask >> i & 1
        ]
        p = [len({(e[i], e[j]) for e in edges}) for i, j in combinations(range(3), 2)]
        assert len(edges) ** 2 <= p[0] * p[1] * p[2]
        count = 0
        for e, f in product(edges, repeat=2):
            count += all(x in edges for x in product(*zip(e, f)))
        assert count * 8**8 >= 64 * len(edges) ** 8
        masks += 1
        common += count
    print("edge sets, complete boxes", masks, common)


def reduce_lattice(x, y):
    while True:
        if norm(x) > norm(y):
            x, y = y, x
        if 2 * abs(dot(x, y)) <= norm(x):
            return x, y
        k = (2 * dot(x, y) + norm(x)) // (2 * norm(x))
        z = (y[0] - k * x[0], y[1] - k * x[1])
        assert norm(z) < norm(y)
        y = z


def check_square():
    bases = points = 0
    for u, v in combinations(product(range(-3, 4), repeat=2), 2):
        d = abs(det(u, v))
        if not d:
            continue
        x, y = reduce_lattice(u, v)
        assert abs(det(x, y)) == d
        assert 4 * d * d >= 3 * norm(x) * norm(y)
        r = 5
        I, J = (isqrt((4 * r * r) // norm(w)) for w in [x, y])
        assert I * J >= 1 and I * J * d <= 4 * r * r
        bases += 1
        for z in product(range(-r, r + 1), repeat=2):
            i, j = det(z, y), det(x, z)
            if i % d or j % d:
                continue
            assert abs(i) <= I * d and abs(j) <= J * d
            points += 1
    print("reduced bases, enclosed lattice points", bases, points)


def check_kernel():
    tested = collapsed = 0
    for a, b in product(range(19), repeat=2):
        g = gcd(a, b)
        if not g:
            continue
        for I, J, L in product(range(1, 5), repeat=3):
            tested += 1
            sides = (range(-I * L, I * L + 1), range(-J * L, J * L + 1))
            points = {a * i + b * j for i, j in product(*sides)}
            collision = len(points) < len(sides[0]) * len(sides[1])
            assert collision == (b // g <= 2 * I * L and a // g <= 2 * J * L)
            if collision:
                assert a * I + b * J <= 4 * g * L * I * J
                collapsed += 1
    print("kernel tests, noninjective enlargements", tested, collapsed)


if __name__ == "__main__":
    check_strips()
    check_density()
    check_square()
    check_kernel()
