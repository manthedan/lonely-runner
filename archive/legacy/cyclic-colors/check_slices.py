"""Independent checks of the rank-three segment lemma, order-five step and reservation."""

from collections import Counter
from itertools import combinations, product


def det(a, b, c):
    return sum(
        a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3])
        for i in range(3)
    )


def witnesses():
    # Normalize the selected odd-determinant basis, then enumerate every
    # permitted coordinate vector independently, without a type list.
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    xyz = tuple(product(range(-2, 3), repeat=3))
    options = [
        [
            v
            for v in xyz
            if all(v[j] % 2 == (i != j) for j in range(3)) and v[(i + 1) % 3] > 0
        ]
        for i in range(3)
    ]
    taken = checked = 0
    for choice in product(*options):
        checked += 1
        vectors = axes + [(1, 1, 1), *choice]
        all_triples = list(combinations(range(7), 3))
        determinants = {
            indices: abs(det(*(vectors[i] for i in indices))) for indices in all_triples
        }
        if max(determinants.values()) > 2:
            continue
        taken += 1
        parity = [indices for indices, d in determinants.items() if not d % 2]
        dependent = [indices for indices, d in determinants.items() if not d]
        (odd_triple,) = [indices for indices, d in determinants.items() if d == 2]
        assert len(parity) == 7 and len(dependent) == 6
        incidence = Counter(i for indices in dependent for i in indices)
        assert sorted(incidence.values()) == [2, 2, 2, 3, 3, 3, 3]
        assert all(incidence[i] == 3 - int(i in odd_triple) for i in range(7))
    print("witness triples", checked, "accepted", taken)
    assert checked == 216 and taken == 7
    for d in range(1, 2001):
        total = sum(min(j, d - j) for j in range(d))
        assert 4 * total <= d * d
        if d >= 3:
            assert 3 * total <= d * (d - 1)
    print("cyclic distance checks", 2000)


def partitions(amount, top):
    if amount == 0:
        yield ()
    for value in range(min(amount, top), 0, -1):
        for rest in partitions(amount - value, value):
            yield (value, *rest)


def extreme(weights, b):
    # Supply b units from left to right at distinct coordinates 0,1,2,...
    total = 0
    for j, count in enumerate(weights):
        used = min(count, b)
        total += used * j
        b -= used
    assert not b
    return total


def planar():
    D = 6
    checks = 0
    for a in range(D + 1, 2 * D + 1):
        for U in range(6 * D - 2 * a + 1, 4 * D + 1):
            for weights in partitions(U, 2 * D):
                b = U - D
                doubled = [2 * w for w in weights]
                low = extreme(doubled, b)
                high = b * (len(weights) - 1) - extreme(reversed(doubled), b)
                assert 2 * a + high - low > 4 * D
                checks += 1
    print("central slice partition checks", checks)
    D = 40
    absorption = 0
    for a in range(D + 1):
        for b in range(-a, a + 1):
            for cost in range(D - abs(b) + 1):
                if b == D:
                    assert a == D and cost == 0
                else:
                    assert cost * (D - a) <= min(cost, D - a) * (D - b)
                absorption += 1
    print("primitive segment absorptions", absorption)
    reserve = 0
    for m in range(D + 1, 2 * D + 1):
        for u in range(4 * D + 1):
            for extra in range(1, D + 1):
                total = 7 * D + extra
                tall = total - m - u
                if tall >= m:
                    continue
                assert tall > D and total - m - D + D > 5 * D
                reserve += 1
    print("heavy plane reservations", reserve)
    proportional = 0
    for h, g in product(range(-100, 101), repeat=2):
        if (g - h) % 5 == 0:
            if abs(h) == abs(g) == 1:
                assert h == g
            if abs(h) == 1:
                assert g
        if (g - 2 * h) % 5 == 0 and abs(h) == 1:
            assert abs(g) >= 2
        proportional += 1
    print("plane label checks", proportional)


def parity():
    valid = 0
    for mask in range(256):
        points = [i for i in range(8) if mask >> i & 1]
        if not 3 <= len(points) < 8:
            continue
        if any((a ^ b ^ c) not in points for a, b, c in combinations(points, 3)):
            continue
        assert len(points) == 4
        assert (
            sum(
                len({(v & key).bit_count() % 2 for v in points}) == 1
                for key in range(1, 8)
            )
            == 1
        )
        valid += 1
    assert valid == 14
    print("proper parity flats with at least three points", valid)


if __name__ == "__main__":
    witnesses()
    planar()
    parity()
