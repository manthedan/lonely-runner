"""Exact finite checks of Wave 67A. Standalone, including under python3 -OB."""

from fractions import Fraction as F
from math import gcd, isqrt, prod


def check(condition, *details):
    if not condition:
        raise ValueError(details)


def units(D):
    return [u for u in range(1, D + 1) if gcd(u, D) == 1]


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def intervals(D, menu, u):
    """Intervals for each label multiplier, independent of the closed formula."""
    for i, (a, b, h) in enumerate(menu):
        for m in range(1, int((D + 1) * b) + 1):
            if (m * u - h) % D == 0:
                yield F(a, m), F(b, m), i, m


def gaps(D, menu):
    """Merge the left-open, right-closed intervals separately in each class."""
    for u in units(D):
        edge = F(1, D + 1)
        for left, right, _, _ in sorted(intervals(D, menu, u)):
            if edge >= 1:
                break
            if left > edge:
                yield u, edge, min(left, F(1))
            edge = max(edge, right)
        if edge < 1:
            yield u, edge, F(1)


def threshold(D, a, h):
    costs = []
    for u in units(D):
        m = int(a) + 1
        while (m * u - h) % D:
            m += 1
        costs.extend((m - a, F(D * a, m)))
    return max(costs)


def test_endpoints():
    for a, expected in [(0, 1), (F(1, 2), F(1, 2)), (F(3, 2), F(3, 4))]:
        check(threshold(1, a, 0) == expected, "shift threshold", a)
    cases = 0
    for D in range(1, 10):
        for h in range(D):
            if D > 1 and gcd(h, D) == 1:
                check(threshold(D, 0, h) == D - 1, "unit threshold", D, h)
            for j in range(17):
                a = F(j, 5)
                c = threshold(D, a, h)
                for change in (-1, 0, 1):
                    b = a + c + F(change, 1000)
                    menu = [(a, b, h)]
                    holes = list(gaps(D, menu))
                    check(bool(holes) == (change < 0), "single", D, a, h, c, change)
                    for u, lo, hi in holes:
                        check(lo < hi and all(not (l < hi <= r) for l, r, _, _
                                               in intervals(D, menu, u)), "endpoint", u, hi)
                    cases += 1
    return cases


def labels(D, menu, N):
    return [{n for n in range(int(a * N) + 1, int(b * N) + 1) if (n - h) % D == 0}
            for a, b, h in menu]


def construct(D, menu, N):
    original = labels(D, menu, N)
    edited = [row - {max(row)} for row in original]
    check(all(edited), "empty after edit")
    B = D + 1
    choices = {u % D: list(intervals(D, menu, u)) for u in units(D)}
    grids = set()
    repairs = set()
    for v in range(1, N + 1):
        w = v
        while gcd(w, D) != 1:
            w //= gcd(w, D)
        h = v // w
        power = 1
        while B * power * w <= N:
            power *= B
        x = F(power * w, N)
        lo, hi, i, m = next(item for item in choices[w % D] if item[0] < x <= item[1])
        n = m * power * w
        scale = F(h, m * power)
        check(lo < x <= hi and n in original[i] and scale * n == v, "label", D, v)
        grids.add((i, scale))
        if n not in edited[i]:
            repairs.add((i, F(v, min(edited[i]))))
    check(len(repairs) <= len(grids), "repair count")
    covered = {scale * n for i, scale in grids | repairs for n in edited[i]}
    check(set(range(1, N + 1)) <= covered, "cover", D, N)
    return len(repairs)


def test_menus():
    # Each half of the first menu fails alone. Together they tile (0,1].
    split = [(0, F(3, 5), 0), (F(3, 5), 1, 0)]
    check(all(list(gaps(1, [row])) for row in split), "split")
    menus = [(1, split), (1, [(F(3, 2), F(9, 4), 0)]),
             (5, [(0, 4, 1)]), (6, [(0, 1, 1), (0, 1, 5)]),
             (15, [(F(1, 2), 1, u) for u in units(15)])]
    repairs = 0
    for D, menu in menus:
        check(not list(gaps(D, menu)), "pass", D, menu)
        for N in (97, 100, 211, 607, 1024):
            repairs += construct(D, menu, N)
    check(repairs > 0, "repairs untested")
    return repairs


def test_prime_projection():
    # m=4 is needed near the top for u=4. The template spans more than 3N.
    D, N, menu = 5, 10007, [(0, F(7, 2), 1)]
    holes = list(gaps(D, menu))
    check(holes == [(4, F(7, 8), F(1))], "unit gap", holes)
    row, = labels(D, menu, N)
    primes = [p for p in range(N) if 7 * N < 8 * p and p % D == 4 and prime(p)]
    check(len(primes) >= 5, "too few primes")
    for p in primes:
        check(not any(n % p == 0 for n in row), "prime in template", p)
    edited = row | {primes[0], 2 * primes[1]}
    check([p for p in primes if any(n % p == 0 for n in edited)] == primes[:2],
          "edited labels")
    # C=1. Exercise denominator cancellation and a raw step above the cutoff.
    bound = 100 * N ** 3
    check(primes[0] ** 4 > bound and primes[-1] ** 3 < bound, "finite cutoff")
    for c in (1, primes[2], prod(primes[2:5]), prod(primes)):
        for d in (1, 6, 36, 216):
            charges = set()
            for n in sorted(row)[:100]:
                a = F(c * n, d).numerator
                check(a == c * (n // gcd(n, d)), "cancellation", c, d, n)
                if a <= bound:
                    charges.update(p for p in primes if a % p == 0)
            check(c % prod(charges) == 0 and len(charges) <= 3, "capacity", c, d)
            if c > bound:
                check(not charges, "oversize scale")
            elif d == 1:
                check(prod(charges) == c, "unexercised charge", c)
    return len(primes)


def test_radius(d, r, e):
    Q = d * r + 1
    N = Q + e
    V = set(range(r + 1, Q + 1)) | {Q + 2 * i - 1 for i in range(1, r + e)}
    H = max(V)
    check(len(V) == N - 1 and gcd(*V) == 1 and 50 * H < 51 * N, "shape")
    check(all(v <= N or (v % 2 == 0 and v <= 2 * N) for v in V), "two grids")
    for g in range(1, H + 1):
        count = sum(v in V for v in range(g, H + 1, g))
        check((100 * count > 51 * N) == (g == 1), "majority", g)
        overlap = sum(v in V for v in range(g, min(H, g * (N - 1)) + 1, g))
        check(N - 1 - overlap >= r, "prefix", g)
    x0 = F(1, N * Q)
    for q in range(1, Q + 1):
        v = (Q // q) * q
        # v ell/q integral, so this checks every numerator and the whole closed window.
        check(v in V and v % q == 0 and v * x0 <= F(1, N), "window", q)
    check(gcd(d, Q) == 1, "terminal unit")
    # Compute distances with one common denominator, also just past contact.
    for step in (0, 1):
        t = F(d, Q) + x0 + F(step, 2 * H * N * Q)
        den = t.denominator
        distances = {v: min((v * t.numerator) % den, (-v * t.numerator) % den)
                     for v in V}
        hits = {v for v, z in distances.items() if N * z <= den}
        check(hits == ({Q} if step == 0 else set()), "contact", d, r, e, step, hits)
        if step == 0:
            check(N * distances[Q] == den, "weak endpoint")
    return prime(Q)



def test_single_grid():
    for N in range(3, 83):
        for j in range(1, N):
            t = F(1, j)
            if 2 * j <= N:
                # The first shift has denominator dividing 2Nj. Moving by
                # another 1/(4 N^2 j) preserves every strict inequality.
                t += F(1, 2 * N * j) + F(1, 4 * N * N * j)
            for v in range(1, N + 1):
                if v != j:
                    a = v * t.numerator
                    b = t.denominator
                    check(N * min(a % b, (-a) % b) > b, "single grid", N, j, v)


def main():
    test_single_grid()
    cases = test_endpoints()
    repairs = test_menus()
    primes = test_prime_projection()
    check(prime(607), "example")
    terminal = [test_radius(d, r, e) for d in (101, 103, 127)
                for r in (2, 4, 6, 10, 16, 24) for e in (0, 1)]
    check(0 < sum(terminal) < len(terminal), "order types")
    for N in range(3, 101):
        for q in (N, N + 1):
            for ell in units(q):
                check(any((ell * v) % q in (1, q - 1) for v in range(1, N)),
                      "signed inverse", q, ell)
    print("PASS", cases, "threshold tests,", repairs, "repairs,", primes,
          "gap primes,", len(terminal), "radii including", sum(terminal), "prime orders")


if __name__ == "__main__":
    main()
