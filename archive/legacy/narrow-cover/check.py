"""Exact finite checks for rational bands and the mixed moment argument."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def height(v, w):
    return max(v, w) // gcd(v, w)


def check_ratios():
    scale = 1061
    points = [(u, u * scale + offset) for u in range(1, 16) for offset in range(-9, 10)]
    proportional = other = 0
    for (a, v), (b, w) in combinations(points, 2):
        lifted = height(b * v, a * w)
        assert lifted <= max(a, b) * height(v, w)
        if b * v == a * w:
            proportional += 1
            assert lifted == 1
        else:
            other += 1
            assert lifted * 9 * (a + b) >= a * b * scale - 9 * max(a, b)
    return proportional, other


def expansion(denominators):
    coeff = {1: 1}
    for div in denominators:
        add = {}
        for j, value in coeff.items():
            k = lcm(j, div)
            add[k] = add.get(k, 0) - value
        for j, value in add.items():
            coeff[j] = coeff.get(j, 0) + value
    return {j: v for j, v in coeff.items() if v}


def check_election():
    cases = removed = 0
    base = 103
    for mask in range(1, 1 << 9):
        labels = [(i + 1) * base for i in range(9) if (mask >> i) & 1]
        for position, v in enumerate(labels):
            earlier = labels[:position]
            divisors = [v // gcd(v, w) for w in earlier]
            coeff = expansion(divisors)
            assert all(v % d == 0 for d in coeff)
            for num in range(-35, 36):
                survives = not any(num * w % v == 0 for w in earlier)
                assert survives == sum(c for d, c in coeff.items() if num % d == 0)
                removed += not survives
                cases += 1
    return cases, removed


def check_dilation():
    # Set n_i = b_i times an integer and cover one complete set of lifts.
    cases = equalities = 0
    for divs in product(range(1, 6), repeat=3):
        common = lcm(*divs)
        labels = tuple(d * v for d, v in zip(divs, (14, 15, 21), strict=True))
        for time_num in range(0, 97, 4):
            nums = tuple((v * time_num + 48) // 97 for v in (14, 15, 21))
            old = tuple(a * b for a, b in zip(nums, divs, strict=True))
            original_equal = old[0] * labels[1] == old[1] * labels[0]
            for j in range(common):
                centers = []
                for div, v, num in zip(divs, labels, old, strict=True):
                    new_v = common * v // div
                    new_num, rem = divmod(num + j * v, div)
                    assert rem == 0
                    assert (v * time_num - 97 * num) * common == div * (
                        new_v * (time_num + j * 97) - common * 97 * new_num
                    )
                    center = Fraction(new_num, new_v)
                    assert common * center == Fraction(num, v) + j
                    centers.append(center)
                assert (centers[0] == centers[1]) == original_equal
                equalities += original_equal
                cases += 1
    return cases, equalities


def check_even_descent():
    pairs = steps = 0
    for x, y in product(range(-120, 121), repeat=2):
        a, b = abs(x), abs(y)
        while a and b and a != b:
            a, b = max(a, b), min(a, b)
            old = a
            # Subtract a nearest even multiple before using either reflection.
            k = (a + b) // (2 * b)
            a = abs(a - 2 * k * b)
            assert a <= b < old
            steps += 1
        assert a == 0 or b == 0 or a == b
        pairs += 1
    return pairs, steps


def check_reflections():
    # On a cyclic grid, impose global sign symmetry and the sum of all
    # eight reflections on every coordinate plane. Each plane test must
    # be one or two entries of equal weight modulo global symmetry.
    # Propagate the forced zero values in the resulting graph.
    cases = nodes = 0
    for modulus in range(1, 35):

        def canonical(x, y, mod=modulus):
            return min((x % mod, y % mod), ((-x) % mod, (-y) % mod))

        graph = {}
        forced = set()
        for i, j in product(range(modulus), repeat=2):
            for point in ((i, j, 0), (0, i, j), (i, 0, j)):
                terms = {}
                for sx, sy, sz in product((-1, 1), repeat=3):
                    x, y, z = point
                    key = canonical(sx * x - sz * z, sy * y - sz * z)
                    terms[key] = terms.get(key, 0) + 1
                assert sorted(terms.values()) in ([8], [4, 4])
                for key in terms:
                    graph.setdefault(key, set()).update(terms)
                if len(terms) == 1:
                    forced.update(terms)
                cases += 1
        queue = list(forced)
        while queue:
            current = queue.pop()
            for other in graph[current]:
                if other not in forced:
                    queue.append(other)
                    forced.add(other)
        expected = {canonical(i, j) for i, j in product(range(modulus), repeat=2)}
        assert expected == forced
        nodes += len(expected)
    return cases, nodes


def check_exhaustion():
    cases = changes = 0
    # A deleted slower winner can change a translated test. It must also
    # lie in the discarded part of the enclosing centered count.
    labels = [a * b for a in (11, 13, 17) for b in range(1, 8)]
    n = 11
    q = 1021
    for time in range(q):
        old = {}
        prev_size = 0
        for size in (3, 7, 13, 18, len(labels)):
            elected = {}
            extra = set()
            for pos, v in enumerate(labels[:size]):
                num = (v * time + q // 2) // q
                error = n * (v * time - num * q)
                if abs(error) > 2 * q:
                    continue
                center = Fraction(num, v)
                if pos >= prev_size:
                    extra.add(center)
                if center not in elected or v < elected[center][0]:
                    elected[center] = (v, -q <= error <= q + v)
            assert old.keys() <= elected.keys()
            changed = {c for c in elected if c not in old or old[c] != elected[c]}
            assert changed <= extra
            changes += len(changed)
            cases += 1
            old = elected
            prev_size = size
    return cases, changes


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print("Proportional and other pairs", check_ratios())
    print("Winning mask tests and exclusions", check_election())
    print("Dilation lifts and common centers", check_dilation())
    print("Rational argument pairs and descent steps", check_even_descent())
    print("Signed plane tests and forced zeros", check_reflections())
    print("Enlargements and changed centers", check_exhaustion())
