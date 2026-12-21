"""Finite support checks for the five-prime proof. Use python3 -IB."""

from itertools import combinations

if not __debug__:
    raise RuntimeError("Assertions required.")


def block(n):
    return (1 << n) - 1


def subsets(n, size):
    for slots in combinations(range(n), size):
        yield sum(1 << i for i in slots)


def consecutive(bits):
    low = bits & -bits
    return low * block(bits.bit_count()) == bits


def translated(n, k, slots):
    for positions in combinations(range(n), k):
        yield sum(1 << positions[i] for i in range(k) if slots >> i & 1)


def sliding(n, k, slots):
    family = set(translated(n, k, slots))
    first = min(family)
    known = first
    for mask in family:
        known |= mask
    size = slots.bit_count()
    assert known.bit_count() >= size + n - k + (n > k and not consecutive(slots))
    checks = 0
    for i in range(n):
        if not known >> i & 1:
            continue
        omitted = 1 << i if first >> i & 1 else first & -first
        record = first ^ omitted
        assert not record >> i & 1 and record.bit_count() - 1 == size - 2
        checks += 1
    # With all labels supplied the first support follows from any of these records.
    current = first
    while current != known:
        old = current
        for mask in family:
            if (mask & ~current).bit_count() == 1:
                current |= mask
        assert current != old
    return known, checks


def rank_rule(n, k, slots):
    assert consecutive(slots)
    start = (slots & -slots).bit_length() - 1
    size = slots.bit_count()
    core = block(size + n - k) << start
    pivot_window = range(start, start + size + 1)
    pivot_core = block(size + 1) << start
    assert pivot_core & core == pivot_core
    checks = 0
    for triple in combinations(pivot_window, 3):
        record = pivot_core ^ sum(1 << i for i in triple)
        assert record.bit_count() - 1 == size - 3
        assert not any(record >> i & 1 for i in triple)
        checks += 1
    return core, checks


def short_support(k):
    checks = 0
    for size in range(2, k + 1):
        for slots in subsets(k, size):
            n = (
                12
                if k == 8 or size == 9 or (size == 8 and not consecutive(slots))
                else 13
            )
            if (
                size >= k - 1
                and consecutive(slots)
                or (k == 9 and size == 7 and consecutive(slots))
            ):
                scope, num = rank_rule(n, k, slots)
                cost = size - 3
            else:
                scope, num = sliding(n, k, slots)
                cost = size - 2
            checks += num
            assert cost <= 6 and (cost < 6 or (k, n) == (9, 12))
            assert scope.bit_count() >= {6: 12, 5: 12, 4: 10, 3: 7}.get(cost, 2)
    print("short supports", k, checks)


def three(d):
    n = 2 * d
    p, k = d + 2, d + 3
    target = 10 if d == 6 else 7
    checks = 0
    for size in range(2, p):
        for slots in subsets(p, size):
            if size == p - 1:
                if not consecutive(slots):
                    assert slots & 1 and slots >> (p - 1) == 1
                    continue
                scope, num = rank_rule(n, p, slots)
                cost = size - 3
            else:
                scope, num = sliding(n, p, slots)
                cost = size - 2
            checks += num
            assert cost <= d - 2 and scope.bit_count() >= {4: 10, 3: 7}.get(cost, 2)
    for size in range(2, d + 1):
        for slots in subsets(k, size):
            scope, num = sliding(n, k, slots)
            checks += num
            if size == d and scope.bit_count() < target:
                assert d == 6 and scope.bit_count() == 9 and consecutive(scope)
                for i in range(n):
                    if scope >> i & 1:
                        continue
                    for seq in combinations(
                        [j for j in range(n) if scope >> j & 1], p - 1
                    ):
                        assert i < min(seq) or i > max(seq)
                        checks += 1
            elif size >= 5:
                assert scope.bit_count() >= {5: 7, 6: 10}[size]
        for slots in subsets(n, size):
            for i in range(n):
                extra = sorted(j for j in range(n) if not slots >> j & 1 and j != i)[
                    : d - size
                ]
                assert i not in extra and size + len(extra) == d
                assert n - (d + 1) >= 2
                checks += 1
    print("three omissions", d, checks)


for k in (8, 9):
    short_support(k)
for d in (5, 6):
    three(d)
