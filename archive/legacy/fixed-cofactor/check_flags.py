"""Test the mixed-order flag lemma and the need to cap row sizes."""

from collections import Counter
from functools import reduce
from itertools import chain, combinations, combinations_with_replacement, product
from math import comb, prod
from operator import xor


def check_flag(p, orders):
    """Enumerate multisets within each row and on the exterior."""
    assert all(n % p == 0 for n in orders)
    group = list(product(*(range(n) for n in orders)))
    index = {g: i for i, g in enumerate(group)}
    add = [
        [index[tuple((x + y) % n for x, y, n in zip(g, h, orders))] for h in group]
        for g in group
    ]
    negate = [index[tuple(-x % n for x, n in zip(g, orders))] for g in group]
    rows = [
        [i for i, g in enumerate(group) if g[j] == 1 and not any(g[j + 1 :])]
        for j in range(len(orders))
    ]

    def sums(terms):
        result = {0}
        for t in terms:
            result |= {add[s][t] for s in result}
        return result

    # Every successful test uses a nonempty exterior set and any row terms.
    # Track the negatives of the nonempty sums separately so a zero coming
    # only from the empty set cannot pass.
    targets = {}
    for size in range(1, p + 1):
        targets[size] = []
        for outside in combinations_with_replacement(range(len(group)), size):
            nonempty = set()
            for t in outside:
                nonempty |= {add[s][t] for s in nonempty} | {t}
            targets[size].append({negate[s] for s in nonempty})

    count = 0
    for deficits in product(range(p), repeat=len(orders)):
        total = sum(deficits)
        if total >= p:
            continue
        choices = [
            combinations_with_replacement(row, n - 1 - d)
            for row, n, d in zip(rows, orders, deficits)
        ]
        for stocks in product(*choices):
            reachable = sums(chain.from_iterable(stocks))
            for wanted in targets[total + 1]:
                assert not reachable.isdisjoint(wanted)
                count += 1
    # Count the same search independently by multiset sizes.
    expected = 0
    for deficits in product(range(p), repeat=len(orders)):
        total = sum(deficits)
        if total < p:
            expected += comb(prod(orders) + total, total + 1) * prod(
                comb(prod(orders[:j]) + n - 2 - d, n - 1 - d)
                for j, (n, d) in enumerate(zip(orders, deficits))
            )
    assert count == expected
    return count


def check_cap():
    # Every mark is one in C_3. Complete each nonempty subset of the
    # last five masks uniquely with binary basis terms.
    extra = [7, 11, 19, 29, 30]
    lengths = Counter(
        k + reduce(xor, chosen).bit_count()
        for k in range(1, 6)
        for chosen in combinations(extra, k)
    )
    assert lengths == {4: 10, 5: 16, 8: 5}
    assert all(n % 3 for n in lengths)
    masks = [1, 2, 4, 8, 16] + extra
    last = sum(mask.bit_count() % 2 for mask in masks)
    assert last == 8
    signed = [1, 1, 1, 1, 5 - last]
    assert sum(signed) == 1 and sum(max(0, d) for d in signed) == 4


if __name__ == "__main__":
    cases = [
        (2, (2, 4)),
        (2, (4, 2)),
        (2, (2, 2, 4)),
        (2, (2, 4, 2)),
        (2, (4, 2, 2)),
        (3, (3, 6)),
        (3, (6, 3)),
    ]
    counts = [check_flag(p, orders) for p, orders in cases]
    print(f"Mixed-order flag counts {counts}")
    check_cap()
    print("The uncapped example has 31 projected zeros and no marked zero.")
