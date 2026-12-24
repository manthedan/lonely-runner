"""Wave 67C. Standalone exact checks of the grid, quotient and signed lift."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

HALF = F(1, 2)
CASES = (
    ((1, 2, 3, 4, 5), F(99, 600), (), 4),
    ((1, 2, 3, 4, 5, 6), F(99, 700), (), 6),
    ((1, 2, 3, 4, 6, 9), F(1, 7), (2, 3, 4, 6), 4),
    ((1, 2, 3, 4, 7, 9), F(1, 7), (2, 3, 4), 4),
    ((1, 2, 3, 4, 8, 12), F(1, 7), (2, 3, 4, 8), 0),
    ((1, 3, 4, 5, 6, 9), F(1, 7), (3, 4, 5, 6), 5),
    ((2, 3, 4, 5, 6, 9), F(1, 7), (4, 6, 9), 0),
)


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def bad(a, mod, N):
    r = a % mod
    return N * min(r, mod - r) <= mod


def v2(v):
    return (v & -v).bit_length() - 1


def grids():
    tests = 0
    for p in (2, 3, 5):
        for s, width in product(range(1, 4), range(3)):
            B = p**s
            for N in (p**width * B + 1, p**width * B * 2, p**width * B * 2 + 1):
                for d in range(1, 4):
                    q = p**d
                    hit = sum(bad(a * (p + 1), B * q, N) for a in range(B * q) if a % B)
                    check(hit == 2 * (B * q // N - q // N), (p, B, N, q))
                    for r in range(width + 1):
                        check(not any(bad(a * (p + 1), B * p**r, N)
                                      for a in range(B * p**r) if a % B), (B, r))
                    tests += 1
    for S in range(2, 10):
        M = 1 << S
        # Symmetric game. Each pure shell has the same cost under the dual.
        for s in range(1, S + 1):
            total = 0
            for d in range(1, S + 1):
                Q = 1 << (s + d)
                count = sum(bad(a, Q, 2 * M) for a in range(1, Q, 2))
                cost = F(2 * M * count, Q)
                check(cost == (0 if s + d <= S else 2 if s + d == S + 1 else 1),
                      (S, s, d))
                total += (1 << (d - 1)) * cost
            check(total == M, ("minimax", S, s))
        # At N=2M exactly one lift of a first-shell killer survives.
        for a in range(1, 2 * M, 2):
            if bad(a, 2 * M, 2 * M):
                check(sum(bad(b, 4 * M, 2 * M) for b in (a, a + 2 * M)) == 1, a)
        check(pow(3, M // 2, 4 * M) == 1 + 2 * M, ("lift swap", M))
        for q in (1 << j for j in range(1, S + 4)):
            units = M * q // (M + 1) - q // (M + 1)
            check(units * M <= (M - 1) * q and
                  ((units * M == (M - 1) * q) == (q == M)), ("power endpoint", q, M))
    return tests


def band_family():
    for M in (8, 16, 32, 64):
        low = tuple(range(1, 2 * (M - 3), 2))
        middle = tuple(M // 2 * (2 * i + 1) for i in range(M // 2 + 2))
        top = tuple(M * (2 * i + 1) for i in range(M // 2 - 1)) + (M * lcm(*range(1, 2 * M, 2)),)
        V = low + middle + top
        check(len(set(V)) == len(V) == 2 * M - 1 and gcd(*top) == M, "band size")
        check(gcd(*(v - 1 for v in V)) == 1 and
              all(any(v % d == 0 for v in V) for d in range(2, 2 * M)) and
              all(v % (2 * M) for v in V), "divisor filter")
        check(lcm(*(v // 2 for v in middle + top)) >= 2**(M - 2), "lcm")
        check(all(any(bad(a * v, 2 * M, 2 * M) for v in low) for a in range(1, 2 * M, 2)),
              "old peak cover")
        B = M // 2
        check(len(low) < M - 2 and len(low + middle) > M - 1, "two band costs")
        good = sum(all(not bad(a * v, M * B, 2 * M) for v in V)
                   for a in range(M * B) if a % B)
        check(good >= M * (B - 1) * F(1, M - 2), ("band count", M, good))


def endpoint_screen():
    count = 0
    for size in range(3, 15):
        for V in combinations(range(1, 15), size):
            R = max(map(v2, V))
            m = sum(v2(v) < R for v in V)
            if m < 2:
                continue
            N = 2 * m + (1 if m & (m - 1) == 0 else 2)
            B = 1 << ((N - 1).bit_length() - 1)
            Q = B << R
            check(any(all(not bad(v * a, Q, N) for v in V)
                      for a in range(1, Q) if a % B), (V, N))
            count += 1
    check(count == 16086, count)
    return count


def tent_integral(V, r: F, phases):
    """Integrate G on a quarter grid of phases. Break at every tent knot."""
    cuts = {F(0), F(1)}
    for v, x in zip(V, phases):
        for knot in (-r, F(0), r):
            for j in range(-1, v + 2):
                t = F(j + knot - x, v)
                if 0 < t < 1:
                    cuts.add(t)
    grid = sorted(cuts)

    def height(t, v, x):
        y = (v * t + x) % 1
        return max(F(0), r - min(y, 1 - y))

    total = F(0)
    for a, b in zip(grid, grid[1:]):
        coeffs = [F(1)]
        for v, x in zip(V, phases):
            L, U = height(a, v, x), height(b, v, x)
            if not (L or U):
                break
            nxt = [F(0)] * (len(coeffs) + 1)
            for j, c in enumerate(coeffs):
                nxt[j] += L * c
                nxt[j + 1] += (U - L) * c
            coeffs = nxt
        else:
            total += (b - a) * sum(F(c, j + 1) for j, c in enumerate(coeffs))
    return F(total, r**(2 * len(V)))


def check_margin():
    # Independent integral checks for a two-level grid, an odd prime, and both
    # dyadic overlap endpoints. Use the actual witness counts in the bound.
    for V, p, R, B, N in (
            ((1, 3, 4, 12, 8, 24), 2, 3, 4, 9),
            ((1, 3, 9, 18), 3, 2, 3, 10),
            ((1, 3, 4, 12), 2, 2, 4, 5),
            ((1, 2, 3, 4), 2, 2, 4, 8)):
        Q = p**R * B
        good = sum(all(not bad(a*v, Q, N) for v in V) for a in range(Q) if a % B)
        r = HALF - F(1, N)
        bound = F(good, Q*N*max(V)) * F(1, 2*N*Q*r*r)**len(V)
        check(tent_integral(V, r, (HALF,) * len(V)) >= bound > 0, ("grid margin", V))


def blocks(V, delta, shifted):
    """Full Fourier filters, with an extra split mod 4 on m_1 for the lift."""
    k = len(V)
    mask = sum((v % 2) << j for j, v in enumerate(V))
    pivot = mask & -mask
    full = (1 << k) - 1
    phases = [u for u in range(1 << k) if not u & pivot]
    cos = (1, 0, -1, 0)
    spectra = {}
    for a, b in product(range(2), repeat=2):
        vals = {}
        for u in phases:
            x = tuple(F((2 * ((u >> i) & 1) + a + b * (i == 0)) % 4, 4) for i in range(k))
            vals[u] = tent_integral(V, HALF - delta, x)
        spectra[a, b] = vals

    def half_value(u):
        return spectra[0, 0][u ^ mask if u & pivot else u]

    if shifted:
        B = sum(1 << i for i, v in enumerate(V) if v in shifted)
        check(half_value(full ^ B) == 0, ("half shift", V))
    coarse, fine = ([], []), ([], [])
    for c in range(1 << k):
        if (mask & c).bit_count() % 2:
            continue
        p = c.bit_count() % 2
        vals = {(a, b): sum((-1)**((u & c).bit_count()) * g for u, g in table.items())
                * F(1, len(phases)) for (a, b), table in spectra.items()}
        coarse[p].append(vals[0, 0])
        pair = []
        for j in (p, p + 2):
            row = tuple(sum(cos[(a * j + b * l) % 4] * w for (a, b), w in vals.items())
                        * F(1, 4) for l in (c % 2, c % 2 + 2))
            check(min(row) >= 0, ("negative block", V, c, j))
            fine[p].append(row)
            pair.append(sum(row))
        check(sum(pair) == vals[0, 0] and (p == 0 or pair[0] == pair[1]), ("split", c))
    E, O = map(sum, coarse)
    check(E + O == half_value(0) and E - O == half_value(full) > 0, ("Parseval", V))
    check(1 <= coarse[0][0] < 2 and 1 <= sum(fine[0][0]) < 2, "inverse")
    return coarse, fine, E - O


def gaps(A, B):
    diffs = []
    gap = F(0)
    for x, y in zip(sorted(A, reverse=True), sorted(B, reverse=True)):
        gap += x - y
        diffs.append(gap)
    return diffs


def signed_mixer(A, B, D):
    n = len(A)
    X = [a - F(sum(A), n) for a in A]
    Y = [b - F(sum(B), n) for b in B]
    norm = sum(x*x for x in X)
    check(sum(y*y for y in Y) <= norm, "centered contraction")
    P = [[F(1, n) + (F(y*x, norm) if norm else 0) for x in X] for y in Y]
    check(all(sum(row) == 1 for row in P) and all(sum(col) == 1 for col in zip(*P)),
          "signed balance")
    check([sum(p*a for p, a in zip(row, A)) for row in P] == [b + F(D, n) for b in B],
          "signed action")
    return P


def mixer(A, target):
    """Successive two-row mixes on the original block coordinates."""
    n = len(A)
    pool = [(x, [F(i == j) for j in range(n)]) for i, x in enumerate(A)]
    P = [None] * n
    for row in sorted(range(n), key=target.__getitem__, reverse=True):
        pool.sort(key=lambda item: item[0], reverse=True)
        t = target[row]
        if pool[0][0] == t:
            P[row] = pool.pop(0)[1]
            continue
        j = next(i for i in range(len(pool) - 1) if pool[i][0] > t >= pool[i + 1][0])
        x, u = pool.pop(j)
        y, v = pool.pop(j)
        alpha = F(t - y, x - y)
        P[row] = [alpha * a + (1 - alpha) * b for a, b in zip(u, v)]
        pool.append((x + y - t, [(1 - alpha) * a + alpha * b for a, b in zip(u, v)]))
    check(all(min(row) >= 0 and sum(row) == 1 for row in P), "stochastic rows")
    check(all(sum(col) == 1 for col in zip(*P)), "stochastic columns")
    check([sum(x * a for x, a in zip(row, A)) for row in P] == target, "mixer action")
    return P


def convolution(a, b):
    return (a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def check_lift(fine, D):
    # Quotient H / {h in H: h_1=0 mod 4} of order two.
    even, odd = fine
    A, B = [list(map(sum, side)) for side in fine]
    slack = F(D, len(B))
    check(all(g > i * slack for i, g in enumerate(gaps(A, B)[:-1], 1)), "strict prefixes")
    signed_mixer(A, B, D)
    P = mixer(A, [b + slack for b in B])
    x, y = even[0]
    inv = (F(x, x*x-y*y), F(-y, x*x-y*y))
    check(convolution(inv, even[0]) == (1, 0), "unit inverse")
    for row, demand in zip(P, odd):
        residual = tuple(demand[i] + (slack if i == 0 else 0)
                         - sum(p * v[i] for p, v in zip(row, even)) for i in range(2))
        corr = convolution(inv, residual)
        check(sum(corr) == 0 and convolution(corr, even[0]) == residual, "signed lift")
    return min(gaps(A, B)[:-1])


def main():
    tests = grids()
    band_family()
    check_margin()
    screened = endpoint_screen()
    for V, delta, shift, cut in CASES:
        coarse, fine, D = blocks(V, delta, shift)
        if not shift:
            check(tent_integral(V, HALF - F(1, len(V) + 1), (HALF,) * len(V)) == 0,
                  "tight critical endpoint")
        signed = signed_mixer(*coarse, D)
        ds = gaps(*coarse)
        if cut:
            check(ds[cut - 1] < 0 and min(map(min, signed)) < 0, ("coarse obstruction", V, cut))
        else:
            check(min(ds) > 0, ("coarse pass", V))
        margin = check_lift(fine, D)
        print(V, "coarse cut", cut, "Delta", D, "minimum proper refined gap", margin)
    print("Wave 67C passed", tests, "grid laws,", screened, "endpoint sets,", len(CASES), "lifts")


if __name__ == "__main__":
    main()
