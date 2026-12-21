"""Exact finite diagnostics for the changing omissions and greedy covers."""

from collections import Counter
from itertools import combinations_with_replacement
from math import prod


def combine(rows):
    mask = 0
    for i in rows:
        mask |= i
    return mask


stats = Counter()


# Work in a fixed denominator for exponents. The symbol unit is the
# numerator of 1, and gap is that of nu.
def check(rows, m):
    n = len(rows)
    a = 2 * m
    step = 2 * n
    gap = 5 * m
    total = n * a
    # c-rows of weight 2m each and active b-primes of weight 2n each.
    assert 2 * a < gap and step >= gap - a
    if any(step * i.bit_count() < gap for i in rows):
        return
    stats["systems"] += 1
    for subset in range(1, 1 << m):
        block = [s for s in rows if (s & subset) == s]
        if not block:
            continue
        union = combine(block)
        e = step * union.bit_count()
        rho = a * len(block)
        for s in set(block):
            seen = s
            size = 1
            for r in block:
                if (seen | r) != seen:
                    size += 1
                    seen |= r
            assert seen == union
            single = step * s.bit_count()
            assert (size - 1) * (gap - a) <= e - single
            stats["covers"] += 1
            for unit in (total, total + a, 2 * total):
                for residual in (0, a // 2, a):
                    jump = single + residual
                    if e + size * a >= unit + gap:
                        continue
                    if e + size * a > unit:
                        stats["one step"] += 1
                        continue
                    k = (unit - e - size * a) // jump
                    if (k + 1) * jump + e + size * a < unit + gap:
                        stats["repeated singleton"] += 1
                        continue

                    # Continue in the loop from the preceding test.
                    if k * jump + e + rho > unit:
                        assert any(
                            unit < k * jump + e + i * a < unit + gap
                            for i in range(size, len(block) + 1)
                        )
                        stats["varying omission"] += 1
                    else:
                        assert rho - size * a <= jump - gap
                        assert rho < e
                        stats["low branch"] += 1

    # For arbitrary initial and subsequent sample sizes, verify by an
    # exact integer union estimate that greedy deletion retains enough
    # rows whenever a cover fails. Minimize the number of rows first.
    block = rows
    j = 0
    retention = []
    while block:
        full = combine(block)
        cover = {0: 0}
        for r in set(block):
            for mask, l in list(cover.items()):
                cover[mask | r] = min(1 + l, cover.get(mask | r, n + 1))
        k = cover[full] - 1
        if k == 0:
            break
        next_rows = max(
            (
                tuple(r for r in block if not r & (1 << i))
                for i in range(m)
                if full & (1 << i)
            ),
            key=len,
        )
        assert len(next_rows) ** k * m >= len(block) ** k
        assert combine(next_rows).bit_count() < full.bit_count()
        retention.append((len(next_rows), len(block)))
        j += 1
        assert j < m
        stats["first removal" if j == 1 else "later removal"] += 1
        block = next_rows
    assert n * prod(p for p, _ in retention) == len(block) * prod(
        q for _, q in retention
    )


for m, n in ((2, 5), (3, 8), (3, 9), (4, 6)):
    for rows in combinations_with_replacement(range(1, 1 << m), n):
        check(rows, m)
assert len(stats) == 8 and all(stats.values())
for key in sorted(stats):
    print(key, stats[key])
