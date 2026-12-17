"""Independent exact checks for saturated differences and the five-output inequality. Use standard Python 3.10+ without -O."""

import re
from collections import Counter
from fractions import Fraction as F
from itertools import combinations as choose
from itertools import permutations, product
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORNERS = ((1, 1), (1, -1), (-1, -1), (-1, 1))
# Coordinates augmented so the last entry also checks the translation term.
INPUT = {
    "U": (2, 0, 0, 2),
    "L": (-2, 0, 0, 2),
    "V": (0, 2, 0, 2),
    "D": (0, -2, 0, 2),
    "C": (0, 0, 2, 2),
    "O": (0, 0, 0, 2),
    **{key: (x, y, -1, 2) for key, (x, y) in zip("ABEF", CORNERS)},
}
OUTPUT = [(x, y, 1, 2) for x, y in CORNERS] + [(0, 0, -2, 2)]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def weighted(u, matrix):
    return tuple(dot(u, v) for v in zip(*matrix, strict=True))


def parse(expr):
    assert expr[0] == expr[-1] == "$"
    pieces = re.findall(r"[-+]?\d*[A-Z]", expr)
    assert "".join(pieces) == expr[1:-1]
    row = Counter()
    for piece in pieces:
        letter = piece[-1]
        assert letter in INPUT
        prefix = piece[:-1]
        row[letter] += int(prefix + "1" if prefix in ("", "-", "+") else prefix)
    return tuple(row[k] for k in INPUT)


def support_certificates():
    """Check rows on the full 10-cube and cover all possible signed dependencies."""
    banned = set()
    nrows = cases = 0
    table = (HERE / "five.md").read_text(encoding="utf-8")
    for line in table.splitlines():
        # The source and GitHub edition use different inline math delimiters.
        line = line.replace("$`", "$").replace("`$", "$")
        if not re.match(r"^\|\d{4}\|", line):
            continue
        inds, signs, *cells = line[1:-1].split("|")
        inds = tuple(int(i) - 1 for i in inds)
        signs = tuple({"+": 1, "−": -1, "-": -1}[c] for c in signs)
        rows = [parse(cell) for cell in cells]
        assert len(inds) == len(signs) == len(rows) == 4
        for i, row in zip(inds, rows):
            assert weighted(row, INPUT.values()) == tuple(2 * y for y in OUTPUT[i])
            nrows += 1
        # Max pair difference tests the dual norm for all six row pairs at once.
        for point in product((-1, 1), repeat=10):
            y = [s * dot(row, point) for s, row in zip(signs, rows)]
            assert max(y) - min(y) <= 4
            cases += 1
        # Generate every permutation of four positions preserving square edges.
        for perm in permutations(range(4)):
            if any((perm[i] - perm[(i + 1) % 4]) % 2 == 0 for i in range(4)):
                continue
            for factor in (-1, 1):
                word = [0] * 5
                for i, s in zip(inds, signs):
                    word[(perm + (4,))[i]] = s * factor
                banned.add(tuple(word))
    assert nrows == 28
    # Any dependence with some zero coefficient can be assigned forbidden signs.
    short = remain = 0
    for word in product((-1, 0, 1), repeat=5):
        k = 5 - word.count(0)
        if 1 <= k <= 3:
            assert any(all(a == 0 or a == b for a, b in zip(word, v)) for v in banned)
            short += 1
        if k == 4:
            allowed = (
                word[0] == word[2] == -word[1] == -word[3]
                if not word[4]
                else word[:4].count(word[4]) == 2
            )
            assert (word not in banned) == allowed
            remain += allowed
    print(
        f"Five outputs: {nrows} affine rows, {cases} cube vertices over the seven certificates, "
        f"{len(banned)} forbidden and {remain} remaining sign patterns, {short} shorter sign patterns."
    )


def dependence_orders():
    # In -t = sum c_i g_i, the values c_i * eps_i are defined up to common
    # translation. Distinctness follows from independence of t with any pair.
    eps = (1, -1, 1, -1)
    count = normalized = 0
    for rank in permutations(range(4)):
        # Remove each opposite input in turn.
        lists = [tuple((x - y) * e for x, e in zip(rank, eps)) for y in rank]
        if any(sum(x > 0 for x in u) != 2 for u in lists):
            continue
        count += 1
        if not (rank[0] < rank[2] and rank[1] > rank[3]):
            continue
        _, ma, b, c = lists[0]
        assert b > -ma > 0 and c > 0
        assert lists[1] == (ma, 0, b + ma, c - ma)
        normalized += 1
    assert count == 4 * normalized and normalized
    print(
        f"Dependencies: {count} surviving strict orders, {normalized} after choosing pair minima."
    )


def primitive_normal(rows):
    def determinant(a, b, c):
        return (
            a[0] * (b[1] * c[2] - b[2] * c[1])
            + a[1] * (b[2] * c[0] - b[0] * c[2])
            + a[2] * (b[0] * c[1] - b[1] * c[0])
        )

    cofac = tuple(
        (-1) ** i * determinant(*(r[:i] + r[i + 1 :] for r in rows)) for i in range(4)
    )
    assert all(dot(cofac, r) == 0 for r in rows)
    g = gcd(*cofac)
    if g:
        return tuple(x // g for x in cofac)


def global_scalar():
    """Exhaust the extremal rays of the endpoint and sign regions in R^4."""
    # The first five forms are p, q, r, s and t = q-r-s.
    # The other three forms cut out the interval for p.
    walls = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (0, 1, -1, -1),
        (1, -1, 0, 0),
        (1, 0, 0, -1),
        (1, -1, 1, 0),
    ]
    # RHS linear on each cone, LHS convex and subadditive. Every cone is
    # pointed because it lies in one orthant. Extreme rays have 3 active walls.
    rays = set()
    for triple in choose(walls, 3):
        n = primitive_normal(triple)
        if n is not None:
            rays.add(n)
            rays.add(tuple(-x for x in n))
    valid = 0
    for p, q, r, s in rays:
        if not min(q, s, q - r) <= p <= max(q, s, q - r):
            continue
        valid += 1
        left = (q - p, r + s + p, q - r, p - s)
        right = (p, q, r, s, q - r - s)
        assert sum(map(abs, left)) <= sum(map(abs, right))
    for p, q, r, s in walls[:4]:
        left = (q - p, r + s + p, q - r, p - s)
        right = (p, q, r, s, q - r - s)
        assert weighted(left, [INPUT[i] for i in "DCAB"]) == weighted(right, OUTPUT)
    print(
        f"Scalar inequality: {valid} eligible rays out of {len(rays)} in the exact fan, "
        "and four affine basis evaluations."
    )


def saturation_rows():
    """Exhaust relations modulo scalar, padding with zeros if rank below 3."""
    tested = hard = 0
    primes = [p for p in range(2, 128) if all(p % j for j in range(2, p))]
    for p in primes:
        # By permuting a nonzero entry to be first and scaling it to 1.
        for a, b in product(range(p), repeat=2):
            tested += 1
            data = [1, a, b, (-1 - a - b) % p]
            multiples = []
            for k in range(1, p):
                u = [x * k % p for x in data]
                if sum(u) == p:
                    break
                multiples.append(u)
            else:
                hard += 1
                assert min(data) > 0 and all(sum(u) == 2 * p for u in multiples)
                rows = [
                    list(next(u for u in multiples if u[i] == p - 1)) for i in range(4)
                ]
                for i, row in enumerate(rows):
                    row[i] -= p
                    assert sum(row) == p and row[i] == -1
                for v, w in choose(rows, 2):
                    assert sum(map(abs, (a + b for a, b in zip(v, w)))) == 2 * p
                    assert sum(map(abs, (a - b for a, b in zip(v, w)))) <= 2 * p
                # Eliminate any chosen interior input from the column combinations.
                for interior in range(4):
                    for i in range(4):
                        if i == interior:
                            continue
                        for j in range(4):
                            if j == interior:
                                continue
                            assert rows[j][i] + rows[interior][i] * rows[j][
                                interior
                            ] >= int(i != j)
    print(
        f"Saturation: {tested} normalized residue vectors at {len(primes)} primes through 127, "
        f"{hard} cases requiring the four-row argument."
    )


def planar_reflections():
    cases = set()
    for d in range(1, 14):
        for x, y in product(range(-12, 13), repeat=2):
            if gcd(x, y, d) > 1:
                continue
            z = (F(x, d), F(y, d), F(d - x - y, d))
            beta = [F(2, 3)] * 3
            beta[z.index(min(z))] -= 1
            s = 1 / (3 * max(z))
            w = [b - 2 * s * t for b, t in zip(beta, z)]
            u = [max(0, t) for t in w]
            v = [max(0, -t) for t in w]
            slack = s - sum(v)
            u[0] += slack
            v[0] += slack
            assert slack >= 0 and sum(u) == 1 - s and sum(v) == s
            for j in range(3):
                assert (
                    u[j] + sum((2 * z[j] - int(i == j)) * v[i] for i in range(3))
                    == beta[j]
                )
            cases.add(z)
    print(f"Planar reflection: {len(cases)} rational affine centers.")


def affine_span(cells):
    if not cells:
        return set()
    a = min(cells)
    span = {a}
    for b in cells:
        span.update([x ^ b ^ a for x in span])
    return span


def parity_partitions():
    allp = set(range(8))
    tally = Counter()
    for word in product((0, 1, 2), repeat=8):
        a = {i for i, t in enumerate(word) if t == 1}
        b = {i for i, t in enumerate(word) if t == 2}
        if not b or affine_span(a) != allp:
            continue
        n = len(b)
        tally[n] += 1
        if n == 1:
            (q,) = b
            triples = [{i, j, k} for i, j, k in choose(a, 3) if i ^ j ^ k == q]
            if len(a) >= 5:
                assert set.union(*triples) == a
            else:
                assert len(triples) == 1
        elif n == 2:
            u, v = b
            d = u ^ v
            cosets = {min(i, i ^ d) for i in a}
            assert len(cosets) == 3
            for i, j, k in choose(a, 3):
                if len({min(x, x ^ d) for x in [i, j, k]}) == 3:
                    assert i ^ j ^ k in b
        elif n == 3:
            assert not any({x ^ z for x in b} == b for z in range(1, 8))
            i, j, k = b
            c = i ^ j ^ k
            assert c in a
            x = a - {c}
            assert len(x) in (3, 4)
            for u, v in choose(x, 2):
                assert u ^ v ^ c in b
            if len(x) == 4:
                for u in x:
                    assert {v ^ c ^ u for v in b} == x - {u}
                for d in {i ^ j, j ^ k, k ^ i}:
                    assert {u ^ d for u in x} == x
                    assert len({u ^ d for u in b} & b) == 2
        else:
            assert n == 4
            i, j, k, l = a
            t = i ^ j ^ k ^ l
            assert {v ^ t for v in a} == b
            assert affine_span(b) == allp
            assert len({u ^ v for u, v in choose(a, 2)}) == 6
            for u, v, w in choose(a, 3):
                assert u ^ v ^ w in b
                assert (u ^ t) ^ (v ^ t) ^ (w ^ t) in a
    print(
        f"Parity partitions: {sum(tally.values())} among 3^8 tested, "
        f"by number of B parities {dict(sorted(tally.items()))}."
    )


def prime_power():
    """Check the zero residue in a fixed-character lattice basis and sharp lengths."""
    tests = 0
    for prime, q in [(2, 2), (2, 4), (2, 8), (3, 3), (3, 9), (5, 5)]:
        for N in (1, prime, prime**2):
            for rank in (1, 2, 3):
                for im in range(1, q + 1):
                    if q % im:
                        continue
                    sizes = (N,) * (rank - 1) + (im * N,)
                    order = q // im
                    for i, size in enumerate(sizes):
                        # Evaluate the power of the augmentation in one coordinate,
                        # written in the group basis. Frobenius gives zero at N_i,
                        # and coefficient 1 at N_i - 1 proves sharp nilpotence degree.
                        vector = [1] + [0] * (size - 1)
                        for _ in range(size - 1):
                            vector = [
                                (x - vector[i - 1]) % prime
                                for i, x in enumerate(vector)
                            ]
                        assert vector[0] == 1
                        assert all(
                            (x - vector[i - 1]) % prime == 0
                            for i, x in enumerate(vector)
                        )
                        for k in range(-2 * size, 2 * size + 1):
                            assert (k % size == 0) == (
                                k % N == 0
                                and (i < rank - 1 or ((k // N) * order) % q == 0)
                            )
                    assert sum(v - 1 for v in sizes) == (rank + im - 1) * N - rank
                    tests += 1
    print(
        f"Prime-power bound: {tests} Smith normal forms and exact nilpotence thresholds."
    )


if __name__ == "__main__":
    support_certificates()
    dependence_orders()
    global_scalar()
    saturation_rows()
    planar_reflections()
    parity_partitions()
    prime_power()
