"""Self-contained exact Fraction/int verifier for Wave 66D.

Verifies every exact identity, inequality, finite base case, multi-grid collapse
instance, quantile-spread instance, linear/polynomial barrier family, and Singer
lift separation in native/replays/wave66d/blueprint.md.
Uses only Python stdlib exact int/Fraction arithmetic (passes --strict AST check
and runs identically under python3 -OB from an isolated copy).
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def check(ok, message):
    if not ok:
        raise ValueError(f"CHECK FAILED: {message}")


def fsum(items) -> Fraction:
    return sum(items, Fraction(0))


def euler_phi(n):
    check(type(n) is int and n >= 1, f"invalid n={n}")
    res = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def num_divisors(n):
    c = 0
    r = isqrt(n)
    for d in range(1, r + 1):
        if n % d == 0:
            c += 2 if d * d != n else 1
    return c


def dist_to_int(x: Fraction) -> Fraction:
    frac = x - (x.numerator // x.denominator)
    return frac if 2 * frac <= 1 else Fraction(1) - frac


def clearance(V, t: Fraction) -> Fraction:
    return min(dist_to_int(t * v) for v in V)


def exact_p_delta(V, delta: Fraction) -> Fraction:
    """Exact Lebesgue measure of {t in [0,1) : min_{v in V} ||vt|| > delta}."""
    bad = []
    for v in V:
        for m in range(v + 1):
            lo = max(Fraction(0), Fraction(m, v) - delta / v)
            hi = min(Fraction(1), Fraction(m, v) + delta / v)
            if lo < hi:
                bad.append((lo, hi))
    bad.sort()
    covered = Fraction(0)
    cur_l, cur_r = bad[0]
    for lo, hi in bad[1:]:
        if lo <= cur_r:
            if hi > cur_r:
                cur_r = hi
        else:
            covered += cur_r - cur_l
            cur_l, cur_r = lo, hi
    covered += cur_r - cur_l
    return Fraction(1) - covered


def exact_G_intervals(Vq, delta: Fraction, T: Fraction):
    """Exact sorted closures of the positive-length components of G_delta^{strict}(Vq) cap [0, T].

    Merging bad intervals with `lo <= merged[-1][1]` collapses touching open bad intervals, so
    isolated weakly good points (measure zero, belonging to G_delta(Vq) \\ G_delta^{strict}(Vq))
    are omitted while every positive-length good interval and Lebesgue measure is exact.
    """
    if not Vq:
        return [(Fraction(0), T)]
    bad = []
    for v in Vq:
        lim = v * T + delta
        mmax = lim.numerator // lim.denominator + 1
        for m in range(mmax + 1):
            lo = max(Fraction(0), (Fraction(m) - delta) / v)
            hi = min(T, (Fraction(m) + delta) / v)
            if lo < hi:
                bad.append((lo, hi))
    bad.sort()
    merged = []
    for lo, hi in bad:
        if merged and lo <= merged[-1][1]:
            if hi > merged[-1][1]:
                merged[-1] = (merged[-1][0], hi)
        else:
            merged.append((lo, hi))
    good = []
    cur = Fraction(0)
    for lo, hi in merged:
        if cur < lo:
            good.append((cur, lo))
        if hi > cur:
            cur = hi
    if cur < T:
        good.append((cur, T))
    return good


def find_u_min(Vq, delta: Fraction):
    """Return the left endpoint of the first positive-length component of G_delta^{strict}(Vq) cap [0, 1].

    Note: this equals inf(G_delta^{strict}(Vq) cap (0, infinity)) when nonempty, and can omit
    earlier isolated weakly good points where two open bad intervals touch. For universal
    lower bounds on monotone functionals S_q and S_q^{sharp} over all of G_delta(Vq) cap (0, infinity),
    verify_barriers also evaluates directly at the analytic lower bound u_lb <= min(G_delta(Vq) cap (0, infinity)).
    """
    if not Vq:
        return Fraction(0)
    v0 = min(Vq)
    T = Fraction(2) * delta / v0
    while T < 1:
        g = exact_G_intervals(Vq, delta, T)
        if g:
            return g[0][0]
        T *= 2
    g = exact_G_intervals(Vq, delta, Fraction(1))
    return g[0][0] if g else None


def indicator_Iq(v, q, u: Fraction, delta: Fraction, strict=True):
    """Exact 0/1 bad-residue indicator I_q(v, u) for v not divisible by q."""
    Q = q // gcd(v, q)
    x = -Fraction(Q * v) * u
    fl = x.numerator // x.denominator
    qdelta = Fraction(Q) * delta
    for m in (fl, fl + 1):
        d = abs(x - m)
        if (d <= qdelta) if strict else (d < qdelta):
            if gcd(m % Q, Q) == 1:
                return 1
    return 0


def E_q_exact(V, q, u: Fraction, delta: Fraction, strict=True) -> Fraction:
    tot = Fraction(0)
    for v in V:
        if v % q == 0:
            continue
        Q = q // gcd(v, q)
        if indicator_Iq(v, q, u, delta, strict=strict):
            tot += Fraction(1, euler_phi(Q))
    return tot


def S_q_coarse(V, q, u: Fraction, delta: Fraction) -> Fraction:
    if u == 0:
        return Fraction(0)
    thresh = delta / u
    tot = Fraction(0)
    for v in V:
        if v % q != 0 and v >= thresh:
            tot += Fraction(1, euler_phi(q // gcd(v, q)))
    return tot


def S_q_sharp(V, q, u: Fraction, delta: Fraction) -> Fraction:
    tot = Fraction(0)
    for v in V:
        if v % q == 0:
            continue
        Q = q // gcd(v, q)
        if Fraction(v) * u >= Fraction(1, Q) - delta:
            tot += Fraction(1, euler_phi(Q))
    return tot


def h_Q_exact(Q, delta: Fraction, X: Fraction) -> Fraction:
    """Exact piecewise-linear kernel h_Q(X) from Step 4."""
    n = X.numerator // X.denominator
    theta = X - n
    phiQ = euler_phi(Q)
    rem = Fraction(0)
    for r in range(1, Q):
        if gcd(r, Q) != 1:
            continue
        lo = Fraction(r, Q) - delta
        hi = Fraction(r, Q) + delta
        if lo >= theta:
            break
        if hi > 0:
            rem += min(theta, hi) - max(Fraction(0), lo)
    return Fraction(n) + rem / (Fraction(2 * phiQ) * delta)


def integral_Iq_interval(v, Q, delta: Fraction, a: Fraction, b: Fraction) -> Fraction:
    """Exact (1/phi(Q)) * int_a^b I_q(v, u) du = (2*delta/v) * (h_Q(vb) - h_Q(va))."""
    return (Fraction(2) * delta / v) * (h_Q_exact(Q, delta, Fraction(v) * b) - h_Q_exact(Q, delta, Fraction(v) * a))


def delta_q_M(V, q, M: Fraction) -> Fraction:
    """Exact master functional Delta_q(V; M) from Step 5."""
    k = len(V)
    Vq = [v for v in V if v % q == 0]
    check(bool(Vq), f"V_q empty for q={q}")
    v1 = min(Vq)
    tail = Fraction(0)
    for v in V:
        if v % q == 0:
            continue
        g = gcd(v, q)
        Q = q // g
        cutoff = Fraction(g * (k + 1) - q, k + 1 - q) * M
        if v > cutoff:
            b1 = Fraction(Q, euler_phi(Q))
            b2 = Fraction(1) + Fraction(q * (k + 1), (k + 1 - q) * v) * M
            tail += b1 if b1 <= b2 else b2
    term_v1 = Fraction((k - 1) * q, (k + 1) * (k + 1 - q) * v1) * M
    return Fraction(1) - term_v1 - Fraction(2, k + 1) * (Fraction(len(Vq)) + tail)


def sieve_primes(limit):
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if is_p[p]:
            is_p[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [i for i in range(2, limit + 1) if is_p[i]]


# ---------- Verification Section 1: Steps 2-4 exact identities ----------

def verify_unit_coset_and_kernel():
    # Step 2: verify exact unit-coset uniformity and Pr_a(||v(a/q+u)|| <= delta) == I_q / phi(Q)
    checked_pairs = 0
    for q in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15):
        units = [a for a in range(1, q) if gcd(a, q) == 1]
        phi_q = len(units)
        check(phi_q == euler_phi(q), f"phi({q})")
        delta = Fraction(1, 2 * q + 3)
        for v in range(1, 2 * q + 1):
            if v % q == 0:
                continue
            g = gcd(v, q)
            Q = q // g
            # Check surjectivity & uniform fiber counts mod Q
            counts = Counter((a * (v // g)) % Q for a in units)
            check(len(counts) == euler_phi(Q) and set(counts.values()) == {phi_q // euler_phi(Q)},
                  f"uniformity q={q}, v={v}")
            # Check exact hit probability at rational u values
            for num in (0, 1, 2, 3, 5, 7):
                u = Fraction(num, 7 * q * v)
                hits = sum(1 for a in units if dist_to_int(Fraction(v) * (Fraction(a, q) + u)) <= delta)
                ind = indicator_Iq(v, q, u, delta, strict=True)
                check(Fraction(hits, phi_q) == Fraction(ind, euler_phi(Q)),
                      f"hit prob mismatch q={q}, v={v}, u={u}")
                if u > 0 and Fraction(v) * u < Fraction(1, Q) - delta:
                    check(ind == 0, f"sharp protection failed q={q}, v={v}, u={u}")
                checked_pairs += 1

    # Step 3: shifted-origin measure bound & unconditional first-passage bound
    for k, Vq in [
        (10, [2, 6, 10]),
        (12, [3, 9, 15, 21, 33]),
        (14, [6, 12, 18, 90, 180]),
        (16, [4, 20, 68, 136, 272, 544]),
    ]:
        delta = Fraction(1, k + 1)
        v1 = min(Vq)
        mq = len(Vq)
        inv_sum = sum((Fraction(1, v) for v in Vq), Fraction(0))
        for mult in (1, 2, 3, 5, 10):
            T = Fraction(mult) * delta / v1
            good = exact_G_intervals(Vq, delta, T)
            meas = sum((b - a for a, b in good), Fraction(0))
            lb = (Fraction(1) - Fraction(2 * mq) * delta) * T - delta / v1 + Fraction(2) * delta * delta * inv_sum
            check(meas >= lb, f"Step 3 measure bound failed k={k}, T={T}")
        u0 = find_u_min(Vq, delta)
        check(u0 is not None and u0 < Fraction(1, (k + 1 - 2 * mq) * v1), f"Step 3 first passage k={k}")

    # Step 4: exact kernel h_Q bounds at right endpoints and intermediate points
    for Q in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 20, 30):
        delta = Fraction(1, 2 * Q + 5)
        phiQ = euler_phi(Q)
        check(h_Q_exact(Q, delta, Fraction(1, Q) - delta) == 0, f"h_Q zero zone Q={Q}")
        test_xs = [Fraction(1, Q) - delta, Fraction(1, Q), Fraction(1, Q) + delta]
        for m in (0, 1, 2):
            for r in range(1, Q):
                if gcd(r, Q) == 1:
                    test_xs.append(Fraction(m) + Fraction(r, Q) + delta)
                    test_xs.append(Fraction(m) + Fraction(r, Q))
        for X in test_xs:
            val = h_Q_exact(Q, delta, X)
            check(val < Fraction(Q, phiQ) * X, f"h_Q slope bound Q={Q}, X={X}")
            check(val <= X + Fraction(1) - Fraction(1, Q) - delta, f"h_Q add bound Q={Q}, X={X}")
            check(val >= X.numerator // X.denominator, f"h_Q floor bound Q={Q}, X={X}")
    # Sharp equality in Step 4(3): h_2(9/14) == 1 == 9/14 + 1 - 1/2 - 1/7 at Q=2, delta=1/7
    check(h_Q_exact(2, Fraction(1, 7), Fraction(9, 14)) == Fraction(1)
          == Fraction(9, 14) + Fraction(1) - Fraction(1, 2) - Fraction(1, 7),
          "h_2(9/14) sharp equality")
    print(f"[PASS] Steps 2-4 exact unit-coset, shifted-origin, and h_Q checks ({checked_pairs} pairs)")


# ---------- Verification Section 2: Step 7 Chebyshev & Bertrand base cases ----------

def verify_chebyshev_and_bertrand():
    primes = sieve_primes(2 * (16 ** 3))
    # 1. Verify (prod_{p <= n} p)^13 >= 2^(n+1) and prod_{p <= n} p < 4^n for all integers 2 <= n <= 6562
    #    (passing from n = floor(x) to every real x in [2, 6562) since x < n + 1)
    prod_p = 1
    idx = 0
    for n in range(1, 6563):
        while idx < len(primes) and primes[idx] <= n:
            prod_p *= primes[idx]
            idx += 1
        check(prod_p < (1 << (2 * n)), f"upper primorial failed at n={n}")
        if n >= 2:
            check(prod_p ** 13 >= (1 << (n + 1)), f"lower real-x primorial failed at n={n}")

    # 2. Verify Bertrand pi(2m) - pi(m) >= 1 for all 1 <= m <= 3281
    p_set = set(primes)
    for m in range(1, 3282):
        check(any(r in p_set for r in range(m + 1, 2 * m + 1)), f"Bertrand failed at m={m}")

    # 3. Verify Step 7(3) and Step 7(4) rational threshold inequalities (including real x < 2m + 2)
    check(Fraction(2, 9) + Fraction(4, 729) == Fraction(166, 729) and Fraction(166, 729) < Fraction(1, 4),
          "Step 7(3) threshold")
    check(6562 > 9 ** 4 and 13 * 3281 >= 6 * (2 * 3281 + 2), "Step 7(3) real-x cutoff")
    step7_rhs = Fraction(9, 2) + Fraction(27, 8) + Fraction(4, 16) + Fraction(6, 64) + Fraction(2, 256)
    check(step7_rhs == Fraction(1053, 128) and step7_rhs < Fraction(32, 3), "Step 7(4) threshold")

    # 4. Verify pi(2k^3) - pi(k^3) >= 4k for k in {12, 13, 14, 15, 16}
    for k in (12, 13, 14, 15, 16):
        lo, hi = k ** 3, 2 * (k ** 3)
        cnt = sum(1 for p in primes if lo <= p <= hi)
        check(cnt >= 4 * k, f"cubic prime count failed k={k}: {cnt} < {4 * k}")
    print("[PASS] Step 7 real-x Chebyshev primorial (n<=6562), Bertrand (m<=3281), and cubic prime counts (k=12..16)")


# ---------- Verification Section 3: Steps 5, 6, 8 Multi-Grid & Quantile Collapse ----------

def find_witness_on_fiber(V, q, delta: Fraction, T: Fraction):
    """Find an explicit rational witness t = a/q + u with clearance(V, t) > delta."""
    Vq = [v for v in V if v % q == 0]
    good = exact_G_intervals(Vq, delta, T)
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    for lo, hi in good:
        # Try midpoint and dyadic subdivisions inside (lo, hi)
        for denom in (2, 4, 8, 16):
            for num in range(1, denom, 2):
                u = lo + (hi - lo) * Fraction(num, denom)
                for a in units:
                    t = Fraction(a, q) + u
                    if clearance(V, t) > delta:
                        return t
    return None


def verify_structural_collapse():
    # Part A: Multi-grid strict LRC (Step 6) across smooth composite q and linear/quadratic heights
    # Build subsets V of G_q(M) = union_{d | q} d[1, M] with M < (k+1)(k+1-q)/(3k+1-2q)
    valid_cases = [
        (12, 8, 28),   # M=8 < 29*17/(85-24) = 493/61, height=96 (~3.4k)
        (12, 9, 31),   # M=9 < 32*20/(94-24) = 640/70, height=108 (~3.5k)
        (24, 14, 56),  # M=14 <= 57/4, height=336 (6k), 8 dilated grids
        (30, 16, 64),  # M=16 <= 65/4, height=480 (7.5k), 8 dilated grids
        (36, 18, 74),  # M=18 <= 75/4, height=648 (~8.8k), 9 dilated grids
        (60, 24, 122), # M=24 <= 123/4, height=1440 (~11.8k), 12 dilated grids
    ]
    for q, M, k in valid_cases:
        check(2 <= q and 2 * q < k + 1, f"q range {q}, {k}")
        divs = [d for d in range(1, q + 1) if q % d == 0]
        pool = sorted({d * a for d in divs for a in range(1, M + 1)})
        check(len(pool) >= k, f"pool too small for q={q}, M={M}: {len(pool)} < {k}")
        # Take the k LARGEST elements of G_q(M) (hardest test: maximizes height and includes q-multiples!)
        V = pool[-k:]
        delta = Fraction(1, k + 1)
        dm = delta_q_M(V, q, Fraction(M))
        lb = Fraction(1) - Fraction(M * (3 * k + 1 - 2 * q), (k + 1) * (k + 1 - q))
        check(dm >= lb and lb > 0, f"Step 6 Delta_q bound failed q={q}, M={M}, k={k}: dm={dm}, lb={lb}")
        T = (Fraction(1, q) - delta) / M
        check(T < Fraction(1, q), "T < 1/q")
        t_wit = find_witness_on_fiber(V, q, delta, T)
        check(t_wit is not None and clearance(V, t_wit) > delta, f"witness failed q={q}, M={M}, k={k}")
        # On the smallest case, verify exact Lebesgue measure p_{k+1}(V) >= phi(q)*T*dm!
        if k == 28:
            exact_p = exact_p_delta(V, delta)
            check(exact_p >= Fraction(euler_phi(q)) * T * dm, f"exact p_29 bound failed: {exact_p}")
    # Verify Step 6 remark: wider bound allows k=90, q=45, M=23 with height 45*23 = 1035 > 90^2/8
    check(Fraction(23) < Fraction(91 * 46, 271 - 90) and 45 * 23 == 1035 and 8 * 1035 > 90 * 90,
          "Step 6 wider quadratic height remark")

    # Verify Step 9 remark: smooth 2-grid [1, 30] plus first 30 multiples of 2C strictly above 30
    k = 60
    delta = Fraction(1, k + 1)
    for C in (3, 4, 6, 10, 20):
        d = 2 * C
        V = list(range(1, 31))
        j = 1
        while len(V) < k:
            if d * j > 30:
                V.append(d * j)
            j += 1
        V.sort()
        minS = min(S_q_coarse(V, q, find_u_min([x for x in V if x % q == 0], delta), delta)
                   for q in range(2, 31))
        u2 = find_u_min([x for x in V if x % 2 == 0], delta)
        s2_sharp = S_q_sharp(V, 2, u2, delta)
        check(minS == Fraction(15, 14) and s2_sharp == 0, f"2-grid C={C}: minS={minS}, s2#={s2_sharp}")

    # Part B: Quantile-spread & sparse-divisibility collapse (Step 8)
    # Test a compressed cluster A subset [L, 2L] (size 3k/4) + cubic-height prime tail B (size k/4)
    # Step 8 guarantees a prime p in [P_0, P_1] achieves Delta_p(V; M_beta) > 0!
    primes = sieve_primes(500000)
    k = 64
    beta = Fraction(1, 4)
    eta = Fraction(1, 8)
    P0 = 5  # ceil(1 + 2*beta/eta) = 5
    L = 1000
    A = list(range(L, L + 48))  # 48 = 3k/4 speeds in [1000, 1047], ratio < 1.05
    # 16 cubic-height primes > k^3 = 262144
    B = [p for p in primes if p > k ** 3][:16]
    V = A + B
    M_beta = Fraction(max(A))
    # Compute P_1 = floor(eta*(k+1) / ((1+eta)*M_beta/v^(1)))
    p1_frac = (eta * (k + 1)) / ((Fraction(1) + eta) * M_beta / Fraction(min(V)))
    P1 = p1_frac.numerator // p1_frac.denominator
    check(P1 >= P0, f"expected P1>=P0, got P1={P1}")
    found_p = None
    for p in primes:
        if P0 <= p <= P1:
            if delta_q_M(V, p, M_beta) > 0:
                found_p = p
                break
    check(found_p is not None, "Step 8 compressed polynomial-height cluster not cleared!")
    delta = Fraction(1, k + 1)
    T = (Fraction(1, found_p) - delta) / M_beta
    t_wit = find_witness_on_fiber(V, found_p, delta, T)
    check(t_wit is not None and clearance(V, t_wit) > delta, "Step 8 witness check failed")

    # Pairwise-coprime compressed cluster at arbitrary height (Step 8(3)):
    # k_cop = 104: 78 consecutive primes >= 10000 + 26 primes > 262144 (pairwise coprime!)
    k_cop = 104
    A_cop = [p for p in primes if p >= 10000][:78]
    B_cop = [p for p in primes if p > 262144][:26]
    V_cop = A_cop + B_cop
    M_cop = Fraction(max(A_cop))
    p1_cop = (eta * (k_cop + 1)) / ((Fraction(1) + eta) * M_cop / Fraction(min(V_cop)))
    P1_cop = p1_cop.numerator // p1_cop.denominator
    check(P1_cop >= 2 * (P0 - 1), f"coprime P1={P1_cop} < 2*(P0-1)={2 * (P0 - 1)}")
    # Since |V_p| <= 1 <= eta*(k_cop+1), EVERY prime p in [P0, P1_cop] either has V_p empty or Delta_p > 0!
    for p in primes:
        if P0 <= p <= P1_cop:
            Vp = [v for v in V_cop if v % p == 0]
            check(not Vp or delta_q_M(V_cop, p, M_cop) > 0, f"coprime prime p={p} failed")
    print("[PASS] Steps 5, 6, 8 multi-grid collapse, smooth 2-grid separation, and quantile-spread collapse")


# ---------- Verification Section 4: Steps 9-10 Exact Barriers & Step 12 Scope Checks ----------

def verify_barriers():
    # 1. EX_W66D_SPLIT_BLOCK (Step 9): linear height Ck (C in {3,4,6,10,20}) and quadratic M=k^2
    for k in (6, 12, 20, 30):
        delta = Fraction(1, k + 1)
        half_lo = k // 2
        half_hi = k - half_lo
        Ms = [C * k - half_hi for C in (3, 4, 6, 10, 20)] + [k * k]
        for M in Ms:
            V = list(range(1, half_lo + 1)) + list(range(M + 1, M + half_hi + 1))
            check(len(V) == k and gcd(*V) == 1, "split-block basics")
            for q in range(2, half_lo + 1):
                Vq = [v for v in V if v % q == 0]
                u_lb = Fraction(1, (k + 1) * q)
                u0 = find_u_min(Vq, delta)
                check(u0 is not None and u0 >= u_lb, f"u_min split-block k={k}, q={q}")
                # Check at universal lower bound u_lb (certifies ALL u in G_delta(Vq) cap (0,infinity),
                # including any isolated weakly good points, by monotonicity of S_q and S_q^{sharp})
                for u_test in (u_lb, u0):
                    sc = S_q_coarse(V, q, u_test, delta)
                    ss = S_q_sharp(V, q, u_test, delta)
                    check(sc >= num_divisors(q) - 1 and sc >= 1, f"split-block S_q failed k={k}, M={M}, q={q}")
                    check(ss >= 1, f"split-block S_q_sharp failed k={k}, M={M}, q={q}")
                    if M == k * k:
                        check(ss >= num_divisors(q) - 1, f"quad split-block S_q# failed k={k}, q={q}")

    # 2. EX_W66D_TWO_TIER_PRIME (Step 10): cubic height <= 2k^3, L(V) >= 1/4, defeats S_q, S_q#, outer int, AND E[E_q|G cap [0,1]]
    primes = sieve_primes(2 * (24 ** 3))
    for k in (12, 16, 20, 24):
        delta = Fraction(1, k + 1)
        A = list(range(k // 4 + 1, k // 2 + 1))
        b_need = k - len(A)
        cand = [p for p in primes if k ** 3 <= p <= 2 * (k ** 3)][: 4 * k]
        check(len(cand) == 4 * k, f"prime pool k={k}")
        # Find an exact rational t0 in [1/k, 3/(2k)] where >= b_need primes satisfy ||p*t0|| >= 1/4
        t0 = None
        B = None
        for denom in (4 * k, 8 * k, 16 * k):
            for num in range(denom // k, (3 * denom) // (2 * k) + 1):
                t_try = Fraction(num, denom)
                if not (Fraction(1, k) <= t_try <= Fraction(3, 2 * k)):
                    continue
                ok_primes = [p for p in cand if dist_to_int(t_try * p) >= Fraction(1, 4)]
                if len(ok_primes) >= b_need:
                    t0 = t_try
                    B = ok_primes[:b_need]
                    break
            if B is not None:
                break
        check(B is not None, f"pigeonhole t0 not found for k={k}")
        V = A + B
        check(len(V) == k and gcd(*V) == 1 and max(V) <= 2 * (k ** 3), f"two-tier basics k={k}")
        check(clearance(V, t0) >= Fraction(1, 4), f"two-tier L(V)>=1/4 failed k={k}")

        lb_S = Fraction(3 * k - 2, 2 * k)
        lb_outer = Fraction((3 * k - 2) * (k - 1), 2 * k * (k + 1))
        lb_cond = Fraction(3 * k - 2, 2 * (k + 1)) * (Fraction(1) - Fraction(k + 1, 2 * k * k))
        check(lb_S > 1 and lb_outer > 1 and lb_cond > 1, f"analytic barrier lbs <= 1 at k={k}")

        u_lb_all = Fraction(2, k * (k + 1))
        for q in range(2, k // 2 + 1):
            Vq = [v for v in V if v % q == 0]
            check(bool(Vq) and set(Vq).issubset(set(A)), f"V_q structure k={k}, q={q}")
            u0 = find_u_min(Vq, delta)
            check(u0 is not None and u0 >= u_lb_all, f"u0 lb k={k}, q={q}")
            for u_test in (u_lb_all, u0):
                sc = S_q_coarse(V, q, u_test, delta)
                ss = S_q_sharp(V, q, u_test, delta)
                check(sc >= ss and ss >= lb_S, f"two-tier S_q failed k={k}, q={q}: sc={sc}, ss={ss}")

            # Verify outer-integral ratio > lb_outer at T = 2*u0 and T = (1/q - delta)/min(Vq)
            v1 = min(Vq)
            for T in (Fraction(2) * u0, (Fraction(1, q) - delta) / v1):
                good_T = exact_G_intervals(Vq, delta, T)
                meas_T = fsum(b - a for a, b in good_T)
                if meas_T == 0:
                    continue
                outer_int = fsum(integral_Iq_interval(v, q // gcd(v, q), delta, Fraction(0), T)
                                 for v in V if v % q != 0)
                check(outer_int / meas_T > lb_outer, f"outer int failed k={k}, q={q}, T={T}")

            # Verify full-circle conditional expectation E[E_q | G_delta(Vq) cap [0, 1]] > lb_cond
            good1 = exact_G_intervals(Vq, delta, Fraction(1))
            check(len(good1) <= (k * k) // 4, f"component count bound k={k}, q={q}")
            meas1 = fsum(b - a for a, b in good1)
            check(meas1 >= Fraction(k, 2 * (k + 1)), f"meas1 bound k={k}, q={q}")
            cond_int = fsum(integral_Iq_interval(v, q // gcd(v, q), delta, a, b)
                            for v in V if v % q != 0 for a, b in good1)
            check(cond_int / meas1 > lb_cond, f"cond int failed k={k}, q={q}: {cond_int / meas1} <= {lb_cond}")

    # 3. Step 12 exact scope checks (referee caveats):
    #    (i) V = [1, 11], q = 4, M = 3 has only 5 < 11/2 outsiders outside G_4(3) yet Delta_4(V; 3) <= 0 and L = 1/12
    V11 = list(range(1, 12))
    G4_3 = {d * a for d in (1, 2, 4) for a in (1, 2, 3)}
    check(len([v for v in V11 if v not in G4_3]) == 5 and delta_q_M(V11, 4, Fraction(3)) <= 0
          and exact_p_delta(V11, Fraction(1, 12)) == 0, "Step 12 V=[1..11] scope check")
    #    (ii) Short-window single-modulus conditional average is NOT blocked by Step 10:
    V12_sw = [4, 5, 6, 1733, 1747, 1759, 1783, 1831, 1867, 1877, 1879, 1889]
    check(clearance(V12_sw, Fraction(1, 12)) >= Fraction(1, 4), "Step 12 k=12 L>=1/4")
    T_sw = Fraction(1, 52) + Fraction(1, 181688)
    g_sw = exact_G_intervals([4, 6], Fraction(1, 13), T_sw)
    meas_sw = fsum(b - a for a, b in g_sw)
    int_sw = fsum(integral_Iq_interval(v, 2, Fraction(1, 13), a, b) for v in V12_sw if v % 2 != 0 for a, b in g_sw)
    check(meas_sw == Fraction(1, 181688) and int_sw == 0, "Step 12 k=12 short-window E_2=0 check")
    print("[PASS] Steps 9-10, 12 exact barriers EX_W66D_SPLIT_BLOCK, EX_W66D_TWO_TIER_PRIME, and Step 12 scope checks")


# ---------- Verification Section 5: Step 11 Exact Singer-Lift Separation ----------

def field_logs(p, degree):
    one = (1,) + (0,) * (degree - 1)
    for c in product(range(p), repeat=degree):
        if not c[0] or len({pow((-1) ** degree * c[0], i, p) for i in range(p - 1)}) != p - 1:
            continue
        v, logs = one, {}
        while v not in logs and any(v):
            logs[v] = len(logs)
            v = tuple((b - v[-1] * a) % p for a, b in zip(c, (0,) + v[:-1]))
        if v == one and len(logs) == p ** degree - 1:
            return logs
    raise ValueError("no generator")


def singer_base(order):
    p = next(i for i in range(2, order + 1) if order % i == 0)
    power, exp = p, 1
    while power < order:
        power *= p
        exp += 1
    check(power == order, f"non-prime-power {order}")
    n = 3 * exp
    logs = field_logs(p, n)
    theta = list(logs)[1]
    base = [(0,) * n] + list(logs)[:: len(logs) // (order - 1)]
    line = [logs[tuple((a + b) % p for a, b in zip(theta, x))] for x in base]
    return order * order + order + 1, [0] + line


def w52c_level(V):
    """Exact reproduction of Wave 52C level(v) classification (0=empty, 1=strict nudge, 2=weak, 3=fail)."""
    k = len(V)
    n = k + 1
    occupied = {}
    for q in range(k - 1, 1, -1):
        h = min((x for x in V if x % q == 0), default=0)
        if not h:
            return 0
        occupied[q] = h
    best = 3
    for q, h in occupied.items():
        d = n * h
        hi = d - h
        for a in range(1, q):
            if gcd(a, q) != 1:
                continue
            b = a * (d // q) + 1
            ok = True
            upper = False
            for x in V:
                r = (x * b) % d
                if r < h or r > hi:
                    ok = False
                    break
                if r == hi:
                    upper = True
            if ok:
                if not upper:
                    return 1
                best = 2
    return best


def verify_singer_separation():
    # 1. Exact check on EX_W52C_SINGER = [5, 8, 9, 23, 28, 30]
    V = [5, 8, 9, 23, 28, 30]
    delta = Fraction(1, 7)
    u2 = find_u_min([v for v in V if v % 2 == 0], delta)
    u3 = find_u_min([v for v in V if v % 3 == 0], delta)
    check(u2 == Fraction(1, 56) and u3 == Fraction(1, 63), f"EX_W52C_SINGER u_min: {u2}, {u3}")
    check(S_q_coarse(V, 2, u2, delta) == 2 and S_q_coarse(V, 3, u3, delta) == 1, "Singer S_q")
    check(S_q_sharp(V, 2, u2, delta) == 1 and S_q_sharp(V, 3, u3, delta) == 1, "Singer S_q#")
    check(E_q_exact(V, 2, u2, delta, strict=False) == 1 and E_q_exact(V, 3, u3, delta, strict=False) == 1,
          "Singer E_q(u_min)")

    # Exact conditional expectations on EX_W52C_SINGER
    T3 = (Fraction(1, 3) - delta) / 9
    check(T3 == Fraction(4, 189) and T3 < Fraction(1, 3), "T3 value")
    g3 = exact_G_intervals([9, 30], delta, T3)
    m3 = fsum(b - a for a, b in g3)
    int3 = fsum(integral_Iq_interval(v, 3, delta, a, b) for v in V if v % 3 != 0 for a, b in g3)
    check(int3 / m3 == Fraction(1025, 1288) and int3 < m3, f"Singer q=3 cond: {int3 / m3}")
    g2 = exact_G_intervals([8, 28, 30], delta, Fraction(1))
    m2 = fsum(b - a for a, b in g2)
    int2 = fsum(integral_Iq_interval(v, 2, delta, a, b) for v in V if v % 2 != 0 for a, b in g2)
    check(int2 / m2 == Fraction(10796, 12397) and int2 < m2, f"Singer q=2 cond: {int2 / m2}")
    check(clearance(V, Fraction(2, 35)) == Fraction(2, 7), "Singer optimal witness")

    # 2. Full orbit sweep of Wave 52C level>=2 Singer lifts for r in {3, 4, 5}
    expected = {3: (10, 7), 4: (2, 1), 5: (2, 2)}
    for order in (3, 4, 5):
        m, w = singer_base(order)
        reps = set()
        for a in range(1, m):
            if gcd(a, m) == 1:
                dil = [(a * x) % m for x in w]
                key = min(tuple(sorted((x - y) % m for x in dil)) for y in dil)
                reps.add(key)
        lv2_cnt = 0
        cleared_cnt = 0
        for s in sorted(reps):
            for j in range(m):
                lift = sorted(((x + j) % m) + 1 for x in s)
                if w52c_level(lift) < 2:
                    continue
                lv2_cnt += 1
                k = len(lift)
                d_k = Fraction(1, k + 1)
                best_ratio = Fraction(10)
                for q in range(2, k // 2 + 1):
                    Vq = [x for x in lift if x % q == 0]
                    if not Vq:
                        best_ratio = Fraction(0)
                        break
                    for T in (Fraction(1), min(Fraction(1), (Fraction(1, q) - d_k) / min(Vq))):
                        if T <= 0:
                            continue
                        g = exact_G_intervals(Vq, d_k, T)
                        meas = fsum(b - a for a, b in g)
                        if meas == 0:
                            continue
                        tot = fsum(integral_Iq_interval(x, q // gcd(x, q), d_k, a, b)
                                   for x in lift if x % q != 0 for a, b in g)
                        ratio = tot / meas
                        if ratio < best_ratio:
                            best_ratio = ratio
                if best_ratio < 1:
                    cleared_cnt += 1
        check((lv2_cnt, cleared_cnt) == expected[order],
              f"Singer r={order}: got {(lv2_cnt, cleared_cnt)}, expected {expected[order]}")
    print("[PASS] Step 11 exact Singer-lift separation (EX_W52C_SINGER + all 14 r=3,4,5 level>=2 lifts)")


if __name__ == "__main__":
    verify_unit_coset_and_kernel()
    verify_chebyshev_and_bertrand()
    verify_structural_collapse()
    verify_barriers()
    verify_singer_separation()
    print("ALL WAVE 66D EXACT CHECKS PASSED")
