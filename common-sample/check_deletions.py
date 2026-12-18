"""Small independent tests of common support, targets and deletions."""

from collections import Counter
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions.")

functions = run_path(Path(__file__).resolve().with_name("check_sample.py"))


def targets(labels, n):
    sums = {0}
    for _ in range(n):
        sums |= {t + sign * x for t in sums for x in labels for sign in (1, -1)}
    return sums


def sample(labels, n):
    support = functions["test_sample"](labels, n, Counter())
    m = max(labels)
    assert m in support
    # Below the caps in the source test, using just one residue system.
    caps = {v: m // 2 for v in support if v != m}
    assert all(c <= 125 * n for c in caps.values())
    caps[m] = n + sum(caps.values())
    translate = sum(v * h for v, h in caps.items())
    possible = 1
    for v, c in caps.items():
        block = 0
        for j in range(2 * c + 1):
            block |= possible << (j * v)
        possible = block
    ts = targets(labels, n)
    for t in ts:
        assert t + translate >= 0
        assert (possible >> (t + translate)) & 1
    return support, ts


def main():
    count, total = 0, 0
    for k in range(1, 10):
        for labels in combinations(range(1, 10), k):
            _, sums = sample(labels, 3)
            total += len(sums)
            count += 1
    print("Lists and signed targets", count, total)

    labels = set(range(2, 24))
    keep = labels.copy()
    samples = []
    for _ in range(5):
        support, sums = sample(keep, 3)
        samples.append((support, sums))
        keep -= support
    assert keep
    ts = targets(keep, 3)
    assert all(ts <= sums for _, sums in samples)
    print("Sample supports", [sorted(s) for s, _ in samples])
    print("Common targets", sorted(keep), "Signed ball", len(ts))
    total = hits = 0
    for k in range(len(samples)):
        for deleted in combinations(labels, k):
            assert any(s.isdisjoint(deleted) for s, _ in samples)
            total += 1
            hits += bool(keep.intersection(deleted))
    print("Deletion sets, including a target", total, hits)


if __name__ == "__main__":
    main()
