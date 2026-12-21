"""Enumerate translation orbits and their projections to lower two-power levels."""

from collections import Counter
from itertools import product


def subgroups(n):
    """Adjoin one cyclic subgroup at a time."""
    start = frozenset([(0, 0)])
    seen = {start}
    todo = [start]
    points = set(product(range(n), repeat=2))
    while todo:
        h = todo.pop()
        yield h
        remaining = points - h
        while remaining:
            x, y = min(remaining)
            generated = set(h)
            for i in range(1, n):
                if (i * x % n, i * y % n) in h:
                    break
                generated.update(((u + i * x) % n, (v + i * y) % n) for u, v in h)
            # Adjoining any point of the first coset produces the same subgroup.
            remaining.difference_update(((u + x) % n, (v + y) % n) for u, v in h)
            new = frozenset(generated)
            if new not in seen:
                seen.add(new)
                todo.append(new)


def check(k):
    n = 2**k
    counts = Counter()
    orbits = checks = 0
    for h in subgroups(n):
        length = len(h)
        j = length.bit_length() - 1
        assert 2**j == length
        counts[j] += 1
        previous = length
        for t in range(k + 1):
            image = {(x % (n >> t), y % (n >> t)) for x, y in h}
            assert previous % len(image) == 0 and previous <= 4 * len(image)
            previous = len(image)
            if len(image) == 1:
                # The fixed multiple factors the map through [2**(k-t)].
                degree = 4 ** (k - t)
                assert length**2 * degree >= n**2
                if j < k:
                    assert degree % 4 ** (k - j) == 0
                break
        if j < k:
            assert all((x * length) % n == (y * length) % n == 0 for x, y in h)
        pending = set(product(range(n), repeat=2))
        while pending:
            a, b = min(pending)
            orbit = {((x + a) % n, (y + b) % n) for x, y in h}
            assert len(orbit) == length and orbit <= pending
            pending -= orbit
            for r in range(k + 1):
                projection = {(u % (n >> r), v % (n >> r)) for u, v in orbit}
                if r >= j:
                    assert len(projection) == 1
                checks += 1
            orbits += 1
    assert counts == Counter(
        {i: 2 ** (min(i, 2 * k - i) + 1) - 1 for i in range(2 * k + 1)}
    )
    print(
        f"mod {n}: {sum(counts.values())} subgroups, {orbits} orbits, {checks} projections"
    )


if __name__ == "__main__":
    for k in (3, 4):
        check(k)
