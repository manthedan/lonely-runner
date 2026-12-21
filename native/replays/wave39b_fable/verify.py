"""Wave 39B (wave39b_fable). Run: python3 -OB verify.py   (exact int/Fraction only, a few seconds).

One-defect fold theorem, collision-count minimality at the origin, and the two-defect / zero-scale barrier.
L(V;alpha) = max_t min_i ||v_i t + alpha_i||;  k_eff(V;alpha) = sum over arc centres p of 1/min{v_i : v_i p + alpha_i in Z}.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = next((d for d in (HERE.parent / "native", HERE.parent.parent, HERE / "base_native")
               if (d / "oracle.py").is_file() and (d / "claims.jsonl").is_file()), None)
if NATIVE is None:
    raise SystemExit("native/ (oracle.py, claims.jsonl) not found")
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402  shared toolbox, unmodified

WAVE = "wave39b_fable"
H = F(1, 2)
Z = F(0)
FAIL6 = [([1, 2, 3, 4, 6, 9], [2, 3, 4, 6]), ([1, 2, 3, 4, 7, 9], [2, 3, 4]), ([1, 2, 3, 4, 8, 12], [2, 3, 4, 8]),
         ([1, 3, 4, 5, 6, 9], [3, 4, 5, 6]), ([2, 3, 4, 5, 6, 9], [4, 6, 9])]  # EX_W31A_HALF_K6
QUARTER = [1, 3, 4, 5, 7, 9, 11, 12]  # EX_W11A_QUARTER


def check(ok, info):
    if not ok:
        raise ValueError(info)


def dist(x):
    x = x % 1
    return min(x, 1 - x)


def L_alpha(V, al):
    """Exact L(V;alpha). A maximum of min_i ||v_i t+al_i|| is a peak 1/2 of one runner or a rising branch of i
    meeting a falling branch of j: (v_i+v_j) t = m - al_i - al_j (i<=j covers both). Integer arithmetic."""
    k = len(V)
    D = reduce(lambda a, b: a * b // gcd(a, b), [F(a).denominator for a in al], 1)
    A = [int(F(a) * D) for a in al]
    bn, bd = -1, 1
    for i in range(k):
        for j in range(i, k):
            s = V[i] + V[j]
            M = D * s
            for m in range(s):
                num = m * D - A[i] - A[j]
                r = M
                for x in range(k):
                    y = (V[x] * num + A[x] * s) % M
                    if 2 * y > M:
                        y = M - y
                    if y < r:
                        r = y
                        if r * bd <= bn * M:
                            break
                if r * bd > bn * M:
                    bn, bd = r, M
    return F(bn, bd)


def half(V, B):
    return [H if v in B else Z for v in V]


def unit(k, j, a):
    return [F(a) if x == j else Z for x in range(k)]


def centres(V, al):
    cen = {}
    for v, a in zip(V, al):
        for m in range(v):
            cen.setdefault(((m - F(a)) / v) % 1, []).append(v)
    return cen


def keff(V, al):
    return sum(F(1, min(vs)) for vs in centres(V, al).values())


def good_half(V, bits, p, q):
    """Is there t with ||v_i t + bits_i/2|| >= p/q for all i? A nonempty closed good set contains an arc endpoint."""
    k = len(V)
    for i in range(k):
        vi = V[i]
        M = 2 * q * vi
        lo = 2 * p * vi
        for n in range(vi):
            for sgn in (1, -1):
                num = 2 * q * n + sgn * 2 * p - q * bits[i]
                for j in range(k):
                    r = (V[j] * num + q * bits[j] * vi) % M
                    if r < lo or r > M - lo:
                        break
                else:
                    return True
    return False


class Lcg:
    """Deterministic generator (no dependence on the random module's version)."""

    def __init__(self, seed):
        self.s = seed

    def below(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % n

    def subset(self, N, k):
        S = set()
        while len(S) < k:
            S.add(1 + self.below(N))
        return sorted(S)


def s1_pointwise():
    """Step 2: max(||x+a||,||x-a||) >= min(||x||, 1/2-||a||) on the grid (1/96)Z, with the equality count."""
    N, eq = 96, 0
    d = [min(n % N, N - n % N) for n in range(2 * N)]
    for x in range(N):
        for a in range(N):
            lhs = max(d[x + a], d[(x - a) % N])
            rhs = min(d[x], N // 2 - d[a])
            check(lhs >= rhs, ("pointwise fold", x, a))
            eq += lhs == rhs
    return N * N, eq


def fold_table(V, base, N):
    """Steps 3-4 on one (V, beta): reflection L(beta+a e_j)=L(beta-a e_j) and the fold bound at beta and beta+e_j/2."""
    k = len(V)
    Lb = L_alpha(V, base)
    tests, low = 0, None
    for j in range(k):
        tab = []
        for n in range(N):
            al = list(base)
            al[j] = (al[j] + F(n, N)) % 1
            tab.append(L_alpha(V, al))
        check(tab[0] == Lb, "base value")
        for n in range(N):
            a = dist(F(n, N))
            check(tab[n] == tab[(N - n) % N], ("reflection", V, j, n))
            check(tab[n] >= min(tab[0], H - a), ("fold bound at beta", V, j, n))
            check(tab[n] >= min(tab[N // 2], a), ("fold bound at beta+e_j/2", V, j, n))
            check(tab[n] >= min(F(1, 4), tab[0], tab[N // 2]), ("two-point floor", V, j, n))
            tests += 1
        m = min(tab)
        low = m if low is None or m < low else low
    return Lb, low, tests


def s2_fold():
    rng = Lcg(39)
    jobs = []
    for V, B in FAIL6:
        jobs += [(V, [Z] * 6, 48), (V, half(V, B), 48)]
    for k in range(2, 8):
        jobs.append((list(range(1, k + 1)), [Z] * k, 48))
    jobs += [([1, 3, 4, 7], [Z] * 4, 24), ([1, 3, 4, 7], half([1, 3, 4, 7], [3]), 24),
             ([1, 2, 3, 4, 5], half([1, 2, 3, 4, 5], [2, 5]), 24), (QUARTER, [Z] * 8, 24)]
    for k in (4, 5, 6, 7, 8):
        for _ in range(6):
            V = rng.subset(16, k)
            jobs.append((V, [H if rng.below(2) else Z for _ in V], 24))
    total, out = 0, {}
    for V, base, N in jobs:
        Lb, low, tests = fold_table(V, base, N)
        total += tests
        out[(tuple(V), tuple(base))] = (Lb, low)
    for V, B in FAIL6:  # the origin and the failing class are both exact minima of all their coordinate circles
        Lb, low = out[(tuple(V), (Z,) * 6)]
        check(Lb == low == oracle.exact_L(V)[0] and Lb > F(1, 7), ("origin axis minimum", V))
        Lb, low = out[(tuple(V), tuple(half(V, B)))]
        check(Lb == low == F(3, 22), ("failing class axis minimum", V))
    for k in range(2, 8):
        V = list(range(1, k + 1))
        check(out[(tuple(V), (Z,) * k)] == (F(1, k + 1), F(1, k + 1)), ("[k] axis minimum", k))
    return len(jobs), total


def s3_cap_and_defect():
    """Step 4 sharpness of the cap, Step 5 one-defect floors, Step 11 single-half-defect boxes."""
    V = [2, 3, 4]
    vals = (L_alpha(V, [Z] * 3), L_alpha(V, unit(3, 1, H)), L_alpha(V, unit(3, 1, F(1, 4))))
    check(vals == (F(1, 3), F(1, 3), F(3, 10)), ("cap witness", vals))  # 3/10 < 1/3 = min(L, L(e_3/2)), 3/10 >= 1/4
    expect = [["1/5", "1/4", "1/4", "1/4", "1/5", "1/5"], ["3/11", "1/5", "3/11", "1/4", "1/5", "1/5"],
              ["1/4", "1/4", "1/4", "2/9", "1/5", "1/5"], ["1/4", "1/5", "1/4", "1/4", "1/6", "2/9"],
              ["1/4", "1/5", "1/4", "1/5", "2/7", "1/4"]]
    floors = []
    for (V, _), row in zip(FAIL6, expect):
        got = [L_alpha(V, unit(6, j, H)) for j in range(6)]
        check([str(x) for x in got] == row, ("single-half-defect row", V, got))
        L0 = oracle.exact_L(V)[0]
        check(L0 == L_alpha(V, [Z] * 6), "oracle L")
        for j in range(6):
            bits = [int(x == j) for x in range(6)]
            for p, q in ((1, 7), (1, 6), (1, 5), (2, 9), (1, 4), (3, 11), (2, 7)):
                check(good_half(V, bits, p, q) == (got[j] >= F(p, q)), ("decision engine", V, j, p, q))
        floors.append(min(F(1, 4), L0, min(got)))
    check(floors == [F(1, 5), F(1, 5), F(1, 5), F(2, 13), F(1, 5)] and min(floors) > F(1, 7), ("floors", floors))
    boxes = []
    for k, N in ((3, 24), (4, 20), (5, 18), (6, 15), (7, 14), (8, 13)):
        sets = 0
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) != 1:
                continue
            sets += 1
            for j in range(k):
                check(good_half(V, [int(x == j) for x in range(k)], 1, k + 1), ("single half defect fails", V, V[j]))
        boxes.append((k, N, sets))
    for k in range(2, 17):  # [k]: every single half defect keeps 1/(k+1)
        V = list(range(1, k + 1))
        for j in range(k):
            check(good_half(V, [int(x == j) for x in range(k)], 1, k + 1), ("[k] single half defect", k, j))
    w = L_alpha([1, 2, 4], unit(3, 2, H))  # the stronger floor 1/k is false
    check(w == F(3, 10) and F(1, 4) < w < F(1, 3), ("1/k floor witness", w))
    return boxes


def s4_collision():
    """Steps 6-9: k_eff(V;alpha) >= k_eff(V), prefix-union lemma, exact values on EX_W31A_HALF_K6, zero-scale barrier."""
    k0 = [F(11, 3), F(88, 21), F(11, 3), F(253, 60), F(119, 30)]
    kf = [F(50, 9), F(362, 63), F(11, 2), F(256, 45), F(241, 45)]
    cnum = [2, 3, 2, 2, 3]
    eqs = []
    for (V, B), a0, a1, c in zip(FAIL6, k0, kf, cnum):
        al = half(V, B)
        check(keff(V, [Z] * 6) == a0 == oracle.exact_k_eff(V), ("k_eff origin", V))
        check(keff(V, al) == a1 and a1 > a0, ("k_eff failing class", V))
        check(max(len(x) for x in centres(V, al).values()) == c, ("collision number", V))
        check(max(len(x) for x in centres(V, [Z] * 6).values()) == 6, "origin collision number")
        check(1 / (2 * a0) <= F(3, 22) == L_alpha(V, al) < F(1, 7) <= L_alpha(V, [Z] * 6), ("zero-scale barrier", V))
        check(L_alpha(V, al) >= 1 / (2 * a1), "union bound at the failing class")
        eq = 0
        for bits in product((0, 1), repeat=6):
            x = keff(V, [F(b, 2) for b in bits])
            check(x >= a0, ("k_eff half shift", V, bits))
            eq += x == a0
        eqs.append(eq)
    check([1 / (2 * x) for x in k0] == [F(3, 22), F(21, 176), F(3, 22), F(30, 253), F(15, 119)], "1/(2 k_eff)")
    check(eqs == [8, 8, 4, 8, 8], ("the origin is a minimiser but not the only half-integer one", eqs))
    rng = Lcg(2026)
    tests = 0
    for _ in range(1500):
        k = 2 + rng.below(6)
        V = rng.subset(24, k)
        D = (2, 3, 4, 6, 12, 24, V[0] * V[-1], reduce(lambda a, b: a * b // gcd(a, b), V))[rng.below(8)]
        al = [F(rng.below(D), D) for _ in V]
        check(keff(V, [Z] * k) == oracle.exact_k_eff(V), "oracle k_eff")
        check(keff(V, al) >= keff(V, [Z] * k), ("k_eff minimality", V, al))
        for m in range(1, k + 1):  # prefix-union lemma |U C_i(alpha)| >= |U C_i(0)|
            check(len(centres(V[:m], al[:m])) >= len(centres(V[:m], [Z] * m)), ("prefix union", V, al, m))
        tests += 1
    klein = [(0, 0), (1, 0), (0, 1), (1, 1)]
    subs = [{(0, 0), g} for g in klein[1:]]
    shifted = [subs[0], subs[1], {(1, 0), (0, 1)}]  # the coset (1,0)+<(1,1)>
    check(len(set().union(*subs)) == 4 and len(set().union(*shifted)) == 3, "Klein four-group: cyclicity is needed")
    return tests


def s5_two_defect():
    """Step 10: the fold bound is false for two displaced runners, and the origin can be a strict saddle."""
    V = [1, 2, 4]
    corners = [L_alpha(V, [x, y, Z]) for x, y in product((Z, H), repeat=2)]
    check(corners == [F(1, 3)] * 4, ("corners 124", corners))
    for n in (12, 48, 1000):
        e = F(1, n)
        check(L_alpha(V, [e, e, Z]) == F(1, 3) - e / 3, ("saddle 124", n))
        check(L_alpha(V, [e, Z, Z]) >= F(1, 3) and L_alpha(V, [Z, e, Z]) >= F(1, 3), "axes 124")
    W = [1, 2, 3, 5]
    corners = [L_alpha(W, [x, Z, y, Z]) for x, y in product((Z, H), repeat=2)]
    check(corners == [F(1, 4), F(1, 3), F(2, 7), F(1, 4)], ("corners 1235", corners))
    for n in (24, 48, 1000):
        e = F(1, n)
        check(L_alpha(W, [e, Z, e, Z]) == F(1, 4) - e / 2, ("saddle 1235", n))
    v = L_alpha(W, [F(1, 12), Z, F(1, 12), Z])
    check(v == F(17, 72) and F(1, 5) <= v < F(1, 4), ("two-defect witness", v))
    return v


def merged_graph():
    claims = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text("utf-8").splitlines() if x.strip()]
    objs = json.loads((HERE / "delta_objects.yaml").read_text("utf-8"))
    ids = [c["id"] for c in claims]
    check(len(set(ids)) == len(ids), "duplicate delta ids")
    check(len([c for c in claims if c["status"] == "OPEN"]) <= 1, "at most one OPEN")
    for c in claims:
        check(c["evidence_paths"] == ["native/replays/%s/blueprint.md" % WAVE,
                                      "native/replays/%s/reproduce.sh" % WAVE], "evidence")
        if c["status"] == "OPEN":
            check(c["open_tier"] == "wave_local" and c["parent_wall"] == "OPEN_W31A_HALF_RANGE", "open card")
        else:
            check(c["status"] in ("PROVED_UNAUDITED", "FALSIFIED"), "status")
    check(all(o["status"] == "proved_unaudited" and "evidence_paths" not in o for o in objs["objects"]), "objects")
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
            base_claims.rstrip("\n") + "\n" + "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in claims), "utf-8")
        for sec in ("objects", "counterexamples"):
            base_objs[sec].extend(objs.get(sec, []))
        (tmp / "objects.yaml").write_text(json.dumps(base_objs, indent=2, ensure_ascii=False), "utf-8")
        run = subprocess.run([sys.executable, "-OB", str(tmp / "query_graph.py"), "--validate", "--assurance"],
                             capture_output=True, text=True)
        check(run.returncode == 0, ("query_graph", run.stdout[-800:], run.stderr[-800:]))
    return len(base_ids), "merged copy validates (+%d claims)" % len(ids)


def manifest():
    path = HERE / "manifest.json"
    if not path.is_file():
        return "absent"
    data = json.loads(path.read_text("utf-8"))
    check(data["wave_id"] == WAVE, "wave_id")
    for name, digest in data["files"].items():
        check(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, ("sha256", name))
    return "%d files" % len(data["files"])


if __name__ == "__main__":
    # Oracle-first sanity (rule 3): the local engine agrees with native/oracle.py at alpha=0.
    for V0 in ([1, 2, 3, 4], [1, 3, 4, 7], QUARTER, [1, 2, 3, 4, 5, 6, 7]):
        check(L_alpha(V0, [Z] * len(V0)) == oracle.exact_L(V0)[0], ("oracle exact_L", V0))
    print("pointwise fold lemma (grid points, equalities)", *s1_pointwise())
    print("fold tables (configurations, one-defect shifts tested)", *s2_fold())
    print("single-half-defect boxes (k, N, sets), none below 1/(k+1):", s3_cap_and_defect())
    print("collision-count minimality: random rational shifts", s4_collision())
    print("two-defect witness L({1,2,3,5};(1/12,0,1/12,0)) =", s5_two_defect())
    print("native claims", *merged_graph())
    print("manifest", manifest())
    print("WAVE 39B OK")
