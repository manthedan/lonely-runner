"""Finite arithmetic checks for the joint action, sparse elections and packet marks."""
try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    import os
    import sys
    from pathlib import Path
    sys.path.insert(0, os.path.relpath(Path(__file__).parents[2]))
    import oracle

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def check(ok, *why):
    if not ok:
        raise ValueError(why)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    return a * b // gcd(a, b)


def mul(values):
    out = 1
    for v in values:
        out *= v
    return out


def screens():
    # The two difference boxes of EX_W32A_SHEAR.
    lo, hi, dz, c = F(99, 500), F(101, 500), F(1, 50), F(2, 5)
    check(0 < lo < hi < c and dz < 1 < 6*lo-dz and hi+c*(6*hi+dz) < 1)
    for n in (5, 10, 15):
        chart = [n*i for i in range(1, 2*n//5+1)]
        block = [n*n+1+n*i for i in range(1, 3*n//5+1)]
        joint = oracle.exact_p_N(chart+block, n)
        check(0 < 2*joint < oracle.exact_p_N(chart, n)*oracle.exact_p_N(block, n))
    # EX_W76E_GATE_JOINING. Only j=0 of the matching correction can give a void.
    signed = (1, -3, 3, -1)
    check([sum(w*j**r for j, w in enumerate(signed)) for r in range(4)] == [0, 0, 0, -6])
    eps = F(1, 10**7)
    core = {d: [] for d in (1, 2, 3)}
    for j, n in product(range(1, 37), range(36)):
        gates = {d for d in core if j <= 12*d and n % d == 0}
        for d in core:
            if gates == set(core)-{d}:
                core[d].append((j, n))
    check([len(core[d]) for d in core] == [72, 72, 144])
    coeff = []
    for d in (1, 2):
        loc = core[d]
        hits = sum(12*d < j <= 18*d and n % (6*d) == 0 for j, n in loc)
        check(all(j <= 36 and n % 3 == 0 for j, n in loc))
        coeff.append(eps*F(hits, len(loc)))
    check(coeff == [F(1, 20000000), 0], coeff)
    # Positive chart multiplier H_1 F_2. Every other line would have determinant <1.
    x, z = F(1, 25), F(4, 5)
    check(x < F(1, 20) < 2*x and z < 1 and 2*x+z*F(1, 20) < 1)
    print("Screens passed. Mixed fringe coefficients per H1 F2 and H2 F4:", *coeff)


def controls():
    check(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact())
    check(oracle.verify_g2_barrier_exact() and oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    data = oracle.CANONICAL_SETS
    check(oracle.verify_packet_actions(data, oracle.exact_k_eff)[-1] > 0)
    check(oracle.verify_packet_prefix(data)[1] > 0)
    for v, n in data.values():
        check(0 <= oracle.exact_p_N(v, n) <= 1 and 1 <= oracle.exact_k_eff(v) <= n)
    print("Oracle controls and packet actions passed on", len(data), "canonical lists")


def transform(letter, clock):
    v, n, x = letter
    d, b, u = clock
    if (n+b*v) % d:
        return None
    return v, (n+b*v)//d, (x-u)*F(1, d)


def compose(first, second):
    d, b, u = first
    e, c, w = second
    return d*e, b+d*c, u+d*w


def actions():
    clocks = [(d, b, F(j, 5)) for d in (1, 2, 3, 6) for b, j in ((0, 0), (1, 2), (-2, -3))]
    tests = 0
    for a, b in product(clocks, repeat=2):
        for v, n in product((2, 3, 5, 7), range(-6, 7)):
            N, B, t = 17, 4, F(3, 11)
            letter = (v, n, N*B*(F(n, v)-t))
            move = transform(letter, a)
            direct = transform(letter, compose(a, b))
            check((None if move is None else transform(move, b)) == direct)
            if direct is not None:
                d, k, u = compose(a, b)
                target = (t+k+u*F(1, N*B))*F(1, d)
                check(direct[2] == N*B*(F(direct[1], v)-target))
            tests += 1
    for h in (1, 2, 3, 4):
        primes = (2, 3, 5, 7)[:h]
        box = {mul(p**k for p, k in zip(primes, ks)) for ks in product(range(h+1), repeat=h)}
        check(len(box) == (h+1)**h)
        H = max(box)*h
        for exps in product(range(3), repeat=h):
            e = mul(p**k for p, k in zip(primes, exps))
            common = len(box & {d*e for d in box})
            check(common == mul(max(0, h+1-k) for k in exps))
            check(1-F(common, len(box)) <= F(sum(exps), h+1))
        check(max(F(d, H) for d in box) == F(1, h))
    print(tests, "joint compositions and four prime boxes passed")


def mask_gap(mask):
    # A residue-zero prefix of length c*m covers rays of length <=c via k=m.
    m = len(mask)
    c = mask[0][0][1]*F(1, m)
    end = max(b for row in mask.values() for _, b in row)
    for u in range(1, m+1):
        if gcd(u, m) != 1:
            continue
        covered = c
        for a, b in sorted((x*F(1, k), y*F(1, k))
                           for k in range(1, end//c+1)
                           for x, y in mask[k*u % m]):
            if a > covered:
                break
            covered = max(covered, b)
        if covered < 1:
            return True
    return False


def frames():
    for m in (2, 6, 30):
        prefix = {r: [] for r in range(m)}
        prefix[0] = [(F(0), F(1))]
        check(mask_gap(prefix))
        mask = {r: [(F(0), F(1))] if gcd(r, m) == 1 else [] for r in range(m)}
        mask[0] = [(F(0), F(1, 10))]
        check(not mask_gap(mask))
        for r in mask:
            if gcd(r, m) == 1:
                mask[r] = [(F(0), F(9, 10))]
        check(mask_gap(mask))
        for A, B in product(range(m), repeat=2):
            if gcd(gcd(A, B), m) == 1:
                check(any(gcd(A+k*B, m) == 1 for k in range(m)))
    # M=6, only residue zero up to 1/10 and the units through 1.
    # The vertical primitive has horizontal residue 2, height 4/5.
    check(F(5, 4) > 1 and 2*F(4, 5) > 1 and gcd(2, 6) != 1)
    check(6*2 % 6 == 0 and 6*F(4, 5) < 6)
    # Vertical patch for centered and dependent offset layers.
    a, tau = F(4, 5), F(-1, 40)
    for k, upper in enumerate((F(9, 20), F(3, 5), F(7, 10))):
        check(k*tau <= 0 and a+k*tau > upper and (k == 0 or k*tau < 0))
    for d in range(1, 19):
        for n in range(-d, d+1):
            if n and n % d == 0:
                check(abs(n)*F(1, a) > d)
    check(sum(F(1, j*j) for j in range(1, 11))+F(1, 10) < F(9, 5))
    check(F(8195, 5184) < F(8, 5) < F(809, 500))
    print("Ray, finite-level, dependent offset and two-gate boundary tests passed")


def sparse_elections():
    # At a common center keep just the least transformed speed.
    # Compare against the exact valuation tests for all assignments of two roles.
    speeds = (6, 8, 9, 12, 15)
    primes, r, L = (2, 3), (2, 3), 36
    tested = 0
    for i in range(2):
        for v in speeds:
            q = L*v//r[i]
            good = sum(all(n % p for p in primes) for n in range(q))
            check(F(good, q*r[i]) == F(1, r[i])*mul(1-F(1, p) for p in primes))
    # At original centers 1/4 and 1/5 only labels 8, 12 and 15 are visible.
    centers = F(1, 4), F(1, 5)
    visible = {v for v in speeds if any((v*x).denominator == 1 for x in centers)}
    check(visible == {8, 12, 15} and abs(centers[0]-centers[1])*max(speeds) < 1)
    theta, retained = F(1, 8), F(0)
    for roles in product((-1, 0, 1), repeat=len(speeds)):
        selected = {v: i for v, i in zip(speeds, roles) if i >= 0}
        containing = []
        for v, i in selected.items():
            q = L*v//r[i]
            containing.extend([q, q//2, q//3])
        if selected.get(8) == 0 and selected.get(15) == 1:
            pair = True
            for pos in centers:
                match = [a for a in containing if (pos*F(a, L)).denominator == 1]
                q = L*pos.denominator
                pair = pair and match.count(q) == 1 and min(match) == q
            if pair:
                retained += theta**len(selected)*(1-2*theta)**roles.count(-1)
            else:
                check(12 in selected)
        for v, i in selected.items():
            q = L*v//r[i]
            for n in range(q):
                # n/q is the source center at T=t/L.
                target = all(n % p for p in primes)
                eligible = [a for a in containing if a*n % q == 0]
                won = eligible.count(q) == 1 and min(eligible) == q
                check(not won or target)
                if len(selected) == 1:
                    check(won == target)
                if target and not won:
                    check(any(w != v and L*w*n % q == 0 for w in selected))
                tested += 1
    check(theta**2*(1-2*theta)**(len(visible)-2) <= retained < theta**2, retained)
    for J, theta in product(range(2, 21), (F(1, 50), F(1, 100))):
        check((1-2*theta)**J >= 1-2*theta*J)
    print(tested, "scaled elections checked, simultaneous retention", retained)


def center_count(speeds):
    return len({F(k, v) for v in speeds for k in range(v)})


def defect(speeds, d, e):
    L = lcm(d, e)
    both = {v*(L//t) for v in speeds for t in (d, e)}
    return F((L//d + L//e - 1)*center_count(speeds)-center_count(both), L)


def marks():
    count = 0
    for size in range(1, 4):
        for speeds in combinations(range(1, 9), size):
            for d, e in combinations(range(1, 7), 2):
                L = lcm(d, e)
                positions = {F(k, v) for v in speeds for k in range(L*v)}
                hits = Counter()
                bad = 0
                for pos in positions:
                    ns = [int(pos*v) for v in speeds if (pos*v).denominator == 1]
                    flags = {t for t in (d, e, L) if any(n % t == 0 for n in ns)}
                    bad += int(d in flags and e in flags and L not in flags)
                    hits.update(flags)
                check(F(bad, L) == defect(speeds, d, e))
                check(all(hits[t]*t == len(positions) for t in (d, e, L)))
                count += 1
    check(defect((2, 3), 2, 3) == F(1, 3))
    # Complete local valuation arrays modulo 12.
    ds = (1, 2, 3, 4, 6, 12)
    for n in range(1, 1 << len(ds)):
        words = [a for j, a in enumerate(ds) if n & (1 << j)]
        flags = {d for d in ds if any(a % d == 0 for a in words)}
        closed = all(lcm(d, e) in flags for d, e in product(flags, repeat=2))
        maximal = [a for a in words if all(a % b == 0 for b in words)]
        check(closed == bool(maximal))
        if closed:
            for d in flags:
                divided = {a//d for a in flags if a % d == 0}
                check(divided == {t for t in ds if maximal[0] % (t*d) == 0})
    print(count, "center defects and 63 mark arrays passed")


def cube():
    pairs = ((47, 31), (61, 41))
    vertices = {}
    for bits in product((0, 1), repeat=2):
        v = (2+bits.count(0) % 2)*mul(p[i] for p, i in zip(pairs, bits))
        vertices[bits] = v
    kept = {s: v for s, v in vertices.items() if v >= 5600}
    check(sorted(kept.values()) == [5673, 5734, 5781])
    lower = F(0)
    for i, (p, q) in enumerate(pairs):
        z = kept[0, 0]//(2*p)
        neighbor = tuple(int(j == i) for j in range(2))
        check(kept[neighbor] == 3*q*z and gcd(z, 6) == 1)
        for a in range(6*z):
            if gcd(a, 6*z) != 1:
                continue
            ns = [v*a//z for v in kept.values() if v*a % z == 0]
            check(sorted(ns) == sorted((2*p*a, 3*q*a)) and all(n % 6 for n in ns))
        lower += F(oracle.euler_phi(z), 3)
    check(defect(kept.values(), 2, 3) >= lower > 0)
    check(oracle.exact_k_eff(kept.values()) >= len(kept)*(1-sum(F(1, q) for p, q in pairs)))
    check(F(49, 50)*F(1, 6*1600) > F(1, 20000))
    # Lower exponential polynomial, no numerical approximation.
    m = F(39, 20)
    series = sum(m**k*F(1, mul(range(1, k+1))) for k in range(6))
    check(2-F(34, 3)*F(1, series) > F(1, 3)+F(1, 400))
    for j in range(5):
        check(j*j-5*j+6 == (6, 2, 0, 0, 2)[j])
    print("Thin slice", sorted(kept.values()), "split rate at least", lower, "and burst bound passed")


def recurrence():
    # A finite density-to-progression check and the disjoint shell condition.
    aps = [(i, i+r, i+2*r) for i in range(9) for r in range(1, 5) if i+2*r < 9]
    for a in combinations(range(9), 6):
        check(any(set(row) <= set(a) for row in aps))
    for eps in (F(1, 10), F(1, 20), F(1, 24)):
        base = 3*eps.denominator
        for i, j in combinations(range(6), 2):
            check(eps*base**j > 2*base**i)
    print("Recurrence and shell separation checks passed")


if __name__ == "__main__":
    screens()
    controls()
    actions()
    frames()
    sparse_elections()
    marks()
    cube()
    recurrence()
