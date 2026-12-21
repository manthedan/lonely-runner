"""Exact finite pressure checks for main.md. Not a proof of the limiting claims."""

from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt
from random import Random


def path_exponents():
    total = 0
    for n in (19, 30):
        for tau in range(n + 1):
            for alpha in range(tau + 1, n + 1):
                beta = alpha - tau
                for left, right in product(range(alpha + 1), range(beta + 1)):
                    if left + right == 0:
                        continue
                    f = alpha - left
                    u = beta - right
                    width = left + right
                    q = min(left, right)
                    k = 1
                    while True:
                        gain = beta + (k // 2) * width
                        if k % 2 == 0:
                            gain -= q
                        if gain > n:
                            break
                        k += 1
                    height = n + k * width - gain
                    if left <= beta:
                        assert height <= n + k * beta
                        if k >= 3:
                            assert height * (k - 2) <= (2 * k - 1) * (n - beta)
                            assert 2 * height <= 5 * n
                    if k == 2:
                        assert height == n - beta + max(left, right) + 2 * q
                    if beta + left > n:
                        assert k == 2
                        assert height <= n + 2 * alpha - tau - f - 2 * u
                    if beta + right > n:
                        assert k == 2
                        assert height <= n + 2 * alpha - 2 * f - u
                    total += 1
    return total


def paths_in_lifts():
    # On each side the coordinates are rational with opposite denominators cleared.
    rng = Random(171910)
    seen = Counter()
    for _ in range(3000):
        m = rng.randint(5, 400)
        length = rng.randint(1, 9)
        offset = rng.randint(0, 1)
        units = [j for j in range(1, 120) if gcd(j, m) == 1]
        t = [rng.choice(units) for _ in range(length + 1)]
        f = [rng.randint(1, 19) for _ in range(length + 1)]
        v = [
            rng.randint(1, 19) if (i + offset) % 2 == 0 else 1
            for i in range(length + 1)
        ]
        u = [x * y for x, y in zip(t, f)]
        p = q = 1
        cut = 1
        for i in range(length):
            left, right = u[i] * v[i + 1], u[i + 1] * v[i]
            # The two residual multipliers give an exact edge congruence.
            a = rng.randint(1, 90)
            b = -a * left + m * rng.randint(-5, 5)
            a *= right
            assert (a * left + b * right) % m == 0
            p *= a
            q *= b
            if i > 0:
                cut *= u[i] * v[i]
        reduced = m // gcd(m, cut)
        assert (p * u[0] * v[-1] - (-1) ** length * q * u[-1] * v[0]) % reduced == 0
        seen[reduced == m] += 1
    return seen


def gaps():
    counts = Counter()
    n = 240
    for mu in range(5 * n // 2 + 1, 3 * n + 1):
        for alpha in range((mu - n + 1) // 2, n + 1):
            lower = 2 * alpha + n - mu
            h = n - alpha
            two_rho = 2 * mu - 5 * n
            delta = 3 * h + two_rho
            gamma = 2 * h + two_rho
            two_e = max(0, h - two_rho)
            two_u = 3 * alpha - 2 * n
            assert 0 <= lower < alpha - n // 2
            assert delta == alpha - 2 * lower
            assert gamma == 2 * alpha - n - 2 * lower
            assert two_e < 2 * gamma <= 2 * delta
            assert 2 * alpha > 2 * lower + 3 * two_e
            assert 4 * min(2 * lower, two_e) < alpha
            assert 4 * two_u - alpha > 4 * lower
            assert 3 * alpha - 2 * n - lower > lower
            counts["base"] += 1
            for t in range(lower + 1):
                for f in range(lower - t + 1, alpha + 1):
                    beta = alpha - t
                    if beta + alpha - f > n:
                        assert n + 2 * alpha - t - f < mu
                        counts["second order"] += 1
                    else:
                        assert f >= mu - 2 * n > lower
                        assert alpha - f <= beta
                        assert n + 2 * alpha - 2 * f < mu
                        counts["later crossing"] += 1
            for s in range(1, alpha + 1):
                if 2 * (3 * alpha - 2 * n - lower + s) <= alpha:
                    assert 2 * s <= two_e
                    counts["residual"] += 1
    return counts


def subset_games():
    def parts(total, minimum):
        if total == 0:
            yield ()
            return
        for head in range(minimum, total + 1):
            for rest in parts(total - head, head):
                yield (head,) + rest

    counts = Counter()
    for total in range(7, 25):
        for lower in range(1, total // 2 + 1):
            delta = total - 2 * lower
            if delta < 2:
                continue
            for small in range(lower + 1):
                for weights in parts(total - small, delta):
                    if not weights or max(weights) > lower:
                        continue
                    whole = (1 << len(weights)) - 1
                    size = [
                        sum(w for i, w in enumerate(weights) if mask & (1 << i))
                        for mask in range(whole + 1)
                    ]
                    if any(lower - small < value < total - lower for value in size):
                        continue
                    counts["partition"] += 1
                    for mask in range(whole + 1):
                        assert (size[mask] <= lower) == (size[mask ^ whole] > lower)
                    minimal = [
                        mask
                        for mask in range(whole + 1)
                        if size[mask] > lower
                        and all(
                            size[mask ^ (1 << i)] <= lower
                            for i in range(len(weights))
                            if mask & (1 << i)
                        )
                    ]
                    if all(a | b == whole for a, b in combinations(minimal, 2)):
                        assert len(weights) == 3
                        assert sorted(minimal) == [3, 5, 6]
                        counts["three"] += 1
                    else:
                        counts["missing"] += 1
                        assert any(
                            total - size[a | b] >= delta
                            for a, b in combinations(minimal, 2)
                        )
    return counts


def primes(end):
    return [p for p in range(2, end + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def rectangles():
    rng = Random(901239)
    selected = primes(1000)
    count = 0
    for p in [3, 5, 7, 11, 13]:
        for _ in range(300):
            rows = rng.choices(range(1, p), k=2)
            cols = rng.choices(range(1, p), k=2)
            used = {p}
            cells = []
            for row, col in product(rows, cols):
                choices = [b for b in selected if b not in used]
                b = rng.choice(choices)
                used.add(b)
                aa = [
                    a
                    for a in selected
                    if a not in used and (a - row * col * b) % p == 0
                ]
                if not aa:
                    break
                a = rng.choice(aa)
                used.add(a)
                cells.append((a, b))
            if len(cells) < 4:
                continue
            (a, b), (c, d), (e, f), (g, h) = cells
            determinant = a * g * d * f - c * e * b * h
            assert determinant != 0 and determinant % p == 0
            count += 1
    return count


def tail():
    count = 0
    ps = primes(500)
    for n in range(10, 240):
        for t in [2, 3, 4, 5]:
            # Direct inclusion-exclusion in a band with at most two large primes.
            lower = t + 1
            while (lower - t) ** 3 <= 2 * n:
                lower += 1
            band = [p for p in ps if lower < p <= n]
            direct = sum(any(i % p == 0 for p in band) for i in range(1, 2 * n + 1))
            sieve = sum(2 * n // p for p in band)
            sieve -= sum(2 * n // (p * q) for p, q in combinations(band, 2))
            assert direct == sieve
            count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    print("Path exponent tuples", path_exponents())
    print("Paths grouped by absence of modulus loss", paths_in_lifts())
    print("Divisor bounds", gaps())
    print("Factor patterns", subset_games())
    print("Prime rectangles", rectangles())
    print("Two-prime inclusion-exclusion", tail())
