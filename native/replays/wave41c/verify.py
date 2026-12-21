"""Wave 41C independent cross-audit of Wave 38D Phase 2. Run with python3 -OB."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_native():
    for cand in (HERE.parent.parent, HERE.parent / "repo_ref" / "native"):
        if (cand / "oracle.py").is_file():
            return cand
    raise FileNotFoundError("Could not locate native/oracle.py")


def find_mask():
    for cand in (
        HERE / "mask.json",
        HERE.parent / "w38d_p2_audit" / "mask.json",
        HERE.parent / "wave38d_p2" / "mask.json",
    ):
        if cand.is_file():
            return cand
    raise FileNotFoundError("Could not locate wave38d_p2 mask.json")


N = find_native()
sys.path.insert(0, str(N))
import oracle

SCALE = 10 ** 40


def check(ok, info):
    if not ok:
        raise ValueError(info)


def odd_primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\0\0"
    i = 2
    while i * i <= n:
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return [p for p in range(3, n + 1) if sieve[p]]


PRIMES = odd_primes(10 ** 6)


def tail_bound(p2):
    unit = 10 ** 24
    total = sum(-(-unit // (p * p)) for p in PRIMES if p > p2)
    return F(total, unit) + F(1, PRIMES[-1])


def g_lower(tau, k_res, p2):
    bins_n = -((-k_res * tau.numerator) // tau.denominator)
    dp = [0] * bins_n
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = -(-k_res // p)
        if w >= bins_n:
            dp = [x * (p - 1) // p for x in dp]
        else:
            dp = [
                dp[k] * (p - 1) // p + (dp[k - w] // p if k >= w else 0)
                for k in range(bins_n)
            ]
    t = tail_bound(p2)
    total = F(0)
    for k, x in enumerate(dp):
        room = tau - F(k, k_res)
        if x and room > t:
            total += x * (1 - t / room)
    return total / SCALE


def g_upper(tau, k_res, p2):
    cap = tau / (1 - tau)
    bins_n = -((-k_res * cap.numerator) // cap.denominator) + 1
    dp = [0] * bins_n
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = k_res // p
        if w >= bins_n:
            dp = [-(-x * (p - 1) // p) for x in dp]
        else:
            dp = [
                -(-dp[k] * (p - 1) // p) + (-(-dp[k - w] // p) if k >= w else 0)
                for k in range(bins_n)
            ]
    return F(sum(dp), SCALE)


def audit_noncoprime():
    # Exact geometric series and mass packing algebra.
    low = F(3, 16) / (1 - F(1, 4))
    high = F(1, 4)
    mid = F(1, 4) * F(1, 2) - F(1, 2) * F(1, 6) * F(1, 4)
    paid = low + high + mid
    check(low == F(1, 4) and mid == F(5, 48) and paid == F(29, 48), "paid mass")
    check(8 * (1 - paid) == F(19, 6), "saturation coefficient")

    # Verify Low interval disjointness: (3*4^(-n-2), 3*4^(-n-1)) for n=0..20.
    for n in range(20):
        lo1, hi1 = F(3, 16) / (4 ** n), F(3, 8) / (4 ** n)
        lo2, hi2 = 2 * lo1, 2 * hi1
        check(hi1 == lo2 and hi2 == F(3, 4) / (4 ** n), "low dyadic")
        if n > 0:
            check(hi2 == F(3, 16) / (4 ** (n - 1)), "low chaining")

    # Hardened common-refinement load check on 1/48 grid over ALL 48 residues
    # (fixing wave38d_p2/verify.py's range(24) oversight; lcm(4,8,12,16)=48).
    # Explicitly restrict the halving discount to j == 3 and 72 <= out < 96.
    for target in (1, 3):
        for out in range(108):
            for mark in range(48):
                load = F(int(out < 18 or (out < 36 and mark % 2 == 0)))
                load += int(36 <= out < 48 or (72 <= out < 96 and mark % 2 == 0))
                for j in range(1, 5):
                    if 24 * j <= out < 36 * j and mark % j == 0 and (mark // j) % 2:
                        if j == 3 and 72 <= out < 96 and (3 * (mark // j)) % 4 == target:
                            load += F(1, 2)
                        else:
                            load += 1
                cap = F(1, 2) if 72 <= out < 96 and mark % 4 == target else 1
                check(load <= cap, ("load overflow", target, out, mark, load, cap))
    print("THM_W38D_P2_NONCOPRIME: OK (29/48, 19/6, full mod-48 grid)")


def audit_strip():
    bands = [
        (252, 310, 316613),
        (310, 327, 331363),
        (327, 331, 333234),
        (331, 334, 333471),
    ]
    check(F(252, 1000) == F(63, 250), "strip chaining with W36B")
    for a, b, expected_m in bands:
        tau = F(3 * a, 19000)
        lo_18 = g_lower(tau, 18000, 4000)
        hi_18 = g_upper(tau, 18000, 4000)
        lo_24 = g_lower(tau, 24000, 6000)
        check(lo_18 * 10 ** 6 // 1 == expected_m, ("mismatch at 18k", a, lo_18))
        check(lo_18 <= lo_24 <= hi_18, ("DP bracket", a, lo_18, lo_24, hi_18))
        target = min(F(b, 1000), F(1, 3))
        check(lo_18 > target and lo_24 > target, ("band fail", a, b))
        print(
            f"  u={a}/1000 tau={tau}: 18k={lo_18*10**6//1} "
            f"24k={lo_24*10**6//1} up={hi_18*10**6//1} > {target}"
        )
    # Check 1/3 directly too (tau = 1/19).
    g_third = g_lower(F(1, 19), 24000, 6000)
    check(g_third > F(1, 3), "G(1/19) > 1/3")
    print(f"THM_W38D_P2_STRIP: OK (G(1/19) >= {g_third*10**6//1}/10^6 > 1/3)")


def frames():
    bc_text = (N / "oracle.py").read_text().split("def binary_contact():")[1]
    signed = bc_text.split('"""')[3]
    for line in signed.splitlines():
        key, *args = line.split()
        i, *p, a, b, w = map(int, args)
        check(w > 0, "positive weight")
        if key == "Q":
            k_top = 2 if i < 7 else 3
            images = [(j, 0, j * i, j * (i + 1)) for j in range(1, k_top + 1)]
        elif key == "D":
            num, den = p
            images = [
                (j, -k, j * i, j * (i + 1))
                for j in range(1, 70 // i + 1)
                for k in range(j + 1)
                if j * i < 70 and 28 * abs(j * num - k * den) < (i + 1) * den
            ]
        else:
            h, s = p
            pairs = (
                [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                if i < 56
                else [(j, k) for j in (1, 2) for k in range(-2, 2)]
            )
            images = [
                (j, k, j * h + k * i, j * (h + s) + k * (i + 1)) for j, k in pairs
            ]
        yield key, [((j * a + k * b) % 2, F(l, 28), F(r, 28)) for j, k, l, r in images]


def bin_weights(e, l, r, m):
    l, r = sorted([l * m, r * m])
    for v in range(l // 1, -(-r // 1)):
        idx = max(v, -1 - v)
        if idx < 9 * m // 4:
            yield 2 * idx + e, (min(r, v + 1) - max(l, v)) / (r - l)


def w34b_rows():
    raw = (
        (N / "replays" / "wave34b" / "verify.py")
        .read_text()
        .split('ROWS="""')[1]
        .split('"""')[0]
        .strip()
    )
    p_rows, om_rows = [], []
    for line in raw.splitlines():
        key, *args = line.split()
        if key == "P":
            i, _ = map(int, args)
            p_rows.append(i)
        else:
            l, u, v, w, a, b, _ = map(int, args)
            om_rows.append(
                (
                    key,
                    [
                        (e, F(x0, 16), F(x1, 16))
                        for e, x0, x1 in [(a, l, u), (b, v, w), ((a + b) % 2, l + v, u + w)]
                    ],
                )
            )
    return p_rows, om_rows


def audit_barrier():
    mask = json.loads(find_mask().read_text())
    check(len(mask) == 2 and all(len(row) == 252 for row in mask), "mask shape")
    check(
        all(isinstance(v, int) and 0 <= v <= 1000 for row in mask for v in row),
        "mask int range",
    )
    z = [F(v, 1000) for pair in zip(*mask) for v in pair]
    check(sum(mask[0]) == 78618 and sum(mask[1]) == 143413, "mask sums")
    check(z[0] == 1 and z[1] == 1, "bin 0 full")
    check(z[450] == 0 and z[451] == 0, "bin 225 empty before 3-unit fill")
    check(all(z[2 * i + 1] == 1 for i in range(186, 225)), "bins 186..224 odd full")
    check(F(186, 112) < F(5, 3) < F(7, 4) < 2 < F(225, 112), "near-unit coverage")
    check(
        min(F(5, 3) - F(186, 112), F(225, 112) - 2) == F(1, 168),
        "eta coverage margin",
    )
    odd_strip = sum(z[2 * i + 1] for i in range(168, 224)) / 56
    check(odd_strip == F(39863, 56000) and odd_strip > F(1, 3), "odd strip avg")

    # Exact total mass including bin 225 odd 3-units (2/3 of one parity bin).
    mass_below_2 = sum(z[:448]) / 224
    mass = (sum(z) + F(2, 3)) / 224
    check(mass_below_2 == F(221031, 224000), "mass below 2")
    check(mass == F(668093, 672000) and mass < 1, "exact total mass")
    check(mass_below_2 > F(78, 2695) > F(351, 344960), "heavy bounds")

    # All 182 Q/D/L rows (both without and with bin 225 odd 3-unit mass).
    frs = list(frames())
    check(len(frs) == 182 and sum(len(im) for _, im in frs) == 1139, "QDL count")
    check({k: sum(1 for fk, _ in frs if fk == k) for k in ("Q", "D", "L")} == {"Q": 19, "D": 53, "L": 110}, "QDL split")
    z_with_225 = z[:451] + [F(2, 3)] + z[452:]
    for label, zz in (("no_225", z), ("with_225", z_with_225)):
        q_min = min(sum(zz[idx] * w for t in im for idx, w in bin_weights(*t, 112)) for fk, im in frs if fk == "Q")
        d_min = min(sum(zz[idx] * w for t in im for idx, w in bin_weights(*t, 112)) for fk, im in frs if fk == "D")
        l_min = min(sum(zz[idx] * w for t in im for idx, w in bin_weights(*t, 112)) for fk, im in frs if fk == "L")
        check(q_min == F(2001, 2000) and d_min == 1 and l_min == F(28003, 28000), (label, q_min, d_min, l_min))

    # All 57 Wave 34B packing rows (8 P + 49 O/M) and Step 13 integrated prices.
    p_rows, om_rows = w34b_rows()
    check(len(p_rows) == 8 and len(om_rows) == 49, "W34B row counts")
    for i in p_rows:
        for sub in range(7 * i, 7 * (i + 1)):
            for e in (0, 1):
                for j in (0, 1):
                    check(z[2 * sub + e] + z[4 * sub + 2 * j] >= 1, ("P row", i, sub, e, j))
    o_min = min(sum(z[idx] * w for t in im for idx, w in bin_weights(*t, 112)) for fk, im in om_rows if fk == "O")
    m_min = min(sum(z[idx] * w for t in im for idx, w in bin_weights(*t, 112)) for fk, im in om_rows if fk == "M")
    check(o_min == F(7001, 7000) and m_min == F(3501, 3500), (o_min, m_min))
    # Step 13 prices when h = k = D = f below 2: S >= 750/763 and S >= 1.
    check(min(o_min, m_min) >= max(F(750, 763), F(1)), "Step 13 integrated prices")

    # Packing subset of Step 1's pure rows passes pointwise.
    for i in range(42):
        for e in (0, 1):
            for j in (0, 1):
                check(z[2 * i + e] + z[4 * i + 2 * j] >= 1, ("low pure", i, e, j))
    for i in range(84, 112):
        for e in (0, 1):
            for j in (0, 1):
                check(z[2 * i + e] + z[4 * i + 2 * j] >= 1, ("high pure", i, e, j))
    for i in range(42, 84):
        check(z[2 * i + 1] == 1, ("middle odd", i))

    # Adversarial check: full Step 1 eq. (19) pure row FAILS on even marks in [56, 84).
    even_int_fails = []
    zero_bins = []
    for i in range(56, 84):
        k_top = 4 if i < 63 else 3
        avg = sum(
            sum(F(mask[0][j], 1000) for j in range(k * i, min(252, k * (i + 1)))) / k
            for k in range(1, k_top + 1)
        )
        if avg < 1:
            even_int_fails.append(i)
        if avg == 0:
            zero_bins.append(i)
    check(len(even_int_fails) == 21, ("expected 21 even pure fails", len(even_int_fails)))
    check(zero_bins == [60, 62, 70, 71], ("expected zero bins", zero_bins))

    # Strict O triple pointwise failure at bins 70 (even), 113 (odd), 183 (odd).
    check(184 < 224 and 2 * 70 + 113 > 252 and 70 + 2 * 113 > 252, "strict O geometry")
    check(z[140] == 0 and z[227] == 0 and z[367] == 0, "pointwise O failure")
    print(
        f"BARRIER_W38D_P2_INTEGRATED: OK (mass={mass}, 182 QDL min=1, "
        f"49 OM min={min(o_min, m_min)}, 21/28 even-mid pure fails incl zero bins {zero_bins})"
    )


if __name__ == "__main__":
    check(oracle.exact_p_N(list(range(1, 13)), 12) == 0, "oracle")
    audit_noncoprime()
    audit_strip()
    audit_barrier()
    print("Wave 41C audit OK")
