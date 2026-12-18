"""Exhaustive finite group tests of the maximum length avoiding m marks."""

from itertools import combinations_with_replacement, product


def all_lists(p, r, q):
    group = list(product(*[range(p)] * r, range(q)))
    index = {g: i for i, g in enumerate(group)}
    field_zero = (1 << q) - 1
    translations = [
        [
            1
            << index[
                tuple((a[i] + b[i]) % p for i in range(r)) + ((a[-1] + b[-1]) % q,)
            ]
            for b in group
        ]
        for a in group[1:]
    ]
    # Extend any nonspanning sequence to span by adding basis positions,
    # which do not enter vector zeros. Put a basis first, sorted by marks,
    # then map it to the standard basis by a change of coordinates.
    states = set()
    for marks in combinations_with_replacement(range(q), r):
        sums = 0
        for vec in product(range(2), repeat=r):
            if any(vec):
                label = sum(a * b for a, b in zip(vec, marks)) % q
                sums |= 1 << index[vec + (label,)]
        states.add(sums)
    checked = edges = 0
    best = [-1] * (q + 1)
    depth = r
    while states:
        following = set()
        checked += len(states)
        for sums in states:
            assert not sums & 1
            k = (sums & field_zero).bit_count()
            for m in range(k + 1, q + 1):
                best[m] = depth
            terms = [i for i in range(1, len(group)) if sums >> i & 1]
            for trans in translations:
                val = sums | trans[0]
                for i in terms:
                    val |= trans[i]
                edges += 1
                if not val & 1:
                    assert val > sums
                    following.add(val)
        states = following
        depth += 1
    target = [(r - 1) * (p - 1) + m * p - 1 for m in range(1, q + 1)]
    print(
        "p r q",
        p,
        r,
        q,
        "states",
        checked,
        "extensions",
        edges,
        "maximum lengths",
        best[1:],
    )
    assert target == best[1:]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    for args in [
        (3, 1, 2),
        (5, 1, 3),
        (3, 1, 4),
        (3, 2, 2),
        (2, 2, 3),
        (2, 3, 3),
        (3, 3, 2),
        (2, 3, 5),
    ]:
        all_lists(*args)
