"""Checks of the inequalities for blocks of successive lengths."""

from collections import Counter
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions.")

base = Path(__file__).with_name("check_volume.py")
data = run_path(str(base))
stats = Counter()


def check_records(s, limit):
    piv, free, a = data["split"](s, limit)
    k, d = len(piv), len(free)
    cols, bounds = data["triangular"](a)
    lengths = []
    f = data["F"]
    caps, _ = data["projection"](
        [[f(x) for x in c] for c in cols], lengths, stats, limit
    )
    index = prod(bounds)
    for i in range(k):
        for j in range(i + 1, k + 1):
            assert lengths[i] ** (j - i) <= k ** (j - i) * prod(lengths[i:j])
            stats["blocks"] += 1
    assert prod(max(lengths[:j]) for j in range(1, k + 1)) <= k**k * index
    assert prod(2 * c + 1 for c in caps) <= (k * (k + 3)) ** k * index
    values = {0}
    for v in s:
        values = {t + v * i for t in values for i in range(limit + 1)}
    assert index * (limit + 1) ** d <= (k + 1) ** k * len(values)
    stats["lists"] += 1


for m in range(1, 5):
    for s in combinations(range(1, 9), m):
        for limit in (1, 2):
            check_records(s, limit)
for s in ((1, 2, 4, 8), (3, 8, 17, 31), (2, 4, 100, 200), (6, 10, 15, 30)):
    check_records(s, 3)
for key in sorted(stats):
    print(key, stats[key])
