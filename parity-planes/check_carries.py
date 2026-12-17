from collections import Counter
from itertools import product
from math import comb
from random import Random


def endpoints():
    q_tests = r_tests = 0
    for p in (19, 23, 29, 31, 37, 41, 43, 47, 53):
        for a, b in product(range(p // 8 + 1), repeat=2):
            for u in range(-p // 6, p // 6 + 1):
                bound_lo = -max(a, u - 1)
                bound_hi = max(-1, b - u)
                for A in range(p):
                    B = (-A - u) % p
                    q = (A + B + u) // p
                    SA = A if 2 * A < p else A - p
                    good = q == 1 and A <= p - 1 - a and B <= p - 1 - b
                    assert good == (not (bound_lo <= SA <= bound_hi))
                    q_tests += 1
            c, d = a, b
            for v in range(-p // 6, p // 6 + 1):
                for D in range(p):
                    C = (v + D) % p
                    r = (C - D - v) // p
                    valid = D <= p - 1 - d and C <= p - 1 - c
                    assert (r == -1 and valid) == (
                        v >= d + 1 and 0 <= p - d - 1 - D <= v - d - 1
                    )
                    r_tests += 1
    print("q and r endpoint tests:", q_tests, r_tests)


def product_series(lhs, rhs, n):
    res = [0] * (n + 1)
    for i, a in enumerate(lhs):
        for j, b in enumerate(rhs):
            if i + j <= n:
                res[i + j] += a * b
    return res


def reciprocal():
    R = Random(19811229)
    nonzero = total = 0
    for _ in range(2400):
        s, c, d = (R.randrange(5) for _ in range(3))
        h = s + c + d + 3
        tau = [R.randrange(5) for _ in range(h)]
        if sum(tau) < c + d + 2:
            tau[-1] += c + d + 2 - sum(tau)
        if (sum(tau) - c - d) % 2:
            tau[-1] += 1
        twice = sum(tau) - c - d - 2
        cap = twice + 4
        dgr = R.choice(list(range(s, -1, -2)))
        dj = R.randrange(dgr + 1)
        mask = Counter(R.randrange(h) for _ in range(dgr - dj))
        base = [1] + [0] * cap
        for i, shift in enumerate(tau):
            # (-1)^Xi (2 Xi - 1)^mask as Xi = 0, 1
            poly = [0] * (shift + 1)
            poly[0] += (-1) ** mask[i]
            poly[shift] -= 1
            base = product_series(base, poly, cap)
        pk = [comb(d + j, d) * (2 * j + d + 1) ** dj for j in range(cap + 1)]
        pc = [comb(c + j, c) for j in range(cap + 1)]
        g = product_series(product_series(base, pk, cap), pc, cap)
        assert not any(g[twice + 1 :])
        assert g[twice // 2] == 0
        assert all(g[j] == -g[twice - j] for j in range(twice + 1))
        total += 1
        nonzero += any(g)
    print("reciprocal series:", total, "nonzero:", nonzero)


def centers():
    tests = hits = ties = multiples = 0
    for m in range(1, 25):

        def pi(x, m=m):
            return (x % (2 * m)) // m

        for r, s in product(range(2 * m), repeat=2):
            carry = (r % m + s % m) >= m
            assert ((pi(r) + pi(s) - pi(r + s)) % 2) == carry
            tests += 1
            ties += r % m + s % m == m
        valid = set()
        for u in product(range(m), repeat=3):
            ok = all(sum(a + (a * n) % m >= m for a in u) % 2 == 0 for n in range(m))
            claim = u == (0, 0, 0) or (u.count(0) == 1 and len(set(u)) == 2)
            assert ok == claim
            hits += 1
            if ok:
                valid.add(u)
        for u, v in product(valid, repeat=2):
            if u == (0, 0, 0) or v == (0, 0, 0):
                continue
            add = tuple((x + y) % m for x, y in zip(u, v))
            if add in valid and sum(x + y >= m for x, y in zip(u, v)) % 2 == 0:
                assert u.index(0) == v.index(0)
            multiples += 1
    print(
        "center pairs:",
        tests,
        "ties:",
        ties,
        "triples:",
        hits,
        "generator pairs:",
        multiples,
    )


if __name__ == "__main__":
    endpoints()
    reciprocal()
    centers()
