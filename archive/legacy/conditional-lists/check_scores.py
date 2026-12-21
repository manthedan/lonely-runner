"""Exact tests of original-winner scoring at a common center."""

from fractions import Fraction as F
from math import gcd


def val(h, p):
    assert h > 0
    r = 0
    while h % p == 0:
        r += 1
        h //= p
    return r


def bit(xs):
    return sum(1 << (x - 1) for x in xs)


n = 9
all_labels = tuple(range(1, n + 1))
centers = sorted({F(i, v) for v in all_labels for i in range(v)})
assert len(centers) == sum(1 for v in all_labels for i in range(v) if gcd(i, v) == 1)
labels = {
    mask: tuple(v for v in all_labels if (1 << (v - 1)) & mask) for mask in range(2**n)
}


def min_label(mask):
    return labels[mask][0] if mask else n + 1


def tuple_at(v, z):
    m = val(v, 2)
    residue = 2**m * (F(5) - z)
    assert residue.denominator % 2
    return (m, residue.numerator * pow(residue.denominator, -1, 8) % 8)


def order(z):
    return tuple(v for v in all_labels if v % z.denominator == 0)


masks = {z: bit(order(z)) for z in centers}
targets = {(v, z): tuple_at(v, z) for z in centers for v in order(z)}
weights = [0] + [F(2, n * v) for v in all_labels] + [0]
means = [
    sum(weights[min_label(mask & members)] for members in masks.values())
    for mask in labels
]
splits = trials = first = changed = blocker = mismatch = 0
for y in labels:
    w = y
    while True:
        d = y ^ w
        assert 0 <= means[y] - means[w] <= F(2 * len(labels[d]), n)
        splits += 1
        for z, members in masks.items():
            active = members & y
            row = active & w
            if not row:
                continue
            best = min_label(active)
            survivor = labels[row][-1]
            test = targets[survivor, z]
            trials += 1
            if any(targets[v, z] == test for v in labels[row]):
                first += 1
                if best not in labels[w] or targets[best, z] != test:
                    changed += 1
                    if best in labels[d]:
                        blocker += 1
                    else:
                        assert val(best, 2) != val(survivor, 2)
                        mismatch += 1
            for v in labels[row]:
                gap = val(v, 2) - val(best, 2)
                if gap > 0:
                    assert int(v * z) % (2**gap) == 0
        if w == 0:
            break
        w = (w - 1) & y
assert splits == 3**n
assert changed == blocker + mismatch and min(blocker, mismatch) > 0
print("list splits", splits, "candidate centers", trials)
print(
    "initial matches",
    first,
    "changed",
    changed,
    "outside winners",
    blocker,
    "index losses",
    mismatch,
)
