"""Rational checks for the two-omission and nine-row estimates."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
from runpy import run_path

signs = run_path(str(Path(__file__).with_name("forest_signs.py")))
matrix, canonical = signs["matrix"], signs["canonical"]
clip, central = signs["clip"], signs["central"]
thresholds = {7: F(28193, 9665), 8: F(1665778, 593469)}
beta = (8 + thresholds[7] + thresholds[8]) / 5


def compatible(H):
    return all(
        sum((H[i][j] != H[i][l], H[j][i] != H[j][l], H[l][i] != H[l][j])) <= 1
        for i, j, l in combinations(range(len(H)), 3)
    )


def permuted(H, p):
    return tuple(tuple(H[i][j] for j in p) for i in p)


def exhaustive_forests():
    for k in range(2, 5):
        raw = set()
        for bits in product(range(2), repeat=k * (k - 1)):
            it = iter(bits)
            H = tuple(
                tuple(-1 if i == j else next(it) for j in range(k)) for i in range(k)
            )
            if compatible(H):
                raw.add(H)
        generated = set()
        for f in signs["forests"](k - 1):
            H = matrix(f)
            assert compatible(H)
            for p in permutations(range(k)):
                h = permuted(H, p)
                generated.add(h)
                generated.add(
                    tuple(tuple(v if v < 0 else 1 - v for v in row) for row in h)
                )
        assert raw == generated
        printed = {canonical(h) for h in raw}
        assert printed == set(signs["patterns"](k, 0))
        print(f"{k} rows, {len(raw)} compatible matrices, {len(printed)} orbits")


def small_clips():
    for k, d in [(5, 2), (6, 1), (7, 2), (8, 1)]:
        m = k * d // 2
        E = [e for e in product(range(d + 1), repeat=k) if sum(e) == m]
        counts = clip(k, d, 2)
        assert len(E) == central(k, d)
        for f, answer in counts.items():
            H = matrix(f)
            assert compatible(H)
            assert canonical(H) == f
            values = [
                (i, j, d * H[i][j], d * H[j][i]) for i, j in combinations(range(k), 2)
            ]
            check = sum(
                min(abs(e[i] - a) + abs(e[j] - b) for i, j, a, b in values) for e in E
            )
            assert check == answer
        print(f"{k} rows, D={d}, {len(counts)} direct clipping comparisons")


def central_parameters(q):
    b = sum(
        (-1) ** j * comb(q, j) * (F(q, 2) - j) ** (q - 1) for j in range(q // 2 + 1)
    ) / factorial(q - 1)
    return b, F(q, 2) - 1 / (2 * b)


def degree_bounds():
    for q in [6, 7]:
        b, w = central_parameters(q)
        j1 = (
            sum(
                (-1) ** j * comb(q, j) * (F(q, 2) - j) ** q / (q - 1 - j)
                for j in range((q + 1) // 2)
            )
            / factorial(q)
            / b
        )
        j2 = F(0)
        for u in [0, 1]:
            for j in range(q):
                p = F(q, 2) - j - u
                v = F(q + 1, 2) - j - 2 * u
                if v:
                    t = (max(F(0), p) ** q - max(F(0), p - v / 2) ** q) / v / q
                else:
                    t = max(F(0), p) ** (q - 1) / 2
                j2 += (-1) ** (u + j) * comb(q - 1, j) * t
        j2 /= factorial(q - 1) * b
        assert (j2, j1) == {
            6: (F(13903, 101376), F(137, 990)),
            7: (F(5000, 41209), F(22487, 188384)),
        }[q]
        a = 2 + F(1, q - 1)
        ts = [(q - a * j) / (w - j) for j in (j2, j1)]
        assert max(ts) == thresholds[q + 1]
        print(f"{q} rows, J2={j2}, J1={j1}, T2={ts[0]}, T1={ts[1]}")


def large_clips():
    d = 20
    for k in (7, 8):
        totals = clip(k, d, 2)
        n = central(k, d)
        w = (k * d * n - (d + 1) ** k + n) // 2
        M = max(totals.values())
        a = 2 + F(1, k - 1)
        assert k * d * n > a * w and w > M
        bound = (k * d * n - a * M) / (w - M)
        assert (len(totals), n, w, M, bound) == {
            7: (263, 43874139, 2192582529, 333465193, F(32519229251, 11154704016)),
            8: (
                1584,
                864287973,
                50663752146,
                5723961673,
                F(882143104665, 314578533311),
            ),
        }[k]
        assert bound < thresholds[k]
        print(f"{k} rows, D=20, {len(totals)} forests, M={M}, T={bound}")


def recovery():
    ninth = set(range(9))
    sevens = [frozenset(s) for s in combinations(ninth, 7)]
    eights = [frozenset(s) for s in combinations(ninth, 8)]
    assert all(sum(J < I for I in eights) == 2 for J in sevens)
    assert 2 * ((len(eights) + 1) // 2) > len(eights)
    S = eights[0]
    cases = 0
    for I in map(frozenset, combinations(S, 6)):
        for a in S - I:
            K = I | {a}
            for size in range(2, 6):
                for last in map(frozenset, combinations(K, size)):
                    assert I & last
                    for r in I & last:
                        for i in last - {r}:
                            for b in S - {i, r}:
                                visible = S - {i, r, b}
                                assert len(visible) == 5 and i not in visible
                                known = visible | {r}
                                assert (S - {b}) - known == {i}
                                assert (S - {i}) - known == {b}
                            j = i if i in I else min(I - {r})
                            visible = I - {r, j}
                            assert len(visible) == 4 and i not in visible
                            known = visible | {r}
                            assert I - known == {j}
                            assert K - (known | {j}) == {a}
                            assert i in {j, a}
                            assert len(last - {r, i}) <= 3
                            cases += 1
    print(f"Nine-row recovery choices {cases}")


def costs():
    assert beta == F(78718438967, 28679389425)
    s = {}
    for k in (6, 7, 8):
        _, w = central_parameters(k)
        s[k] = (k - (2 + F(1, k - 1)) / k) / (w - F(1, k))
    assert tuple(s.values()) == (F(1859, 635), F(236321, 84021), F(65383, 23947))
    assert s[8] < beta < thresholds[8] < thresholds[7] < 3
    assert 3 * (3 - beta) + F(3, 128) + s[6] - beta < F(".972")
    assert thresholds[8] * F(127, 128) > beta
    assert 3 * (3 - beta) < 1 and F(11, 12) * s[6] < beta
    for t, bound in [(F(1, 128), F(".988")), (F(1, 12), F(".933"))]:
        cost = (
            3 * (3 - beta) + 2 * t + sum(max(0, s[k] * (1 - t) - beta) for k in (6, 7))
        )
        assert cost < bound
    print(f"beta={beta} ({float(beta):.12f})")


if __name__ == "__main__":
    exhaustive_forests()
    small_clips()
    degree_bounds()
    recovery()
    costs()
    large_clips()
