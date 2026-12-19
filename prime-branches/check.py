"""Exact local checks for the multiple-coordinate labeling examples."""

from itertools import permutations, product
from math import factorial


def encode(p, schedule, entries):
    digits = list(entries)
    result = 0
    for i, slot in enumerate(schedule):
        digits[slot], digit = divmod(digits[slot], p)
        result += digit * p**i
    return result


def tree(p, n, value, history=1):
    """Finite prefix permutation with a different shift at each vertex."""
    result = 0
    for i in range(n):
        value, digit = divmod(value, p)
        result += ((digit + history) % p) * p**i
        history = (history * (p + 1) + digit + 1) % (p * p)
    return result


def interleavings():
    sections = units = 0
    for p in (2, 3, 5):
        for schedule in product(range(2), repeat=4):
            j = schedule[0]
            sizes = [p ** schedule.count(k) for k in range(2)]
            values = set()
            seen = {}
            for entries in product(*(range(m) for m in sizes)):
                raw = encode(p, schedule, entries)
                values.add(raw)
                stripped = list(entries)
                stripped[j], d = divmod(stripped[j], p)
                after = encode(p, schedule[1:], stripped)
                assert raw == p * after + d
                assert tree(p, 4, raw) // p == tree(
                    p, 3, after, (p + 1 + d + 1) % (p * p)
                )
                sections += 1
                for u in range(1, p):
                    changed = encode(p, schedule, (entries[0] * u, entries[1]))
                    for n in range(1, 5):
                        index = u, n, raw % p**n
                        z = changed % p**n
                        assert seen.setdefault(index, z) == z
                        units += 1
            assert len(values) == p**4
            for u in range(1, p):
                for n in range(1, 5):
                    assert len({seen[u, n, t] for t in range(p**n)}) == p**n
    return sections, units


def index_matrices():
    matrices = rows = 0
    for p in (2, 3, 5, 7, 11):
        for u, v, j in product(range(p), range(p), range(2)):
            k = ((1, u), (v, 1 + u * v))
            a = (k[0][j], k[1][j])
            b = [[1, 0], [0, 1]]
            t = 0 if a[0] % p else 1
            b[t][t] = p
            b[1 - t][t] = (-a[1 - t] * pow(a[t], -1, p)) % p
            image = [
                [sum(b[i][s] * k[s][w] for s in range(2)) for w in range(2)]
                for i in range(2)
            ]
            for i in range(2):
                assert image[i][j] % p == 0
                image[i][j] //= p
            assert image[0][0] * image[1][1] - image[0][1] * image[1][0] == 1
            matrices += 1
            for x, y in product(range(p), repeat=2):
                original = [x * b[0][s] + y * b[1][s] for s in range(2)]
                for w in range(2):
                    old = sum(original[s] * k[s][w] for s in range(2))
                    new = x * image[0][w] + y * image[1][w]
                    assert old == new * (p if w == j else 1)
                rows += 1
    return matrices, rows


def differences():
    comparisons = 0
    for p in (5, 7):
        totals = [0] * p
        for rho in permutations(range(p)):
            for a in range(1, p):
                counts = [0] * p
                for t in range(p):
                    counts[(rho[(t + a) % p] - rho[t]) % p] += 1
                totals[a] += sum(n * n for n in counts)
                comparisons += p * p
        for a in range(1, p):
            assert totals[a] * (p - 3) <= factorial(p) * p * (3 * (p - 3) + p)
    return comparisons


if __name__ == "__main__":
    print("sections, units", *interleavings())
    print("matrices, rows", *index_matrices())
    print("difference comparisons", differences())
