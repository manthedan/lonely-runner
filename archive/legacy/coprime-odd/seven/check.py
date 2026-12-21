"""Exact checks for seven and for the additional-primes version of its estimates."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path


def rank_combinations():
    bounds = [
        (13, "T", "31a 18m 49d 6:006 6:015 6:114", Q(19, 65)),
        (11, "T", "20m 6:006 6:015 2:024 4:114 6:123 4:222", Q(6, 11)),
        (31, "M", "8e 6:006 6:015 6:024 7:033 25:123", Q(1076, 465)),
        (5040, "F", "4254m 3678d 684:006 1479:024 2127:033 2487:114 1069:222", Q(7999, 75600)),
        (8190, "F", "2162m 192:006 1226:015 641:024 1081:033 1053:114 741:222", Q(523, 4914)),
        (210, "F", "26m 31e 27:006 2:015 14:114 26:123 6:222", Q(619, 6300)),
    ]
    target = {
        "T": [0, 0, 0, 1, 1, 1, 1],
        "M": [1] * 7,
        "F": [Q(x, 35) for x in [5, 5, 3, 0, -2, -4, -5]],
    }
    for cut, (den, goal, terms, rhs) in enumerate(bounds, start=2):
        left, right = [Q(0)] * 7, Q(0)
        for term in terms.split():
            if ":" in term:
                num, indices = term.split(":")
                i, j, k = map(int, indices)
                assert i <= j <= k and j < cut and i+j+k >= 6
                coeff = [Q(0)] * 7
                coeff[i] += 1
                coeff[j] += 1
                coeff[k] += 1 if k < cut else Q(31, 6)
                bound = Q(7, 6) if k < cut else 2
            else:
                num, code = term[:-1], term[-1]
                coeff = [Q(0)] * 7
                if code == "m":
                    coeff, bound = [-1] * 7, -Q(7, 3)
                elif code == "a":
                    coeff[2], coeff[3], bound = -1, 1, 0
                elif code == "d":
                    coeff[cut], bound = 1, Q(1, 5)
                else:
                    assert code == "e"
                    coeff[cut-1], bound = -1, -Q(1, 5)
            weight = Q(int(num), den)
            assert weight > 0
            for i, value in enumerate(coeff):
                left[i] += weight * value
            right += weight * bound
        assert left == target[goal] and right == rhs
        assert right < {"T": Q(".546"), "F": Q(".107"), "M": Q(7, 3)}[goal]


def tail_comparisons(root):
    tables = [
        ("axis/tail.py", [
            (5, 3, ".546", ".19", ".019"), (4, 4, ".057", ".136", ".144"),
            (5, 3, ".201", ".40", "1e-11"), (4, 4, "3e-11", ".16", ".033"),
            (4, 3, ".0331", ".30", ".00005"), (4, 3, ".000051", ".33", ".000002"),
        ]),
        ("all-primes/verify.py", [
            (5, 3, ".546", ".19", ".023"), (4, 4, ".069", ".132", ".148"),
            (5, 3, ".217", ".40", "2e-9"), (4, 4, "6e-9", ".166", ".046"),
            (4, 3, ".0461", ".285", ".00032"), (4, 3, ".000321", ".332", ".000007"),
        ]),
    ]
    for file, rows in tables:
        tail = run_path(str(root / file))["tails"]()
        t1, t2 = Q(".546"), Q(4)
        for j, u, old, threshold, cost in rows:
            c = Q(8-j, 2)
            assert u <= 8-j and u > c
            assert (t1 if u == 3 else t2) <= Q(old)
            t = Q(threshold)
            assert (Q(7, 3) - Q(old) - c)/(u-c) > t
            assert (6*tail(t) + tail(t-Q(1, 7)))/7 < Q(cost)
            if j == 5:
                t2 = 3*Q(cost)
            else:
                assert j == 4
                t1 = Q(cost) + t2
        assert t1 < Q("1e-5")


def shapes():
    ring = range(7)
    progressions = {
        frozenset((i+d*j) % 7 for j in range(3)): d
        for i in ring for d in range(1, 4)
    }
    assert len(progressions) == 21
    for row in map(frozenset, combinations(ring, 3)):
        for marker in map(frozenset, combinations(ring, 3)):
            if len({(a+b) % 7 for a in row for b in marker}) <= 5:
                assert progressions[row] == progressions[marker]
        if row not in progressions:
            continue
        d = progressions[row]
        pair = set(ring) - {(i+s*d) % 7 for i in row for s in (-1, 1)}
        assert len(pair) == 2 and any((i+d) % 7 in pair for i in pair)
        for mask in range(128):
            other = {i for i in ring if (1 << i) & mask}
            if len({(a+b) % 7 for a in row for b in other}) <= 5:
                assert any(other <= ap and progressions[ap] == d for ap in progressions)
    choices = [(0, 1), (0, 2), (0, 1, 2)]
    for rows in product(choices, repeat=3):
        banned = {sum(x) % 7 for x in product(*rows)}
        for m in set(ring) - banned:
            twice = (sum(max(x) for x in rows)-2*m-7) % 14
            bound = min(twice, 14-twice)
            if all(r == (0, 2) for r in rows):
                assert bound == (7 if m == 3 else 3)
            else:
                assert bound <= 2


def matching():
    # Tests B, C+, C-. The same index is used for the omitted edge vertex.
    for flags in product((0, 1), repeat=9):
        b, plus, minus = flags[:3], flags[3:6], flags[6:]
        kept = set()
        for i, j, k in permutations(range(3)):
            c = plus if j == (i+1) % 3 else minus
            if not b[i] and not b[j] and not c[k]:
                kept.add((i, j))
        size = max(sum((i, j) in kept for i, j in enumerate(match)) for match in permutations(range(3)))
        cost = 2 * (sum(b) >= 2)
        cost += sum(b[i] * (plus[i]+minus[i]) for i in range(3))
        cost += 2 * (sum(plus) >= 2 and sum(minus) >= 2)
        assert max(0, 2-size) <= cost


def margins():
    x, z = Q(".145"), Q(".23")
    u = x*x + 2*x*z
    v = 2*x*x + max(x*x, z*z-Q(1, 49))
    assert 2*(u+v+u*u) < Q(".342")
    assert Q(5, 13)-Q(1, 3)+Q(".00001") < Q(".0513")
    d = Q(".0513")*14/13
    assert Q(1, 3)-Q(".00002")-Q(".0513") > z+Q(".04")
    assert Q(14, 13)*(Q(1, 3)-Q(".00002")-Q(1, 14))-Q(".0033") > Q(".2787")
    assert d+Q(".0033") < Q(".059")
    assert 2*(Q(".2787")+d)-Q(".342") > 3*d
    assert 18*Q(".059")+4*Q(".52") < 4
    assert Q(".913")*6/7 > Q(".782")
    assert Q(".25")-5*Q(".218")/4-4*Q(".0033")+Q("2.5")*Q(".2787")-Q(".577")-3*d/2 > Q(".001")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rank_combinations()
    tail_comparisons(Path(__file__).resolve().parent.parent)
    shapes()
    matching()
    margins()
    print("Seven ranks, both tail tables, shapes, 512 matching tests and angular margins passed.")
