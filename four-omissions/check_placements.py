"""Exact central section bounds for nine and ten positions."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions required.")

SCALE = 10**6
M9 = F(6013, 10000)
M10 = F(9261, 10000)
WORDS = range(64)


def mass(k, xi):
    return sum(
        (-1) ** a * comb(k, a) * max(xi - a, F()) ** (k - 1) for a in range(k + 1)
    )


def moments(k, xi):
    """Integrals for r specified coordinates exceeding the same threshold."""
    out = [F(1)]
    for r in range(1, k + 1):
        v = F()
        for a in range(r + 1):
            for b in range(k - r + 1):
                A, B = xi - a - b, r - a
                if A > 0:
                    integral = (
                        F(A**k - max(A - B, 0) ** k, k * B) if B else F(A ** (k - 1))
                    )
                    v += (-1) ** (a + b) * comb(r, a) * comb(k - r, b) * integral
        out.append(v / mass(k, xi))
    assert out[1] == F(xi, k)
    return out


def order(m, ps):
    """Increasing order among m of the k coordinates."""
    return [
        sum(
            (-1) ** (r - j) * comb(r - 1, j - 1) * comb(m, r) * ps[r]
            for r in range(j, m + 1)
        )
        for j in range(m, 0, -1)
    ]


@cache
def tail(t):
    if t[0] >= 0:
        return 1 if t[-1] > 0 else 0
    if t[-1] <= 0:
        return 0
    a, b = t[0], t[-1]
    return F(b * tail(t[1:]) - a * tail(t[:-1]), b - a)


def density(t):
    t = tuple(sorted(t))
    if t[0] >= 0 or t[-1] <= 0:
        return 0
    return F((len(t) - 1) * (tail(t[1:]) - tail(t[:-1])), t[-1] - t[0])


def signed_ranks(k):
    total = 0
    for signs in product((-1, 1), repeat=k):
        knots = tuple(sum(signs[i:]) for i in range(k + 1))
        w = density(knots)
        if not w:
            continue
        gaps = [density(knots + (u,)) / (w * (k + 1)) for u in knots]
        assert sum(gaps) == 1
        x = tuple((1 + sgn * sum(gaps[: i + 1])) / 2 for i, sgn in enumerate(signs))
        assert sum(x) == F(k, 2)
        total += w
        yield w, x
    assert total == 2 ** (k - 1) * mass(k, F(k, 2)) / factorial(k - 1)


def averages(exe, k, queries, monotone=0):
    """Queries map labels to pairs (word, mask of gaps usable at most once)."""
    forms = sorted({f for pair in queries.values() for f in pair})
    index = {f: i for i, f in enumerate(forms)}
    if monotone:
        left, right = monotone, 7 - monotone
        assert forms == [(2**monotone - 1, 0)]
        table = list(signed_ranks(k))
    else:
        left = right = 0
        table = [(1, order(k, moments(k, F(k, 2))))]
    n = factorial(k) // factorial(left) // factorial(right)
    assert n * (k - 6) * SCALE < 2**63
    lines = [f"{k} {left} {right} {len(forms)} {len(queries)} {len(table)}"]
    lines.extend(f"{s} {t}" for s, t in forms)
    lines.extend(f"{index[a]} {index[b]}" for a, b in queries.values())
    for _, x in table:
        assert len(x) == k and sum(x) == F(k, 2)
        lines.append(" ".join(str(round(y * SCALE)) for y in x))
    out = run(
        [exe], input="\n".join(lines) + "\n", text=True, capture_output=True, check=True
    )
    sums = dict.fromkeys(queries, 0)
    for (weight, _), line in zip(table, out.stdout.splitlines(), strict=True):
        m, *values = map(int, line.split())
        assert m == n
        for key, v in zip(queries, values, strict=True):
            assert 0 <= v <= n * (k - 6) * SCALE
            sums[key] += weight * v
    den = n * sum(w for w, _ in table) * SCALE
    return {key: F(v, den) + F(k - 6, 2 * SCALE) for key, v in sums.items()}


def flexible(exe):
    queries = {(s, t): ((s, 63), (t, 63)) for s, t in combinations(WORDS, 2)}
    step = 0
    while queries:
        values = averages(exe, 9, queries)
        if step == 0:
            edges = set(queries)
        good = {pair for pair, cost in values.items() if cost <= M9}
        assert good
        edges -= good
        print(
            "Pruning round",
            step + 1,
            "tested",
            len(queries),
            "deleted",
            len(good),
            "largest bound deleted",
            max(values[pair] for pair in good),
            flush=True,
        )
        queries = {}
        for s, t in sorted(edges):
            mask = s ^ t
            if mask.bit_count() < 2:
                continue
            for w in WORDS:
                if tuple(sorted((w, s))) in edges and tuple(sorted((w, t))) in edges:
                    mask |= s ^ w
            queries[s, t] = ((s, mask), (t, mask))
        step += 1
    assert all((s ^ t).bit_count() == 1 for s, t in edges)
    queries = {
        (s, i): ((s, 0), (s ^ (1 << i), 1 << i)) for s in WORDS for i in range(6)
    }
    values = averages(exe, 9, queries)
    print(
        "One flexible gap",
        len(values),
        "tests, maximum",
        max(values.values()),
        flush=True,
    )
    assert max(values.values()) <= M9


def canonical(s):
    r = int(f"{s:07b}"[::-1], 2)
    return min(s, r, 127 - s, 127 - r)


def fixed(exe):
    reps = {canonical(s) for s in WORDS}
    queries = {s: ((s, 0), (s, 0)) for s in sorted(reps - {3, 7})}
    values = averages(exe, 10, queries)
    print(
        "Ordinary ranks",
        len(values),
        "tests, maximum",
        max(values.values()),
        flush=True,
    )
    for a in (2, 3):
        s = 2**a - 1
        values.update(averages(exe, 10, {s: ((s, 0), (s, 0))}, a))
        print("Signed ranks", s, values[s], flush=True)
    assert set(values) == reps and max(values.values()) <= M10


def main():
    with TemporaryDirectory() as name:
        exe = Path(name) / "placements"
        run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                Path(__file__).with_name("placements.cpp"),
                "-o",
                exe,
            ],
            check=True,
        )
        fixed(exe)
        flexible(exe)


if __name__ == "__main__":
    main()
