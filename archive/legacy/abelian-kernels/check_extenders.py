"""Exhaust all reachable subset sums of length D(K)-2 for small rank-two K."""

from itertools import product


def check(s, t):
    assert t % s == 0
    group = list(product(range(s), range(t)))
    index = {u: i for i, u in enumerate(group)}
    negative = [1 << index[-i % s, -j % t] for i, j in group]
    forms = [
        sum(1 << k for k, (i, j) in enumerate(group) if (a * i + b * j) % s == 1)
        for a, b in product(range(s), repeat=2)
    ]
    shifts = []
    # Encode each group by rows of t bits, with t the larger order.
    entire = (1 << len(group)) - 1
    for i, j in group[1:]:
        low = sum(((1 << (t - j)) - 1) << (k * t) for k in range(s))
        high = entire ^ low
        shifts.append((negative[index[i, j]], low, high, j, i * t))
    states = {1}
    extensions = 0
    for _ in range(s + t - 3):
        new = set()
        for mask in states:
            for bad, lo, hi, j, offset in shifts:
                if mask & bad:
                    continue
                rotated = ((mask & lo) << j) | ((mask & hi) >> (t - j))
                moved = ((rotated << offset) & entire) | (
                    rotated >> (len(group) - offset)
                )
                value = mask | moved
                assert value != mask
                new.add(value)
                extensions += 1
        states = new
    covers = maximal = 0
    for mask in states:
        extenders = sum(1 << i for i, test in enumerate(negative) if not mask & test)
        if not extenders:
            continue
        assert any(extenders & form == extenders for form in forms)
        covers += 1
        maximal += extenders.bit_count() == t
    print(
        "orders",
        s,
        t,
        "extensions, final states, nonempty, full fiber",
        extensions,
        len(states),
        covers,
        maximal,
        flush=True,
    )
    return extensions, len(states), covers, maximal


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    cases = (
        (2, 2),
        (2, 4),
        (2, 6),
        (2, 8),
        (2, 10),
        (2, 12),
        (3, 3),
        (3, 6),
        (3, 9),
        (4, 4),
        (4, 8),
        (5, 5),
        (6, 6),
    )
    print("totals", *(sum(entry) for entry in zip(*(check(s, t) for s, t in cases))))
