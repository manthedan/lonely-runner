"""Verify the one-step tags and all integrated price inequalities."""

import argparse
import runpy
import subprocess
import tempfile
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRID = 84
SCALE = 10**10


def prices(reflection):
    helper = runpy.run_path(str(reflection / "check.py"))
    ordinary, _ = helper["rates"]()
    budget = helper["budgets"](sorted(ordinary))
    need = {
        p: w * F(7, 6) * (F(12, 13) if p > 13 else F(1))
        for p, w in budget.items()
        if p != 13
    }
    need[7] = F(1, 36)
    del ordinary[13]
    thresholds = [
        (F(1, 6), F(24954, 100000)),
        (F(1, 3), F(13, 59)),
        (F(1, 2), F(2, 11)),
    ]
    assert F(87746993, 351622082) >= thresholds[0][1]
    ordinary[7] = [(u, (7 * w - 1) / 6) for u, w in thresholds]
    tagged = {7: []}
    for row in (ROOT / "tag-rates.txt").read_text().splitlines():
        p, h, step, *ts = map(int, row.split())
        assert p not in tagged and p >= 11 and h > 0 and step > 0 and ts
        assert all(0 < t < 7500 for t in ts)
        tagged[p] = [
            (F(i * step, (p - 1) * h), F(t, 10000)) for i, t in enumerate(ts, 1)
        ]
    assert ordinary.keys() == tagged.keys() == need.keys()
    return ordinary, tagged, need


def check(reflection):
    ordinary, tagged, need = prices(reflection)
    primes = sorted(ordinary)
    earlier = [p for p in primes if p <= 41]
    nodes = [u for n in range(3) for u in combinations(earlier, n)]
    masks = {sum(1 << primes.index(q) for q in u): u for u in nodes}
    assert len(masks) == len(nodes) == 46
    capacity = {v: [0] * GRID for v in nodes}
    gains = {(a, p, u): F() for a in "ac" for p in primes for u in nodes}
    rows = (ROOT / "allocation.txt").read_text().splitlines()
    for row in rows:
        kind, *data = row.split()
        p, mask, j, share = map(int, data)
        assert kind in ("a", "c") and p in primes and 0 <= j < GRID
        u = masks[mask]
        assert all(q < p for q in u) and share > 0
        for v in nodes:
            if v[: len(u)] == u and (v == u or p < v[len(u)]):
                capacity[v][j] += share
        table = ordinary if kind == "a" else tagged
        end = F(j + 1, GRID)
        best = max((r for t, r in table[p] if t >= end), default=F())
        assert best > 0
        gains[kind, p, u] += best * F(share, SCALE * GRID)
    cap = max(max(row) for row in capacity.values())
    assert cap <= SCALE
    print(
        "Allocation rows",
        len(rows),
        "nodes",
        len(nodes),
        "capacity checks",
        len(nodes) * GRID,
    )
    print("Maximum share", F(cap, SCALE))
    ratios = {}
    for p in primes:
        delivered = {}
        for u in reversed(nodes):
            if u and u[-1] >= p:
                continue
            extra = F()
            if len(u) < 2:
                for q in earlier:
                    if q < p and (not u or u[-1] < q):
                        extra += F(q, (q - 1) ** 2) * delivered[u + (q,)]
            delivered[u] = gains["a", p, u] + min(gains["c", p, u], extra)
        ratios[p] = delivered[()] / need[p]
    minimum = min(ratios.values())
    print("Prime groups", len(primes), "minimum delivered / required", minimum)
    assert minimum > F(1003, 1000)
    return sum(map(len, tagged.values()))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "reflection",
        nargs="?",
        type=Path,
        default=ROOT.parent / "bounded-height" / "reflection",
    )
    args = parser.parse_args()
    cases = check(args.reflection)
    with tempfile.TemporaryDirectory() as folder:
        exe = Path(folder) / "tags"
        subprocess.run(
            ["c++", "-O3", "-std=c++17", str(ROOT / "tag.cpp"), "-o", str(exe)],
            check=True,
        )
        result = subprocess.run(
            [exe, ROOT / "tag-rates.txt"], check=True, text=True, stdout=subprocess.PIPE
        )
        assert result.stdout.splitlines()[-1] == f"Total thresholds checked {cases}"
    print("One-step tag thresholds", cases)


if __name__ == "__main__":
    main()
