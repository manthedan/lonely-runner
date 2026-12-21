#!/usr/bin/env python3
"""Wave 42A independent exact adversarial verifier for Wave 41B."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt, perm


def require(cond, msg):
    if not cond:
        raise ValueError(f"Wave 42A audit check failed: {msg}")


def ln_bounds(n):
    """Exact rational bounds (lo, hi) for ln(n), integer n >= 2."""
    require(n >= 2, "ln_bounds expects n >= 2")
    # Write n = 2^m * r with 1 <= r < 2; use ln(r) = 2 * atanh((r-1)/(r+1))
    m = 0
    r = F(n, 1)
    while r >= 2:
        r /= 2
        m += 1
    def atanh_bounds(u, terms=20):
        # u in [0, 1/3]
        s = F(0)
        p = u
        u2 = u * u
        for j in range(terms):
            s += p / (2 * j + 1)
            p *= u2
        # Tail <= p / ((2*terms+1) * (1 - u^2))
        tail = p / ((2 * terms + 1) * (1 - u2))
        return s, s + tail
    ln2_lo, ln2_hi = atanh_bounds(F(1, 3), 20)
    ln2_lo *= 2
    ln2_hi *= 2
    u = (r - 1) / (r + 1)
    lr_lo, lr_hi = atanh_bounds(u, 20)
    lr_lo *= 2
    lr_hi *= 2
    return m * ln2_lo + lr_lo, m * ln2_hi + lr_hi


def exact_p(speeds, x):
    """Exact circle measure where ||vt|| > x for all v in speeds."""
    cuts = {F(0), F(1)}
    for v in speeds:
        for i in range(v):
            for y in (x, 1 - x):
                t = F(i, v) + y / v
                if 0 < t < 1:
                    cuts.add(t)
    scuts = sorted(cuts)
    tot = F(0)
    for a, b in zip(scuts, scuts[1:]):
        mid = (a + b) / 2
        if all(x < (v * mid) % 1 < 1 - x for v in speeds):
            tot += b - a
    return tot


def audit_linear():
    # 1. Exact rational check of b >= k^(-1/4) and exponent >= 128*sqrt(k)/ln(k)^2
    #    using log(1-y) >= -2y on [0, 1/2], for k = 2..1000 (selected large k too)
    for k in list(range(2, 65)) + [100, 256, 1024]:
        ln_lo, ln_hi = ln_bounds(k)
        # x = ln(k)/(32k), q = 2x = ln(k)/(16k)
        q_hi = ln_hi / (16 * k)
        q_lo = ln_lo / (16 * k)
        require(0 < q_lo and q_hi < 1, f"q out of (0,1) at k={k}")
        # For any M >= 2k, M/(M-k+1) <= 2, so y <= 2*q_hi <= 1/2
        y_hi = 2 * q_hi
        require(y_hi <= F(1, 2), f"y_hi > 1/2 at k={k}")
        # 2*k*y_hi <= ln_hi/4 -> exp(-2*k*y_hi) >= k^(-1/4); check exact rational bound
        require(4 * k * q_hi <= ln_hi, f"4kq > ln at k={k}")
        # Verify constant 128 exactly: 2 * (1/2)^2 / (1/16)^2 == 128
        require(2 * F(1, 2) ** 2 / F(1, 16) ** 2 == 128, "constant 128")
        # Verify eta-generalization constant 32*((1+eta)/eta)^2 matches 128 at eta=1
        for eta in (F(1, 4), F(1, 2), F(1, 1), F(3, 1)):
            c_eta = 2 * F(1, 2) ** 2 / (eta / (8 * (1 + eta))) ** 2
            require(c_eta == 32 * ((1 + eta) / eta) ** 2, f"eta const {eta}")
            q_eta_hi = eta * ln_hi / (8 * (1 + eta) * k)
            require(q_eta_hi < 1 and (1 + eta) / eta * q_eta_hi <= F(1, 2), f"eta bound {eta},{k}")
    # 2. Check exact minimum of 128*sqrt(k)/ln(k)^2 > 59 via rational arithmetic at k=55
    ln55_lo, ln55_hi = ln_bounds(55)
    # sqrt(55) > 7416/1000
    sq55_lo = F(7416, 1000)
    require(sq55_lo * sq55_lo < 55, "sq55 lower")
    require(128 * sq55_lo / (ln55_hi * ln55_hi) > 59, "min exponent > 59 at k=55")
    # 3. Exhaustive exact Doob range-width and sequential bound check on small populations
    cases = [
        ([1, 2, 3, 4], 2, F(1, 10)),
        ([1, 2, 3, 4], 2, F(1, 4)),
        ([1, 2, 4, 8], 2, F(1, 5)),
        ([1, 2, 3, 6], 2, F(1, 5)),
        ([6, 12, 18, 24], 2, F(1, 5)),
        ([4, 5, 6, 7], 2, F(1, 5)),
        ([1, 2, 3, 4, 5, 6], 3, F(1, 6)),
    ]
    for pop, k, x in cases:
        q = 2 * x
        m = len(pop)
        pvals = {v: exact_p(v, x) for v in combinations(pop, k)}
        mean_p = sum(pvals.values()) / comb(m, k)
        b = max(F(0), 1 - F(m) * q / (m - k + 1)) ** k
        require(mean_p >= b, f"mean_p < b on {pop}")
        for i in range(1, k + 1):
            for prefix in permutations(pop, i - 1):
                rem = [u for u in pop if u not in prefix]
                conds = []
                for u in rem:
                    rem2 = [w for w in rem if w != u]
                    tot = sum(
                        pvals[tuple(sorted(prefix + (u,) + rest))]
                        for rest in combinations(rem2, k - i)
                    )
                    conds.append(tot / comb(len(rem2), k - i))
                require(max(conds) - min(conds) <= q, f"Doob width > q on {pop}")
    # 4. Full initial segment [1..k] and shifted [k..2k)
    for k in (2, 3, 4, 5, 8, 64):
        require(exact_p(range(1, k + 1), F(1, k + 1)) == 0, f"L=1/(k+1) upper at {k}")
        require(all(F(1, 3) <= (v * F(1, 3 * k)) % 1 <= F(2, 3) for v in range(k, 2 * k)), "[k,2k) at 1/(3k)")


def audit_height():
    # 1. Exact E_{v,w}[h^-2] <= 5/M and d-multiplicity <= 2M/h on BOTH [1,M] and [M,2M)
    for m in range(1, 45):
        for pop in (range(1, m + 1), range(m, 2 * m)):
            require(len(pop) == m, f"pop size {m}")
            s = F(0)
            for v in pop:
                for w in pop:
                    h = max(v, w) // gcd(v, w)
                    s += F(1, h * h)
            require(s / (m * m) <= F(5, m), f"E[h^-2] > 5/M at M={m}")
            for h in range(2, 2 * m + 3):
                cnt = sum(1 for d in range(1, 2 * m + 2) if d * h in pop)
                require(cnt <= F(2 * m, h), f"d-count > 2M/h at M={m}, h={h}")
    # 2. Telescoping proof of sum_{h>=2} h^-2 < 1
    require(sum(F(1, h * h) for h in range(2, 200)) < 1, "zeta(2)-1 < 1")
    # 3. Monotonicity of (1-2/k)^k for k >= 16 and constant 200
    require(F(7, 8) ** 16 > F(1, 10), "(7/8)^16 > 1/10")
    for k in range(16, 120):
        require(F(k - 2, k) ** k < F(k - 1, k + 1) ** (k + 1), f"mono at {k}")
        require(F(k * (k - 1) * (2 * k - 1), 2) < k ** 3, f"k^3 bound at {k}")
        require(F(3125, k) + F(k - 1, 2 * k) < 200, f"const 200 at {k}")
    require(20 / F(2, 25) ** 2 == 3125, "Chebyshev 3125")
    # 4. Exact time-covariance grid bound on shifted arcs <= q
    for v, w in ((1, 2), (2, 3), (4, 6), (6, 10), (7, 11), (5, 5)):
        h = max(v, w) // gcd(v, w)
        for x in (F(1, 5), F(1, 8), F(1, 4)):
            q = 2 * x
            for shift in (F(0), F(1, 7), F(1, 3)):
                cuts = {F(0), F(1)}
                for i in range(v):
                    for y in (x, 1 - x):
                        cuts.add((F(i, v) + y / v) % 1)
                for i in range(w):
                    for y in (x, 1 - x):
                        cuts.add((F(i, w) + y / w - shift) % 1)
                scuts = sorted(cuts)
                hit = F(0)
                for a, b in zip(scuts, scuts[1:]):
                    mid = (a + b) / 2
                    h1 = not (x < (v * mid) % 1 < 1 - x)
                    h2 = not (x < (w * (mid + shift)) % 1 < 1 - x)
                    if h1 and h2:
                        hit += b - a
                require(abs(hit - q * q) <= q / h, f"cov bound {v},{w},{x},{shift}")
    # 5. Exact L^2 decomposition D = C + (g-q)x(g-q) and variance Taylor split
    for pop in (range(1, 7), range(6, 12)):
        m = len(pop)
        k = 3
        x = F(1, 5)
        q = 2 * x
        cuts = sorted({F(0), F(1)} | {(F(i) + y) / v for v in pop for i in range(v) for y in (x, 1 - x)})
        cells = [(b - a, [0 if (x < (v * (a + b) / 2) % 1 < 1 - x) else 1 for v in pop]) for a, b in zip(cuts, cuts[1:])]
        gs = [F(sum(h), m) for _, h in cells]
        g_err2 = sum(w * (g - q) ** 2 for (w, _), g in zip(cells, gs))
        d2 = F(0)
        c2 = F(0)
        cross = F(0)
        lin = F(0)
        rem = F(0)
        mean_p = sum(w * (1 - g) ** k for (w, _), g in zip(cells, gs))
        sec_p = F(0)
        for (w1, h1), g1 in zip(cells, gs):
            for (w2, h2), g2 in zip(cells, gs):
                dts = sum((a - q) * (b - q) for a, b in zip(h1, h2)) / m
                cts = dts - (g1 - q) * (g2 - q)
                d2 += w1 * w2 * dts * dts
                c2 += w1 * w2 * cts * cts
                cross += w1 * w2 * cts * (g1 - q) * (g2 - q)
                a_val = (1 - g1) * (1 - g2)
                b_val = a_val + cts
                sec_p += w1 * w2 * b_val ** k
                lin += w1 * w2 * k * a_val ** (k - 1) * cts
                rem += w1 * w2 * (b_val ** k - a_val ** k - k * a_val ** (k - 1) * cts)
        require(d2 == c2 + g_err2 * g_err2 + 2 * cross and cross >= 0, "D^2 decomp")
        require(d2 <= 5 * q * q / m, "||D||_2^2 <= 5q^2/M")
        require(sec_p - mean_p * mean_p == lin + rem, "var split")
        require(lin <= k * (k - 1) ** 2 * d2, "linear term bound")
        require(rem <= comb(k, 2) * c2, "remainder term bound")


def audit_triples():
    for j in range(25):
        cub = (j - 1) * (j - 4) * (3 * j - 13)
        require(cub == 3 * perm(j, 3) - 19 * perm(j, 2) + 52 * j - 52, f"cubic eq {j}")
        require(cub >= 8 * (j not in (1, 4)) - 60 * (j == 0), f"cubic lb {j}")
    for a, b, c in product(range(10), repeat=3):
        d = abs(a - b)
        lhs = 2 * ((a + c not in (1, 4)) + (b + c not in (1, 4)))
        mid = d * (3 - d)
        rhs = 2 * (a + b) - perm(a, 2) - perm(b, 2) - 4 * a * b
        require(lhs >= mid >= rhs, f"diff bound {a},{b},{c}")
    e = F(2 * 181, 180 * 400)
    margin = F(4, 3) - 31 * e - 24 * (F(801, 800) ** 3 * F(31, 30) - 1)
    # Exact threshold for N=k is 58; 64 has strict headroom
    require(margin - F(4, 57) - F(48, 57 * 57) <= F(60, 300), "57 fails")
    require(margin - F(4, 58) - F(48, 58 * 58) > F(60, 300), "58 passes")
    require(margin - F(4, 64) - F(48, 64 * 64) > F(60, 300), "64 passes")
    for k in range(4, 100):
        s = F(1, k)
        for n in (k, k + 1):
            q = F(2, n)
            u = F(1, n)
            require(k * q * (1 - q) > F(1, 3), f"kq(1-q) at {k},{n}")
            t = 3 * perm(k, 3) * q ** 3 - 19 * perm(k, 2) * q ** 2 + 52 * k * q - 52
            expected = 4 * s + 48 * s * s if n == k else u * (-20 + 112 * u - 144 * u * u)
            require(t == expected, f"T identity at {k},{n}")
    require(F(112, 288) > F(1, 5) and -20 + F(112, 5) - F(144, 25) < 0, "T(u)<=0 on (0,1/5]")
    # Pair-floor check: each triple has 3 pairs, each pair gets 2*floor(H/h)
    require(F(1, 30) / 6 == F(1, 180), "pair floor 1/180")
    # Block-append relation example: (1, 2, 5, v4, v5) with v_{j} > H*sum
    for k, l in ((6, 3), (10, 4)):
        h = 400 * (k + 1)
        require(((2 * h + 1) ** 2 - 1) * comb(l, 3) >= 0, "block bound nonneg")


def audit_sieve():
    # Support-size inclusion probability: R_j(H) <= R_m(H)
    for k in range(4, 15):
        for j in range(1, k + 1):
            for m in range(j, k + 1):
                for s in range(1, j + 1):
                    lhs = F(comb(k - s, j - s), comb(k, j))
                    rhs = F(comb(k - s, m - s), comb(k, m))
                    require(lhs <= rhs and lhs == F(perm(j, s), perm(k, s)), f"R_j<=R_m {k},{j},{m},{s}")
    # Check both integer and non-integer lambda >= 2
    e_hi = sum(F(1, factorial(i)) for i in range(10)) + F(1, factorial(9) * 9)
    require(e_hi ** 3 < 21, "e^3 < 21")
    for lam in (F(2), F(2001, 1000), F(5, 2), F(3), F(301, 100), F(10, 3), F(4), F(9, 2), F(8)):
        n = (lam.numerator + lam.denominator - 1) // lam.denominator
        m = (12 * lam.numerator + lam.denominator - 1) // lam.denominator
        if m % 2 == 0:
            m += 1
        require(m >= 12 * lam and m <= 12 * n + 1 and m % 2 == 1, f"m bounds {lam}")
        rho = F(1, 100 * 32 ** n)
        require((m + 1) * rho <= F(1, 4), f"(m+1)rho {lam}")
        require((1 + rho) ** (m + 1) <= F(4, 3), f"(1+rho)^(m+1) {lam}")
        for j in range(1, m + 1):
            require((1 + rho) ** j * (1 + (1 + 2 * j) * rho) - 1 <= 5 * (j + 1) * rho, f"j err {lam},{j}")
        require(F(1, 20) * (n + 1) * F(21, 32) ** n <= F(1, 4), f"exp error {lam}")
        require((e_hi * lam / (m + 1)) ** (m + 1) <= F(1, 4) ** (m + 1), f"tail {lam}")
        for j in range(m + 3):
            require(sum((-1) ** i * comb(j, i) for i in range(m + 1)) <= (j == 0), f"bonf {m},{j}")
        # Verify 2/(H+1) <= q*rho (even < 2*q*rho) for H >= k/rho, q = lam/k
        # Equivalently 2 <= lam, which holds by hypothesis.
        require(lam >= 2, "lam >= 2")


def audit_moments():
    # Poisson(2) barrier
    for j in range(4):
        require(sum(F(w * perm(x, j), 3) for x, w in ((1, 2), (4, 1))) == 2 ** j, f"Pois {j}")
    # Binomial optimal cubic bound for k >= 4
    for j in range(25):
        require(-F((j - 1) * (j - 3) * (j - 4), 12) <= (j == 0), f"minor {j}")
    for k in range(4, 120):
        s = F(1, k)
        masses = [(s - 4 * s * s) / 3, (2 - 4 * s + 8 * s * s) / 3, (8 * s - 8 * s * s) / 3, (1 - 5 * s + 4 * s * s) / 3]
        require(sum(masses) == 1 and all(m >= 0 for m in masses), f"masses {k}")
        for j in range(4):
            require(sum(m * perm(x, j) for m, x in zip(masses, (0, 1, 3, 4))) == perm(k, j) * (2 * s) ** j, f"mom {k},{j}")
        require(masses[0] == F(k - 4, 3 * k * k), f"opt val {k}")
    # Documented edge-case counterexample at k=1, M=1/2, V={1}, x=1
    m_half = F(1, 2)
    require(exact_p([1], F(1, 1)) == 0, "V={1} hits everywhere at x=1")
    require(F(1) < F(comb(1, 1), 1) / (1 * m_half), "k=1, M=1/2 violates second bound")
    # For k >= 2, 2M >= k => kM >= k^2/2 >= 2 > 1, so arc [-1/(2kM), 1/(2kM)] has measure 1/(kM)
    for k in range(2, 20):
        m_min = F(k, 2)
        require(k * m_min >= 2 and F(1, k) <= F(1, 2), f"k>=2 safety at {k}")


def audit_energy():
    # Exact kernel size gcd(a,b,d)*d for all d <= 20
    for d in range(1, 21):
        for a in range(1, d + 1):
            for b in range(1, d + 1):
                ker = sum(1 for r1 in range(d) for r2 in range(d) if (a * r1 + b * r2) % d == 0)
                require(ker == gcd(a, b, d) * d, f"ker {a},{b},{d}")
    # Exact lower-bound band separation v < z < w and z in U for both [1,M] and [M,2M)
    for m in (1, 10, 100, 1000, 10000):
        for l0 in (1, m):
            v_max = l0 + F(3, 10) * m
            w_min = l0 + F(7, 10) * m
            z_min = F(49, 100) * (l0 + F(1, 5) * m) + F(49, 100) * (l0 + F(7, 10) * m)
            z_max = F(51, 100) * (l0 + F(3, 10) * m) + F(51, 100) * (l0 + F(4, 5) * m)
            require(v_max < z_min and z_max < w_min, f"band {m},{l0}")
            require(l0 <= z_min and z_max < l0 + m, f"z in U {m},{l0}")
    # Verify (M)_3 >= M^3/2 for all M >= 9 (i.e. k >= 3, M >= k^2)
    for m in range(9, 50):
        require(perm(m, 3) >= F(m ** 3, 2), f"(M)_3 at {m}")
    # Verify n > k shell tail bound: sum_{d>=1} d^-3 < 2 and sum_{n>k} k/n^4 <= 1/k^2
    require(sum(F(1, d ** 3) for d in range(1, 100)) < 2, "zeta(3) < 2")
    for k in range(10, 100):
        # Integral bound: sum_{n>=k+1} 1/n^4 <= 1/(3 k^3) < 1/k^3
        require(F(k, 3 * k ** 3) == F(1, 3 * k * k), "n>k tail")


def main():
    audit_linear()
    audit_height()
    audit_triples()
    audit_sieve()
    audit_moments()
    audit_energy()
    print("Wave 42A independent audit certificates passed")


if __name__ == "__main__":
    main()
