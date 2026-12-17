"""Monotone families, strict exponent constraints and finite transfer models."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def crossings(m=30):
    """Use p_x, p_z directly, allowing the second to be negative."""
    totals = {"length_2": 0, "length_later": 0, "negative": 0, "prime_interval": 0}
    for g in range(1, m + 1):
        for te in range(g + 1):
            for px in range(g - te + 1):
                for pz in range(te - g, g + 1):
                    a = px + pz
                    if not 0 < a <= 2 * g - te:
                        continue
                    ell = min(px, pz)
                    k = 2
                    while (lhs := g + k // 2 * a - (0 if k % 2 else ell)) <= m:
                        k += 1
                    upper_mu = k * a + te + m - lhs
                    assert 2 * upper_mu <= (2 * m + 4 * g if k == 2 else 5 * m)
                    totals["length_2" if k == 2 else "length_later"] += 1
                    totals["negative"] += pz < 0
        for mu in range(5 * m // 2 + 1, m + 2 * g + 1):
            # T is four times the midpoint of the auxiliary-prime interval.
            T = 7 * g - 2 * mu
            assert 0 <= 4 * (2 * g + m - mu) < T < 6 * g - 4 * m < 4 * g
            f4 = 8 * g - 4 * m - T
            assert f4 > 2 * g and max(T, 8 * g - 2 * f4) < 4 * g
            totals["prime_interval"] += 1
    return totals


def shapes(n):
    """Exhaust all monotone self-dual small sets with every singleton small."""
    full = (1 << n) - 1
    small = {0} | {1 << i for i in range(n)}
    pairs = [
        (i, full ^ i)
        for i in range(1, full + 1)
        if 2 <= i.bit_count() <= n - 2 and i < (full ^ i)
    ]
    counts = [0, 0]

    def visit(j):
        if j == len(pairs):
            counts[0] += 1
            maximal = [i for i in small if all(i == k or i & k != i for k in small)]
            if all(a & b == 0 for a, b in combinations(maximal, 2)):
                assert n == 3 and sorted(maximal) == [1, 2, 4]
                counts[1] += 1
            return
        for i in pairs[j]:
            # Two chosen small sets cannot cover all n points. With self-duality
            # this is equivalent to downward closure.
            if all(i | k != full for k in small):
                small.add(i)
                visit(j + 1)
                small.remove(i)

    visit(0)
    return tuple(counts)


def alternatives(m=18):
    """Check all D/S patterns with arbitrary strictly positive free entropies."""
    trials = passed = 0
    for u in combinations_with_replacement(range(1, m + 1), 3):
        for pattern in product(range(2), repeat=6):
            # Lower every unconstrained positive variable to 1/4 in grid units.
            # All S inequalities are upper bounds on sums.
            trials += 1
            ok = True
            for side, i in product(range(2), range(3)):
                j, k = (i + 1) % 3, (i + 2) % 3
                if pattern[3 * side + i]:
                    ok &= u[j] == u[k]
                    for h in (j, k):
                        opp = pattern[3 * (1 - side) + h]
                        ok &= 1 + (1 if opp else 4 * u[i]) <= 4 * u[i]
                else:
                    ok &= max(u[j], u[k]) <= u[i]
                if not ok:
                    break
            if ok:
                passed += 1
                assert u[0] == u[1] == u[2]
    return trials, passed


def final_bounds(m=360):
    total = 0
    for u in range(3 * m // 10 + 1, m // 3 + 1):
        for mu in range(5 * m // 2 + 1, 6 * u + m + 1):
            threshold = 4 * u - m - max(0, 8 * u - mu)
            assert 2 * threshold > u
            assert 4 * u > m + max(0, 8 * u - mu)
            total += 1
    return total


def model(same):
    """Independent two-bit inputs and six-bit side information each way.

    'same' passes individual bits in both directions. The other model adds
    both inputs. Test each of the six directed resamplings on every outcome.
    """

    def push(a):
        if not same:
            return tuple(a[(i + 1) % 3] ^ a[(i + 2) % 3] for i in range(3))
        return tuple(
            (a[(i + 1) % 3] >> 1) | ((a[(i + 2) % 3] & 1) << 1) for i in range(3)
        )

    def mix(a, b):
        return tuple(x ^ y for x, y in zip(a, push(b)))

    def record(mapping, key, outcome):
        mapping.setdefault(key, Counter())[outcome] += 1

    triples = list(product(range(4), repeat=3))
    image = set()
    one_input, two_inputs = {}, {}
    transitions = [{}, {}]
    count = 0
    for p, y in product(triples, repeat=2):
        q = mix(y, p)
        z = mix(p, q)
        assert mix(z, q) == p
        image.add((q, z))
        for i, j, k in permutations(range(3)):
            for side, a, b, c in [(0, y, p, q), (1, z, q, p)]:
                record(one_input, (side, i, j, a, b[j]), c[i])
                record(two_inputs, (side, i, j, a, b[j], b[k]), c[i])
            for value in range(4):
                p2 = p[:i] + (value,) + p[i + 1 :]
                q2 = mix(y, p2)
                for h, m in enumerate([k, j]):
                    record(transitions[h], (i, j, z, q[m], value), q2[j])
                count += 1
    assert len(image) == len(triples) ** 2
    for mapping in (one_input, two_inputs, *transitions):
        assert all(len(set(v.values())) == 1 for v in mapping.values())
    assert {len(v) for v in two_inputs.values()} == {1}
    assert {len(v) for v in one_input.values()} == ({2} if same else {4})
    assert {len(v) for v in transitions[int(same)].values()} == {1}
    assert min(map(len, transitions[int(not same)].values())) > 1
    return count


if __name__ == "__main__":
    print("Path inequalities", crossings())
    print(
        "Monotone self-dual families and survivors", {n: shapes(n) for n in range(3, 7)}
    )
    print("D/S exponent patterns and survivors", alternatives())
    print("Equal exponents and strict thresholds", final_bounds())
    print("Finite transitions", {"D": model(False), "S": model(True)})
