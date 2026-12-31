"""Independent bounded-calibration audit. No candidate code or generated tables.
Arithmetic assumes the per-row bounds derived in blueprint.md, fixed R >= max(T,401),
and the crossing condition there. Small races use physical cells, not the mesh limit.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys

for root in Path(__file__).resolve().parents:
    for sub in (root.joinpath("base", "native"), root.joinpath("native")):
        if sub.joinpath("oracle.py").is_file():
            sys.path.insert(0, str(sub))
import oracle


def require(ok, *context):
    if not ok:
        raise ArithmeticError(context)


cache = lru_cache(None)
S = 10**12
A, b0, Y, eps = F(51, 50), F(193, 1000), F(11, 8), F(1, 10000)
P = [p for p in range(3, 4001, 2) if all(p % i for i in range(2, isqrt(p) + 1))]
I, D = P[:4], 1155
masks = [s for s in range(1, D + 1) if D % s == 0]
orders = {1: F(1297, 1000), 2: F(71, 40), 4: 4, 8: 35, 12: 500, 20: 264000}
lam = {p: F(p, p - 1) for p in P}
tail = {k: F(c, prod(1 + F(lam[p] ** k - 1, p) for p in I)) for k, c in orders.items()}
bands = ((F(1, 3), F(1, 2), 3), (F(1, 7), F(1, 3), D))


def core(a, b):
    # 0 <= z <= 1/3. Error per scaled power <3, hence total <128 units.
    require(b <= a <= 2 * b)
    z, term, total = (a - b) * S // (a + b), S, 0
    for j in range(1, 26):
        term = term * z // S
        if j % 2:
            total += 2 * (term // j)
    return total


@cache
def logq(x, up=False):
    a, b = x.numerator, x.denominator
    e = (a // b).bit_length() - 1
    return F(e * core(2, 1) + core(a, b << e) + int(up) * 128 * (1 + e), S)


@cache
def z(u, after=2):
    return prod((lam[p] for p in P if after < p <= u and u % p == 0), start=F(1))


@cache
def beta(m, f):
    return prod((F(p - 1, p) for p in I if f % p == 0 and m % p), start=F(1))


def constants():
    for k, bound in orders.items():
        w = S
        for p in P:
            den = p * (p - 1) ** k
            w = (w * ((p - 1) ** (k + 1) + p**k) + den - 1) // den
        require(F(w * (4000 - k), S * (4000 - 2 * k)) < bound, k)
    freq = Counter(gcd(n, D) for n in range(D))
    loss = sum(
        F(freq[s], D)
        * min(max(0, z(s) - 2) + z(s) * (tail[1] - 1), F(19**19, 2**19 * 20**20) * z(s) ** 20 * tail[20])
        for s in masks
    )
    require(A * loss < 2 * b0 * (A - 1) and loss < F(1, 200))
    require(logq(2) - F(1, 2) > b0 + eps and A * orders[1] < F(1323, 1000))
    require(prod(F(p - 1, p) for p in P if p < 401) > F(186, 1000))
    require(2 * (2 + logq(401, True)) < F(401, 25) and J(2, 3) > F(1, 25))
    require(2 * S * 9 < 27 * 3**27 * 8)
    print("Moment bounds through 4000 + tail, stop loss upper billionths", 1 + loss * 10**9 // 1)


def J(l, h):
    return logq(F(h, l)) + F(1, h) - F(1, l)


# Reverse and forward partner counts from residues, including both halves of a pair.
tax = {s: max(1, F(sum((h - l) * beta(s, f) for l, h, f in bands), b0)) for s in masks}


@cache
def packet(m, f):
    units = [n for n in range(D) if gcd(m, n) == 1]
    count = Counter(gcd(m - n, D) for n in units if gcd(f, n) == 1)
    require(sum(count.values()) == len(units) * beta(m, f))
    return [(F(j, len(units)) * min(2, z(s)), tax[s]) for s, j in count.items()]


@cache
def partners(m, t, y):
    return sum(
        (h - max(l, F(1, t))) * sum(c * max(0, 1 - y * g) for c, g in packet(m, f)) for l, h, f in bands
    )


@cache
def rate(m, t, far):
    if far:
        return F(186, 1000) * z(m) * (J(2, t) - F(1, 25))
    return J(2, 3) * beta(m, 15) + J(3, min(7, t)) * beta(m, D)


def floors():
    corners = [0, Y] + [F(1, g) for g in tax.values()]
    near = min(rate(m, 7, False) * y + partners(m, 7, y) for m in masks for y in corners)
    far = min(rate(m, 18, True) * Y for m in masks)
    require(min(near, far) > F(259, 1000))
    print("Large t income floors in millionths", near * 10**6 // 1, far * 10**6 // 1)


@cache
def first(v):
    return next((p for p in P if p <= v and v % p == 0), v)


@cache
def B(p):
    return prod(lam[q] for q in P if q <= p)


@cache
def coarse(v):
    # Exact reduced sums before applying harmonic estimates.
    b = B(first(v)) if v % 2 else 0
    a = sum(F(z(u), u) for u in range(v // 2, v) if gcd(u, v) == 1)
    start = max(1, v // (3 if gcd(v, D) > 1 else 7))
    h = sum(F(1, u) for u in range(start, v) if gcd(u, v) == 1) if gcd(v, 6) == 1 else 0
    return 2 * A * orders[1] * (1 + b) * a + 4 * h


def screen():
    require(2 * A * orders[1] ** 2 * (1 + logq(2, True)) < 6)
    require(4 * (1 + logq(12, True)) < 14 and 4 * (1 + logq(4, True)) < 10)
    for low, c in ((2, 9), (3, 4), (5, 2)):
        require(
            prod(max(F((j + 1) ** 4, p**j) for j in range(6)) for p in (2, 3, 5, 7, 11, 13) if p >= low)
            < c**4
        )
    require(7**4 < 2 * 6**4 and F(82 + 30 * 12, 12**3) < F(258, 1000))
    # B(p) <= sqrt(p). Above sqrt(t) the only possible least prime is v itself.
    size = 12**4
    cap = [0] * size
    for v in range(3, size):
        price = 6
        if v % 2:
            price += 1 + isqrt(36 * first(v))
            if v % 3:
                price += 10 if gcd(v, D) > 1 else 14
        for t in range(v, size, v):
            cap[t] += price
    left = [t for t in range(3, size) if t < 18 or 1000 * cap[t] >= 258 * t]
    require(max(left) <= P[-1])
    rest = [
        t for t in left if t < 18 or 1000 * sum(coarse(v) for v in range(3, t + 1) if t % v == 0) >= 258 * t
    ]
    fine = [t for t in rest if t < 18 or simple(t) >= F(258, 1000)]
    print("Divisor, reduced, exact-band survivors", len(left), len(rest), len(fine), fine)
    return fine


@cache
def histogram(m, u0, v0):
    # Count the *joint* target mask and first stop in the four small prime residues.
    data = Counter()
    for n in range(D):
        if gcd(m, n) > 1 or gcd(m - u0 * n, v0) > 1:
            continue
        mask = gcd(m - u0 * n, D)
        stop = gcd(v0 * n, D)
        data[mask, first(stop) if stop > 1 else 0] += 1
    total = sum(data.values())
    require(total == D * beta(1, m) * beta(m, v0))
    return [(s, p, F(c, total)) for (s, p), c in data.items()]


@cache
def even(m, u0, v0, Z):
    return sum(
        prob * min(2 * F(A * z(s) * Z, 2) ** k * tail[k] for k in orders)
        for s, p, prob in histogram(m, u0, v0)
    )


@cache
def odd(m, u, v, k):
    value = 0
    for s, p0, prob in histogram(m, gcd(u, D), gcd(v, D)):
        p = p0 or first(v)
        require(s % p != 0)
        c = p * logq(lam[p], True) if k == 1 else lam[p]
        # If there is no small stop, pay all prefix factors through p-1.
        scale = B(p - 1) * z(s, p)
        value += prob * scale**k * c
    return F(-((-value * (A * z(u, 11)) ** k * tail[k] * S) // 1), S)


@cache
def rows(t):
    out = []
    for j in range(1, t):
        a = F(j, t)
        u, v = a.numerator, a.denominator
        if v == 2:
            continue
        L, U = F(j - 1, t), F(j + 1, t)
        b = max(L, F(1, 2))
        req = [
            (max(L, l), min(U, h), max(0, min(U, 1 - l) - max(L, 1 - h)), f)
            for l, h, f in bands
            if v % 2 and gcd(v, f) == 1
        ]
        out.append((a, u, v, b, U, req))
    return out


def simple(t):
    cost = 0
    for a, u, v, b, U, req in rows(t):
        if U > b:
            f = gcd(u, D)
            w = even(f, f, gcd(v, D), z(u, 11))
            if v % 2:
                w += A * orders[1] * B(first(v)) * z(u, first(v) - 1)
            cost += F(w * (U - b), u)
        cost += sum(F(Y * max(0, h - l) + 2 * r, u) for l, h, r, f in req)
    return cost


def area(a, y, s, w, l, h):
    if h <= l or w <= 0:
        return 0
    if not y:
        return w * max(0, min(h, a) - l)
    # Difference of two positive-part deficits, combined into one positive log.
    end, k = s + w, a * y

    def cut(b):
        return end if b <= a else min(end, max(s, F(k, b - a)))

    p, q = cut(h), cut(l)
    return (h - l) * w - (h - a) * (end - p) + (l - a) * (end - q) + k * logq(F(q, p), True)


@cache
def prepared(m, t):
    out = []
    for a, u, v, b, U, req in rows(t):
        c = F(beta(m, v), u)
        E = c * even(m, gcd(u, D), gcd(v, D), z(u, 11)) * (U - b) if U > b else 0
        O = (odd(m, u, v, 1), odd(m, u, v, 2)) if U > b and v % 2 else None
        channels = [(l, h, r, F(beta(m, v * f), u), v % 5 == 0) for l, h, r, f in req]
        out.append((a, b, U, E, O, c, channels))
    return out


def margin(m, t, l, r):
    far = r is None
    val = rate(m, t, far) * l + (0 if far else partners(m, t, r))
    for a, b, U, E, O, c, channels in prepared(m, t):
        val -= E
        if O:
            x0 = F(l, 1 - a)
            rest = O[0] - min(A, x0)
            if x0:
                rest = min(rest, F(O[1], 4 * x0))
            require(rest >= 0)
            val -= c * ((U - b) * rest if far else area(a, r, F(a * r, 1 - a), rest, b, U))
        for low, high, upper, f, only in channels:
            if far:
                val -= f * upper * (2 - Y)
            else:
                cap = F(a * r, 1 - a)
                charge = (
                    max(0, high - low) * max(0, min(cap, 1 - l)) if only else area(a, r, 0, Y - l, low, high)
                )
                val -= f * (charge + upper * min(cap, 2 - l))
    return val


def continuum(fine):
    leaves = depth = 0
    near = far = F(1)
    for m, t in product(masks, fine):
        gap = margin(m, t, Y, None)
        require(gap > eps, m, t, "far", gap)
        far = min(far, gap)
        todo = [(F(0), Y, 0)]
        while todo:
            l, r, d = todo.pop()
            gap = margin(m, t, l, r)
            if gap > eps:
                leaves += 1
                near = min(near, gap)
                depth = max(depth, d)
            else:
                require(d < 14, m, t, l, r, gap)
                # Unequal split keeps this cover independent of the candidate's mesh.
                mid = F(3 * l + 2 * r, 5)
                todo.extend(((l, mid, d + 1), (mid, r, d + 1)))
    print("Near leaves, deepest split, far cases", leaves, depth, len(fine) * len(masks))
    print("Minimum certified margin in millionths, near and far", near * 10**6 // 1, far * 10**6 // 1)


def cells(N, H, tally):
    # Actual positive orientation with both signs by reflection. Use modular inverses,
    # no replacement of congruences by equality, and no sieve or leading widths.
    require(2 * max(H) < N and max(d * t for d, t in H.items()) < N and max(H.values()) < N - max(H))
    total = 0
    for d, t in H.items():
        q = N - d
        for delta in range(1, t * d):
            k = d - delta
            if (k > 0 and k not in H) or gcd(delta, q) > 1:
                continue
            h = -pow(delta, -1, q)
            lo = max(F(1, t), F(d, N - k) if k > 0 else 0)
            hi = min(1, F(N * H[k] - q, H[k] * (N - k))) if k > 0 else F(d, delta)
            if lo >= hi:
                continue
            hits = []
            for i, b in H.items():
                if i in (d, k):
                    continue
                v = (N - i) * b
                j = -h * v % q
                if j > b:
                    continue
                a, c = max(lo, F(j * N - q, v)), min(hi, F(j * N + q, v))
                if a >= c:
                    continue
                if j * delta != b * (d - i):
                    tally["wrap"] += 1
                else:
                    u, w = F(j, b).as_integer_ratio()
                    n = delta // w
                    require(0 < j < b and d - i == n * u and delta == n * w and gcd(n, N - i) == 1)
                    if delta % 2 and k <= 0 and first(n) < first(w) and n > 1:
                        tally["early"] += 1
                        if any(q % p == 0 and p > first(n) for p in I):
                            tally["suffix"] += 1
                hits.append((a, c))
            end = lo
            for a, c in sorted(hits):
                tally["overlap"] += int(a < end)
                total += F(2 * N, q) * max(0, a - end)
                end = max(end, c)
            total += F(2 * N, q) * (hi - end)
    return total


def prefix(N, m):
    # Closed all-double expression, consecutive depths only, N>5m.
    require(N > 5 * m)
    return sum(
        F(N * (2 * d - f), (N - d) * f)
        for d in range(1, m + 1)
        for f in range(d, 2 * d)
        if f % 2 and gcd(f, N - d) == 1
    ) + sum(
        F(N * (d + k), (N - d) * (N - k))
        for d in range(1, m + 1)
        for k in range(1, d)
        if (d - k) % 2 and gcd(N - d, d - k) == 1
    )


def races():
    for V, N in oracle.CANONICAL_SETS.values():
        require(oracle.exact_p_N(V, N) == oracle.exact_p_N([2 * v for v in V], N))
    require(
        oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5)
        and oracle.verify_f_kill_mass()
        and oracle.verify_239_240_exact()
        and oracle.verify_g2_barrier_exact()
    )
    tally = Counter()
    cases = [(14, {1: 6, 5: 2}, 1), (13, {1: 3, 3: 2}, 1), (213, {1: 2, 3: 3}, 1)]
    for n, ds, Q in ((19, (1, 2, 4), 2), (31, (1, 3, 5), 1)):
        cases.extend((n, dict(zip(ds, t)), Q) for t in product((2, 3, 4), repeat=3))
    for N, H, Q in cases:
        V = [Q * (N - i) * H.get(i, 1) for i in range(1, N)]
        require(len(set(V)) == N - 1 and min((N - i) * t for i, t in H.items()) >= N)
        value = cells(N, H, tally)
        require(value == N * N * oracle.exact_p_N(V, N), N, H)
        if N == 213:
            require(value == prefix(N, 1))
    print("Canonical, barriers and finite cell vs oracle races", len(oracle.CANONICAL_SETS), 4, len(cases))
    floor = F(1931, 26480)
    N = 923790
    H = dict.fromkeys(range(1, 11), 2)
    p = F(cells(N, H, tally), 100)
    require(p == F(prefix(N, 10), 100) and p < floor)
    print("N=923790, ten consecutive doubles, floor of scaled P/m^2 (10^12)", p * S // 1)
    for t in (3, 13, 401):
        N = 9 + 2 * prod(p for p in P if p < 9 * t)
        H = {1: 2, 2: 2, 3: 2, 4: 2, 9: t}
        value = cells(N, H, tally)
        require(value == prefix(N, 4) and F(value, 25) < F(67048, 10**6) < floor)
        print(
            "Depth nine multiplier, N digits, floor of scaled P/m^2 (10^12)", t, len(str(N)), value * S // 25
        )
    for shift in (1, 2, 3, 5):
        huge = 10**80 + shift
        H = {i: (3, 5, 7, 11, 13, 17, 19)[i % 7] for i in range(1, 30)}
        require(cells(huge, H, tally) > floor * len(H) ** 2)
    require(all(tally[k] for k in ("overlap", "early", "suffix", "wrap")), tally)
    print("Active internal contacts across tests", sorted(tally.items()))


if __name__ == "__main__":
    races()
    constants()
    floors()
    continuum(screen())
