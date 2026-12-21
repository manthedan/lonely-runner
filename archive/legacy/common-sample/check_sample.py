"""Exact small checks of weighted tests and capped representations."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def signed(u, modulus):
    r = u % modulus
    return r if 2 * r <= modulus else r - modulus


def ball(labels, n):
    steps = {0, *labels, *(-u for u in labels)}
    sums = {0}
    for _ in range(n):
        sums = {x + y for x in sums for y in steps}
    return sums


def check_minors():
    total = 0
    for m in range(3, 13):
        for speeds in combinations(range(1, m + 1), 3):
            rows = [tuple(signed(w * x, m) for w in speeds) for x in range(1, m)]
            for (a, b, c), (d, e, f), (g, h, i) in combinations(rows, 3):
                det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
                assert det % (m * m) == 0
                total += 1
    return total


def convolve(counts, step, width):
    """Add one uniform from 0, ..., width-1 in units of step, cyclically."""
    m = len(counts)
    result = [0] * m
    for start in range(gcd(step, m)):
        value = sum(counts[(start - j * step) % m] for j in range(width))
        t = start
        while True:
            result[t] = value
            t = (t + step) % m
            if t == start:
                break
            value += counts[t] - counts[(t - width * step) % m]
    assert min(result) >= 0
    assert sum(result) == width * sum(counts)
    return result


def check_convolution():
    total = 0
    for m in range(1, 11):
        data = [i * i + 1 for i in range(m)]
        for step, width in product(range(-m, m + 1), range(1, 25)):
            direct = [
                sum(data[(i - step * j) % m] for j in range(width)) for i in range(m)
            ]
            assert convolve(data, step, width) == direct
            total += 1
    return total


def test_sample(labels, n, stats, initial=()):
    """Use toy cutoffs L=5, d+1=5, J=2 and integral reciprocal widths."""
    labels = sorted(labels)
    m = max(labels)
    square = [0] * m
    tests = []

    def add(w, b):
        tests.append((w, b))
        for x in range(m):
            square[x] += (b * signed(x * w, m)) ** 2

    for w in initial:
        assert w in labels
        add(w, 25 * n)
    for b in (25 * n, 50 * n, 100 * n):
        while True:
            near = [x for x in range(m) if square[x] <= 25 * m * m]
            witness = next(
                (
                    (x, w)
                    for x in near
                    for w in labels
                    if b * abs(signed(x * w, m)) > 4 * m
                ),
                None,
            )
            if witness is None:
                break
            x, w = witness
            touched = []
            for y in range(m):
                if square[y] > m * m:
                    continue
                pair = y, (x + y) % m
                assert max(square[z] for z in pair) <= 36 * m * m
                touched.append(
                    next(z for z in pair if b * abs(signed(z * w, m)) > 2 * m)
                )
            assert max(Counter(touched).values()) <= 2
            stats["pairs"] += len(touched)
            stats["added"] += 1
            add(w, b)
    # R>L implies at least one b||wx/m|| exceeds L/sqrt(len(tests)).
    # The geometric sum bound then gives total tail less than Phi(0)/4.
    assert 4 * m * len(tests) ** 5 < 100**5
    weights = [1] + [0] * (m - 1)
    caps = Counter()
    for w, b in tests:
        caps[w] += 5 * b
        for _ in range(5):
            weights = convolve(weights, w, b)
            weights = convolve(weights, -w, b)
    assert sum(weights) == prod(b**10 for _, b in tests)
    # Record one explicit, signed lifted sum per residue independently.
    lift = {0: 0}
    for w, cap in caps.items():
        nxt = {}
        for x in lift.values():
            for j in range(-min(cap, m), min(cap, m) + 1):
                nxt.setdefault((x + j * w) % m, x + j * w)
                if len(nxt) == m:
                    break
            if len(nxt) == m:
                break
        lift = nxt
    assert set(lift) == {x for x, v in enumerate(weights) if v}
    budget = n + sum(caps.values())
    targets = ball(labels, n)
    for t in targets:
        assert all(25 * abs(signed(t * x, m)) <= m for x in near)
        assert weights[t % m] > 0
        coefficient, err = divmod(t - lift[t % m], m)
        assert err == 0 and abs(coefficient) <= budget
    caps[m] += budget
    translate = sum(w * c for w, c in caps.items())
    assert all(0 <= t + translate <= 2 * translate for t in targets)
    stats["lists"] += 1
    stats["targets"] += len(targets)
    stats["nonzero returns"] += len(near) - 1
    stats["repeated"] += len(tests) - len({w for w, b in tests})
    return set(caps)


def check_samples():
    stats = Counter()
    for n in range(2, 5):
        for bits in range(1, 256):
            test_sample([i + 1 for i in range(8) if bits >> i & 1], n, stats)
    for m in (71, 120, 181, 210, 301, 420, 1009, 1200):
        for n in (2, 4):
            for steps in ((1, 2, 3), (3, 6, 15), (m // 2, m // 3, m // 7)):
                labels = {*steps, m}
                test_sample(labels, n, stats, (steps[0], steps[0]))
    labels = set(range(2, 24))
    samples = []
    for _ in range(5):
        chosen = test_sample(labels, 3, stats)
        samples.append(chosen)
        labels.difference_update(chosen)
    assert labels
    deletions = 0
    for count in range(len(samples)):
        for deleted in combinations(range(2, 24), count):
            assert any(s.isdisjoint(deleted) for s in samples)
            deletions += 1
    return stats, deletions


if __name__ == "__main__":
    print("Residual minors", check_minors())
    print("Cyclic convolutions", check_convolution())
    stats, deletions = check_samples()
    for key in sorted(stats):
        print(key, stats[key])
    print("Deletion sets", deletions)
