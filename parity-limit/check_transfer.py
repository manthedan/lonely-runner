"""Exact finite checks for the marked projection and boundary-packet arguments."""

from itertools import combinations, product
from random import Random


def rank(rows, p):
    rows = [[x % p for x in row] for row in rows]
    r = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        v = rows[r]
        inv = pow(v[j], -1, p)
        for w in rows[r + 1 :]:
            if w[j]:
                t = w[j] * inv
                w[:] = [(x - t * y) % p for x, y in zip(w, v)]
        r += 1
    return r


def exchanges():
    # B starts with an identity block. Vary its integral right inverse by
    # adding relations. Test both full and deficient spans before exchanges.
    rng = Random(7219)
    trials = 0
    for p, k in product((3, 5, 7, 11, 13), range(3)):
        for _ in range(100):
            m = k + rng.randint(1, 4)
            cols = [[int(i == j) for j in range(k)] for i in range(k)]
            cols.extend([[rng.randint(-2, 2) for _ in range(k)] for _ in range(m - k)])
            marks = [rng.randrange(2) for _ in cols]
            u = [[int(i == j) for j in range(k)] for i in range(m)]
            for i in range(k, m):
                for j in range(k):
                    t = rng.randint(-1, 1)
                    u[i][j] += t
                    for h in range(k):
                        u[h][j] -= t * cols[i][h]
            rel = [
                [
                    2 * (int(i == j) - sum(x * y for x, y in zip(u[j], cols[i])))
                    for j in range(m)
                ]
                for i in range(m)
            ]
            counts = [max(2, *(abs(w[j]) for w in rel)) for j in range(m)]
            d = rng.randint(0, 3 - k)
            scalar = [rng.randrange(p) for _ in range(k)]
            data = []
            swaps = []
            for col, n in zip(cols, counts):
                fixed = sum(a * b for a, b in zip(col, scalar)) % p
                pool = [
                    col + [rng.randrange(p) for _ in range(d)] + [fixed] * (3 - k - d)
                    for _ in range(n)
                ]
                data.append(pool)
                swaps.extend([[x - y for x, y in zip(v, pool[0])] for v in pool[1:]])
            moves = []
            for w in rel:
                assert sum(a * c for a, c in zip(w, marks)) % 2 == 0
                move = [0, 0, 0]
                for a, pool in zip(w, data):
                    for v in pool[: abs(a)]:
                        for j in range(3):
                            move[j] += v[j] if a > 0 else -v[j]
                assert move[:k] == [0] * k
                moves.append(move)
            assert k + rank(swaps + moves, p) == rank(
                [row for group in data for row in group], p
            )
            trials += 1
    return trials


def growth():
    # Exhaust all small sets of density <=1/2, then sample dimension three.
    trials = 0
    rng = Random(119)
    for p, d in ((3, 1), (5, 1), (7, 1), (3, 2), (3, 3), (5, 3)):
        group = list(product(range(p), repeat=d))
        n = len(group)
        if n <= 9:
            samples = (s for k in range(1, n // 2 + 1) for s in combinations(group, k))
        else:
            samples = [rng.sample(group, rng.randint(1, n // 2)) for _ in range(250)]
        for sample in samples:
            subset = set(sample)
            z = len(subset)
            h = min(i for i in range(2, p + 1) if i**d >= 2 * z)
            gains = []
            for j in range(d):
                shifted = set()
                for point in subset:
                    v = list(point)
                    v[j] = (v[j] + 1) % p
                    shifted.add(tuple(v))
                gains.append(len(shifted - subset))
            assert 2 * d * (h - 1) * max(gains) >= z
            trials += 1
    return trials


def boundary():
    # Numerators of capacities with denominator 10. Enumerate both signs
    # with primitive multiples 1, 2, 3, and every possible kernel mass.
    den, p = 10, 101
    sides = []
    for a in product(range(11), range(6), range(4)):
        reach = sum(i * x for i, x in enumerate(a, 1))
        if 1 <= reach <= den:
            sides.append((a, reach))
    trials = 0
    for (pos, up), (neg, down), kernel in product(sides, sides, range(11)):
        cap = max(up, down)
        if kernel + sum(pos) + sum(neg) - cap <= den:
            continue
        assert kernel * cap + sum(pos) * sum(neg) > den * cap
        used_pos, used_neg = [0] * 3, [0] * 3
        packets = [(0,)] * (p * kernel // den)
        for i, a in enumerate(pos, 1):
            for j, b in enumerate(neg, 1):
                n = p * a * b // (den * cap)
                used_pos[i - 1] += j * n
                used_neg[j - 1] += i * n
                packet = (i,) * j + (-j,) * i
                assert not sum(packet)
                packets.extend([packet] * n)
        assert all(den * u <= p * a for u, a in zip(used_pos, pos))
        assert all(den * u <= p * a for u, a in zip(used_neg, neg))
        assert len(packets) > p
        trials += 1
    return trials


if __name__ == "__main__":
    print("Marked exchange spans:", exchanges())
    print("Digit-box gain inequalities:", growth())
    print("Boundary-packet allocations:", boundary())
