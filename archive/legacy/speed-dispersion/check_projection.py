"""Finite subgroup projection, pair identity and Cauchy bound in (9)."""

from itertools import product


def check(p, n, cells, boundary):
    r = p**n
    size = r * cells
    # H is the multiplier fixed by shifts through integer multiples of cells.
    H = [int((i % cells) * 2 < cells) for i in range(size)]
    B = [(-1) ** ((i * boundary) // size) for i in range(size)]
    E = [int((i * i + 3 * i + 1) % 11 < 5) for i in range(size)]
    f = [b * (7 * e - 3) for b, e in zip(B, E)]
    projected = [sum(f[i::cells]) for i in range(cells)]
    for j in range(r):
        for i in range(cells):
            assert H[i] == H[i + j * cells]
    pair = sum(
        sum(x * f[(i + j * cells) % size] for i, x in enumerate(f)) for j in range(r)
    )
    assert pair == sum(x * x for x in projected)
    weighted = sum(x * y for x, y in zip(f, H))
    assert weighted == sum(x * y for x, y in zip(projected, H[:cells]))
    assert weighted**2 <= cells * pair
    return pair > 0, weighted != 0, weighted**2 < cells * pair


tests = [
    check(p, n, c, b)
    for p, n, c, b in product((2, 3, 5), (1, 2, 3), (2, 7, 11), (1, 2, 3, 7))
]
print("arrays, positive squared norm, nonzero correlation, strict Cauchy")
print(len(tests), *map(sum, zip(*tests)))
