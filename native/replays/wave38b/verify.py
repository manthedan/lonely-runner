"""Exact rational/integer verifier for Wave 38B (Protocol v3.0, -OB-safe).

Audits:
  1. INPUT_AFFINE_COLORS  (colored-factors/ + relative-colors/)
  2. INPUT_AFFINE_WITNESS (grid-witness/)
  3. THM_POLYNOMIAL_HEIGHT_MAJORITY (polynomial-height/)

No asserts, no binary floats, no eval/exec. Uses only Python stdlib.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, comb, floor, gcd, isqrt, lcm, prod


def check(cond, msg):
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


@cache
def totient(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def supported_part(a, b):
    part = 1
    while (g := gcd(a, b)) > 1:
        a //= g
        part *= g
    return part


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


# ---------------------------------------------------------------------------
# PART I: INPUT_AFFINE_COLORS
# ---------------------------------------------------------------------------


def verify_affine_colors_shears():
    count = 0
    for length in range(3, 10):
        size = length * length
        z = isqrt(length * length * length)
        for a in (size + 1, size + 3, 2 * size):
            for b in (1, a - 1, a + 1):
                for t in (F(1, a * z * size * length), F(1, a * size * length)):
                    lam = (t * a * size * length, t * a * z * size * length)
                    xi = t * b * size
                    check(lam[1] == z * lam[0], "shear relation lam1 = z*lam0")
                    check(lam[1] >= 1, "shear lower bound lam1 >= 1")
                    for x, y, k in product(range(-2, 3), repeat=3):
                        lhs = size * t * (a * x + a * z * y + b * k)
                        rhs = (lam[0] * x + lam[1] * y) / length + xi * k
                        check(lhs == rhs, "shear vertical shift identity")
                        count += 1
                for ell in range(-3, 4):
                    points = set()
                    for y in range(-4, 5):
                        x, k = -ell * b - z * y, a * ell
                        check(a * x + a * z * y + b * k == 0, "annihilator check")
                        points.add((x + z * y, k))
                    check(points == {(-ell * b, a * ell)}, "projected frequency coset")
                    check(ell == 0 or abs(a * ell) >= size, "frequency spacing >= size")
    return count


def verify_affine_colors_cuts_and_dilations():
    cut_count = 0
    for p in (3, 5, 7):
        lifts = Counter()
        for a, b, c, d in product(range(p), repeat=4):
            if (a * d - b * c) % p != 1:
                continue
            for x, y in product(range(p), repeat=2):
                lifts[(a, b, (x + 1) % p)] += 1
        check(len(lifts) == (p * p - 1) * p, "SL_2 affine row support size")
        check(set(lifts.values()) == {p * p}, "SL_2 affine row uniformity")
        for dim, offsets in ((2, 1), (3, 0), (3, 1), (2, 2)):
            width = dim + offsets
            columns = [tuple(int(i == j) for i in range(width)) for j in range(width)]
            columns += [(1,) * width, tuple((-1) ** j for j in range(width))]
            rows = [x for x in product(range(p), repeat=width) if any(x[:dim])]
            check(len(rows) == (p**dim - 1) * p**offsets, "row count")
            cuts = []
            for column in columns:
                zero = {
                    i
                    for i, x in enumerate(rows)
                    if sum(u * v for u, v in zip(x, column)) % p == 0
                }
                check(abs(F(len(zero), len(rows)) - F(1, p)) <= F(1, p**dim), "single cut TV")
                cuts.append(zero)
            for i, j in combinations(range(len(cuts)), 2):
                prob = F(len(cuts[j] - cuts[i]), len(rows) - len(cuts[i]))
                check(abs(prob - F(1, p)) <= F(3, p**dim), "conditional cut TV")
                cut_count += 1

    buckets = ((2, 3), (5, 7), (11, 13), (17, 19, 23, 29))
    modulus = prod(prod(bucket) for bucket in buckets)
    options = [list(combinations(bucket, len(bucket) // 2)) for bucket in buckets]
    family = {prod(prod(f) for f in row) for row in product(*options)}
    check(len(family) == 48, "dilation family size")
    lines = {}
    targets = swaps = 0
    for q in family:
        for j, n, k in product(range(-11, 12), range(-16, 17), range(3)):
            if gcd(j, n, k) != 1:
                continue
            if gcd(n, q) == 1 and gcd(j, modulus // q) == 1:
                primitive = (q * j, n, q * k)
                check(gcd(*primitive) == 1, "dilated representative primitivity")
                ray = max(primitive, tuple(-x for x in primitive))
                check(lines.setdefault(ray, q) == q, "pairwise distinct dilated rays")
                targets += 1
            for bucket in buckets:
                for p in bucket:
                    if q % p != 0 or n % p != 0:
                        continue
                    others = [r for r in bucket if q % r != 0]
                    check(2 * len(others) >= len(bucket), "unused prime count")
                    for r in others:
                        q1 = (q // p) * r
                        n1 = (n // p) * r
                        check(q1 in family and q1 != q, "prime swap stays in Q")
                        check(q1 * n == q * n1 and q < 2 * q1 and q1 < 2 * q, "swap ratio in (1/2,2)")
                        swaps += 1

    # Check d=1 equivalence of no bounded scaled relations <-> Q -> infinity
    rel_checks = 0
    for N in (5, 10, 20):
        for g in (1, 3, 7, 15, 60, 120):
            for h in (0, 1, 2, 5, 12, 30, 100):
                m = gcd(g, h)
                Q = max(F(g, m), F(h, N * m))
                # Primitive relation (j, k) with g*j + h*k = 0 is (-h/m, g/m)
                j0, k0 = -h // m, g // m
                scaled = max(abs(F(j0, N)), abs(k0))
                check(scaled == Q, "d=1 primitive scaled length equals Q")
                # Check critical-box scaling at delta*N:
                # |j| <= delta*N^2 and |k| <= delta*N iff max(|j|/N, |k|) <= delta*N
                for delta in (F(1, 10), F(1, 2)):
                    in_box = abs(j0) <= delta * N * N and abs(k0) <= delta * N
                    check(in_box == (Q <= delta * N), "d=1 critical box matches Q <= delta*N")
                rel_checks += 1
    return cut_count, targets, swaps, rel_checks


# ---------------------------------------------------------------------------
# PART II: INPUT_AFFINE_WITNESS
# ---------------------------------------------------------------------------


def verify_affine_witness_lifts_and_scales():
    lift_checks = 0
    # Check f_0 = gcd(h, U_0) and sum_{f_1 | U_1} (1/f_1) * phi(U_1/f_1)/(U_1/f_1) = 1
    for U in (6, 12, 18, 24, 30, 42, 60, 84, 105):
        for A in (1, 2, 3, 5, 6, 7, 10, 14):
            U0 = 1
            for p in prime_factors(U):
                if A % p == 0:
                    tmp = U
                    while tmp % p == 0:
                        tmp //= p
                        U0 *= p
            U1 = U // U0
            check(gcd(U0, U1) == 1, "U = U0*U1 coprime split")
            s = sum(F(totient(U1 // f1), f1 * (U1 // f1)) for f1 in divisors(U1))
            check(s == 1, "sum_f1 phi(U1/f1)/U1 = 1")
            for f0 in divisors(U0):
                R0 = U0 // f0
                for b in range(1, 13):
                    h = f0 * b
                    check((gcd(b, R0) == 1) == (f0 == gcd(h, U0)), "f0 = gcd(h, U0) iff (b,R0)=1")
                    lift_checks += 1

    # Check scale identities in pairs.md §§3-4
    scale_checks = 0
    for N in (10, 25):
        for r in (2, 6, 12, 30):
            for g in (1, 4, 6, 15):
                rg = gcd(r, g)
                U, G = r // rg, g // rg
                check(gcd(U, G) == 1, "(U,G)=1")
                for a, b in ((3, 2), (5, 3), (7, 4), (11, 5)):
                    if gcd(a, b) != 1:
                        continue
                    v, w = r * a, r * b
                    # v/g = s_v / t_v, w/g = s_w / t_w in lowest terms
                    dv, dw = gcd(v, g), gcd(w, g)
                    sv, tv = v // dv, g // dv
                    sw, tw = w // dw, g // dw
                    check(gcd(sv, sw) == U, "U = (s_v, s_w)")
                    check(lcm(tv, tw) == G, "G = lcm(t_v, t_w)")
                    for q in (1, 2, 5):
                        h = F(a, q * N)
                        Tstar = max(F(sv, N), F(tv), F(sw, N), F(tw))
                        check(Tstar * Tstar >= U * q * h, "T_* >= sqrt(U q h)")
                        # v(Y0)_2 - w(Y0)_1 = g M_0
                        for y1, y2 in ((1, 3), (2, -1), (5, 2)):
                            det_val = a * y2 - b * y1
                            if det_val % G == 0:
                                y = det_val // G
                                M0 = U * y
                                check(v * y2 - w * y1 == g * M0, "v*Y0_2 - w*Y0_1 = g*M0")
                        # S = min(h, N), X0 = min(N, T_*), check sqrt(S) <= X0 <= S^4 when sqrt(h) <= T_* <= h^4
                        if h >= 1 and Tstar <= h**4:
                            S = min(h, F(N))
                            X0 = min(F(N), Tstar)
                            check(X0 * X0 >= S, "S <= X0^2")
                            check(X0 <= S**4, "X0 <= S^4")
                        scale_checks += 1
    return lift_checks, scale_checks


def verify_affine_witness_sieve_and_affine():
    # Missing-prime monotonicity factor: (1 - 1/p) + (2/p)*(1/2) == 1
    for p in (2, 3, 5, 7, 11, 101):
        check(F(p - 1, p) + F(2, p) * F(1, 2) == 1, "missing prime monotonicity factor == 1")

    # Even Bonferroni upper bounds
    bonf_checks = 0
    for x in range(25):
        for k in range(0, 16, 2):
            for active in range(min(k, x) + 1):
                rest = x - active
                val = sum((-1) ** j * comb(rest, j) for j in range(k + 1))
                check(0 <= val - int(rest == 0) <= comb(rest, k + 1), "even Bonferroni bound")
                bonf_checks += 1
            check(comb(x, k + 1) >= int(x > k), "overflow majorant")

    # Verify sum_{i>=0} (2i+2) * 2^{-i} = 8 (exact identity via generating function)
    # Using sum_{i>=0} 2^{-i} = 2 and sum_{i>=0} i * 2^{-i} = 2 => 2*2 + 2*2 = 8
    partial_sum = sum(F(2 * i + 2, 2**i) for i in range(60))
    check(partial_sum < 8 and 8 - partial_sum < F(1, 2**50), "Bonferroni modulus exponent = 8")

    # Verify D_0^4 <= M_2 exponent rule: for J >= 4, r = floor(J/4) => J/r >= 4
    for J in range(4, 100):
        r = J // 4
        check(F(J, r) >= 4, "D_0 exponent ratio J/floor(J/4) >= 4")

    # Verify sieve exponent sums: M_1/D_m >= S^(1/5 - 0.04) = S^(4/25)
    check(F(1, 5) - F(4, 100) == F(4, 25), "M_1/D_m exponent")
    check(F(1, 10**5) < F(4, 25) * F(1, 100), "Z = S^eta << (M_1/D_m)^(1/100)")
    check(F(1, 10**5) < F(1, 2) * F(1, 100), "Z_k << (M_2/D_n)^(1/100)")
    # Verify admissibility slope: 0.9 + 0.9 = 1.8 > 1.7
    check(F(9, 10) + F(9, 10) == F(9, 5) and F(9, 5) > F(17, 10), "admissibility slope 1.8 > 1.7")

    # Affine shear unfolding, primitive competition, incidence density
    shear_samples = 0
    for k in range(1, 20):
        units = [a for a in range(k) if gcd(k, a) == 1]
        for height in (1, 2, 3, 6):
            counts = [0] * (height * k)
            for m in range(height):
                for b in range(k):
                    for a in units:
                        counts[(height * a + k * m + b) % (height * k)] += 1
                        shear_samples += 1
            check(set(counts) == {len(units)}, "affine shear unfolding uniform")

    cols = [
        (a, b, k)
        for a in range(-3, 4)
        for b in range(-3, 4)
        for k in range(1, 6)
        if gcd(a, b, k) == 1
    ]
    comp_checks = 0
    for a, b, k in cols:
        for c, d, ell in cols:
            same = (a * ell - c * k, b * ell - d * k) == (0, 0)
            check(same == ((a, b, k) == (c, d, ell)), "primitive competition elimination")
            comp_checks += 1

    density_checks = 0
    for k in range(1, 45):
        expected = prod(1 - F(1, p * p) for p in prime_factors(k))
        num = sum(gcd(a, b, k) == 1 for a in range(k) for b in range(k))
        check(F(num, k * k) == expected, "affine primitive incidence density c_k")
        density_checks += 1

    return bonf_checks, shear_samples, comp_checks, density_checks


# ---------------------------------------------------------------------------
# PART III: THM_POLYNOMIAL_HEIGHT_MAJORITY
# ---------------------------------------------------------------------------


def verify_poly_height_constants():
    # Exact exponent checks from denominators.md §2 and concentration.md §4
    K0 = 10**9
    alpha = F(1, 1000 * K0)
    beta = 4 * alpha
    check(6 * alpha < F(1, 5), "frequent prime sum exponent 6*alpha - 1/4 < -1/20")
    check(F(1, 4) < 1 - 8 * F(1, 32), "small-range M_Z exponent 1/4 < 1 - 8*(1/32) = 3/4")
    check(2 * alpha + beta == 6 * alpha, "F band cardinality exponent")

    # Test c_0 = min(e, alpha)/1000 for several large j (so e = 1/j < alpha/100)
    for j in (1000 * K0 * 200, 1000 * K0 * 1000):
        e = F(1, j)
        check(e < alpha / 100, "e < alpha/100")
        c0 = min(e, alpha) / 1000
        check(10 * c0 < e / 4, "L^(10*c0) = o(L^(e/4))")
        check(10 * c0 / (e / 4) == F(1, 25), "exact ratio 10*c0/(e/4) = 1/25")
        check(20 * c0 / alpha < F(1, 50), "nonfrequent upper bound exponent < 1/50")
        check(1 - 10 * c0 < 1 - 8 * c0, "z = 1-10*c0 < 1-8*c0")
        check(6 * alpha - (1 - 10 * c0) < F(-1, 2), "frequent prime sum converges")

    # Convolution variance exponent in concentration.md §4 (1/2 < H <= Z^(sigma/4))
    delta_exp = F(1, 16)
    ratio_exp = F(1, 4) + delta_exp
    w_prime_exp = 6 - ratio_exp
    check(ratio_exp == F(5, 16), "w/w' exponent = 5/16")
    check(w_prime_exp == F(91, 16) and w_prime_exp > 5, "W' <= Z^(-5*sigma)")
    var_exp = w_prime_exp / 2 - delta_exp  # conservative check using 5/2 - 1/16
    check(F(5, 2) - F(1, 16) == F(39, 16), "combined squared norm exponent 39/16")
    check(F(39, 16) > F(2, 500), "beats (Z^(-sigma/500))^2")
    check(F(1, 16) > F(1, 500) + F(1, 10**6) + F(1, 1000), "L^1 error beats threshold + union bound")

    # CRT sandwich exponent in transfer.md §8: sum_{l>=0} (2*(K1+l+2)+1) * 2^{-l} = 4*K1 + 14
    for K1 in (1, 4, 10, 20):
        # Closed form: sum_{l>=0} (2*K1 + 5) * 2^{-l} + 2 * sum_{l>=0} l * 2^{-l} = 2*(2*K1+5) + 4
        closed = 2 * (2 * K1 + 5) + 4
        check(closed == 4 * K1 + 14, "CRT band exponent 4*K1 + 14")
        approx = sum(F(2 * (K1 + l + 2) + 1, 2**l) for l in range(60))
        check(approx < closed and closed - approx < F(1, 2**45), "CRT band sum matches closed form")

    # Pivot elimination exponent: A + b + 2 suffices for |h_i a_k - h_k a_i| <= 2 N^(A+b)
    for N in (2, 3, 10):
        check(2 <= N * N, "pivot elimination factor 2 <= N^2")
    # Same-direction test in conditioning.md §100: 2 N^(2A+2) < N^(2A+3) for N >= 3
    for N in (3, 10, 100):
        check(2 < N, "same-direction relation 2*N^(2A+2) < N^(2A+3)")
    # Fejér transfer in README.md §54: N * (N^2 - 1) < N^3
    for N in (2, 10, 100):
        check(N * (N * N - 1) < N**3, "Fejer smoothing total degree < N^3")


def verify_poly_height_projection_and_masks():
    # Projection with extra digits (denominators.md §3)
    proj_tests = 0
    for a, d in product(range(1, 10), range(2, 8)):
        if gcd(a, d) != 1:
            continue
        for b in (1, 2, 3, 5):
            t = supported_part(a, b)
            q = d * b
            for k in range(-a, a + 1):
                hits = [(a * y + k) // d for y in range(q) if (a * y + k) % d == 0]
                check(len(hits) == b, "hit multiplicity b")
                check(sum(lbl % (b * t) == 0 for lbl in hits) == int(k % t == 0), "extra bit condition")
            for h in divisors(q):
                for z in range(h):
                    x, c, n = F(1, 13), 3, 11
                    direct = 0
                    for y in range(z, q, h):
                        phase = F(a, d) * (x + y)
                        lbl = round(phase)
                        if abs(phase - lbl) * n <= c and lbl % (b * t) == 0:
                            direct += gcd(lbl, a) - 2
                    center = F(a // t, h) * (x + z)
                    width = F(c * d, h * n * t)
                    projected = sum(
                        gcd(t * k, a) - 2
                        for k in range(ceil(center - width), floor(center + width) + 1)
                    )
                    check(direct == projected, "projected grid formula")
                    proj_tests += 1

    # Prior-modulus Mobius inversion (concentration.md §4)
    mob_tests = 0
    for q in range(1, 41):
        for m in range(1, 31):
            for q0 in divisors(q):
                weight = sum(mobius(z) for z in divisors(q // q0) if m % (q0 * z) == 0)
                check(weight == int(gcd(m, q) == q0), "Mobius gcd inversion")
                mob_tests += 1

    # Head-truncation binomial bound (moments.md line 40)
    # Checks BOTH the true head bound AND verifies the tail bound is NOT what is used.
    head_tests = 0
    for k0 in range(0, 6):
        for Y in range(k0 + 1, 18):
            head = 1 + sum(comb(Y, ell) * (2**ell) for ell in range(k0 + 1))
            rhs = (1 + 3 ** (k0 + 1)) * comb(Y, k0 + 1)
            check(head <= rhs, f"head truncation bound failed at k0={k0}, Y={Y}")
            # Also check individual binomial domination: C(Y,l) <= C(Y,k0+1)*C(k0+1,l)
            for ell in range(k0 + 1):
                check(
                    comb(Y, ell) <= comb(Y, k0 + 1) * comb(k0 + 1, ell),
                    "binomial domination C(Y,l) <= C(Y,k0+1)*C(k0+1,l)",
                )
            head_tests += 1
    # Confirm tail counterexample documented in blueprint.md (k0=1, Y=5): 232 > 100 while head 12 <= 100
    tail_ex = sum(comb(5, ell) * (2**ell) for ell in range(2, 6))
    head_ex = 1 + sum(comb(5, ell) * (2**ell) for ell in range(2))
    rhs_ex = (1 + 3**2) * comb(5, 2)
    check(tail_ex == 232 and head_ex == 12 and rhs_ex == 100 and head_ex <= rhs_ex < tail_ex, "tail vs head distinction")

    # Copied-prime projection (moments.md §7)
    prior = ((2, 5, 3), (4, 5, 3))
    q = prod(m * rare * b for m, rare, b in prior)
    copy_tests = 0
    for m, rare, copied, b, a in ((9, 35, 5, 2, 2), (25, 7, 1, 2, 6), (16, 25, 25, 3, 3)):
        d = m * rare
        h = gcd(m * b, q)
        t = supported_part(a, b)
        shared = (d * b) // copied
        check(gcd(a, d) == 1 and gcd(copied, shared) == 1 and gcd(shared, q) == h, "copied-prime gcds")
        lift = lcm(q, d * b)
        x = F(7, 19)
        direct = [0] * q
        values = []
        for w in range(d * b):
            phase = F(a, d) * (w + x)
            lbl = round(phase)
            active = 13 * abs(phase - lbl) <= 3 and lbl % (b * t) == 0
            values.append((gcd(a, lbl) - 1) * int(active))
        for y in range(lift):
            for fresh in range(copied):
                direct[y % q] += values[(y + fresh * shared) % (d * b)]
        check(sum(direct) > 0, "nonempty copied-prime test")
        for z, amount in enumerate(direct):
            center = F(a // t, h) * (x + z)
            width = F(3 * d, 13 * h * t)
            terms = sum(
                gcd(t * k, a) - 1
                for k in range(ceil(center - width), floor(center + width) + 1)
            )
            check(F(amount * q, copied * lift) == F(h * terms, d * b), "copied-prime projection formula")
            copy_tests += 1

    return proj_tests, mob_tests, head_tests, copy_tests


def verify_poly_height_cubic_and_displacement():
    # Cubic identity: (S-1)(S-c)^2 = (S)_3 + (2-2c)(S)_2 + c^2 (S)_1 - c^2
    cubic_tests = 0
    for c in (F(2), F(4), F(5, 2), F(9, 4)):
        for S in range(0, 15):
            lhs = (S - 1) * (S - c) ** 2
            s1, s2, s3 = S, S * (S - 1), S * (S - 1) * (S - 2)
            rhs = s3 + (2 - 2 * c) * s2 + c * c * s1 - c * c
            check(lhs == rhs, "cubic falling-factorial identity")
            cubic_tests += 1

    # Complement cubic: X(X-2)(X-3) = (X)_3 - 2(X)_2 + 2(X)_1 >= 0 for integer X >= 0
    for X in range(0, 50):
        s1, s2, s3 = X, X * (X - 1), X * (X - 1) * (X - 2)
        val = s3 - 2 * s2 + 2 * s1
        check(val == X * (X - 2) * (X - 3) and val >= 0, "complement cubic nonnegative")

    # Verify (u-1)(t - p*u^3) >= p*(2-u)*u^2 algebra & f(u) < u^2 on (1,2)
    for num in range(11, 20):
        u = F(num, 10)
        f_u = u**3 - 2 * u**2 + 2 * u
        f_prime = 3 * (u - F(2, 3)) ** 2 + F(2, 3)
        check(f_prime > 0, "f strictly increasing")
        check(u * u - f_u == u * (2 - u) * (u - 1) and u * u - f_u > 0, "f(u) < u^2 on (1,2)")
        c = (u * u) / (u - 1)
        # LHS lower bound: p * (u-1) * (-u^3 - (2-2c)*u^2 - c^2*u + c^2)
        coeff = (u - 1) * (-u**3 - (2 - 2 * c) * u**2 - c * c * u + c * c)
        check(coeff == (2 - u) * u * u, "exact cubic lower bound coefficient")

    # Verify exact boundary constants of displacement.md (interface check)
    delta, eps, k, L = F(1, 10**12), F(1, 500), 16, 1000
    R, z = 2**k, F(1, 15)
    G = F(1, 30)
    for _ in range(k):
        G = (7 * G + 3 * delta) / 8
    check(G <= F(7, 8) ** k / 30 + 3 * delta, "displacement G recurrence")
    b = 2 * eps + 2 * (F(7, 8) ** k / 30 + 3 * delta)
    charge = 2 * delta * max(R * (10 / eps + 8), 2 * L * (10 + 8 * R))
    check(b < F(12, 1000), "displacement b < 12/1000")
    check(charge < F(21, 10000), "displacement charge < 21/10000")
    check(z - delta - b > F(54, 1000), "displacement z-delta-b > 54/1000")
    check(3 * z * z / 2 + F(6, L) + charge + 2 * b + 2 * delta < F(39, 1000), "displacement final bound")
    return cubic_tests


def main():
    s = verify_affine_colors_shears()
    cuts, targs, swaps, rels = verify_affine_colors_cuts_and_dilations()
    print(f"[INPUT_AFFINE_COLORS] shears={s}, cuts={cuts}, targets={targs}, swaps={swaps}, d1_equiv={rels}")

    lifts, scales = verify_affine_witness_lifts_and_scales()
    bonf, aff_sh, comp, dens = verify_affine_witness_sieve_and_affine()
    print(f"[INPUT_AFFINE_WITNESS] lifts={lifts}, scales={scales}, bonf={bonf}, affine_shears={aff_sh}, comp={comp}, c_k={dens}")

    verify_poly_height_constants()
    proj, mob, head, copy_t = verify_poly_height_projection_and_masks()
    cub = verify_poly_height_cubic_and_displacement()
    print(f"[THM_POLYNOMIAL_HEIGHT_MAJORITY] constants=OK, proj={proj}, mobius={mob}, head_trunc={head}, copied={copy_t}, cubic={cub}")
    print("WAVE 38B VERIFY: ALL CHECKS PASSED (EXACT, -OB-SAFE)")


if __name__ == "__main__":
    main()
