from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
native = here.parents[1]
if not (native / "oracle.py").is_file():
    native = here.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_L


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def poly_mul_mod(a, b, mod_poly, p):
    """Multiply two polynomials over F_p modulo monic mod_poly of degree d."""
    d = len(mod_poly) - 1
    prod = [0] * (2 * d)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] = (prod[i + j] + ai * bj) % p
    for deg in range(len(prod) - 1, d - 1, -1):
        coeff = prod[deg] % p
        if coeff:
            for k in range(d + 1):
                prod[deg - d + k] = (prod[deg - d + k] - coeff * mod_poly[k]) % p
    return tuple(prod[:d])


def primitive_logs(p, d):
    """Independently find a monic primitive polynomial of degree d over F_p."""
    target = p ** d - 1
    one = (1,) + (0,) * (d - 1)
    x_poly = (0, 1) + (0,) * (d - 2) if d > 1 else (0,)
    # Try monic polynomials x^d + c_{d-1} x^{d-1} + ... + c_0 with c_0 != 0.
    for low in product(range(p), repeat=d):
        if low[0] == 0:
            continue
        mod_poly = low + (1,)
        cur = one
        logs = {}
        ok = True
        for e in range(target):
            if cur in logs:
                ok = False
                break
            logs[cur] = e
            cur = poly_mul_mod(cur, x_poly, mod_poly, p)
        if ok and cur == one and len(logs) == target:
            return logs
    raise ValueError(f"No primitive polynomial found for p={p}, d={d}")


def build_singer_and_bose(p, f, degree):
    """Construct Singer (degree=3) or Bose-Chowla (degree=2) sets in [1, M]."""
    q = p ** f
    d = f * degree
    logs = primitive_logs(p, d)
    inv_logs = {e: vec for vec, e in logs.items()}
    total = p ** d - 1
    step = total // (q - 1)
    zero = (0,) * d
    one = inv_logs[0]
    theta = inv_logs[1]
    subfield = [zero] + [inv_logs[j * step] for j in range(q - 1)]

    def add_vec(u, v):
        return tuple((a + b) % p for a, b in zip(u, v))

    if degree == 2:
        elems = [1 + logs[add_vec(theta, s)] for s in subfield]
        return sorted(elems), q * q - 1

    m = q * q + q + 1
    pts = [1] + [1 + (logs[add_vec(theta, s)] % m) for s in subfield]
    return sorted(pts), m


def verify_sidon_and_L(label, speeds, mod_m=None, expected_L=None, expected_t=None):
    k = len(speeds)
    require(len(set(speeds)) == k, f"{label}: repeated speed")
    require(all(v > 0 for v in speeds), f"{label}: non-positive speed")
    int_diffs = [x - y for x in speeds for y in speeds if x != y]
    require(len(set(int_diffs)) == k * (k - 1), f"{label}: not integer Sidon")
    missing = None
    if mod_m is not None:
        require(all(1 <= v <= mod_m for v in speeds), f"{label}: out of [1, M]")
        mod_diffs = {(x - y) % mod_m for x in speeds for y in speeds if x != y}
        require(0 not in mod_diffs and len(mod_diffs) == k * (k - 1),
                f"{label}: not cyclic Sidon mod {mod_m}")
        missing = (mod_m - 1) - k * (k - 1)
    val, witness = exact_L(speeds)
    def dist(x):
        return abs(x - round(x))
    require(min(dist(v * witness) for v in speeds) == val,
            f"{label}: oracle witness mismatch")
    if expected_L is not None:
        require(val == expected_L, f"{label}: L={val} != {expected_L}")
    if expected_t is not None:
        require(witness == expected_t, f"{label}: t={witness} != {expected_t}")
    if mod_m is not None:
        # Check explicit Fourier-uniformity bound L(V) <= min(1/2, 24*eta^(2/3) + 18/M).
        eta_sq = F(k - 1 + missing, k * k)
        require(val <= F(1, 2), f"{label}: L > 1/2")
        rem = val - F(18, mod_m)
        if rem > 0:
            require(rem ** 3 <= (24 ** 3) * eta_sq,
                    f"{label}: explicit uniform bound violated")
    print(f"{label} k={k} M={mod_m} L={val} t={witness}")
    return val, witness, missing


def nearest_int_dist(x):
    # Exact distance from Fraction x to nearest integer.
    q = x.numerator // x.denominator
    frac = x - q
    return frac if frac <= F(1, 2) else 1 - frac


def verify_section1_lemmas():
    # Check interval count lemma #(v in [1, M] : ||vt|| < g) >= (M+1)g/2 - 1/2
    # including composite M, g=1/2, and non-coprime grid times t=r/M.
    cases = [
        (1, F(1, 2), F(1, 2)),
        (6, F(1, 2), F(1, 2)),
        (12, F(1, 3), F(1, 2)),
        (12, F(1, 4), F(1, 3)),
        (15, F(1, 5), F(1, 5)),
        (20, F(1, 6), F(3, 10)),
        (30, F(1, 10), F(7, 30)),
        (31, F(1, 7), F(11, 37)),
        (40, F(3, 16), F(13, 40)),
    ]
    for m, g, t in cases:
        cnt = sum(1 for v in range(1, m + 1) if nearest_int_dist(v * t) < g)
        rhs = F(m + 1, 2) * g - F(1, 2)
        require(cnt >= rhs, f"interval count failed for {(m, g, t)}")
        # Check weighted tent average lower bound >= g/8 - 1/(4M)
        tent_avg = F(1, m) * sum(
            max(F(0), 1 - nearest_int_dist(v * t) / g) for v in range(1, m + 1)
        )
        require(tent_avg >= F(1, 8) * g - F(1, 4 * m),
                f"tent average failed for {(m, g, t)}")

    # Check convolution weight w = (1_{[1, M-H]} * 1_{[0, H-1]}) / H: no wraparound,
    # range [0, 1], total mass M-H, and Parseval-CS factor squared (M-H)/H <= M/H.
    for m, h in [(10, 1), (10, 5), (25, 6), (40, 20)]:
        require(1 <= h <= m // 2, "invalid H")
        w = [F(0)] * (m + 1)
        for x in range(1, m - h + 1):
            for y in range(0, h):
                v = x + y
                require(1 <= v <= m - 1, f"wraparound v={v} for m={m}, h={h}")
                w[v] += F(1, h)
        require(w[0] == 0 and w[m] == 0, "boundary weight nonzero")
        require(all(F(0) <= val <= F(1) for val in w), "weight out of [0,1]")
        require(sum(w) == m - h, "weight mass mismatch")
        factor_sq = F(m * (m - h) * m * h, (m * h) ** 2)
        require(factor_sq == F(m - h, h) <= F(m, h), "Parseval-CS factor mismatch")

    # Check exact optimization bound H = max(1, ceil(M * eta^(2/3))) -> g <= min(1/2, 24*e + 18/M).
    # Parameterize e = eta^(2/3) as a rational directly.
    for m in [1, 2, 3, 5, 10, 50, 1000]:
        for e in [F(0), F(1, 2000), F(1, 100), F(1, 10), F(1, 4), F(1, 2), F(1)]:
            me = m * e
            ceil_me = -((-me.numerator) // me.denominator)
            h = max(1, ceil_me)
            if h > m // 2:
                # Trivial bound 1/2 <= 24*e + 18/M
                require(F(1, 2) <= 24 * e + F(18, m), "trivial branch failed")
            else:
                # Bound 8*(1/(4M) + H/M + e*sqrt(M/H)); since H >= M*e, sqrt(M/H) <= e^(-1/2),
                # so e*sqrt(M/H) <= max(1/M, e) when h = max(1, ceil(M*e)).
                eta_term = e if me > 1 else F(1, m)
                # eta*sqrt(M/H) <= eta_term iff eta^2*(M/H) <= eta_term^2 iff e^3*M <= eta_term^2*H.
                require(e * e * e * m <= eta_term * eta_term * h,
                        "eta term inequality failed")
                bound = 8 * (F(1, 4 * m) + F(h, m) + eta_term)
                require(bound <= 24 * e + F(18, m), f"opt bound failed {(m, e)}")


def verify_dense_identities(label, speeds, mod_m):
    k = len(speeds)
    # Find exact H = floor(M^(3/4)) with integer arithmetic.
    h = 1
    while (h + 1) ** 4 <= mod_m ** 3:
        h += 1
    require(h ** 4 <= mod_m ** 3 < (h + 1) ** 4, "bad integer H")
    r = [0] * (mod_m + h + 1)
    for v in speeds:
        for j in range(1, h + 1):
            r[v + j] += 1
    total = sum(r)
    require(total == k * h, f"{label}: sum r != kH")
    sum_sq = sum(x * x for x in r)
    diff_set = {x - y for x in speeds for y in speeds if x != y}
    expected_sq = k * h + sum(
        (h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d in diff_set
    )
    require(sum_sq == expected_sq, f"{label}: sum r^2 identity failed")
    require(sum_sq <= k * h + h * (h - 1) <= k * h + h * h, f"{label}: upper bound failed")
    deficit = h * (h - 1) - (sum_sq - k * h)
    expected_def = sum(
        (h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d not in diff_set
    )
    require(deficit == expected_def >= 0, f"{label}: deficit mismatch")
    # Cauchy-Schwarz lower bound on sum r^2.
    require(sum_sq * (mod_m + h) >= (k * h) ** 2, f"{label}: CS lower bound failed")
    # Relative squared deviation bound.
    lhs = F(mod_m + h, (k * h) ** 2) * sum_sq - 1
    rhs = (mod_m + h) * (F(1, k * h) + F(1, k * k)) - 1
    require(F(0) <= lhs <= rhs, f"{label}: relative dev bound failed")
    # Verify exact algebraic splitting lemma: if x^2 <= 2*y^2 + 2*e and x*y <= 2*e,
    # then x^2 <= max(2*e^(1/2) + 2*e, 4*e^(3/2)) (check on rational e=s^4, y).
    for s in [F(1, 10), F(1, 3), F(1, 2)]:
        e = s ** 4
        for y in [F(0), s / 2, s, 2 * s]:
            max_x_sq = 2 * y * y + 2 * e
            if y > 0:
                max_x_sq = min(max_x_sq, (2 * e / y) ** 2)
            target = max(2 * s * s + 2 * e, 4 * s ** 6)
            require(max_x_sq <= target, "splitting lemma failed")


def verify_section2_cover():
    for h in range(2, 7):
        # Choose smallest n >= 1 with g = 32*h*n / 2^n <= 1/2.
        n = 1
        while F(32 * h * n, 2 ** n) > F(1, 2):
            n += 1
        for dn in (0, 2):
            nn = n + dn
            k = 2 ** nn
            m = k ** (2 * h + 1)
            g = F(32 * h * nn, k)
            require(F(0) < g <= F(1, 2), "cover g out of range")
            require(m * g >= 2, "cover Mg < 2 so hit prob >= g/4 fails")
            require(F(g, 2) - F(1, 2 * m) >= F(g, 4), "hit prob bound failed")
            kg4 = (k * g) // 4
            require(kg4 == 8 * h * nn, "kg/4 mismatch")
            col_prob = F(k ** (2 * h), m)
            miss_prob = (m * m) * F(1, 2 ** kg4)
            require(col_prob == F(1, k), "collision prob mismatch")
            require(miss_prob == F(1, 2 ** ((4 * h - 2) * nn)) <= F(1, 64),
                    "miss prob bound failed")
            require(col_prob + miss_prob < 1, "total failure prob >= 1")
            # Also check multiset-pair count <= k^(2h) for small k.
            if k <= 16:
                num_ms = comb(k + h - 1, h)
                require(comb(num_ms, 2) <= k ** (2 * h), "multiset pair count exceeded")


def is_Bh(speeds, h):
    sums = [sum(c) for c in combinations_with_replacement(speeds, h)]
    return len(sums) == len(set(sums))


def check_product_integral_bounds(label, speeds, h, require_unbalanced=False):
    k = len(speeds)
    require(h >= k, f"{label}: h < k")
    require(len(set(speeds)) == k and all(v > 0 for v in speeds), f"{label}: bad speeds")
    require(is_Bh(speeds, h), f"{label}: not B_{h}")
    found_unbalanced = False
    for subset in [speeds] + [speeds[:i] + speeds[i + 1:] for i in range(k)]:
        mass = F(0)
        totals = set()
        for r in product((-1, 0, 1), repeat=len(subset)):
            if sum(x * y for x, y in zip(r, subset)) == 0:
                tot = sum(r)
                sup = sum(abs(x) for x in r)
                require(tot not in totals, f"{label}: duplicate total {tot}")
                totals.add(tot)
                if tot == 0:
                    require(sup == 0, f"{label}: nonzero total-zero relation")
                else:
                    require(sup >= abs(tot) + 2 and (sup - abs(tot)) % 2 == 0,
                            f"{label}: support/parity violation")
                    found_unbalanced = True
                mass += F(-1, 2) ** sup
        require(F(2, 3) <= mass <= F(7, 6), f"{label}: mass {mass} out of [2/3, 7/6]")
        # Compute L(V) lower bound sanity check on small k (exact_L is slow for huge bases).
    if require_unbalanced:
        require(found_unbalanced, f"{label}: expected genuine unbalanced {{-1,0,1}} relation")


def verify_section3_product():
    # Exact geometric series constants.
    odd_loss = 2 * F(1, 8) / (1 - F(1, 4))
    even_gain = 2 * F(1, 16) / (1 - F(1, 4))
    require(odd_loss == F(1, 3), "odd loss mismatch")
    require(even_gain == F(1, 6), "even gain mismatch")
    require(1 - odd_loss == F(2, 3) and 1 + even_gain == F(7, 6), "integral bounds mismatch")

    # Rational enclosure of pi: 157/50 < pi < 22/7.
    pi_lo = F(157, 50)
    pi_hi = F(22, 7)
    require(pi_hi * pi_hi < 10, "pi_hi^2 >= 10")
    # For k >= 33: 2(k+1)^2 - 70k = 2k(k-33) + 2 >= 2 > 0.
    for k in [33, 34, 50, 100, 1000]:
        require(2 * (k + 1) ** 2 - 70 * k == 2 * k * (k - 33) + 2 >= 2,
                "k >= 33 algebraic identity failed")
    # Threshold tightness: at k = 32, 2*(k+1)^2 < 7*pi_lo^2*k.
    require(2 * 33 ** 2 < 7 * pi_lo * pi_lo * 32, "k=32 should fail strict bound")
    # k = 1 boundary check: L({1}) = 1/2, (1/2)^2 > 2/(7*pi_lo^2).
    v1, _ = exact_L([1])
    require(v1 == F(1, 2) and v1 * v1 > F(2, 7) / (pi_lo * pi_lo), "k=1 failed")

    # Genuine B_k sets WITH genuine unbalanced {-1,0,1} zero relations:
    # [1, 4, 5] is B_3 with 1 + 4 - 5 = 0 (odd total d = +-1, s = 3, I = 3/4).
    check_product_integral_bounds("B3_odd_unbal", [1, 4, 5], 3, require_unbalanced=True)
    # [1, 5, 12, 18] is B_4 with 1 + 5 + 12 - 18 = 0 (even total d = +-2, s = 4, I = 9/8).
    check_product_integral_bounds("B4_even_unbal", [1, 5, 12, 18], 4, require_unbalanced=True)
    # Base-(k+1) B_k family for k = 2..7.
    for k in range(2, 8):
        a = [1, 2] + [2 * (k + 1) ** j for j in range(1, k - 1)]
        check_product_integral_bounds(f"B{k}_base", a, k)


def verify_section4_barrier():
    # Exact c_0 = (2*ceil(M*g) - 1) / M across odd/even M and boundary g = 1/2.
    for m in [1, 2, 3, 4, 7, 10, 13, 16, 21]:
        for g in [F(1, 10), F(1, 4), F(1, 3), F(1, 2)]:
            mg = m * g
            ceil_mg = -((-mg.numerator) // mg.denominator)
            expected = F(2 * ceil_mg - 1, m)
            actual = F(sum(1 for j in range(m) if nearest_int_dist(F(j, m)) < g), m)
            require(actual == expected, f"c0 mismatch for M={m}, g={g}")
            if g <= F(1, 4):
                # Check tent majorant 1_{||x|| < g} <= 2*T_{2g}(x) and Riemann error <= 1/M.
                t_sum = F(0)
                for j in range(m):
                    d = nearest_int_dist(F(j, m))
                    t_val = max(F(0), 1 - d / (2 * g))
                    ind = F(1) if d < g else F(0)
                    require(ind <= 2 * t_val, "tent majorant violated")
                    t_sum += t_val
                require(abs(t_sum / m - 2 * g) <= F(1, m), "Riemann sum error > 1/M")

    # Sharpness of relative uniformity alone: V = [1, k] has L(V) = 1/(k+1).
    for k in range(1, 11):
        val, wit = exact_L(list(range(1, k + 1)))
        require(val == F(1, k + 1), f"full interval k={k}: L={val}")
        require(min(nearest_int_dist(v * wit) for v in range(1, k + 1)) == val,
                f"full interval k={k}: witness mismatch")


def main():
    verify_section1_lemmas()

    expected_singer = {
        2: (F(2, 7), F(2, 7)),
        3: (F(2, 7), F(2, 7)),
        4: (F(5, 16), F(5, 16)),
        5: (F(1, 4), F(1, 4)),
        7: (F(1, 4), F(1, 4)),
        8: (F(4, 19), F(28, 95)),
        9: (F(23, 107), F(30, 107)),
        11: (F(31, 123), F(32, 123)),
        13: (F(51, 283), F(72, 283)),
    }
    for p, f in [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1)]:
        q = p ** f
        s, m = build_singer_and_bose(p, f, 3)
        require(len(s) == q + 1 and m == q * q + q + 1, "bad Singer params")
        exp_L, exp_t = expected_singer[q]
        _, _, missing = verify_sidon_and_L(f"Singer(q={q})", s, m, exp_L, exp_t)
        require(missing == 0, f"Singer(q={q}) missing diff={missing}")

        # Translated Singer set containing M (i.e. 0 mod M): kills every r/M grid point.
        s0 = s[0]
        shifted = sorted(((v - s0 - 1) % m) + 1 for v in s)
        require(m in shifted, "shifted Singer missing M")
        require(all(any((r * v) % m == 0 for v in shifted) for r in range(m)),
                "shifted Singer failed to hit grid point")
        require(all(sum((x - y) % m == j for x in shifted for y in shifted) == 1
                    for j in range(1, m)),
                "shifted Singer lost difference set property")

        # Unit dilation preserves perfect cyclic difference set property.
        u = 2 if m % 2 != 0 else 3
        dilated = sorted(((u * v - 1) % m) + 1 for v in s)
        require(all(sum((x - y) % m == j for x in dilated for y in dilated) == 1
                    for j in range(1, m)),
                "dilated Singer lost difference set property")

        # Exact representation / deficit identities on Singer lifted to [1, M].
        if q in (3, 4, 5, 7):
            verify_dense_identities(f"Singer(q={q})", s, m)

        # Bose-Chowla family (M = q^2 - 1, k = q).
        b, mb = build_singer_and_bose(p, f, 2)
        require(len(b) == q and mb == q * q - 1, "bad Bose params")
        _, _, missing_b = verify_sidon_and_L(f"Bose(q={q})", b, mb)
        require(missing_b == q - 2, f"Bose missing diff={missing_b} != {q - 2}")

        # Ruzsa family (M = p(p-1), k = p-1) for odd primes.
        if f == 1 and p >= 3:
            gen = next(g for g in range(2, p)
                       if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)
            rz = sorted(x for x in range(1, p * (p - 1) + 1) if x % p == pow(gen, x, p))
            mr = p * (p - 1)
            require(len(rz) == p - 1, "bad Ruzsa size")
            _, _, missing_r = verify_sidon_and_L(f"Ruzsa(p={p})", rz, mr)
            require(missing_r == 2 * p - 3, f"Ruzsa missing diff={missing_r} != {2 * p - 3}")

    # Greedy Sidon sequence and EX_W42B_GREEDY = {1,2,4,8,13,21}.
    greedy = [1]
    for k in range(2, 11):
        diffs = {x - y for x in greedy for y in greedy}
        nxt = next(x for x in range(greedy[-1] + 1, 1000)
                   if all(x - y not in diffs for y in greedy))
        greedy.append(nxt)
        val, _, _ = verify_sidon_and_L(f"greedy(k={k})", greedy)
        if k == 6:
            require(greedy == [1, 2, 4, 8, 13, 21], "greedy(6) mismatch")
            require(val == F(7, 29) and val < F(1, 4), "EX_W42B_GREEDY L mismatch")

    # Dyadic Sidon set.
    dy_val, _, _ = verify_sidon_and_L("dyadic(7)", [1, 2, 4, 8, 16, 32, 64])
    require(dy_val == F(1, 3), "dyadic(7) L != 1/3")

    verify_section2_cover()
    verify_section3_product()
    verify_section4_barrier()
    print("Wave 43A audit certificates passed")


if __name__ == "__main__":
    main()
