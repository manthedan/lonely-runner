"""Wave 36B (wave36b_fable). Run: python3 -OB verify.py   (exact int/Fraction only)."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as F
from itertools import product
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = next((d for d in (HERE.parent / "native", HERE.parent.parent, HERE / "base_native")
               if (d / "oracle.py").is_file() and (d / "claims.jsonl").is_file()), None)
if NATIVE is None:
    raise SystemExit("native/ (oracle.py, claims.jsonl) not found")
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402  shared toolbox, unmodified

SCALE = 10 ** 40
WAVE = "wave36b_fable"


def check(ok, info):
    if not ok:
        raise ValueError(info)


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
    """Upper bound for sum over primes p > p2 of 1/p^2 (integer ceilings, then 1/m^2 tail)."""
    unit = 10 ** 24
    total = sum(-(-unit // (p * p)) for p in PRIMES if p > p2)
    return F(total, unit) + F(1, PRIMES[-1])


def g_lower(tau, k_res, p2):
    """Lower bound for G(tau) = Haar{rho(r) > 1 - tau | r odd}.
    Sufficient event: sum_{p | r} 1/p < tau.  Weights ceil(K/p), floors in the DP, Markov tail."""
    bins = -((-k_res * tau.numerator) // tau.denominator)      # k with k/K < tau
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
    """Upper bound for G(tau).  Necessary event: sum_{p | r, p <= p2} 1/p < tau/(1-tau)."""
    cap = tau / (1 - tau)
    bins = -((-k_res * cap.numerator) // cap.denominator)
    dp = [0] * bins
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = k_res // p
        dp = [-(-dp[k] * (p - 1) // p) + (-(-dp[k - w] // p) if k >= w else 0)
              for k in range(bins)]
    return F(sum(dp), SCALE)


def algebra():
    """Step 2: (5) with rho*Q <= M - b and I + b = mu/4 forces mu <= 8(M - rho) - 4b."""
    grid = [F(i, 12) for i in range(13)]
    tested = 0
    for rho, mass, mu, b in product(grid[1:], grid, [4 * g for g in grid], grid):
        if b > mu / 4 or b > mass:
            continue
        coprime_window = mu / 4 - b               # I in Step 2
        q_top = (mass - b) / rho                  # largest Q allowed by the mass
        if q_top - 1 >= coprime_window / (2 * rho):   # (5) can hold for some admissible Q
            check(mu <= 8 * (mass - rho) - 4 * b, ("step2", rho, mass, mu, b))
        tested += 1
    # Finite model mod 4*3*5*7: mass identity I + b = mu/4 and independence of class and coprimality.
    n = 420
    vals = [(37 * s * s + 11 * s + 5) % 7 for s in range(n)]           # arbitrary f in {0..6}/6
    for r in (3, 5, 7, 15, 21, 35, 105):
        for j in (1, 3):
            cls = [s for s in range(n) if s % 4 == j]
            cop = [s for s in cls if gcd(s, r) == 1]
            rho = F(1)
            for p in (3, 5, 7):
                if r % p == 0:
                    rho *= F(p - 1, p)
            check(F(len(cop), len(cls)) == rho, "independence")
            i_part = F(sum(vals[s] for s in cop), 6 * n)
            b_part = F(sum(vals[s] for s in cls if s not in set(cop)), 6 * n)
            check(i_part + b_part == F(sum(vals[s] for s in cls), 6 * n), "split")
    return tested


def survivor_numbers():
    out = {}
    # Kill ladder at a = 1/4 (C = 9/4): band [t1, t2] is excluded when G(t1/16) > t2.
    ladder = [(F(6, 25), F(63, 250), 100000, 12000),
              (F(11, 50), F(6, 25), 100000, 12000),
              (F(9, 50), F(11, 50), 120000, 12000),
              (F(3, 25), F(9, 50), 100000, 20000),
              (F(1, 65), F(3, 25), 400000, 40000)]
    for t1, t2, k_res, p2 in ladder:
        low = g_lower(t1 / 16, k_res, p2)
        check(low > t2, ("ladder", t1, t2, low))
        out["low %s" % (t1 / 16)] = low
    # Below 1/65: G(tau) >= 1/(2 sqrt(P)) for odd P >= 1/tau, and 64t + 8t^2 < 1.
    for kk in range(1, 400):
        num, den = 1, 1
        for m in range(1, kk + 1):
            num *= 2 * m
            den *= 2 * m + 1
        check(num * num * (2 * kk + 1) >= den * den, "odd product")
    t = F(1, 65)
    check(64 * t + 8 * t * t < 1, "crude range")
    # Exact survivor t = 1/4: tau = 1/64 at y -> 7/4; certified with margin at tau = 1/65.
    low65 = g_lower(F(1, 65), 100000, 12000)
    check(low65 > F(51, 200), ("survivor", low65))
    check(F(1, 4) * (2 - F(114, 65)) / 4 == F(1, 65) and F(7, 4) < F(114, 65), "window")
    out["low 1/65"] = low65
    # Barrier: t = 3/10 passes at every a < 1/3 since tau < t/12 = 1/40.
    up40 = g_upper(F(1, 40), 20000, 3000)
    check(up40 < F(3, 10), ("barrier", up40))
    out["up 1/40"] = up40
    up59 = g_upper(F(27, 1600), 40000, 3000)
    check(up59 < F(27, 100), ("fixed point", up59))
    out["up 27/1600"] = up59
    # Mod-4 imbalance (1/2, 0): tau < (1/2)(1/3)/4 = 1/24 needs no odd prime <= 23, so G < 1/2.
    crude = F(1)
    for p in PRIMES:
        if p > 23:
            break
        crude *= F(p - 1, p)
    check(all(F(1, p) >= F(1, 24) for p in PRIMES[:8]) and PRIMES[7] == 23 and crude < F(1, 2),
          ("imbalance", crude))
    out["up 1/24"] = crude
    # Bracket of G(1/64) (threshold of the constant family at C = 9/4).
    lo64, up64 = g_lower(F(1, 64), 100000, 12000), g_upper(F(1, 64), 40000, 3000)
    check(F(2555, 10000) < lo64 <= up64 < F(2564, 10000), ("bracket", lo64, up64))
    out["1/64"] = (lo64, up64)
    return out


def naive_saturation():
    """Step 8: full cylinder (3-coprime, measure g among odd) at fixed odd mean t violates
    THM_FOUR_RAYS (1) at the W34B sharp frame (q,h,q-h,q+h), 3-adic inputs (0,c)."""
    tested = 0
    for t in (F(1, 4), F(3, 10), F(13, 40)):
        for g in (F(1, 10), F(1, 4), F(27, 100)):
            if g >= t:
                continue
            u = (t - g) / (1 - g)                 # value off the cylinder
            t3 = (3 * t - u) / 2                  # odd mean on marks prime to 3
            check((u + 2 * t3) / 3 == t and u < t < t3, "means")
            s = u + t3 + (1 - t) + 0
            m = max(u, t3, 1 - t)
            check(m == 1 - t and s + m == 2 - (t - u) / 2 and s + m < 2, "violation")
            tested += 1
    return tested


def merged_graph():
    claims = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text("utf-8").splitlines()
              if x.strip()]
    objs = json.loads((HERE / "delta_objects.yaml").read_text("utf-8"))
    ids = [c["id"] for c in claims]
    check(len(set(ids)) == len(ids), "duplicate delta ids")
    opens = [c for c in claims if c["status"] == "OPEN"]
    check(len(opens) <= 1, "at most one OPEN")
    for c in claims:
        check(c["evidence_paths"] == ["native/replays/%s/blueprint.md" % WAVE,
                                      "native/replays/%s/reproduce.sh" % WAVE], "evidence")
        if c["status"] == "OPEN":
            check(c["open_tier"] in ("bridge", "wave_local")
                  and c["parent_wall"] == "OPEN_CASE1_ALL_CN", "open card")
        else:
            check(c["status"] == "PROVED_UNAUDITED", "status")
    check(all(o["status"] == "proved_unaudited" for o in objs["objects"]), "object status")
    base_claims = (NATIVE / "claims.jsonl").read_text("utf-8")
    base_ids = {json.loads(x)["id"] for x in base_claims.splitlines() if x.strip()}
    base_objs = json.loads((NATIVE / "objects.yaml").read_text("utf-8"))
    obj_ids = {o["id"] for sec in base_objs.values() for o in sec}
    new_obj = [o["id"] for sec in objs.values() for o in sec]
    already = base_ids.intersection(ids) | obj_ids.intersection(new_obj)
    if already:
        check(already == set(ids) | set(new_obj), ("partial collision", sorted(already)))
        return len(base_ids), "already merged"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        shutil.copy(NATIVE / "query_graph.py", tmp / "query_graph.py")
        (tmp / "claims.jsonl").write_text(
            base_claims.rstrip("\n") + "\n"
            + "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in claims), "utf-8")
        for sec in ("objects", "counterexamples"):
            base_objs[sec].extend(objs.get(sec, []))
        (tmp / "objects.yaml").write_text(json.dumps(base_objs, indent=2, ensure_ascii=False), "utf-8")
        run = subprocess.run([sys.executable, "-OB", str(tmp / "query_graph.py"),
                              "--validate", "--assurance"], capture_output=True, text=True)
        check(run.returncode == 0, ("query_graph", run.stdout[-800:], run.stderr[-800:]))
    return len(base_ids), "merged copy validates (+%d claims)" % len(ids)


def manifest():
    path = HERE / "manifest.json"
    if not path.is_file():
        return "absent"
    import hashlib
    data = json.loads(path.read_text("utf-8"))
    check(data["wave_id"] == WAVE, "wave_id")
    for name, digest in data["files"].items():
        check(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, ("sha256", name))
    return "%d files" % len(data["files"])


if __name__ == "__main__":
    # Oracle-first sanity (rule 3): the two grids are exact covers with odd strip mass zero.
    check(oracle.exact_p_N([2 * i for i in range(1, 13)], 12) == 0, "2[1,n]")
    check(oracle.exact_p_N(list(range(1, 13)), 12) == 0, "[1,n]")
    print("algebra cases", algebra())
    nums = survivor_numbers()
    for key, val in nums.items():
        if isinstance(val, tuple):
            print("G(%s) in [%d, %d] / 10^6" % (key, val[0] * 10 ** 6 // 1, -(-val[1] * 10 ** 6 // 1)))
        else:
            print("G bound", key, "~", val * 10 ** 6 // 1, "/ 10^6")
    print("naive saturation violations", naive_saturation())
    print("native claims", *merged_graph())
    print("manifest", manifest())
    print("WAVE 36B OK")
