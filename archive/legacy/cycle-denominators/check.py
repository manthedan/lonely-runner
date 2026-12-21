"""Finite checks for the common-denominator second moment."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd

LABELS = (5, 7, 11)


def leg_list(a, d):
    out = []
    for q, h in permutations(LABELS, 2):
        I, w = divmod(q * a, d)
        for L in range(h):
            C = I - L
            # m=a/d, v=w/d, u=U/(hd).
            U = w + L * d
            assert q * a - U == C * d
            out.append((q, h, C, U, L))
    return out


def matching():
    total = hits = right = bad = end = 0
    for d in range(1, 51):
        for a in range(d):
            if gcd(a, d) != 1:
                continue
            for q, h, C, U, L in leg_list(a, d):
                total += 1
                reduced = h * d // gcd(U, h * d)
                matched = d % h != 0 and (q * a - C * d) % h == 0
                assert matched == (reduced % h != 0)
                if not matched:
                    end += 1
                    continue
                hits += 1
                if d % q == 0:
                    bad += 1
                    continue
                I, w = divmod(q * a, d)
                assert gcd(w, d) == 1
                assert (w + I * d) % q == 0
                assert (w + L * d) % h == 0
                assert U % h == 0 and gcd(U // h, d) == 1
                right += 1
    print("matches", total, hits, right, bad, end)


def resonances():
    counts = Counter()
    for d in (2, 3, 5, 7, 8, 9, 11, 13):
        a = d // 2 + 1 if d % 2 else 1
        groups = defaultdict(list)
        for q, h, C, U, _ in leg_list(a, d):
            z = C * pow(q, -1, h) % h
            for n in range(-8, 9):
                l, x = divmod(n * U, d * h)
                key = (x // gcd(x, d * h), d * h // gcd(x, d * h))
                groups[key].append((q, h, C, U, z, n, l))
        seen = {}
        for rows in groups.values():
            for (q, h, C, _, z, n, l), (r, k, F, _, w, t, j) in permutations(rows, 2):
                if q == r:
                    continue
                counts["total"] += 1
                B = n * q * k - t * r * h
                E = n * C * k - t * F * h + (l - j) * h * k
                assert B * a == E * d
                if h != k or z != w:
                    key = (q, h, C, r, k, F, B)
                    assert seen.setdefault(key, (n, t)) == (n, t)
                    counts["unique"] += 1
                if not B:
                    assert E == 0
                    counts["zero"] += 1
                    if h != k:
                        assert n == t == 0
                    else:
                        assert n % r == t % q == 0 and n // r == t // q
                        assert z == w or n == t == 0
                        counts["same_zero"] += 1
                    continue
                D = gcd(B, E)
                assert D * d == abs(B)
                if h != k:
                    if D % h:
                        assert (a - z * d) % h == 0 and d % h
                        counts["one"] += 1
                    if D % k:
                        assert (a - w * d) % k == 0 and d % k
                        counts["one"] += 1
                    counts["cross"] += q == k or r == h
                    counts["both"] += D % h != 0 and D % k != 0
                else:
                    assert D % h == 0
                    assert (n * q * z - t * r * w - E // h) % h == 0
                    if z == w and D % (h * h):
                        assert (a - z * d) % h == 0 and d % h
                        counts["same_match"] += 1
                    counts["different"] += z != w
    print("resonances", dict(counts))


def right():
    total = single = mixed = trials = 0
    for a, m in ((1, 2), (2, 3), (3, 5), (7, 11), (9, 25), (7, 29)):
        legs = leg_list(a, m)
        for d in range(1, 401):
            hits = defaultdict(list)
            for q, h, C, U, L in legs:
                trials += 1
                b = (d * U + h * m // 2) // (h * m)
                if 4 * max(LABELS) * abs(d * U - b * h * m) > h * m:
                    continue
                if gcd(b, d) > 1 or d % h == 0:
                    continue
                c = h * b - L * d
                assert gcd(c, d) == 1 and (c + L * d) % h == 0
                w = q * a % m
                assert 4 * abs(w * d - c * m) <= m
                hits[q].append((h, L, c))
                total += 1
            for rows in hits.values():
                for (h, L, c), (k, H, f) in product(rows, repeat=2):
                    assert c == f
                    if h == k:
                        assert L == H
                        single += 1
                    else:
                        assert (c + L * d) % h == 0 and (c + H * d) % k == 0
                        mixed += 1
    print("right", trials, total, single, mixed)


def margins():
    base = 120
    J = 5 * base // 3
    setting = first = second = third = 0
    for t in range(1, base // 8 + 1):
        for g in range(base // 3, 2 * base // 3 - 2 * t + 1):
            setting += 1
            j = base - 2 * t
            rho = J - j
            A = 2 * base - g
            delta2 = 4 * base - g - j
            assert J >= A and base + j >= A and rho < base
            assert 2 * (j + t - base) + delta2 < 2 * J
            assert delta2 < 4 * base and 2 * A < 4 * base
            assert J + base // 3 + A - base < 2 * J
            for delta in range(4 * base):
                if delta <= base // 3:
                    assert base + J + base // 3 + delta <= 2 * J
                    assert A - 2 * delta + 2 * (J - base) + delta <= 2 * J
                    first += 1
                else:
                    assert base + A - 2 * delta < 2 * base
                    if 2 * delta <= A:
                        assert A - delta + 2 * base <= 2 * J
                        second += 1
                    if 2 * delta > delta2:
                        assert max(0, 4 * base - g - 2 * delta) + rho < J
                        third += 1
    print("exponents", setting, first, second, third)


if __name__ == "__main__":
    matching()
    resonances()
    right()
    margins()
