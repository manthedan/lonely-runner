"""Replay finite parts of the fixed-summand and endpoint counting arguments."""

from itertools import combinations, product
from math import gcd


def subsums(a, mods):
    zero = (0,) * len(mods)
    sums = set()
    for x in a:
        sums |= {
            tuple((u + v) % m for u, v, m in zip(x, y, mods)) for y in sums | {zero}
        }
    return sums


def cyclic():
    tested = 0
    for q in range(3, 10):
        for b in range(q // 2 + 1, q):
            for a in combinations(range(1, q + b - 1), b):
                # Entries are a nondecreasing sequence in [1,q-1].
                w = tuple(j - i for i, j in enumerate(a))
                # The upper combination endpoint is exclusive.
                assert 1 <= w[0] <= w[-1] < q
                if (0,) in subsums([(x,) for x in w], (q,)):
                    continue
                best = max(w.count(x) for x in w)
                assert min(b // 2, b - best) <= q - 1 - b
                if b > 3 * q / 4:
                    assert best > q / 2 and any(
                        gcd(x, q) == 1 and w.count(x) == best for x in w
                    )
                tested += 1
    assert tested
    print("Cyclic exchange bounds passed.", tested)


def padding():
    tested = 0
    for e in (4, 6):
        for r in range(4):
            for word in product(list(product(range(e), range(2))), repeat=r):
                red = [x for x, y in subsums(word, (e, 2)) if y == 0]
                for a in range(r + 1):
                    real = word + ((1, 0),) * (e + a - 1 - r)
                    assert ((0, 0) not in subsums(real, (e, 2))) == all(
                        1 <= x <= r - a for x in red
                    )
                    tested += 1
    print("Padding systems passed.", tested)


def weights():
    # A direct witness of positive defect. Each nonzero word in the
    # seven-column kernel of this 4x7 binary matrix has weight four.
    cols = [1, 2, 4, 8, 7, 11, 13]
    masks = []
    for v in range(128):
        x = 0
        for i, a in enumerate(cols):
            if v >> i & 1:
                x ^= a
        if x == 0:
            masks.append(v.bit_count())
    assert sorted(masks) == [0] + [4] * 7
    for s in range(1, 11):
        for k in range(s + 1, 31):
            if k % 2:
                e = 2 * k
                b = (k + 1) // 2
                assert 4 * b % e == 2
                assert all(1 <= 4 * j * b % e <= 2 * s for j in range(1, s + 1))
                assert 7 * s + (e - 2 * s - 1) == e + 5 * s - 1
    for m in (1, 2, 3, 6, 10):
        for q in (1, 2, 6, 7, 9, 15, 20, 25):
            # Marginal in the finite gcd law of equation (3).
            cnt = {}
            for u in range(1, q + 1):
                g = gcd(m * u, q)
                cnt[g] = cnt.get(g, 0) + 1
            for g in range(1, q + 1):
                assert sum(w for d, w in cnt.items() if d % g == 0) == (
                    q * gcd(g, m) // g if q % g == 0 else 0
                )
    print("Positive defect examples and gcd laws passed.")


def patterns():
    checked = 0
    # Compare the compressed regular pattern of (2) with every subset.
    for m, q in ((2, 3), (2, 4), (3, 3)):
        e = m * q
        alpha = list(product(range(m), repeat=2))
        opts = range(m + 2) if m == 2 else range(4)
        for n in product(opts, repeat=len(alpha)):
            if sum(n) > e + 3 or (m == 3 and sum(n) < e - 2):
                continue
            if m == 3 and (n[0] != 0 or n[3] != 1 or n[6] != 2):
                continue
            word = [(1 + q * j, z) for (j, z), v in zip(alpha, n) for _ in range(v)]
            real = subsums(word, (e, m))
            calc = set()
            for a in product(*(range(min(v + 1, m)) for v in n)):
                b = sum(j * x for (j, _), x in zip(alpha, a))
                z = sum(c * x for (_, c), x in zip(alpha, a)) % m
                top = sum(n) - sum((v - u) % m for v, u in zip(n, a))
                for h in range(sum(a) or m, top + 1, m):
                    calc.add(((q * b + h) % e, z))
            assert real == calc
            checked += 1
    print("Regular subset patterns passed.", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    cyclic()
    padding()
    weights()
    patterns()
