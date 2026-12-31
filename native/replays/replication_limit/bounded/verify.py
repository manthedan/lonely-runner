"""Finite-flag calibration certificate and adversarial race controls.

Use python3 -OB -S verify.py. No optimization-sensitive checks.
The analytic bounds and variable names are in blueprint.md and certificate.md.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod, gcd
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    for sub in (parent.joinpath("native"), parent.joinpath("base", "native")):
        if sub.joinpath("oracle.py").is_file():
            sys.path.insert(0, str(sub))
            break
import oracle


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


PR = [p for p in range(3, 3001, 2) if all(p % k for k in range(2, p))]
P = (3, 5, 7, 11)
ALL = prod(P)
MASKS = tuple(
    prod(p**i for p, i in zip(P, s)) for s in product(range(2), repeat=len(P))
)
A = F(51, 50)
B0 = F(193, 1000)
Y = F(11, 8)
HALF = F(1, 2)
GAP = F(1, 10000)
LAYERS = ((HALF, F(1, 3), 3), (F(1, 3), F(1, 7), ALL))
MOMENTS = {1: F(1297, 1000), 2: F(1775, 1000), 4: 4, 8: 35, 12: 500, 20: 264000}
S = 10**6


def upper(x):
    return F(-((-x * S) // 1), S)


def unit(x):
    check(1 <= x <= 2, x)
    z = F(x - 1, x + 1)
    lo = 2 * sum(F(z**j, j) for j in range(1, 14, 2))
    return lo, lo + F(2 * z**15, 15 * (1 - z * z))


L2, H2 = unit(2)


def logs(x):
    check(x >= 1, x)
    k = (x.numerator // x.denominator).bit_length() - 1
    a, b = unit(F(x, 1 << k))
    return a + k * L2, upper(b + k * H2)


def R(p):
    return F(p, p - 1)


@lru_cache(None)
def moment(p, k):
    return 1 + F(R(p) ** k - 1, p)


@lru_cache(None)
def res(k):
    return F(MOMENTS[k], prod(moment(p, k) for p in P))


@lru_cache(None)
def beta(m, q):
    return prod((F(p - 1, p) for p in P if m % p and q % p == 0), start=F(1))


def constants():
    for k, limit in MOMENTS.items():
        e = F(1)
        for p in PR:
            e = upper(e * moment(p, k))
        e *= 1 + F(k, 3000 - 2 * k)
        check(e < limit, k, e)
    check(L2 - HALF > B0 + GAP)
    # Condition on the first four flags. Use the better of two convex bounds.
    stop = F(0)
    for s in MASKS:
        w = F(1, beta(1, s))
        prob = prod(F(1 if s % p == 0 else p - 1, p) for p in P)
        stop += prob * min(
            max(0, w - 2) + w * (res(1) - 1),
            F(19**19, 20**20 * 2**19) * w**20 * res(20),
        )
    check(stop < F(1, 200) and A * stop < 2 * B0 * (A - 1), stop)
    check(prod(F(p - 1, p) for p in PR if p < 401) > F(186, 1000))
    check(F(2, 401) * (2 + logs(F(401))[1]) < F(1, 25))
    print(
        "Moment orders",
        tuple(MOMENTS),
        "stop-loss upper millionths",
        int(upper(stop) * S),
    )


@lru_cache(None)
def packet(m):
    # Per source m, build partner flag probabilities for both lower layers.
    out = []
    for hi, lo, q in LAYERS:
        for s in MASKS:
            prob = F(1)
            for p in P:
                hit = F(0) if m % p == 0 else F(1, p - 1 if q % p == 0 else p)
                prob *= hit if s % p == 0 else 1 - hit
            if prob:
                height = min(2, F(1, beta(1, s)))
                tax = sum((u - l) * beta(s, f) for u, l, f in LAYERS)
                out.append((hi, lo, beta(m, q) * prob, height, max(1, F(tax, B0))))
    return out


def pairs(m, t, y):
    return sum(
        c * max(0, hi - max(lo, F(1, t))) * max(0, 1 - rate * y) * height
        for hi, lo, c, height, rate in packet(m)
    )


@lru_cache(None)
def single(m, t):
    def extra(k):
        return logs(F(k, 3))[0] + F(1, k) - F(1, 3)

    return beta(m, 15) * first_layer() + beta(m, ALL) * extra(min(7, t))


def first_layer():
    return logs(F(3, 2))[0] - F(1, 6)


@lru_cache(None)
def rough(m, t):
    return F(F(186, 1000), beta(1, m)) * (logs(F(t, 2))[0] + F(1, t) - HALF - F(1, 25))


def floors():
    for m in MASKS:
        # Piecewise linear gain, with corners at saturation depths.
        check(
            min(
                single(m, 7) * y + pairs(m, 7, y)
                for y in [0, Y] + [F(1, r) for *_, r in packet(m)]
            )
            > F(259, 1000),
            m,
        )
        check(rough(m, 18) * Y > F(259, 1000), m)


@lru_cache(None)
def forced(u):
    check(u <= PR[-1], u)
    return prod((R(p) for p in PR if p > 11 and u % p == 0), start=F(1))


@lru_cache(None)
def even_price(affected, z):
    # z includes forced small flags and a worst-case choice for factors above 11.
    total = F(0)
    for bits in MASKS:
        if gcd(bits, affected) > 1:
            continue
        w = F(z, beta(1, bits))
        prob = prod(
            (F(1 if bits % p == 0 else p - 1, p) for p in P if affected % p), start=F(1)
        )
        total += prob * min(res(k) * w**k * (A * HALF) ** (k - 1) for k in MOMENTS)
    return upper(total * A)


def even(m, u, v):
    if v == 2:
        return F(0)
    return even_price(gcd(ALL, m * u * v), F(forced(u), beta(1, gcd(m, u))))


@lru_cache(None)
def cp(p, k):
    return p * logs(R(p))[1] if k == 1 else R(p)


def small(m, u, v, k):
    # Expected kth power of V from flags through 11.
    return prod(
        (
            R(p) ** k
            if gcd(m, u) % p == 0
            else F(1)
            if (m * u * v) % p == 0
            else moment(p, k)
            for p in P
        ),
        start=F(1),
    )


def small_odd(m, u, v, k, initial):
    # Include the first prime *of the cofactor* if it comes first.
    p = next(q for q in PR if v % q == 0)
    val = initial
    for q in reversed(P):
        if q >= p:
            continue
        z = R(q) ** k
        if m % q == 0:
            if u % q:
                val *= z
        else:
            val = F(cp(q, k) + (q - 1) * z * val, q)
            if u % q:
                val = F(val, moment(q, k))
    return val * small(m, u, v, k)


@lru_cache(None)
def odd(m, u, v):
    p = next(q for q in PR if v % q == 0)
    prior = prod((R(q) for q in PR if 11 < q < p), start=F(1))

    def price(k):
        raw = small_odd(m, u, v, k, cp(p, k) * prior**k)
        return upper(raw * res(k) * (A * forced(u)) ** k)

    return price(1), price(2)


@lru_cache(None)
def rows(m, t):
    rr = []
    for j in range(1, t):
        g = gcd(t, j)
        u, v = j // g, t // g
        a, L, U = F(j, t), F(j - 1, t), F(j + 1, t)
        c = F(beta(m, v), u)
        E = c * even(m, u, v)
        O = (c, *odd(m, u, v)) if v % 2 else None
        reserves = []
        if v % 2:
            for i, (hi, lo, q) in enumerate(LAYERS):
                if gcd(q, v) == 1:
                    reserves.append((i, hi, lo, F(beta(m, v * q), u)))
        rr.append((a, L, U, O, E, reserves))
    return rr


def lens(y, a, B, U, start, width):
    # t'=x-y. Integrate the band clipped at a+a*y/t'.
    if B >= U or width <= 0:
        return F(0)
    if not y:
        return width * max(0, min(a, U) - B)
    k = a * y
    p = max(start, F(k, U - a)) if U > a else start + width
    q = min(start + width, F(k, B - a)) if B > a else start + width
    s = min(p - start, width) * (U - B)
    if p < q:
        s += k * logs(F(q, p))[1] + (q - p) * (a - B)
    return s


def gap(m, t, l, r):
    # Uniform for l<=y<=r<=Y.
    cost = F(0)
    for a, L, U, O, E, rs in rows(m, t):
        if U > HALF:
            B = max(L, HALF)
            cost += E * (U - B)
            if O:
                c, H, H2 = O
                x0 = F(l, 1 - a)
                rest = H - min(A, x0)
                if x0:
                    rest = min(rest, F(H2, 4 * x0))
                cost += c * lens(r, a, B, U, F(a * r, 1 - a), rest)
        for i, hi, lo, c in rs:
            only_pair = i == 0 and a.denominator % 5 == 0
            if only_pair:
                cost += (
                    c
                    * max(0, min(U, hi) - max(L, lo))
                    * max(0, min(1 - l, F(a * r, 1 - a)))
                )
            else:
                cost += c * lens(r, a, max(lo, L), min(hi, U), 0, Y - l)
            cost += (
                c
                * max(0, min(U, 1 - lo) - max(L, 1 - hi))
                * min(2 - l, F(a * r, 1 - a))
            )
    return l * single(m, t) + pairs(m, t, r) - cost


def far(m, t):
    cost = F(0)
    for a, L, U, O, E, rs in rows(m, t):
        if U > HALF:
            c = E
            if O:
                weight, H, H2 = O
                c += weight * min(H - A, F(H2 * (1 - a), 4 * Y))
            cost += c * (U - max(L, HALF))
        for i, hi, lo, c in rs:
            cost += c * max(0, min(U, 1 - lo) - max(L, 1 - hi)) * (2 - Y)
    return Y * rough(m, t) - cost


def tail():
    # B(v)<=2*v^(1/4) by the 210-period bound, tau(t)<=9*t^(1/4).
    val = F(1)
    for v in range(1, 211):
        if v in PR:
            val *= R(v)
        check(val**4 <= 16 * v, v)
    check((val * F(210, 210 - 48)) ** 4 < 16 * 210)
    check(F(7, 6) ** 4 < 2)
    check(
        prod(max(F((a + 1) ** 4, p**a) for a in range(6)) for p in (2, 3, 5, 7, 11, 13))
        < 9**4
    )
    check(A * MOMENTS[1] ** 2 * (1 + logs(F(3))[1]) < 4)
    check(2 * (1 + logs(F(14))[1]) < 8)
    check(26**4 < 1 << 19 and F(9, 26**2) * (16 + F(24, 26)) < F(258, 1000))
    check(A * MOMENTS[1] < F(1324, 1000))


def sieve():
    # All units in the arrays z, B, Z, h use rounding up to multiples of 10^-5.
    N = 1 << 19
    D = 10**5
    z = [D] * (N + 1)
    prime = [0] * (N + 1)
    B = [0] * (N + 1)
    bh = D
    for i in range(3, N + 1, 2):
        if not prime[i]:
            bh = -((-bh * i) // (i - 1))
            B[i] = bh
            for n in range(i, N + 1, i):
                z[n] = -((-z[n] * i) // (i - 1))
                if not prime[n]:
                    prime[n] = i
    Z = [0]
    h = [0]
    for i in range(1, N + 1):
        Z.append(Z[-1] + (z[i] + i - 1) // i)
        h.append(h[-1] + (D + i - 1) // i)
    s = [0] * (N + 1)
    for v in range(3, N + 1):
        c = (Z[v - 1] - Z[v // 2 - 1]) * 1324
        if v % 2:
            c += (c * B[prime[v]] + D - 1) // D
            if v % 3:
                h0 = max(v // (3 if gcd(v, ALL) > 1 else 7) - 1, 0)
                c += 2000 * (h[v - 1] - h[h0])
        for j in range(v, N + 1, v):
            s[j] += c
    cand = [j for j in range(3, N) if j <= 17 or 2 * s[j] >= 258 * D * j]
    check(max(cand) < PR[-1], max(cand))
    return cand


def secondary(t):
    c = F(0)
    for j in range(1, t):
        g = gcd(t, j)
        u, v = j // g, t // g
        if v == 2:
            continue
        L, U = F(j - 1, t), F(j + 1, t)
        width = max(0, U - max(L, HALF))
        cost = width * even(gcd(ALL, u), u, v)
        if v % 2:
            p = next(k for k in PR if v % k == 0)
            old = prod(
                (R(q) for q in PR if q < p or (q >= p and u % q == 0)), start=F(1)
            )
            cost += width * A * MOMENTS[1] * old * cp(p, 1)
            for hi, lo, q in LAYERS:
                if gcd(q, v) == 1:
                    cost += Y * max(0, min(U, hi) - max(L, lo)) + 2 * max(
                        0, min(U, 1 - lo) - max(L, 1 - hi)
                    )
        c += F(cost, u)
    return c


def certificate():
    constants()
    floors()
    tail()
    candidates = sieve()
    fine = [t for t in candidates if t <= 17 or secondary(t) >= F(258, 1000)]
    print("Divisor sieve survivors", len(candidates), "largest", max(candidates))
    print("Fine tests", len(fine), fine)
    near = F(1)
    distant = F(1)
    total = depth = 0
    for t in fine:
        for m in MASKS:
            f = far(m, t)
            check(f > GAP, "far", t, m, f)
            distant = min(distant, f)
            todo = [(F(0), Y, 0)]
            while todo:
                l, r, d = todo.pop()
                g = gap(m, t, l, r)
                if g <= GAP:
                    check(d < 15, "near", t, m, l, r, g)
                    mid = F(l + r, 2)
                    todo.extend([(l, mid, d + 1), (mid, r, d + 1)])
                else:
                    total += 1
                    depth = max(depth, d)
                    near = min(near, g)
    print("Masks per t", len(MASKS), "leaves", total, "maximum depth", depth)
    print("Least certified millionths near and far", int(near * S), int(distant * S))


def calibration_controls():
    # Use every residue for the first four odd primes to test both sides of the
    # transfer between missing-site surplus and the partner reserve.
    prices = payments = 0
    qtax = {}
    for s in MASKS:
        tax = F(1, 6) * beta(s, 3) + F(4, 21) * beta(s, ALL)
        rate = max(1, F(tax, B0))
        qtax[s] = (min(2, F(1, beta(1, s))), rate)
    for m in MASKS:
        units = [h for h in range(ALL) if gcd(h, m) == 1]
        # Odd parity is independent of this complete period.
        first = Counter(gcd(h, ALL) for h in units)
        B = F(1)
        knots = [F(1)]
        previous = {}
        for p in P:
            if m % p:
                previous[p] = B
                B *= R(p)
                knots.append(B)
        for x in knots + [F(a + b, 2) for a, b in zip(knots, knots[1:])]:
            total = 0
            for s, count in first.items():
                if s == 1:
                    total += count
                else:
                    p = next(k for k in P if s % k == 0)
                    total += count * min(1, max(0, F(p * previous[p], x) - (p - 1)))
            check(x * total == len(units), m, x, total)
            prices += 1
        for sign in (-1, 1):
            counts = Counter((gcd(m + sign * h, ALL), gcd(h, ALL)) for h in units)
            for t, y in product((3, 4, 7), [0, F(1, 7), F(1, 2), F(3, 4), 1]):
                total = F(0)
                for (s, r), count in counts.items():
                    H, g = qtax[s]
                    length = F(1, 6) * int(r % 3 != 0) + (F(1, 3) - F(1, t)) * int(
                        r == 1
                    )
                    total += count * H * max(0, 1 - g * y) * length
                check(total == len(units) * pairs(m, t, y), m, t, y, total)
                payments += 1
        H, g = qtax[m]
        demand = sum(
            F(1, 6) * int(h % 3 != 0) + F(4, 21) * int(gcd(h, ALL) == 1) for h in units
        )
        check(demand <= B0 * g * len(units), m, H, g)
    print(
        "Sieve price and partner gain identities",
        prices,
        payments,
        "payer bounds",
        len(MASKS),
    )


def residue_controls():
    # Independent residue calculation, including first primes from h.
    # Here V and B are truncated to P, v has no earlier primes missing from P.
    z = {s: F(1, beta(1, s)) for s in MASKS}
    count = earlier = 0
    for m in MASKS:
        for v in (3, 5, 7, 9, 11, 13, 15, 21, 35):
            for u in range(1, min(v, 9)):
                if gcd(u, v) != 1:
                    continue
                p = next(q for q in PR if v % q == 0)
                hist = Counter()
                for h in range(ALL):
                    l = m - u * h
                    if gcd(m, h) != 1 or gcd(v, l, ALL) != 1:
                        continue
                    first = next((q for q in P if q < p and h % q == 0), p)
                    hist[gcd(ALL, l), first] += 1
                    earlier += int(first < p)
                n = sum(hist.values())
                check(n > 0, (m, u, v))
                for k in (1, 2):
                    ordinary = sum(z[s] ** k * j for (s, f), j in hist.items())
                    check(ordinary == n * small(m, u, v, k), m, u, v, k)
                    value = F(0)
                    for (s, f), j in hist.items():
                        b = prod((R(q) for q in P if q < f and s % q), start=F(1))
                        value += j * (b * z[s]) ** k * cp(f, k)
                    check(
                        value == n * small_odd(m, u, v, k, cp(p, k)), m, u, v, k, value
                    )
                    count += 1
    check(earlier > 0)
    print(
        "First-prime residue moment identities",
        count,
        "cofactor supplies earlier prime on",
        earlier,
        "residues",
    )


def width(lo, hi, blocks):
    pos = lo
    value = F(0)
    for a, b in sorted(blocks):
        if pos < min(a, hi):
            value += min(a, hi) - pos
        pos = max(pos, b)
    return value + max(0, hi - pos)


def charts(N, H):
    # Full integer charts versus the limiting word. The finite version checks actual
    # congruences. This also tests several small N where equality need not replace them.
    check(4 * max(H) < N and 2 * max(d * t for d, t in H.items()) < N)
    finite = word = F(0)
    pairs = odd = even = overlap = early = 0
    for d, t in H.items():
        q = N - d
        cells = [(f, F(0), F(d, f), 0) for f in range(d, t * d) if gcd(q, f) == 1]
        cells.extend(
            (d - e, F(d, N - e), F(1), e) for e in H if e < d and gcd(q, d - e) == 1
        )
        for delta, start, end, e in cells:
            exact = []
            lim = []
            attackers = []
            for i, b in H.items():
                for j in range(b + 1):
                    rem = j * delta - b * (d - i)
                    if rem % q == 0:
                        exact.append(
                            (F(j * N - q, b * (N - i)), F(j * N + q, b * (N - i)))
                        )
                    if rem == 0:
                        left, right = F(j - 1, b), F(j + 1, b)
                        lim.append((left, right))
                        if not 0 < j < b:
                            continue
                        g = gcd(j, b)
                        u, v = j // g, b // g
                        h = delta // v
                        check(
                            d - i == u * h
                            and delta == v * h
                            and gcd(h, N - i) == gcd(v, q) == 1
                        )
                        if e:
                            pairs += 1
                        elif delta % 2:
                            odd += 1
                            early += int(
                                any(
                                    h % p == 0
                                    for p in P
                                    if p < next(a for a in PR if v % a == 0)
                                )
                            )
                        else:
                            even += 1
                            check(q % 2 == 1 and (v != 2 or i == d - delta // 2))
                        attackers.append((left, right))
            finite += F(2 * N, q) * width(start, end, exact)
            word += 2 * width(0, end, lim)
            overlap += int(
                any(
                    max(x, a) < min(y, b, end)
                    for k, (x, y) in enumerate(attackers)
                    for a, b in attackers[:k]
                )
            )
    return finite, word, (pairs, odd, even, overlap, early)


def physical(N, H, Q=1):
    race = [Q * (N - d) * H.get(d, 1) for d in range(1, N)]
    check(len(set(race)) == N - 1 and all(t * (N - d) >= N for d, t in H.items()))
    actual = N * N * oracle.exact_p_N(race, N)
    fin, word, tally = charts(N, H)
    check(actual == fin, N, H, Q, actual, fin)
    return actual, word, tally


def controls():
    for V, N in oracle.CANONICAL_SETS.values():
        check(oracle.exact_p_N(V, N) == oracle.exact_p_N([2 * v for v in V], N))
    check(
        oracle.verify_f_kill_mass()
        and oracle.verify_g2_barrier_exact()
        and oracle.verify_239_240_exact()
    )
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    print(
        "Oracle canonical dilation tests",
        len(oracle.CANONICAL_SETS),
        "and four barrier controls",
    )
    residue_controls()
    calibration_controls()
    tot = [0] * 5
    count = diff = 0
    for n, D, menu in (
        (17, (1, 2), (0, 2, 3)),
        (32, (1, 3), (2, 3, 4)),
        (47, (1, 2, 4), (0, 2, 3)),
        (77, (1, 2, 5), (2, 3, 5)),
    ):
        for ts in product(menu, repeat=len(D)):
            H = {i: t for i, t in zip(D, ts) if t}
            if not H:
                continue
            f, w, v = physical(n, H, 1 + int(n == 17))
            count += 1
            diff += int(f != w)
            tot = [a + b for a, b in zip(tot, v)]
    # This finite improvement on prescribed even depths rules out a stronger comparison.
    f, w, _ = physical(182, {2: 2, 16: 2})
    g, z, _ = physical(182, {2: 3, 16: 2})
    check(f - g == F(182**2 * 11, 634452), f, g)
    print(
        "Full races",
        count + 2,
        "finite vs leading differences among first",
        count,
        diff,
    )
    print(
        "N=182 even depths 2 and 16, switch at 2 saves",
        f - g,
        "in N^2 units, word saving",
        w - z,
    )
    # Many simultaneous blockers and very large height. No enumeration of O(N^2) intervals.
    words = [
        {d: 2 + (d * d + 2 * d) % 12 for d in range(1, 32)},
        {d: (3 if d <= 6 else 2) for d in range(2, 42, 2)},
        {d: (3, 5, 7, 11, 13)[d % 5] for d in range(1, 35) if d % 7 not in (0, 3)},
    ]
    n0 = prod(p for p in PR if p < 300)
    for H in words:
        bound = max(H) * (max(H.values()) ** 2 + max(H.values()) + 1)
        for shift in (0, 1, 7):
            n = n0 + shift
            check(n > bound)
            fin, word, v = charts(n, H)
            check(abs(fin - word) < F(1, 10**50))
            tot = [a + b for a, b in zip(tot, v)]
    check(min(tot) > 0, tot)
    print(
        "9 large-N chart tests at", len(str(n0)), "digits, absolute errors below 10^-50"
    )
    print("Total internal pair, odd, even, overlapping and earlier-prime contacts", tot)


if __name__ == "__main__":
    controls()
    certificate()
