"""Wave 40C exact verifier: cross-audit of Wave 38D Phase 1 (THM_W38D_ODD_EVEN_PRICE)."""
from fractions import Fraction as F
import hashlib
from itertools import combinations, product
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
NATIVE = next(
    (
        d
        for d in (
            Path(os.environ["NATIVE"]) if "NATIVE" in os.environ else None,
            HERE.parent / "repo_ref" / "native",
            HERE.parent.parent,
            HERE.parent / "native",
        )
        if d is not None and (d / "oracle.py").is_file() and (d / "claims.jsonl").is_file()
    ),
    None,
)
if NATIVE is None:
    raise SystemExit("native/ (oracle.py, claims.jsonl) not found")
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402

SCALE = 10 ** 40


def check(cond, label):
    if not cond:
        raise ValueError(label)


def odd_primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\0\0"
    i = 2
    while i * i <= n:
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return [p for p in range(3, n + 1) if sieve[p]]


PRIMES = odd_primes(10 ** 6)


def tail_bound(p2):
    unit = 10 ** 24
    total = sum(-(-unit // (p * p)) for p in PRIMES if p > p2)
    return F(total, unit) + F(1, PRIMES[-1])


def g_lower(tau, k_res, p2):
    bins = -((-k_res * tau.numerator) // tau.denominator)
    dp = [0] * bins
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = -(-k_res // p)
        if w >= bins:
            dp = [x * (p - 1) // p for x in dp]
        else:
            dp = [dp[k] * (p - 1) // p + (dp[k - w] // p if k >= w else 0) for k in range(bins)]
    t = tail_bound(p2)
    total = F(0)
    for k, x in enumerate(dp):
        room = tau - F(k, k_res)
        if x and room > t:
            total += x * (1 - t / room)
    return total / SCALE


def g_upper(tau, k_res, p2):
    cap = tau / (1 - tau)
    bins = -((-k_res * cap.numerator) // cap.denominator)
    dp = [0] * bins
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = k_res // p
        dp = [
            -(-dp[k] * (p - 1) // p) + (-(-dp[k - w] // p) if k >= w else 0)
            for k in range(bins)
        ]
    return F(sum(dp), SCALE)


def audit_dp_and_w36b():
    check(oracle.exact_p_N(range(1, 13), 12) == 0, "oracle [1,12]")
    check(oracle.exact_p_N([2 * i for i in range(1, 13)], 12) == 0, "oracle 2[1,12]")
    check(PRIMES[-1] == 999983, "prime cutoff")
    # Wave 38D repair of Wave 36B barrier range [3/10, 1/3)
    up36 = g_upper(F(1, 36), 40000, 4000)
    check(up36 < F(3, 10), ("G(1/36)", up36))
    # Wave 38D forced-residue lower bound
    lo3200 = g_lower(F(3, 200), 100000, 12000)
    check(lo3200 > F(63, 250), ("G(3/200)", lo3200))
    # Wave 36B spot checks: fixed point bracket & naive saturation defect
    check(g_upper(F(27, 1600), 40000, 3000) < F(27, 100), "G(27/1600)")
    check(g_lower(F(1, 65), 100000, 12000) > F(51, 200), "G(1/65)")
    for t in (F(1, 4), F(3, 10), F(13, 40)):
        for g in (F(1, 10), F(1, 4), F(27, 100)):
            if g >= t:
                continue
            u = (t - g) / (1 - g)
            t3 = (3 * t - u) / 2
            check((u + 2 * t3) / 3 == t and u < t < t3 < F(1, 2), "naive means")
            s = u + t3 + (1 - t)
            m = max(u, t3, 1 - t)
            check(m == 1 - t and s + m == 2 - (t - u) / 2 < 2, "naive violation")
    print("DP & W36B spot checks OK:", "G_up(1/36)<", -(-up36 * 10 ** 6 // 1), "/1e6,",
          "G_lo(3/200)>", lo3200 * 10 ** 6 // 1, "/1e6")


def audit_w38d_theorem():
    # Step 1: forced residues
    check(F(63, 250) * (2 - F(44, 25)) / 4 > F(3, 200), "tau lower")
    check(F(3, 2) * F(63, 250) == F(189, 500), "unit lower")
    check(1 - F(189, 500) == F(311, 500) < F(5, 8), "Q_k upper")
    check(F(1, 2) < F(5, 8), "imbalanced Q_k upper")
    check(F(1, 3) > F(3, 200), "3-divisible excluded")
    # Step 2: exact 3-ray frame across dense grid in cell
    expected = sorted([(1, 0), (1, -1), (0, 1)])
    checked = 0
    for xi in range(98, 256):
        for yi in range(98, 256):
            x, y = F(xi, 200), F(yi, 200)
            q = x + y
            if not (F(7, 4) < q < F(44, 25) and q + min(x, y) > F(9, 4)):
                continue
            rows = []
            for m in range(-4, 5):
                for n in range(-8, 9):
                    if m == 0 and n == 0:
                        continue
                    big_x = m * x + n * q
                    big_y = F(m) / q
                    if abs(big_x) <= F(9, 4) and abs(big_y) <= 1:
                        if m > 0 or (m == 0 and n > 0):
                            rows.append((m, n))
            check(sorted(rows) == expected, ("frame", x, y, rows))
            checked += 1
    check(checked == 152, ("frame grid count", checked))
    dets = [abs(a * d - b * c) for (a, b), (c, d) in combinations([(1, 0), (-1, 1), (0, 1)], 2)]
    check(dets == [1, 1, 1], ("dets", dets))
    check(F(2) / F(44, 25) > 1 and 2 * F(7, 4) > F(9, 4), "no doubles")
    # Step 3: Wave 34B Steps 6-11 spot checks
    e2 = F(1)
    for p in PRIMES:
        if p < 5 or p > 50000:
            continue
        e2 *= 1 + F(2 * p - 1, p * (p - 1) ** 2)
    check(e2 < F(3, 2), ("E[rho^-2] trunc", e2))
    # Tail factor for p > 50000: (2p-1)/(p(p-1)^2) <= 3/p^2
    check(e2 * (1 + 3 * tail_bound(50000)) < 3, "E[rho^-2] full")
    lifts = 0
    for bits in product(range(2), repeat=6):
        v = [i % 2 + 2 * z for i, z in enumerate(bits)]
        if all((v[a] + v[2 + b] - v[4 + (a + b) % 2]) % 4 == 0 for a, b in product(range(2), repeat=2)):
            lifts += 1
    check(lifts == 0, "mod-4 carry contradiction")
    # Step 4: row summation (affine endpoints t in [1/4, 1/3])
    h = F(9999, 10000)
    check(2 * h > 1, "at most one heavy X_i")
    check(F(5, 8) < h, "Q_k < H")
    for t in (F(1, 4), F(63, 250), F(1, 3)):
        unit = F(7, 6) - t
        zero = 1 - F(3, 2) * t
        check(h >= unit, ("heavy Y_j unit", t))
        check((3 - (1 - h) - 3 * t) / 2 >= unit, ("heavy X_i unit", t))
        check(h >= zero, ("heavy Y_0", t))
        check(F(3, 2) - (1 - h) - F(5, 8) >= zero, ("heavy X_1/X_2 zero", t))
        check((3 - (1 - h) - 3 * t) / 2 >= zero, ("heavy X_0 zero", t))
        avg = (2 * unit + zero) / 3
        check(avg == F(10, 9) - 7 * t / 6, ("avg id", t))
        check(avg - (1 - t) == F(1, 9) - t / 6 >= F(1, 18), ("excess", t))
    # Adversarial extreme-vertex check on the exact Step 3 disjunction
    def min_even(xv, qv):
        ys = []
        for j in (0, 1, 2):
            need = F(0)
            for i in (0, 1, 2):
                if (i, j) == (0, 0):
                    continue
                if xv[i] < h:
                    val = min(h, F(3, 2) - xv[i] - qv[(i + j) % 3])
                    if val > need:
                        need = val
            ys.append(need)
        return sum(ys) / 3

    x_verts = [
        (F(0), F(0), F(0)), (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)),
        (h, 1 - h, F(0)), (F(0), h, 1 - h), (F(0), 1 - h, h),
        (F(1, 3), F(1, 3), F(1, 3)), (F(0), F(1, 2), F(1, 2)),
    ]
    for t, q_lo in ((F(1, 4), F(0)), (F(63, 250), F(189, 500)), (F(1, 3), F(189, 500))):
        bound = F(10, 9) - 7 * t / 6
        rem = 3 * t - 2 * q_lo
        q_verts = [(rem, q_lo, q_lo), (q_lo, rem, q_lo), (q_lo, q_lo, rem), (t, t, t)]
        for xv in x_verts:
            for qv in q_verts:
                if all(0 <= q < F(5, 8) for q in qv):
                    check(min_even(xv, qv) >= bound, ("adversarial", t, xv, qv))
    # Step 5: open square around (351/400, 351/400) and shear stability
    x0, eps = F(351, 400), F(1, 500)
    for dx in (-eps, F(0), eps):
        for dy in (-eps, F(0), eps):
            x, y = x0 + dx, x0 + dy
            q = x + y
            check(F(7, 4) < q < F(44, 25), "square q")
            check(q + min(x, y) > F(9, 4), "square height")
            check(F(4, 5) < x < F(19, 20) and F(4, 5) < y < F(19, 20), "square W34B")
            for m_abs in (2,):
                check(m_abs - F(1, 20) * F(9, 4) > q, "shear stability")
    print("THM_W38D_ODD_EVEN_PRICE exact checks OK (152 frame grid pts, 0 bad)")


def audit_merged_graph():
    delta_claims = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text("utf-8").splitlines() if line.strip()]
    delta_objs = json.loads((HERE / "delta_objects.yaml").read_text("utf-8"))
    for sec, items in delta_objs.items():
        for item in items:
            check("evidence_paths" not in item, ("object evidence_paths forbidden", item["id"]))
    by_id = {c["id"]: c for c in delta_claims}
    target = by_id["THM_W38D_ODD_EVEN_PRICE"]
    check(target["status"] == "AUDITED", "W38D status")
    for p in (
        "native/replays/wave38d/blueprint.md",
        "native/replays/wave38d/reproduce.sh",
        "native/replays/wave40c/blueprint.md",
        "native/replays/wave40c/reproduce.sh",
    ):
        check(p in target["evidence_paths"], ("missing evidence", p))
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "native"
        shutil.copytree(NATIVE, base)
        for name in ("wave36b_fable", "wave38d", "wave40c"):
            (base / "replays" / name).mkdir(parents=True, exist_ok=True)
        w38d_dir = HERE.parent / "w38d_copy"
        if w38d_dir.is_dir():
            for name, src in (("wave36b_fable", w38d_dir / "w36b_src"), ("wave38d", w38d_dir)):
                for f in ("blueprint.md", "reproduce.sh"):
                    shutil.copy(src / f, base / "replays" / name / f)
        else:
            for name in ("wave36b_fable", "wave38d"):
                for f in ("blueprint.md", "reproduce.sh"):
                    p = base / "replays" / name / f
                    if not p.exists():
                        p.write_text("# placeholder\n", "utf-8")
        for f in ("blueprint.md", "reproduce.sh"):
            shutil.copy(HERE / f, base / "replays" / "wave40c" / f)
        rows = {c["id"]: c for c in map(json.loads, (base / "claims.jsonl").read_text("utf-8").splitlines())}
        for c in delta_claims:
            rows[c["id"]] = c
        (base / "claims.jsonl").write_text(
            "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in rows.values()), "utf-8"
        )
        obj_data = json.loads((base / "objects.yaml").read_text("utf-8"))
        for k, vals in delta_objs.items():
            ids = {v["id"] for v in vals}
            obj_data[k] = [v for v in obj_data[k] if v["id"] not in ids] + vals
        (base / "objects.yaml").write_text(json.dumps(obj_data, indent=2, ensure_ascii=False), "utf-8")
        proc = subprocess.run(
            [sys.executable, "-OB", "query_graph.py", "--validate", "--assurance"],
            cwd=base,
            capture_output=True,
            text=True,
            check=True,
        )
        out = proc.stdout
        check("DAG VALID:" in out and "invalid=0" in out, ("dag", out[-400:]))
        check(
            "unconditional: THM_W38D_ODD_EVEN_PRICE" in out
            or "conditional: THM_W38D_ODD_EVEN_PRICE -> THM_W34B_MOD6_PRESSURE [PROVED_UNAUDITED]" in out,
            "assurance line",
        )
        check("unconditional: THM_W36B_MARGINAL_SATURATION" in out, "w36b sat")
        check("unconditional: THM_W36B_STRIP_KILL" in out, "w36b strip")
        for line in out.splitlines():
            if line.startswith(("DAG VALID:", "unconditional=")):
                print(line)
            elif "THM_W38D_ODD_EVEN_PRICE" in line or "BARRIER_W36B_SAT_WINDOW" in line:
                print(line)


def audit_manifest():
    mpath = HERE / "manifest.json"
    if not mpath.is_file():
        print("manifest.json not yet generated")
        return
    data = json.loads(mpath.read_text("utf-8"))
    check(data["wave_id"] == "wave40c", "wave_id")
    for name, digest in data["files"].items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        check(actual == digest, ("sha256 mismatch", name, actual, digest))
    print(f"Wave 40C manifest OK ({len(data['files'])} files)")


if __name__ == "__main__":
    audit_dp_and_w36b()
    audit_w38d_theorem()
    audit_merged_graph()
    audit_manifest()
    print("WAVE 40C OK")
