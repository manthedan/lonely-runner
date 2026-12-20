"""Exact low-dimensional and arithmetic checks for the two-prime transfer."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd
from random import Random


def transfer():
    lifts = masks = shared = 0
    for p, q in permutations((2, 3, 5), 2):
        for i, j, u, w, s in product(range(3), range(3), (1, 7), (1, 11), (1, 7)):
            b = p**i * q**j
            x, y, v = b * q * u, b * p * w, b * s
            covered = set()
            for ell, n, k, t0 in product(
                (-5, 0, 7), (-3, q, u), (4, -p, w), range(p * q)
            ):
                t, den = 13 * b, 89 * b
                target = p * q * t - 89 * (p * q - 1) * t0
                l1 = p * q * ell - (p * q - 1) * s * t0
                n1 = p * n - (p * q - 1) * u * t0
                k1 = q * k - (p * q - 1) * w * t0
                assert v * target - den * l1 == p * q * (v * t - den * ell)
                assert (x // q) * target - den * n1 == p * (x * t - den * n)
                assert (y // p) * target - den * k1 == q * (y * t - den * k)
                recovered = (l1 * pow(s, -1, p * q)) % (p * q)
                covered.add(recovered)
                assert recovered == t0
                digit_p = l1 * pow(v // (p**i), -1, p)
                digit_q = l1 * pow(v // (q**j), -1, q)
                assert (n1 - x // (q * p**i) * digit_p) % p == 0
                assert (k1 - y // (p * q**j) * digit_q) % q == 0
                assert (n * y == k * x) == (n1 * (y // p) == k1 * (x // q))
                shared += n * y == k * x
                for z, z1, speed in ((n, n1, u), (k, k1, w)):
                    assert gcd(z, speed) == gcd(z1, speed)
                    masks += 1
                lifts += 1
            assert len(covered) == p * q
    print("representatives, masks, common centers", lifts, masks, shared)


def dot(a, x):
    return sum(u * v for u, v in zip(a, x))


def linear_traces():
    """Rank three in dimension three. Count passing directions without a rank heuristic."""
    checked = vanish = passed = 0
    for p in (2, 3):
        vs = [v for v in product(range(p), repeat=3) if any(v)]

        def multiply(a, c, p=p):
            return tuple(c * v % p for v in a)

        def normalize(a, p=p):
            return multiply(a, pow(next(v for v in a if v), -1, p))

        def cross(a, b, p=p):
            return tuple(
                (a[i - 2] * b[i - 1] - b[i - 2] * a[i - 1]) % p for i in range(3)
            )

        directions = sorted(set(map(normalize, vs)))
        hits = Counter()
        for a, b in permutations(vs, 2):
            if not any(cross(a, b)):
                continue
            digits = defaultdict(list)
            for x in directions:
                if dot(b, x) % p:
                    digits[dot(a, x) * pow(dot(b, x), -1, p) % p].append(x)
            pairs = [
                pair for group in digits.values() for pair in permutations(group, 2)
            ]
            hits.update(product(pairs, repeat=2))
        # For a prescribed kernel line, passing B avoids the two distinct planes
        # annihilated in the dual pencil. There are (p-1)^2 choices for B and
        # p^2-p choices for A.
        success = (p - 1) ** 2 * (p**2 - p)
        for ab, cd in product(permutations(directions, 2), repeat=2):
            t = cross(cross(*ab), cross(*cd))
            if not any(t):
                continue
            expected = 0 if normalize(t) in (*ab, *cd) else success
            assert hits[ab, cd] == expected
            vanish += expected == 0
            passed += expected > 0
            checked += 1
    print("rank-three quadruples, excluded, positive", checked, vanish, passed)


def affine_checks():
    checked = parallel = independent = 0
    for p in (2, 3, 5):
        points = tuple(product(range(p), repeat=3))
        forms = points[1:]
        hyperplanes = {u: {a for a in forms if dot(a, u) % p == 0} for u in forms}
        for u, v in product(forms, repeat=2):
            count = len(hyperplanes[u] & hyperplanes[v])
            multiple = all(
                (v[i] * u[j] - u[i] * v[j]) % p == 0
                for i, j in permutations(range(3), 2)
            )
            assert count == (p**2 - 1 if multiple else p - 1)
            checked += 1
            parallel += multiple
            independent += not multiple
    print("difference pairs, parallel, independent", checked, parallel, independent)


def fourth_trace(matrix):
    return sum(dot(a, b) ** 2 for a, b in product(matrix, repeat=2))


def compare(weights, row, col, p, q, width, cell):
    valid = [
        i for i in range(len(weights)) if row[i] is not None and col[i] is not None
    ]
    rows, cols = Counter(row), Counter(col)
    cells = Counter((row[i], col[i]) for i in valid)
    good = [
        i
        for i in valid
        if rows[row[i]] <= width
        and cols[col[i]] <= width
        and cells[row[i], col[i]] <= cell
    ]
    matrix = [[0] * q for _ in range(p)]
    for i in good:
        matrix[row[i]][col[i]] += weights[i]

    def compress(a, b):
        # h=(weights_i weights_j) on pairs of common a-digit, then partition by b.
        sizes, values = Counter(), Counter()
        for i, j in product(good, repeat=2):
            if a[i] == a[j]:
                values[b[i], b[j]] += weights[i] * weights[j]
                sizes[b[i], b[j]] += 1
        assert max(sizes.values(), default=0) <= width * cell
        return sum(x * x for x in values.values())

    value = fourth_trace(matrix)
    assert compress(row, col) == compress(col, row) == value
    return len(valid) - len(good), value


def clipping():
    rng = Random(281)
    examples = losses = positive = 0
    indices = list(product(range(-1, 2), repeat=3))
    for p, q in permutations((3, 5, 7), 2):

        def sample(modulus, kind):
            while True:
                a, b = (
                    tuple(rng.randrange(modulus) for _ in range(3)) for _ in range(2)
                )
                if any(
                    (a[i] * b[j] - a[j] * b[i]) % modulus
                    for i, j in permutations(range(3), 2)
                ):
                    break
            u, v = (
                (0, 0)
                if kind == 0
                else (rng.randrange(modulus), rng.randrange(modulus))
            )
            table = []
            for x in indices:
                den = (dot(x, b) + v) % modulus if kind != 2 else 1
                table.append(
                    (dot(x, a) + u) * pow(den, -1, modulus) % modulus if den else None
                )
            return table

        for left, right in ((0, 0), (1, 1), (1, 2), (2, 1), (2, 2)):
            for _ in range(8):
                row, col = sample(p, left), sample(q, right)
                weights = [rng.randrange(-2, 3) for _ in indices]
                for width, cell in ((4, 1), (7, 2), (12, 4), (27, 27)):
                    loss, value = compare(weights, row, col, p, q, width, cell)
                    examples += 1
                    losses += loss
                    positive += value > 0
    print("clipped trace identities, deletions, positive", examples, losses, positive)


if __name__ == "__main__":
    transfer()
    linear_traces()
    affine_checks()
    clipping()
