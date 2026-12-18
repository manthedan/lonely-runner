"""Exact finite calculations for order multipliers and congruence fibers."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor, gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def divisors(n):
    return [j for j in range(1, n + 1) if n % j == 0]


def exact_layers(values):
    """Fourier projections to characters of order d, scaled by the period."""
    length = len(values)
    layers = {}
    for d in divisors(length):
        total = [d * sum(values[i::d]) for i in range(d)]
        layers[d] = [
            total[i % d] - sum(layers[h][i] for h in divisors(d)[:-1])
            for i in range(length)
        ]
    for i, v in enumerate(values):
        assert sum(row[i] for row in layers.values()) == length * v
    return layers


def omega(n):
    factors = 0
    while n > 1:
        n //= divisors(n)[1]
        factors += 1
    return factors


def rotate(layers, transform):
    """Use fourth roots i**Omega(n) as a toy multiplicative unitary."""
    n = len(layers[1])
    output = [[0, 0] for _ in range(n)]
    for h, layer in layers.items():
        k = omega(transform(h)) % 4
        for t, v in enumerate(layer):
            output[t][k % 2] += v if k < 2 else -v
    return output


def energy(values, residue, d):
    return sum(a * a + b * b for a, b in values[residue::d])


def check_unitaries(stats):
    for n in range(1, 81):
        delta = exact_layers([1] + [0] * (n - 1))
        for d in divisors(n):
            outer = rotate(delta, lambda h, d=d: h // gcd(h, d))
            assert all(x == [0, 0] for j, x in enumerate(outer) if j % d)
            for k in range(n):
                order = n // gcd(n, k)
                product_order = n // gcd(n, k * d)
                assert order == gcd(order, d) * product_order
                stats["order identities"] += 1
        for off in (0, 1, 3):
            tests = [((d * d + off + n // d) % d, d) for d in divisors(n) if d > 1]
            values = [int(any(j % d == r for r, d in tests)) for j in range(n)]
            layers = exact_layers(values)
            full = rotate(layers, lambda h: h)
            assert energy(full, 0, 1) == n * n * sum(values)
            for d in divisors(n):
                inner = rotate(layers, lambda h, d=d: gcd(h, d))
                for r in range(d):
                    assert energy(full, r, d) == energy(inner, r, d)
                    stats["conditional unitary energies"] += 1
                    if (r, d) in tests:
                        assert all(values[r::d])
                        assert sum((a - n) ** 2 + b * b for a, b in full[r::d]) == sum(
                            (a - n) ** 2 + b * b for a, b in inner[r::d]
                        )
                        stats["planted classes"] += 1


def overlap_integral(a, b, z):
    """Primitive of the overlap length for half-widths a,b and shift z."""
    return sum(
        i * j * max(0, z + i * a + j * b) ** 2 for i in (-1, 1) for j in (-1, 1)
    ) / F(2)


def check_pairs(labels, n, length, stats):
    for (w, r), (v, s) in combinations(labels, 2):
        h = v // gcd(v, w)
        mesh = F(1, lcm(v, w))
        a, b = F(1, n * v), F(1, n * w)
        shift = length * (s - r)
        total = F(0)
        for k in range(
            floor((-a - b - max(0, shift)) / mesh),
            ceil((a + b - min(0, shift)) / mesh) + 1,
        ):
            z = mesh * k
            if shift:
                total += (
                    gcd(v, w)
                    * (overlap_integral(a, b, z + shift) - overlap_integral(a, b, z))
                    / shift
                )
            else:
                amount = gcd(v, w) * max(0, min(a, z + b) - max(-a, z - b))
                if not k:
                    assert amount == F(2, n * h)
                else:
                    total += amount
        if shift:
            assert total == F(4, n * n)
            stats["different directions"] += 1
        else:
            assert total <= F(4, n * n)
            stats["equal directions"] += 1


def check_fibers(labels, n, length, stats):
    denominators = [(v * r).denominator for v, r in labels]
    assert sorted(labels) == labels
    assert len(labels) <= n and all(2 * d < n and length % d == 0 for d in denominators)
    # Use exact rational t,x with a common scaled denominator.
    scale = n * length * 7
    for x in range(7):
        for t in range(n * 3):
            active = []
            for i, (v, r) in enumerate(labels):
                a, d = (v * r).as_integer_ratio()
                positions = {}
                for m in range(length):
                    # t/(3n) and x/7.
                    num = t * v * scale + (7 * m + x) * a * (3 * n * scale // (7 * d))
                    den = 3 * n * scale
                    k = (num + den // 2) // den
                    if n * abs(num - den * k) <= den:
                        positions[m] = k
                active.append(positions)
                if not positions:
                    continue
                start = min(positions)
                assert start < d and list(positions) == list(range(start, length, d))
                assert all(
                    k == positions[start] + a * ((m - start) // d)
                    for m, k in positions.items()
                )
                stats["nonempty tests"] += 1
                coincident = {}
                for j, (w, s) in enumerate(labels[:i]):
                    common = positions.keys() & active[j].keys()
                    if not common:
                        continue
                    delta = denominators[j] // gcd(d, denominators[j])
                    c = (min(common) - start) // d
                    assert common == set(range(start + c * d, length, delta * d))
                    stats["earlier restrictions"] += 1
                    if r != s:
                        continue
                    h = v // gcd(v, w)
                    assert delta == h // gcd(h, a)
                    shared = {m for m, k in positions.items() if not k % h}
                    assert shared == {
                        m for m in common if positions[m] * w == active[j][m] * v
                    }
                    if shared:
                        assert shared == common
                        if h in coincident:
                            assert coincident[h] == common
                            stats["duplicates removed"] += 1
                        coincident[h] = common
                        stats["coincident restrictions"] += 1
                    else:
                        stats["distinct-center restrictions"] += 1


if __name__ == "__main__":
    stats = Counter()
    check_unitaries(stats)
    n, length = 31, 12
    for labels in (
        [(v, F(1, length)) for v in [*range(1, 17), 24, 35, 48, 60]],
        [(v, F(v % 3 - 1, length)) for v in [*range(1, 12), 24, 35, 48]],
    ):
        check_pairs(labels, n, length, stats)
        check_fibers(labels, n, length, stats)
    assert all(
        stats[key] for key in ("duplicates removed", "distinct-center restrictions")
    )
    for key in sorted(stats):
        print(key, stats[key])
