"""Independent controls for the placement review. Run with python3 -OB -S."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import sys

for ancestor in Path(__file__).resolve().parents:
    candidates = (ancestor / "native", ancestor / "base" / "native")
    selected = next((p for p in candidates if (p / "oracle.py").is_file()), None)
    if selected:
        sys.path.insert(0, str(selected))
        break
import oracle


def need(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def controls():
    for speeds, n in oracle.CANONICAL_SETS.values():
        need(oracle.exact_p_N(speeds, n) == oracle.exact_p_N([3 * v for v in speeds], n), n)
    need(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
         and oracle.verify_g2_barrier_exact(), "canonical controls")
    need(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "equality")
    print("Canonical dilations", len(oracle.CANONICAL_SETS), "and four adversarial controls passed")

    def cost(x, y, t):
        return oracle.exact_p_N([v for v in range(1, 13) if v not in (x, y)]
                                + [2 * x, t * y], 13)
    mixed = cost(10, 12, 3)
    doubles = min(cost(x, y, 2) for x, y in combinations(range(7, 13), 2))
    need(mixed == F(1, 117) < doubles == F(3, 286), mixed, doubles)
    print("N=13 mixed beats finite all-double minimum", mixed, doubles)


P = (3, 5, 7, 11, 13, 17)
MOD = prod(P)
A = F(51, 50)


def row(source, u, v):
    # Exhaust the actual n-progression, with no source-based filtering shortcut.
    need(0 < u < v and gcd(u, v) == 1, u, v)
    hist = Counter()
    for n in range(1, 2 * MOD + 1):
        diff, target = v * n, source - u * n
        if gcd(diff, target, 2 * MOD) != 1:
            continue
        stop = next(p for p in P if diff % p == 0) if diff % 2 else 0
        hist[stop, gcd(target, MOD)] += 1
    degree = prod(p - int(source * v % p == 0) for p in P)
    prob = {p: F(int(source % p == u % p == 0)) if source * u * v % p == 0
            else F(1, p) for p in P}
    tested = 0
    for odd in (0, 1):
        marginal = Counter()
        for (stop, mask), count in hist.items():
            if bool(stop) == odd:
                marginal[mask] += count
        active = (v % 2 == 1) if odd else (v % 2 == 0 or source % 2 == 1)
        need(sum(marginal.values()) == degree * active, "parity", source, u, v, odd)
        for mask, count in marginal.items():
            expected = degree * prod(prob[p] if mask % p == 0 else 1 - prob[p] for p in P)
            need(count == expected, "marginal", source, u, v, mask)
    if v % 2 == 0:
        return tested
    # Exact coefficient of each c_(p,k) separately, including the logarithmic
    # one. Keep target flags AFTER a stop. No need for a log approximation.
    for k in (1, 2):
        observed = Counter()
        for (stop, mask), count in hist.items():
            if stop:
                factor = prod(F(p, p - 1) for p in P if p < stop or mask % p == 0)
                observed[stop] += count * factor**k
        survival = F(1)
        for p in P:
            hazard = F(1) if v % p == 0 else F(int(source % p != 0), p)
            before = prod(F(q, q - 1)**k for q in P if q < p)
            after = prod(1 + prob[q] * (F(q, q - 1)**k - 1) for q in P if q > p)
            expected = degree * survival * hazard * before * after
            need(observed[p] == expected, "stop coefficient", source, u, v, k, p)
            survival *= 1 - hazard
            tested += 1
        need(not survival, "last stop", v)
    return tested


def conditional():
    cases = [(13, 13, 17), (1, 11, 17), (30, 9, 13), (35, 8, 15),
             (15, 3, 11), (11, 1, 2), (6, 5, 12), (1, 7, 10)]
    tested = sum(row(*c) for c in cases)
    print("Parity and mask rows", len(cases), "period", 2 * MOD,
          "formal stop-moment coefficients", tested)

    # Check both signs of each request against actual eligibility. A source
    # with additional prime 13 is charged through W, outside the small mask.
    for source in (13, 3 * 7 * 13, 1155):
        period = 2 * 1155 * 13
        W = prod(F(p - 1, p) for p in P[:-1] if source % p == 0)
        tax = F(0)
        for f, width in ((3, F(1, 6)), (1155, F(4, 21))):
            beta = prod(F(p - 1, p) for p in P[:4] if f % p == 0 and source % p)
            cnt = Counter()
            for sign in (-1, 1):
                for delta in range(1, period, 2):
                    q = source + sign * delta
                    if gcd(delta, q * f, period) == 1:
                        cnt[sign, gcd(q, 1155)] += 1
            for (sign, mask), count in cnt.items():
                expected = F(period, 2) * W * beta
                for p in P[:4]:
                    r = F(0) if source % p == 0 else F(1, p - int(f % p == 0))
                    expected *= r if mask % p == 0 else 1 - r
                need(expected == count, "partner", source, f, sign, mask)
            need(sum(cnt.values()) == period * W * beta, source, f)
            tax += width * beta
        slope = max(1, F(tax, F(193, 1000)))
        need(W * tax <= slope * F(193, 1000), "payer", source)
    print("Partner densities both directions and payer budgets passed")


def hostile_contact():
    # The cofactor of 17 stops at 3. The target still carries 5 and 13.
    # 13 is forced by u and the source, beyond the four small mask primes.
    depths = (*range(1, 270), 280)
    for scale in (1, 10**101 + 1):
        N = 2 * MOD * scale + 20
        d, i, delta = 280, 7, 357
        q = N - d
        need(gcd(q, MOD) == 65 and gcd(N - i, MOD) == 13, "flags", q)
        need(13 * delta == 17 * (d - i) and gcd(q, delta) == 1, "attack")
        h = -pow(delta, -1, q) % q
        a, b = 4 * h * N + 3, 4 * N * q

        def fails(w):
            rem = w * a % b
            return N * min(rem, b - rem) <= b

        if scale == 1:
            need([w for w in range(1, N) if fails(w)] == [q], "original failures")
        need(fails(q) and F(3, 4) < F(d, delta), "single", N)
        need(not any(fails(2 * (N - j)) for j in depths), "pure doubles")
        need(fails(17 * (N - i)), "actual attack", i)
        V = F(65, 48)
        need(A < F(d, len(depths)) <= F(1324 * d, 1000 * len(depths)) < A * V, "plateau")
        # Compare the two weights at one test coordinate, not a claim about M.
        need(min(1, F(3 * A * V, F(4, 3)) - 2) == 1
             and F(3 * A, F(4, 3)) - 2 == F(59, 200), "later flags")
        print("Early stop actual contact", len(str(N)), "digit N, m", len(depths),
              "q mask 65, correct vs lost-later-flags at x=4/3", 1, F(59, 200))


def rank():
    # R=5 has rho=V<=2, M=49/40. Boundaries are multiples of 15.
    m, mesh = 294, 240
    for residue in range(15):
        N = 15 * 10**100 + residue
        scores = []
        for d in range(1, 2 * mesh + 1):
            W = prod(F(p - 1, p) for p in (3, 5) if (N - d) % p == 0)
            scores.append(F(d * W, mesh))
        for s in (F(1, 2), F(1)):
            need(sum(x < s for x in scores) == s * m - 1, residue, s)
            need(scores.count(s) == 1, "boundary", residue, s)
    print("R=5 exact rank ties for all 15 residues at half and full mass")


def rank_cut():
    # R=7. The only possible height above 2 belongs to the full odd mask.
    # At x=41/20 use B(1/x)<=1/2-1/x. The empty mask receives from
    # just the full odd mask with flag 2 off, of probability 1/210.
    bmin = F(193, 1000)
    high, lower = F(35, 16), F(41, 20)
    need(lower * (bmin + F(1, 2) - F(1, lower)) < high * bmin, "heavy lower")
    need(A * F(15, 8) < 2 and high - 2 < 210 * bmin * F(1, 200), "light upper")
    EV = prod(1 + F(1, p * (p - 1)) for p in (3, 5, 7))
    Mlo, Mhi = EV - F(high - lower, 210), EV + F(16, 35 * 200)
    N, m, d, k = 12650, 1260, 2045, 1021
    q, delta = N - d, 2 * (d - k)
    need(q % 2 and q % 105 == 0 and gcd(N - k, 105) == 1, "rank flags")
    need(F(d * Mhi, m) < lower and F(k * Mlo, m) > F(201, 200), "rank crossing")
    need(d <= delta < 2 * d and gcd(q, delta) == 1, "eligible even")
    h = -pow(delta, -1, q) % q
    a, b = 4 * N * h + 3, 4 * N * q

    def fails(w):
        return N * min(w * a % b, -w * a % b) <= b

    need([w for w in range(1, N) if fails(w)] == [q], "even single")
    pool = [*range(1, m + 1), d]
    need([j for j in pool if fails(2 * (N - j))] == [k], "unique midpoint")
    need(4 * d < N and k < m < d, "legal swap")
    # Omit pool except k, then pool except m. The occupied midpoint closes
    # the interval at z=3/4. Test for genuine interior, including reflection.
    for j in pool:
        for v in (N - j, 2 * (N - j)):
            need(N * min(v * a % b, -v * a % b) != b, "boundary", j)
    print("R=7 active directed cut with M between", Mlo, Mhi, "unique blocker depth", k)


def primitive(w):
    k = w // 1
    return k * w - F(k * (k + 1), 2)


def lifts():
    N = 19
    D = [*range(1, 17), 34, 36]
    # Each positive test interval clears D throughout, and their reflections
    # exhaust strict measure by the oracle. The last is a two-failure cell.
    pieces = []
    for q, h, top in [(18, 17, F(1)), (17, 11, F(2, 3)), (17, 16, F(7, 12))]:
        L, U = F(h + F(1, 2 * N), q), F(h + F(top, N), q)
        pieces.append((q, h, L, U))
        for w in D:
            k = w * L // 1
            need(k + F(1, N) <= w * L < w * U <= k + 1 - F(1, N), "unclear", w, q)
        mid = F(L + U, 2)
        signed = [(w, (w * mid + F(1, 2)) % 1 - F(1, 2)) for w in (17, 18)]
        hit = [(w, e) for w, e in signed if N * abs(e) < 1]
        need(hit[0][0] == q and hit[0][1] > 0, "sign", hit)
        if (q, h) == (17, 16):
            need(len(hit) == 2 and hit[1][1] < 0, "orientation", hit)
        else:
            need(len(hit) == 1, "single", hit)
    ordered = sorted((l, r) for _, _, l, r in pieces)
    need(ordered[0][0] > F(1, 2) and all(x[1] <= y[0] for x, y in zip(ordered, ordered[1:])), "overlap")
    p = oracle.exact_p_N(D, N)
    need(2 * sum(r - l for _, _, l, r in pieces) == p, "coverage")
    huge = 306 * 10**97
    for a, b in [(306, 19), (306, 11), (31, 2), (38, 1),
                 (306 * huge, 9 * huge - 1), (306 * huge, 9 * huge + 1),
                 (306 * huge**2, 9 * huge + 1)]:
        need(gcd(a, b) == 1 and (b > 1 or a >= N), a, b)
        radius = F(b, N)
        # Sum the number of integers in [a*x-b/N,a*x+b/N] over x.
        # Each integer selects precisely one of b lift classes.
        def antiderivative(x):
            return F(primitive(a * x + radius) - primitive(a * x - radius), a * b)
        central = Counter()
        other = Counter()
        for q, h, L, U in pieces:
            total = 2 * (antiderivative(U) - antiderivative(L))
            exact = F(0)
            if a % q == 0:
                exact = F(2 * max(0, min(U, F(h, q) + F(radius, a)) - L), b)
            need(0 <= exact <= total, q, a)
            central[q] += exact
            other[q] += total - exact
        touched = [q for q in (17, 18) if central[q]]
        need(len(touched) <= b and max(other.values()) * N**2 <= 12, a, b)
        need(sum(central.values()) <= F(p, b), "lift mass", a, b)
        if a % 306 == 0:
            need(touched == [q for q in (17, 18) if a < 2 * q * b], "threshold", a, b)
        loss = sum(central.values()) + sum(other.values())
        need(0 <= loss <= p, "loss", a, b)
        if b <= 19:
            VD = [b * w for w in D]
            need(p - loss == oracle.exact_p_N(VD + [a], N), "lift oracle", a, b)
            V = [w for w in VD if w != 16 * b] + [a]
            filled = [w for w in VD if w != 16 * b] + [32 * b]
            need(len(set(V)) == N - 1, "actual outsider")
            pv = oracle.exact_p_N(V, N)
            need(pv >= p - loss and oracle.exact_p_N(filled, N) <= pv + loss + F(18, N**2), "refill")
        print("Lift row digits", len(str(a)), len(str(b)), "contacts", touched,
              "direct oracle" if b <= 19 else "integrated only")
    # Nested lift divisibility. Testing independence would give a wrong union.
    q, h, Q = 17, 16, 19**2
    events = [{j for j in range(Q) if (q * j + h) % b == 0} for b in (19, Q)]
    need(events[1] < events[0] and len(events[0]) == 19 and len(events[1]) == 1, "nested")
    print("Nested contact union", F(len(events[0] | events[1]), Q))


if __name__ == "__main__":
    controls()
    conditional()
    hostile_contact()
    rank()
    rank_cut()
    lifts()
