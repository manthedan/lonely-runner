"""Independent arithmetic review. 'target' is the unchanged proposed package.
Its functions are compared only after constructing independent bounds or tests.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod, gcd, isqrt, ceil
from pathlib import Path
import sys

for root in Path(__file__).resolve().parents:
    for pth in (root / "native", root / "base" / "native"):
        if (pth / "oracle.py").is_file():
            sys.path.insert(0, str(pth))
            break
import oracle
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bounded import verify as draft


def require(ok, *where):
    if not ok:
        raise ArithmeticError(where)


def check_doubles(N, H):
    # This formula requires no interval union and includes the finite pair cost.
    require(N > 5 * max(H))
    singles, pairs = F(0), F(0)
    midpoint = 0
    for d in H:
        q = N - d
        for delta in range(1, 2 * d):
            if gcd(q, delta) != 1:
                continue
            if delta % 2 == 0 and d - delta // 2 in H:
                midpoint += 1
                continue
            if delta >= d:
                singles += F(N * (2 * d - delta), q * delta)
            elif d - delta in H:
                k = d - delta
                pairs += F(N * (d + k), q * (N - k))
    return singles, pairs, midpoint


def races():
    for V, N in oracle.CANONICAL_SETS.values():
        require(oracle.exact_p_N(V, N) == oracle.exact_p_N([3 * v for v in V], N))
    require(
        oracle.verify_f_kill_mass()
        and oracle.verify_g2_barrier_exact()
        and oracle.verify_239_240_exact()
        and oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5)
    )
    for N in (7, 13, 29):
        require(oracle.exact_p_N(range(1, N), N) == 0)
    cnt = pair = blocked = 0
    for N, Q in ((26, 1), (31, 2)):
        for word in range(1, 32):
            H = {i + 1 for i in range(5) if word >> i & 1}
            V = [Q * (N - i) * (1 + (i in H)) for i in range(1, N)]
            a, b, c = check_doubles(N, H)
            require(N * N * oracle.exact_p_N(V, N) == a + b, N, H)
            cnt += 1
            pair += b > 0
            blocked += c
    huge = 10**183 + 378
    for H in ({1, 2, 5, 6, 7, 11, 17}, {2, 4, 6, 12, 13, 18, 22}, set(range(1, 24, 2))):
        a, b, c = check_doubles(huge, H)
        full, leading, _ = draft.charts(huge, dict.fromkeys(H, 2))
        require(a + b == full and 0 < full - leading < F(1, 10**175), H)
    require(pair and blocked)
    print(
        "Canonical and exact equality controls passed. All-double oracle lists, positive pair totals, midpoint cuts",
        cnt,
        pair,
        blocked,
    )
    print(
        "Finite closed formula also matched original charts on three 184-digit heights"
    )

    # Two contacts on one far single and two distinct reduced denominators
    # at the same attacking site and the same numerator and cofactor.
    t = 401 * 409
    N = t**12 + 191
    d = 190
    q = N - d
    seen = []
    for delta in (401, 409):
        h = (q - 1) // delta
        z = F(189, delta)
        X = F(h + F(z, N), q)
        require(h * delta == q - 1 and F(1, 3) < z < min(F(d, delta), F(1, 2)))
        require(N * oracle.dist_to_int(3 * q * X) > 1)
        require(N * oracle.dist_to_int(t * (N - 1) * X) < 1)
        seen.append((delta, t // delta))
    z = F(377, 802)
    X = F((q - 1) // 401 + F(z, N), q)
    require(N * oracle.dist_to_int(3 * q * X) > 1)
    for i in (1, 2):
        require(N * oracle.dist_to_int(401 * (N - i) * X) < 1)
    print(
        "Far-single cofactor 1, numerator 189, (denominator,c) pairs",
        seen,
        "and two simultaneous blockers at z",
        z,
    )


A, Y, HALF, B0, EPS = F(51, 50), F(11, 8), F(1, 2), F(193, 1000), F(1, 10000)
I = (3, 5, 7, 11)
P = prod(I)
masks = [d for d in range(1, P + 1) if P % d == 0]
layers = ((F(1, 3), HALF, 3), (F(1, 7), F(1, 3), P))
D = {1: F(1297, 1000), 2: F(71, 40), 4: 4, 8: 35, 12: 500, 20: 264000}
primes = tuple(
    p for p in range(3, 11001, 2) if all(p % j for j in range(3, isqrt(p) + 1, 2))
)


def rounded(x, scale=10**12):
    return F(ceil(x * scale), scale)


@lru_cache(None)
def local_log(num, den):
    # -log(1-z), z=1-den/num in [0,1/2], fixed-point lower sums.
    require(den <= num <= 2 * den)
    if num == den:
        return F(0), F(0)
    scale = 10**15
    power = scale
    total = 0
    for j in range(1, 43):
        power = power * (num - den) // num
        total += power // j
    return F(total, scale), F(total + 200, scale)


@lru_cache(None)
def ln(q):
    require(q >= 1, q)
    a, b = q.numerator, q.denominator
    n = (a // b).bit_length() - 1
    lo, hi = local_log(a, b << n)
    l2, h2 = local_log(2, 1)
    return lo + n * l2, hi + n * h2


@lru_cache(None)
def beta(s, q):
    return prod((F(p - 1, p) for p in I if q % p == 0 and s % p), start=F(1))


@lru_cache(None)
def inv(p):
    return F(p, p - 1)


def moment(p, k):
    return F(p - 1 + inv(p) ** k, p)


rest = {k: F(D[k], prod(moment(p, k) for p in I)) for k in D}


def constants():
    for k in D:
        v = F(1)
        for p in primes:
            if p > 3000:
                break
            v = rounded(v * moment(p, k))
        require(v * F(3000 - k, 3000 - 2 * k) < D[k], k)
    counts = Counter(gcd(i, P) for i in range(P))
    excess = F(0)
    for s, c in counts.items():
        w = F(1, beta(1, s))
        excess += F(c, P) * min(
            max(0, w - 2) + w * (rest[1] - 1),
            F(19**19, 2**19 * 20**20) * w**20 * rest[20],
        )
    require(excess < F(1, 200) and A * excess < 2 * (A - 1) * B0)
    require(prod(moment(p, 1) for p in I) - F(1, 200) > F(22**2, 8 * 7**2))
    require(ln(2)[0] - HALF > B0 + EPS and A * D[1] < F(1323, 1000))
    require(prod(F(p - 1, p) for p in primes if p < 401) > F(186, 1000))
    require(2 * (2 + ln(401)[1]) < F(401, 25))
    require(A * D[1] ** 2 * (1 + ln(3)[1]) < 4 and 2 * (1 + ln(14)[1]) < 8)
    cur = F(1)
    for n in range(1, 211):
        if n in primes:
            cur *= inv(n)
        require(cur**4 <= 16 * n)
    require((cur * F(210, 162)) ** 4 < 16 * 210)
    require(
        prod(
            max(F((j + 1) ** 4, p**j) for j in range(10)) for p in (2, 3, 5, 7, 11, 13)
        )
        < 9**4
    )
    require(
        11**4 < 2 * 10**4
        and 26**4 < 2**19
        and F(9, 26**2) * (16 + F(24, 26)) < F(258, 1000)
    )
    print(
        "Independent logarithm, moment and tail controls passed. Excess upper millionths",
        ceil(10**6 * excess),
    )


def first_interaction():
    # At R=7 solve for the ratio of the all-three-odd, parity-off
    # height to the empty-odd-mask height. These are the only moving heights.
    require(A * F(35, 16) < 2 * F(7, 6))
    require(max(F(1, beta(1, d)) for d in masks if 105 % d == 0 and d != 105) < 2)

    def equation(r):
        b, B = ln(2)
        b, B = b - HALF, B - HALF
        l, L = ln(r - 1)
        x, X = ln(F(r, r - 1))
        coeff = F(16, 35)
        return (
            b - F(L, 210) - coeff * (2 * r * B + 1 - r * x),
            B - F(l, 210) - coeff * (2 * r * b + 1 - r * X),
        )

    low, high = 2 * 10**8, 35 * 10**8 // 16
    while high > low + 1:
        mid = (low + high) // 2
        lo, hi = equation(F(mid, 10**8))
        if lo > 0:
            low = mid
        elif hi < 0:
            high = mid
        else:
            raise ArithmeticError(("unresolved sign", mid))
    require(equation(F(low, 10**8))[0] > 0 and equation(F(high, 10**8))[1] < 0)
    print("R=7 height ratio bracket in units of 10^-8", low, high)


def nonuniform_probe():
    # m=1 example with both first ranks low enough for a strict request.
    # N-2 even and divisible by each p from 5 through 79. N-1 divisible by 3.
    period = 2 * prod(p for p in primes if 5 <= p <= 79)
    N = 2 + period * (3 - period % 3)
    Mmax = F(1324, 1000)
    require((N - 1) % 3 == 0 and (N - 2) % 2 == 0 and N > 10**30)
    V1, V2 = (
        prod(inv(p) for p in primes if p <= 79 and (N - d) % p == 0) for d in (1, 2)
    )
    require(min(2, V1) > Mmax and V2 > 2 * Mmax)
    B = 100000
    require(1 - F(Mmax, 2) > F(1, 3) and F(EPS * (B - 1), 3 * Mmax) > 2)
    print("At R=79 and m=1 both depths 1 and 2 are selected for N", N)


def large_screen():
    # Independent split by denominator parity; even v uses 8/t by A9.
    limit = 1 << 19
    scores = [0] * limit
    for v in range(3, limit):
        unit = 8 if v % 2 == 0 else 24 + 16 * (isqrt(isqrt(v - 1)) + 1)
        for t in range(v, limit, v):
            scores[t] += unit
    cand = [t for t in range(3, limit) if t <= 17 or 1000 * scores[t] >= 258 * t]
    top = max(cand)
    require(top <= 11000)
    # Sum directly over reduced u, without rounded prefix differences.
    scale = 10**9
    z = [scale] * (top + 1)
    b = [0] * (top + 1)
    val = scale
    for p in primes:
        if p > top:
            break
        val = (val * p + p - 2) // (p - 1)
        for u in range(p, top + 1, p):
            z[u] = (z[u] * p + p - 2) // (p - 1)
            if not b[u]:
                b[u] = val

    @lru_cache(None)
    def reduced(v):
        total = 0
        cut = 3 if gcd(v, P) > 1 else 7
        for u in range(1, v):
            if gcd(u, v) > 1:
                continue
            if 2 * (u + 1) > v:
                multiplier = scale + (b[v] if v % 2 else 0)
                total += 1 + (1323 * z[u] * multiplier - 1) // (1000 * u * scale)
            if v % 2 and v % 3 and cut * (u + 1) > v:
                total += 1 + (2 * scale - 1) // u
        return total

    survivors = []
    for t in cand:
        score = sum(reduced(v) for v in range(3, t + 1) if t % v == 0)
        if t <= 17 or 2000 * score >= 258 * t * scale:
            survivors.append(t)
    print(
        "Independent parity screen and direct reduced sums",
        (len(cand), top),
        (len(survivors), max(survivors)),
    )
    return survivors


@lru_cache(None)
def after11(u):
    require(u < 3001, u)
    return prod((inv(p) for p in primes if 11 < p <= u and u % p == 0), start=F(1))


@lru_cache(None)
def even_length(s, u, v):
    if v == 2:
        return F(0)
    fixed = gcd(s, u)
    allowed = P // gcd(P, s * u * v)
    # Law is obtained by counting a full period, with deterministic factors.
    return even_expected(fixed, allowed, after11(u))


@lru_cache(None)
def even_expected(fixed, allowed, extra):
    multiplicities = Counter(gcd(n, allowed) for n in range(allowed))
    total = F(0)
    for bits, cnt in multiplicities.items():
        a = F(A * extra, beta(1, bits * fixed))
        total += cnt * min(F(rest[k] * a**k, 2 ** (k - 1)) for k in D)
    return F(total, allowed)


def intersection(L, U, b, c):
    return max(0, min(U, c) - max(L, b))


def independent_secondary(t):
    loss = F(0)
    for j in range(1, t):
        ratio = F(j, t)
        u, v = ratio.numerator, ratio.denominator
        low, high = ratio - F(1, t), ratio + F(1, t)
        width = intersection(low, high, HALF, 1)
        amount = width * even_length(gcd(P, u), u, v)
        if v % 2:
            p = next(p for p in primes if v % p == 0)
            # Bound by the entire possible support, not its logarithmic mean.
            support = prod(
                inv(q) for q in primes if q <= max(p, u) and (q <= p or u % q == 0)
            )
            amount += width * A * D[1] * support
            for b, c, q in layers:
                if gcd(q, v) == 1:
                    amount += Y * intersection(low, high, b, c) + 2 * intersection(
                        low, high, 1 - c, 1 - b
                    )
        loss += F(amount, u)
    return loss


@lru_cache(None)
def cp(p, k):
    return p * ln(inv(p))[1] if k == 1 else inv(p)


@lru_cache(None)
def stop_sum(s, u, v, k, small, price):
    # Stop at a specified prime. Condition on all previous primes surviving.
    first = next(p for p in primes if v % p == 0)
    d = {
        p: (
            inv(p) ** k
            if gcd(s, u) % p == 0
            else 1
            if s * u * v % p == 0
            else moment(p, k)
        )
        for p in small
    }
    weight = F(1)
    total = F(0)
    for p in small:
        if p >= first:
            break
        hazard = F(int(s % p != 0), p)
        total += weight * hazard * price(p, k) * prod(d[q] for q in small if q > p)
        weight *= (1 - hazard) * inv(p) ** k
    total += (
        weight
        * price(first, k)
        * prod(d[q] for q in small if q >= first)
        * prod(inv(q) ** k for q in primes if max(small) < q < first)
    )
    return total


@lru_cache(None)
def odd_length(s, u, v, k, original=False):
    total = stop_sum(s, u, v, k, I, draft.cp if original else cp)
    return rounded(
        total * rest[k] * (A * after11(u)) ** k, 10**6 if original else 10**12
    )


def check_rows(s, t):
    contacts = draft.rows(s, t)
    require(len(contacts) == t - 1)
    for j, (a, L, U, O, E, rs) in enumerate(contacts, 1):
        require((a, L, U) == (F(j, t), F(j - 1, t), F(j + 1, t)))
        u, v = a.numerator, a.denominator
        c = F(beta(s, v), u)
        require(E == c * rounded(even_length(s, u, v), 10**6), s, t, j, E)
        if v % 2:
            require(
                O == (c, odd_length(s, u, v, 1, True), odd_length(s, u, v, 2, True)),
                s,
                t,
                j,
                O,
            )
            require(
                rs
                == [
                    (i, h, b, F(beta(s, v * q), u))
                    for i, (b, h, q) in enumerate(layers)
                    if gcd(v, q) == 1
                ]
            )
        else:
            require(O is None and not rs)
    return t - 1


def residue_probe():
    # Target flags conditioned on all eligibility tests, including 2 and 13.
    period = 2 * P * 13
    rows = (
        (1, 2),
        (1, 3),
        (3, 14),
        (5, 7),
        (7, 15),
        (11, 13),
        (13, 17),
        (15, 17),
        (14, 19),
    )
    tests = earlier = absent = 0
    for source in (1, 2, 3, 6, 5 * 7, 2 * 11, 13, 2 * 13, 3 * 5 * 13, period):
        for u, v in rows:
            if v % 2:
                first = next(p for p in primes if v % p == 0)
            for parity in (0, 1):
                hist = Counter()
                for n in range(period):
                    if v * n % 2 != parity or gcd(source - u * n, v * n, period) != 1:
                        continue
                    stop = next((p for p in I + (13,) if v * n % p == 0), 0)
                    hist[gcd(source - u * n, period // 2), stop] += 1
                size = sum(hist.values())
                if v % 2 == 0 and parity or v % 2 and not parity and source % 2 == 0:
                    require(not size, source, u, v, parity)
                    absent += 1
                    continue
                expected = F(period, 2) * prod(
                    F(p - 1, p) for p in I + (13,) if source * v % p == 0
                )
                require(size == expected, source, u, v, parity)
                tests += 1
                if not parity or first > 17:
                    continue
                for k in (1, 2):
                    val = F(0)
                    for (flags, stop), count in hist.items():
                        stop = stop or first
                        effective = prod(
                            inv(p) for p in I + (13,) if p < stop or flags % p == 0
                        )
                        val += count * effective**k * cp(stop, k)
                        if stop == 13 and first > 13:
                            earlier += count
                    require(
                        F(val, size) == stop_sum(source, u, v, k, I + (13,), cp),
                        source,
                        u,
                        v,
                        k,
                    )
                    require(
                        F(val, size) <= draft.odd(gcd(P, source), u, v)[k - 1],
                        source,
                        u,
                        v,
                        k,
                    )
    require(earlier > 0)
    print(
        "Full-period source/row parity tests over",
        period,
        ": positive, excluded, earlier 13 (two moments)",
        tests,
        absent,
        earlier,
    )


@lru_cache(None)
def tax(m):
    return max(1, F(sum((c - b) * beta(m, q) for b, c, q in layers), B0))


@lru_cache(None)
def partner(s, q):
    # Enumerate actual differences, with no probabilistic mask implementation.
    units = [h for h in range(P) if gcd(h, s) == 1]
    plus = Counter(gcd(s + h, P) for h in units if gcd(q, h) == 1)
    minus = Counter(gcd(s - h, P) for h in units if gcd(q, h) == 1)
    require(plus == minus and sum(plus.values()) == beta(s, q) * len(units))
    return [
        (F(n, len(units)) * min(2, F(1, beta(1, m))), tax(m)) for m, n in plus.items()
    ]


@lru_cache(None)
def gains(s, t):
    def part(i, j):
        return ln(F(j, i))[0] + F(i - j, i * j)

    near = beta(s, 15) * part(2, 3) + beta(s, P) * part(3, min(t, 7))
    far = F(186, 1000) * (part(2, t) - F(1, 25)) * F(1, beta(1, s))
    pay = Counter()
    for b, c, q in layers:
        for coeff, slope in partner(s, q):
            pay[slope] += coeff * max(0, c - max(b, F(1, t)))
    return near, far, tuple(pay.items())


def revenue(s, t, left, right, distant):
    near, far, pay = gains(s, t)
    if distant:
        return Y * far
    return left * near + sum(coeff * max(0, 1 - rate * right) for rate, coeff in pay)


def floor_checks():
    for s in masks:
        grid = {F(0), Y} | {F(1, tax(m)) for m in masks}
        require(min(revenue(s, 7, y, y, False) for y in grid) > F(259, 1000))
        require(revenue(s, 18, Y, Y, True) > F(259, 1000))
        for t in (3, 5, 7, 18):
            near, far, pay = gains(s, t)
            require(
                near + F(1, 10**9) >= draft.single(s, t)
                and far + F(1, 10**9) >= draft.rough(s, t)
            )
            for y in grid:
                require(revenue(s, t, 0, y, False) == draft.pairs(s, t, y), s, t, y)


def z_integral(y, a, B, U, start, length):
    # Reverse the order of integration in A7-8: full x length for low z,
    # then ay/(z-a)-start for the remaining subinterval, then zero.
    if B >= U or length <= 0:
        return F(0)
    k = a * y
    if k == 0:
        return length * max(0, min(U, a) - B)
    full = a + F(k, start + length)
    part = min(U, a + F(k, start)) if start else U
    total = length * max(0, min(U, full) - B)
    lo = max(full, B)
    if lo < part:
        total += k * ln(F(part - a, lo - a))[1] - start * (part - lo)
    return total


@lru_cache(None)
def contacts(s, t):
    total_even = F(0)
    odds = []
    reserves = []
    for j in range(1, t):
        a = F(j, t)
        u, v = a.numerator, a.denominator
        L, U = a - F(1, t), a + F(1, t)
        B = max(HALF, L)
        coeff = F(beta(s, v), u)
        if U > B:
            total_even += (U - B) * coeff * even_length(s, u, v)
            if v % 2:
                odds.append(
                    (a, B, U, coeff, odd_length(s, u, v, 1), odd_length(s, u, v, 2))
                )
        if v % 2:
            for lo, hi, q in layers:
                if gcd(v, q) != 1:
                    continue
                c = F(beta(s, q * v), u)
                if intersection(L, U, lo, hi):
                    reserves.append(
                        (
                            a,
                            max(L, lo),
                            min(U, hi),
                            c,
                            1 if q == 3 and v % 5 == 0 else 0,
                        )
                    )
                if intersection(L, U, 1 - hi, 1 - lo):
                    reserves.append((a, max(L, 1 - hi), min(U, 1 - lo), c, 2))
    return total_even, odds, reserves


def independent_gap(s, t, l, r, distant=False):
    cost, odds, reserves = contacts(s, t)
    for a, b, c, coeff, first, second in odds:
        cut = F(l, 1 - a)
        length = first - min(A, cut)
        if cut > 0:
            length = min(length, F(second, 4 * cut))
        require(length >= 0)
        cost += coeff * (
            (c - b) * length
            if distant
            else z_integral(r, a, b, c, F(a * r, 1 - a), length)
        )
    for a, b, c, coeff, kind in reserves:
        if kind == 0:
            cost += coeff * z_integral(r, a, b, c, 0, Y - l)
        else:
            length = max(0, kind - l)
            if not distant:
                length = min(length, F(a * r, 1 - a))
            cost += coeff * (c - b) * length
    return revenue(s, t, l, r, distant) - cost


def certify():
    constants()
    floor_checks()
    first_interaction()
    nonuniform_probe()
    survivors = large_screen()
    final = [
        t for t in survivors if t <= 17 or independent_secondary(t) >= F(258, 1000)
    ]
    print("Independent support screen", len(final), final)
    # Probe the submitted decision boundaries as well as our own estimates.
    coarse = draft.sieve()
    original = [t for t in coarse if t <= 17 or draft.secondary(t) >= F(258, 1000)]
    require(set(survivors) <= set(coarse))
    require(len(coarse) == 156 and len(original) == 38 and set(original) <= set(final))
    for t in coarse:
        require(independent_secondary(t) + F(1, 10**5) >= draft.secondary(t), t)
    row_checks = 0
    close = distant = F(1)
    near_case = far_case = None
    leaves = probes = original_leaves = 0
    for t in sorted(set(final) | set(original)):
        for s in masks:
            row_checks += check_rows(s, t)
            diff = independent_gap(s, t, Y, Y, True)
            require(
                diff > EPS and diff + F(1, 10**8) >= draft.far(s, t) > EPS, t, s, diff
            )
            if diff < distant:
                distant, far_case = diff, (t, s)
            todo = [(F(0), Y, 0)]
            while todo:
                l, r, depth = todo.pop()
                mine = independent_gap(s, t, l, r)
                theirs = draft.gap(s, t, l, r)
                probes += 1
                require(mine + F(1, 10**8) >= theirs, t, s, l, r, mine, theirs)
                if theirs > EPS:
                    require(mine > EPS, t, s, l, r)
                    leaves += 1
                    original_leaves += int(t in original)
                    if mine < close:
                        close, near_case = mine, (t, s, l, r)
                else:
                    require(depth < 15, t, s, l, r)
                    mid = F(l + r, 2)
                    todo.extend(((mid, r, depth + 1), (l, mid, depth + 1)))
    require(original_leaves == 2987, original_leaves)
    print("Individually checked submitted row records", row_checks)
    print(
        "Reversed integration probes, accepted intervals, submitted leaves",
        probes,
        leaves,
        original_leaves,
    )
    print(
        "Independent lower bounds, millionths and responsible boxes",
        int(close * 10**6),
        near_case,
        int(distant * 10**6),
        far_case,
    )


if __name__ == "__main__":
    races()
    residue_probe()
    certify()
