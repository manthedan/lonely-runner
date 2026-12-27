"""External finite checks and formal identities for the single-order argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle
import query_graph as graph

HERE = Path(__file__).resolve().parent


def check(ok, *why):
    if not ok:
        raise ValueError(why)


def hits(n, speeds, a, q, j=0, weak=False):
    # Evaluate the actual times before any reduction to affine lists.
    u, v = (a * j * n + 1, q * j * n) if j else (a, q)
    return {x for x in speeds if n * min(u * x % v, -u * x % v) < v + int(weak)}


def counts(n, speeds, k):
    miss = [0] * 6
    for q in range(1, 3 * n):
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            if q <= 2 * n:
                failed = int(not hits(n, speeds, a, q))
                miss[int(q > n)] += failed
                if q == k:
                    miss[5] += failed
            if q <= n:
                for j, i in ((1, 2), (3, 3)):
                    miss[i] += int(not hits(n, speeds, a, q, j))
            if q not in (n, 2 * n):
                miss[4] += int(not hits(n, speeds, a, q, weak=True))
    return miss


def trial(name, n, speeds, k):
    speeds = sorted(set(speeds))
    check(n < k < 2 * n and k % 2, name, k)
    record = counts(n, speeds, k)
    zero = oracle.exact_p_N(speeds, n) == 0
    print(name, n, len(speeds), max(speeds), k, int(k in speeds), *record, int(zero))
    return record, zero


def controls():
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(
            (oracle.exact_L(speeds)[0] <= F(1, n))
            == (oracle.exact_p_N(speeds, n) == 0),
            speeds,
        )
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    check(oracle.verify_f_kill_mass())
    check(oracle.verify_239_240_exact())
    check(oracle.verify_g2_barrier_exact())
    print("native controls", len(oracle.CANONICAL_SETS), "plus 1347, F_KILL, 239/240, G2")
    print("case n size H k selected_k misses_P1 P2 S1 S3 ordinary at_k zero_p")
    for g in [1, 2]:
        check(trial("grid" + str(g), 22, range(g, 23 * g, g), 43) == ([0] * 6, True))
    check(trial("1347", 5, [1, 3, 4, 7], 9) == ([4, 0, 4, 0, 0, 0], True))
    row, zero = trial("n22", 22, [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)], 43)
    check(row == [0, 0, 0, 0, 4, 0] and not zero)
    for m in range(1, 6):
        speeds = [*range(1, m), *range(4 * m + 1, 6 * m + 1)]
        row, zero = trial("3m", 3 * m, speeds, 6 * m - 1)
        check(row[:3] == [0] * 3 and row[3] > 0 and not zero)
    speeds = (set(range(1, 74)) - {70, 72}) | {140, 144}
    row, zero = trial("equality", 74, speeds, 139)
    check(row[0] > 0 and row[4] == row[5] == 0 and zero)
    # The translated set and reversed core from Sprint 5 traces/lower Step 4.
    row, zero = trial("translated", 48, range(49, 97), 89)
    check(row[:2] == [0, 0] and min(row[3:5]) > 0 and not zero)
    row, zero = trial("reversed", 48, [*range(1, 25), *range(25, 72, 2)], 89)
    check(row[1] == row[5] == 0 and min(row[0], row[4]) > 0 and not zero)
    for k in [5, 7, 11, 17, 23, 43, 59, 89]:
        n = (k + 1) // 2
        check(oracle.euler_phi(k) == k - 1 and gcd(k, 3 * n) == 1)
        row, zero = trial("3grid", n, range(3, 3 * n, 3), k)
        check(zero and row[4:] == [0, 0])
        check(sum(row[:2]) <= 3 * n and row[2] <= 3 * n and row[3] <= n)
        for j in [1, 3]:
            for q in range(1, n + 1):
                num = sum(3 * (j * n * a + 1) % (j * q) == 0 for a in range(q))
                check(num <= 3 // j)
    # A perfect list at one prime k with the B support confined to 2 mod 4.
    for k in (43, 113):
        n = (k + 1) // 2
        V = {k - x if x % 4 == 2 else x for x in range(1, n)}
        row, zero = trial("mixed", n, V, k)
        check(row[5] == row[1] == 0 and min(row[0], row[4]) > 0 and not zero)
        check(all(x in V or 2 * x in V for x in range(1, (n + 1) // 2)))
        check(all(y not in V and 2 * y not in V for y in range(n // 2 + 1, n) if y % 4 == 2))
    k = 113
    # A true D obstruction to reasoning from the starting bit B(h) alone.
    V = (set(range(1, 57)) - {8, 18, 22}) | {k - 8, k + 18, k - 22}
    row, zero = trial("intermediate", 57, V, k)
    check(row[5] == 0 and min(row[1], row[4]) > 0 and not zero)
    check(all(x in V or 2 * x in V for x in range(1, 57)))
    h, s = 22, 4
    check(k - h in V and k - h - 2 * s not in V and k - s not in V)
    for q, x, winner in [(105, 22, 105), (109, 22, 131), (109, 26, 26)]:
        check(hits(57, V, pow(x, -1, q), q) == {winner})
    print("intermediate D witness h=22, s=4, B(22)=1, B(30)=0, winners 105 131 26")


def finite_rows():
    counts_by_type = Counter()
    # Include the true caps and regions where both boundaries of a list matter.
    cases = [(n, c) for n in (21, 34, 59, 76) for c in (F(9, 4), F(5, 2), F(8, 3))]
    cases += [(n, F(299, 100)) for n in (1201, 2401, 10007)]
    for n, c in cases:
        H = int(c * n)
        V = set(range(1, H + 1))
        k = 2 * n - 1
        for x in range(1, min(9, (3 * n - H) // 3)):
            a = x - 1
            check(hits(n, V, a, x, 3) == {x, 2 * x})
            counts_by_type["shift"] += 1
            for q in range(3 * n - 6, 3 * n):
                if q - 2 * x <= H or gcd(q, x) > 1:
                    continue
                check(hits(n, V, pow(x, -1, q), q, weak=True) == {x, 2 * x})
                counts_by_type["upper"] += 1
        for y in range(n - 5, n):
            if 3 * y <= H:
                continue
            check(hits(n, V, 1, y) == hits(n, V, 1, y, weak=True) == {y, 2 * y})
            counts_by_type["lower"] += 1
        for t in range(0, min(9, (3 * n - H) // 3)):
            q = k - t
            samples = range(1, n + 2) if n < 100 else [1, 2, 7, n // 2, n - 2, n, n + 1]
            for h in samples:
                if gcd(h, q) > 1 or 2 * q - h <= H:
                    continue
                a = pow(h, -1, q)
                check(hits(n, V, a, q) == hits(n, V, a, q, weak=True))
                check(hits(n, V, a, q) == V & {h, q, k - (h + t), k + h - t})
                counts_by_type["core" if q + h > H else "extra"] += 1
                if h < t:
                    counts_by_type["reflected"] += 1
                if c == F(299, 100):
                    counts_by_type["C299"] += 1
        if n >= 100:
            continue
        # Empty, multiple and nonunit counts bound the exceptions to (2).
        for t in range(0, 9, 2):
            q = k - t
            if 3 * q <= 2 * H:
                continue
            for r in (0, 1, 2, 3):
                speeds = {x for x in V if x % 4 == r and x != q}
                used = set()
                missed = bad = 0
                for h in range(1, q // 2 + 1):
                    if gcd(h, q) != 1:
                        bad += 1
                        continue
                    a = pow(h, -1, q)
                    row = hits(n, speeds, a, q)
                    check(row == speeds & {h, q - h, q + h})
                    check(not used & row)
                    used |= row
                    missed += int(not row)
                    bad += int(len(row) != 1)
                units = oracle.euler_phi(q) // 2
                check(bad <= q // 2 - units + len(speeds) - units + 2 * missed)
                counts_by_type["defect"] += 1
    check(set(counts_by_type) == {"lower", "upper", "shift", "core", "extra", "C299", "reflected", "defect"})
    print("direct row checks", sorted(counts_by_type.items()))


def differences():
    # Derive a formal integer linear combination of (2) for each pair of steps.
    powers = (1, 2, 4, 8)
    pairs = [(d, e) for d, e in combinations(powers, 2) if e <= 4 * d]
    for bits in product([0, 1], repeat=4):
        if any(i and j for i, j in zip(bits, bits[1:])):
            continue
        absent = {d for d, v in zip(powers, bits) if v == 0}
        check(any({d, e} <= absent for d, e in pairs), bits)
    certificates = []
    for d, e in pairs:
        l = e - d
        check(24 % l == 24 % d == 24 % e == 0)
        coeff = Counter()
        terms = 0
        for j in range(0, 24, l):
            for step, sign in [(e, 1), (d, -1)]:
                for offset in range(step, 25, step):
                    i = j - d + offset
                    check(-8 <= i <= 56)
                    coeff["B", i + step] += sign
                    coeff["B", i] -= sign
                    coeff["D", i - step] += sign
                    coeff["D", i] -= sign
                    terms += 1
        check({k: v for k, v in coeff.items() if v} == {("B", 0): 1, ("B", 24): -2, ("B", 48): 1})
        certificates.append((d, e, terms))
    for x, y, z in product([0, 1], repeat=3):
        if x - 2 * y + z == 0:
            check(x == y == z)
    print("integer identities (d,e,terms)", certificates)

    # Enumerate the local one-winner bits at h-2s,...,h+2s.
    eligible = shielded = 0
    for a, b, x, y, z in product("ABD", repeat=5):
        if x != "B":
            continue
        for single, double in [(0, 0), (0, 1), (1, 0)]:
            if not (double or a == "D" or z == "B"):
                continue
            if not (single or b == "D" or y == "B"):
                continue
            if not (single or y == "A" or x == "D" or z == "B"):
                continue
            if a == b == "B":
                check(z == "B")
                eligible += 1
            if z != "B":
                shielded += 1
    check(eligible and shielded)
    check(8 * F(1, 100000) < F(1, 1000))
    check(24 * F(1, 1000) + F(1, 5) < 1 and F(20, 100000) < F(1, 1000))
    print("three-source cases", eligible, "lost if retaining only starting B", shielded)


def modular():
    tests = 0
    for k in range(15, 100, 2):
        for h in range(1, k - 4):
            for z in range(h + 4, k, 4):
                s = (z - h) // 2
                literal = [gcd(h, k - 2 * s), gcd(h, k - s), gcd(h + s, k - s)]
                projected = [gcd(h, k - z), gcd(h, 2 * k - z), gcd(h + k, k - z)]
                for i, v in enumerate(projected):
                    while v % 2 == 0:
                        v //= 2
                    check(literal[i] == v, h, z, k)
                tests += 1
    sieve = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        for k in [0, 1]:
            def allowed(h, z):
                s = (z - h) * pow(2, -1, p) % p
                return not ((h % p == 0 and k % p in (s, 2 * s % p)) or ((h + s) % p == 0 and k == s))
            for h, z in product(range(p), repeat=2):
                forbidden = set()
                if h == 0:
                    forbidden.update([k, 2 * k % p])
                if (h + k) % p == 0:
                    forbidden.add(k)
                if z == k:
                    forbidden.update([0, -k % p])
                if z == 2 * k % p:
                    forbidden.add(0)
                bad = {y for y in range(p) if not (allowed(h, y) and allowed(y, z))}
                check(bad == forbidden and len(bad) <= 4)
                if p == 3 and h == z and k:
                    check(h not in bad)
                if not allowed(h, z):
                    s = (z - h) * pow(2, -1, p) % p
                    check(z in (k, 2 * k % p) and s in (k, k * pow(2, -1, p) % p))
                sieve += 1
    check(1 - F(4, 5) >= (1 - F(1, 5)) ** 8)
    print("integer gcd triples", tests, "local sieve cases", sieve)

    survivors = []
    for bits in product([0, 1], repeat=12):
        L = {i for i, v in enumerate(bits) if v}
        if any((1 - r) % 12 in L or (1 - 2 * r) % 12 not in L for r in L):
            continue
        if any(gcd(r, u, 12) == 1 and (1 - r - u) % 12 not in L for r in L for u in L):
            continue
        check(not L or {3, 7, 11} <= L)
        check(all(r % 2 for r in L))
        survivors.append(tuple(sorted(L)))
    check(set(survivors) == {(), (3, 7, 11), (1, 3, 5, 7, 9, 11)})
    for k in range(24):
        if gcd(k, 24) > 1:
            continue
        for y in range(24):
            r = y * pow(k, -1, 12) % 12
            check((k - 2 * y) % 24 == ((1 - 2 * r) * k) % 24)
            if r == 3:
                check(gcd(k - 2 * y, 24) == 1)
    print("4096 residue sets, survivors before Step 11", sorted(survivors))


def tilings():
    samples = 0
    for g in [1, 2, 3]:
        for r in range(12):
            for u in (1, 5, 7, 11):
                # Every signed grid boundary has integral real coordinate.
                for real in (F(1, 2), F(3, 2)):
                    sheets = sum(
                        abs(real + 2 * j) < g and (r + j * u) % g == 0
                        for j in range(-3, 4)
                    )
                    check(sheets == 1)
                    samples += 1
    # Cylinder counting at a low cutoff h*n and exact grid centres.
    for M in [6, 30, 210]:
        for size in [9, 17, 32]:
            cutoff = M * size
            n = 5 * cutoff
            for g in [1, 2]:
                V = set(range(g, g * n + 1, g))
                low = range(M, cutoff, M)
                doubled = range(M, (cutoff + 1) // 2, M)
                check(all(x in V or 2 * x in V for x in doubled))
                for u in range(M):
                    if gcd(u, M) > 1:
                        continue
                    high = range(2 * n - cutoff + u, 2 * n, M)
                    check(len(V.intersection(low)) + len(V.intersection(high)) <= size)
                    check(2 * len(set(high) - V) >= len(doubled))
                    samples += 1
    print("signed grid and cylinder controls", samples)


def cards():
    claims, objects = graph.load_claims(), graph.load_object_ids()
    data = graph.parse_objects((HERE / "delta_objects.yaml").read_text())
    check(set(data) == {"objects", "counterexamples"} and data["counterexamples"] == [])
    for item in data["objects"]:
        graph.check_fields(item, {"id", "kind", "symbol", "definition", "status", "source"}, {"invariants"})
        check(item["status"] in graph.OBJECT_STATUSES[item["kind"]])
        check(item in graph.parse_objects((graph.DIR/'objects.yaml').read_text())['objects'] and item["id"].startswith("OBJ_S6_"))
    added = []
    for line in (HERE / "delta_claims.jsonl").read_text().splitlines():
        item = json.loads(line, object_pairs_hook=graph.unique_mapping)
        cid = item["id"]
        check(cid.startswith("THM_S6_") and claims[cid] == item and item["status"] == "AUDITED")
        for evidence in item["evidence_paths"]:
            check(evidence.startswith("native/replays/sprint6_missing/") or evidence == "native/blueprints/sprint6_missing.md")
            check(HERE.parents[2].joinpath(evidence).is_file(), evidence)
        added.append(cid)
    errors = graph.validate(claims, objects)
    check(not errors, errors)
    assurance = graph.compute_transitive_assurance(claims)
    for cid in added:
        check(assurance[cid] == ("unconditional", []))
    check(len(added) == len(data["objects"]) == 1)
    print("in-memory graph", added, "unconditional, one object")


if __name__ == "__main__":
    controls()
    finite_rows()
    differences()
    modular()
    tilings()
    cards()
