"""Finite identities for prime changes and two interval-root tests."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def dot(row, vector):
    return sum(a * b for a, b in zip(row, vector, strict=True))


def frame_changes():
    trials = examined = inside = surviving = 0
    for rank, p, q in ((2, 3, 5), (3, 5, 2), (3, 2, 3), (4, 3, 2)):
        for seed in range(5):
            left = (1,) + tuple((seed + i * i) % p for i in range(1, rank))
            right = (1,) + tuple((seed * i + i + 1) % q for i in range(1, rank))
            tail = tuple((seed + i) % q for i in range(1, rank))
            drift = ((1 - dot(right[1:], tail)) % q,) + tail
            assert dot(right, drift) % q == 1
            allowed = {tuple(k * x % q for x in drift) for k in range(q)}
            size = old = 0
            for w in product(range(p * q), repeat=rank):
                projected = dot(right, w)
                hidden = tuple(x - y * projected for x, y in zip(w, drift, strict=True))
                local = dot(left, w) % p == 0 and all(x % q == 0 for x in hidden)
                line = tuple(x % q for x in w) in allowed
                assert local == (dot(left, w) % p == 0 and line)
                examined += 1
                if not local:
                    continue
                size += 1
                physical = projected * pow(p, -1, q) % q
                if all(x % q == 0 for x in w):
                    original = tuple(x // q for x in w)
                    assert dot(left, original) % p == 0 and physical == 0
                    old += 1
            assert size == q * p ** (rank - 1) and old == p ** (rank - 1)
            trials += 1
            inside += size
            surviving += old
    return trials, examined, inside, surviving


def lines():
    boxes = total = directions = collisions = off = 0
    for q in (3, 5, 7, 11, 13):
        sigma = {
            d: min(
                max(abs(u), abs(v))
                for u in range(1, q)
                for v in (u * d % q, u * d % q - q)
            )
            for d in range(1, q)
        }
        for radius in range(1, q):
            assert sum(s <= radius for s in sigma.values()) <= 4 * radius**2
        for rank in range(2, 5):
            for lengths in combinations_with_replacement(range(1, min(q, 7)), rank):
                limits = lengths[::-1]
                entries = {}
                for x in product(*(range(1, r + 1) for r in limits)):
                    if gcd(*x[-2:]) != 1:
                        continue
                    line = tuple(n * pow(x[-1], -1, q) % q for n in x)
                    for y in entries.setdefault(line, []):
                        d = y[-1] * pow(x[-1], -1, q) % q
                        assert d != 1 and y[-1] * x[-2] != x[-1] * y[-2]
                        assert sigma[d] <= limits[-1]
                        assert 2 * limits[-2] * sigma[d] >= q
                        off += 2
                    entries[line].append(x)
                size = sum(map(len, entries.values()))
                second = sum(len(z) ** 2 for z in entries.values())
                assert len(entries) * second >= size * size
                boxes += 1
                total += size
                directions += len(entries)
                collisions += second
    assert total + off == collisions and off > 100
    return boxes, total, directions, collisions, off


def change():
    maps = roots = pairs = chosen = 0
    for p, q in ((p, q) for p in (2, 3, 5, 7) for q in (2, 3, 5, 7) if p != q):
        for n in range(2, 15):
            seen = Counter()
            matches = Counter()
            new = range(q * n)
            for x in range(p * n):
                for j in range(q):
                    z = q * (x // p) + j
                    assert p * (z - j) == q * (x - x % p)
                    seen[z] += 1
                    roots += 1
                    for y in range(x % p, p * n, p):
                        if y == x:
                            continue
                        w = q * (y // p) + j
                        assert p * (w - z) == q * (y - x)
                        matches[z, w] += 1
                        pairs += 1
            assert all(seen[z] == p for z in new)
            assert all(
                matches[z, w] == p
                for z in new
                for w in new
                if z != w and (w - z) % q == 0
            )
            for modulus in (3, 5):
                target = {z: w for z in new if (w := (z + q) % (q * n)) % modulus != 1}
                assert sum(matches[z, w] for z, w in target.items()) == p * len(target)
                chosen += len(target)
            maps += 1
    return maps, roots, pairs, chosen


def intervals():
    length = 480
    # epsilon=1/24, length*epsilon=20
    trials = good = near = bad = 0
    for shifts in product((-1, 0, 1), repeat=5):
        base = {k * length for k in (*range(-5, -2), *range(3, 6))}
        base.update((k - 2) * length + v for k, v in enumerate(shifts))
        for deltas in combinations((-510, -480, -246, -1, 0, 8, 232, 480, 524), 2):
            centers = base.union(deltas)
            for hole in (0, 1):
                points = centers if not hole else {x for x in centers if abs(x) > 2}
                starts = Counter()
                for x in points:
                    starts[max(x - length // 2, -5 * length)] += 1
                    starts[min(x + length // 2, 5 * length)] -= 1
                miss = excess = active = 0
                old = -5 * length
                for s, jump in sorted(starts.items()):
                    miss += (active == 0) * (s - old)
                    excess += max(0, active - 1) * (s - old)
                    active += jump
                    old = s
                close = right = 0
                for x in points:
                    if abs(x) > length:
                        continue
                    close += any(0 < abs(y - x) <= length // 2 for y in points)
                    right += any(abs(y - x - length) <= 20 for y in points)
                assert close * length <= 4 * excess
                if miss + excess < 5:
                    assert right > 0
                    good += 1
                trials += 1
                near += right
                bad += close
    assert good > 10 and bad > 0
    return trials, good, near, bad


if __name__ == "__main__":
    for test in (frame_changes, lines, change, intervals):
        print(test.__name__, *test())
