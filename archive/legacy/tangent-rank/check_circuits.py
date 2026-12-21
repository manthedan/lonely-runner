"""Independent exact checks for primitive relations and sliding support blocks."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, prod
from random import Random


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** j * a * determinant([v[:j] + v[j + 1 :] for v in rows[1:]])
        for j, a in enumerate(rows[0])
    )


def rank(rows):
    mat = [list(map(F, row)) for row in rows]
    n = 0
    for j in range(len(mat[0])):
        for i in range(n, len(mat)):
            if mat[i][j]:
                mat[n], mat[i] = mat[i], mat[n]
                break
        else:
            continue
        for i in range(n + 1, len(mat)):
            a = mat[i][j] / mat[n][j]
            mat[i] = [x - a * y for x, y in zip(mat[i], mat[n])]
        n += 1
    return n


def smooth_part(n, g):
    m = n
    while (d := gcd(m, g)) > 1:
        m //= d
    return n // m


def circuits():
    rng = Random(20261217)
    tests = checked = 0
    for r in range(1, 5):
        target = tests + 100
        while tests < target:
            a = [[rng.randint(-2, 2) for _ in range(r)] for _ in range(r + 1)]
            q = [rng.randint(1, 7) for _ in a]
            if any(gcd(*row, m) > 1 for row, m in zip(a, q)):
                continue
            p = [(-1) ** i * determinant(a[:i] + a[i + 1 :]) for i in range(r + 1)]
            if 0 in p:
                continue
            g = gcd(*(x * y for x, y in zip(p, q)))
            d = [smooth_part(abs(x), g) for x in p]
            l = [abs(x) // y for x, y in zip(p, d)]
            i = l.index(max(l))
            m = l[i]
            if m**r > 20000:
                continue
            others = [j for j in range(r + 1) if j != i]
            assert p[i] * prod(q[j] for j in others) % g == 0
            assert all(sum(x * row[v] for x, row in zip(p, a)) == 0 for v in range(r))
            assert all((p[j] * q[j] // g) % l[j] == 0 for j in range(r + 1))
            assert all(gcd(x, m) == 1 for x in d)
            feasible = []
            for lifts in product(range(1, m + 1), repeat=r):
                vec = [
                    sum(
                        (1 if p[j] > 0 else -1) * d[j] * h * a[j][v]
                        for j, h in zip(others, lifts)
                    )
                    for v in range(r)
                ]
                if all(x % m == 0 for x in vec):
                    feasible.append(lifts)
            assert len(feasible) == m
            assert tuple(l[j] for j in others) in feasible
            tests += 1
            checked += m**r
    print("Smith kernels", tests, "candidate lifts", checked)


def gluing():
    count = 0
    for r in range(1, 7):
        n = r + 4
        vectors = [[a**j for j in range(r)] for a in range(1, n + 1)]
        gradients = {}
        for support in combinations(range(n), r + 1):
            u = [0] * n
            for j, s in enumerate(support):
                u[s] = (-1) ** j * determinant([vectors[i] for i in support if s != i])
            norm = gcd(*u)
            gradients[support] = [x // norm for x in u]
        assert rank(gradients.values()) == n - r
        for block in combinations(range(n), r + 2):
            assert rank([gradients[S] for S in combinations(block, r + 1)]) == 2
            count += 1
    print("Local rank checks", count)


def supports():
    cases = records = 0
    for k, n in ((8, 11), (7, 9), (6, 7)):
        a = k + 1
        for s in range(2, k):
            for pattern in combinations(range(a), s):
                supports = {
                    tuple(row[p] for p in pattern) for row in combinations(range(n), a)
                }
                assert supports == {
                    tuple(p + d for p, d in zip(pattern, shifts))
                    for shifts in combinations_with_replacement(range(n - a + 1), s)
                }
                union = set().union(*supports)
                assert len(union) >= s + n - a
                for i in union:
                    start = min(x for x in supports if i in x)
                    j = min(set(start) - {i})
                    record = set(start) - {i, j}
                    assert len(record) == s - 2 <= k - 3
                    known = record | {j}
                    while True:
                        more = set().union(
                            *(set(x) for x in supports if len(set(x) - known) <= 1)
                        )
                        if more <= known:
                            break
                        known |= more
                    assert union == known
                    records += len(union) - 1
                cases += 1
    print("Support patterns", cases, "missing/reference pairs", records)


def parameters():
    rho = {6: F(66, 23), 7: F(82418, 29689), 8: F(2416, 893)}
    for k, r in rho.items():
        d = 1024
        m = k * d // 2
        n = sum(
            (-1) ** i * comb(k, i) * comb(m - i * (d + 1) + k - 1, k - 1)
            for i in range(m // (d + 1) + 1)
        )
        w = m * n - ((d + 1) ** k - n) // 2
        c = F(k * d * n, w)
        assert 2 < r < c < 3 and d * n < w
    a, b = rho[6], rho[7]
    beta = (8 + a + b) / 5
    assert beta == F(9317864, 3414235)
    assert F(8, 3) < rho[8] < beta < b < a < 3 and 5 - a - b < 0
    assert 3 * (3 - beta) + 3 * (1 - beta / a) < F("0.96")
    assert 7 * (3 - beta) / 2 < F("0.95")
    print(
        "Beta",
        beta,
        "cost bounds",
        3 * (3 - beta) + 3 * (1 - beta / a),
        7 * (3 - beta) / 2,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    parameters()
    circuits()
    gluing()
    supports()
