#!/usr/bin/env python3
"""Exact replay for Wave 48A. Integers and Fractions only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

HALF = F(1, 2)


def check(cond, info):
    if not cond:
        raise SystemExit(f"FAILED: {info}")


def dist(x):
    y = x % 1
    return min(y, 1-y)


def endpoints(speeds, shifts, d):
    """All ends of the closed good set {min >= d}. If that set is non-empty and proper, one end is good."""
    return {((s*d-a+i)/v) % 1 for v, a in zip(speeds, shifts) for i in range(v) for s in (1, -1)}


def good(speeds, shifts, t, d):
    return all(dist(v*t+a) >= d for v, a in zip(speeds, shifts))


def reaches(speeds, shifts, d):
    return any(good(speeds, shifts, t, d) for t in endpoints(speeds, shifts, d))


# ---------- Theorem 1 ----------

def ties(k, t):
    """Forced values of eps at time t: speed -> 0 or 1 (integer arithmetic)."""
    q, n, D = k+1, t.numerator, t.denominator
    out = {}
    for v in range(1, k+1):
        r = v*n % D
        r = min(r, D-r)
        if q*r < D:
            out[v] = 1
        elif q*(D-2*r) < 2*D:
            out[v] = 0
    return out


def certificate(q):
    """Times of the proof (each is also used after adding 1/2), with the tie sets that the proof states."""
    out = []
    if q % 2:
        out.append((1+F(1, 3*q), {1: 1, 2: 1}))
        r = pow(q-2, -1, 2*q)
        out.append((F(r, 2*q), {q-2: 1, 2: 0}))
        return out
    out.append((F(1, q), {q//2: 0}))
    if q % 4 == 2:
        return out
    if q % 8 == 4:
        x, y = q//4, q//2-1
        out.append((F(1, y), {y: 1, 2*y: 1}))
        out.append((F(pow(4, -1, x), x)+F(4, 3*q*q), {x: 1, 2*x: 1, q-2: 0}))
        return out
    x = q
    while x % 2 == 0:
        x //= 2
    out.append((F(1, x)+F(1, 3*x*q), {x: 1, 2*x: 1}))
    y = 2*x
    while 8*y <= q:
        out.append((F(1, 2*y)+F(1, 3*y*q), {y: 0, 2*y: 1}))
        y *= 2
    check(y == q//4, ("chain", q))
    out.append((F(2, q)+F(4, 3*q*q), {q//2: 1, q//4: 0, q-1: 1}))
    return out


def failing_assignment(tie_sets):
    """An assignment violating every tie set, or None (small DPLL)."""
    def go(sets, eps):
        if not sets:
            return eps
        rest = min(sets, key=len)
        for v, e in rest.items():
            new = []
            for s in sets:
                if v in s:
                    if s[v] != e:
                        continue
                    s = {a: b for a, b in s.items() if a != v}
                    if not s:
                        new = None
                        break
                new.append(s)
            # choose eps_v to violate this tie: value 1-e satisfies sets that force e
            flipped = []
            dead = False
            for s in sets:
                if v in s:
                    if s[v] == e:
                        continue
                    s = {a: b for a, b in s.items() if a != v}
                    if not s:
                        dead = True
                        break
                flipped.append(s)
            if not dead:
                found = go(flipped, {**eps, v: 1-e})
                if found is not None:
                    return found
        return None
    if any(not s for s in tie_sets):
        return None
    return go(list(tie_sets), {})


def half_consecutive(Q):
    for k in range(1, 5):
        for eps in product((0, 1), repeat=k):
            check(reaches(range(1, k+1), [F(e, 2) for e in eps], F(1, k+1)), ("small", k, eps))
    longest = 0
    for q in range(6, Q+1):
        cert = certificate(q)
        sets = []
        for t, stated in cert:
            now, later = ties(q-1, t), ties(q-1, t+HALF)
            check(now == stated, ("ties", q, t, now, stated))
            check(later == {v: e if v % 2 == 0 else 1-e for v, e in stated.items()}, ("half turn", q, t))
            sets += [now, later]
        check(failing_assignment(sets) is None, ("cover", q))
        longest = max(longest, len(sets))
        # negative control: the first time and its half turn are both needed when 4 | q
        if q % 4 == 0:
            bad = failing_assignment(sets[2:])
            check(bad is not None and all(any(bad.get(v) == 1-e for v, e in s.items()) for s in sets[2:]),
                  ("control", q))
    print("half starts on [k]: k<=4 exhaustive, certificates k=5..%d, at most %d times" % (Q-1, longest))
    for k in range(5, 13):
        T = [t+h for t, _ in certificate(k+1) for h in (0, HALF)]
        for eps in product((0, 1), repeat=k):
            a = [F(e, 2) for e in eps]
            check(any(good(range(1, k+1), a, t, F(1, k+1)) for t in T), ("brute", k, eps))
    print("half starts on [k]: direct distances for all 2^k starts, k=5..12")


def controls():
    V, B = (1, 2, 3, 4, 6, 9), {2, 3, 4, 6}
    a = [HALF if v in B else F(0) for v in V]
    check(not reaches(V, a, F(1, 7)), "six-speed half failure not seen")
    check(reaches(V, a, F(3, 22)), "six-speed value")
    check(not reaches(V, a, F(3, 22)+F(1, 10**6)), "six-speed value upper")
    check(not reaches((1, 2, 3, 4, 5), [F(0)]*5, F(1, 6)+F(1, 10**6)), "consecutive value")
    check(failing_assignment([{1: 1, 2: 0}, {1: 0}]) == {1: 1, 2: 1}, "solver control")
    check(failing_assignment([{1: 1}, {1: 0}]) is None, "solver control 2")
    print("negative controls: value 3/22 < 1/7 on the known failing half start")


def one_free_coordinate():
    n = 0
    for k in range(3, 7):
        for eps in product((0, 1), repeat=k):
            for j in range(k):
                for i in range(1, 10):
                    a = [F(e, 2) for e in eps]
                    a[j] += F(i, 20)
                    check(reaches(range(1, k+1), a, F(1, k+1)), ("fold", k, a))
                    n += 1
    print("Corollary 2: %d exact sample starts" % n)


# ---------- Theorem 3 ----------

def near(x, c, q):
    return dist(x-c) < F(1, q)


def exceptional(q, u, w, a, b):
    for (x, y, s, z) in ((u, w, a, b), (w, u, b, a)):
        if q % 4 == 0:
            if 2*x == q and 4*y in (q, 3*q) and near(s, HALF, q) and near(z, HALF, q):
                return True
            if 4*x == q and 4*y == 3*q and any(
                    near(s, F(e, 4), q) and near(z, F(e, 4), q) for e in (1, -1)):
                return True
        if q % 6 == 0:
            if 6*x == q and 6*y == 5*q and any(
                    near(s, F(e, 6), q) and near(z, F(e, 6), q) for e in (1, -1)):
                return True
            if 3*x in (q, 2*q) and 6*y in (q, 5*q):
                h = 1 if 3*x == q else -1
                g = 1 if 6*y == q else -1
                if any(near(s, F(r*h, 3), q) and near(z, F(-r*g, 6), q) for r in (1, -1)):
                    return True
    return False


def grid_times(Q):
    """All real a,b: the tests |a+n/q| < 1/q are constant on points j/q and on the open cells between them."""
    for q in range(6, Q+1, 2):
        bad = {}
        for x in range(1, q):
            bad[x] = [sum(1 << r for r in range(q)
                          if min((2*x*r+j) % (2*q), -(2*x*r+j) % (2*q)) < 2) for j in range(2*q)]
        full, n = (1 << q)-1, 0
        special = {q//2, q//4 if q % 4 == 0 else 0, 3*q//4 if q % 4 == 0 else 0} | (
            {q//6, q//3, 2*q//3, 5*q//6} if q % 6 == 0 else set())
        for u, w in combinations(range(1, q), 2):
            still = 0
            for x in range(1, q):
                if x not in (u, w):
                    still |= bad[x][0]
            for i in range(2*q):
                m = still | bad[u][i]
                for j in range(2*q):
                    fails = m | bad[w][j] == full
                    if fails or (u in special and w in special):
                        check(fails == exceptional(q, u, w, F(i, 2*q), F(j, 2*q)), ("grid", q, u, w, i, j))
                    n += fails
        check((n == 0) == (q % 12 in (2, 10)), ("class", q, n))
    print("Theorem 3: grid times classified for all real starts, even q=6..%d" % Q)


# ---------- Theorem 4 ----------

def inside(lo, hi, q):
    n = lo.numerator//lo.denominator
    return lo-n >= F(1, q) and hi-n <= 1-F(1, q)


def proof_pieces(q):
    """(u, w, centre a, centre b, time, a-offset interval, b-offset interval)."""
    e = F(1, q)
    full = (-e, e)
    out = []
    if q % 4 == 0:
        u, w = q//2, 3*q//4
        for r, part in ((1, (F(0), e)), (-1, (-e, F(0)))):
            out.append((u, w, HALF, HALF, F(r, w), part, full))
        out.append((u, q//4, HALF, HALF, 4*e+F(4, 3*q*q), full, full))
        for s in (1, -1):
            out.append((q//4, w, F(s, 4), F(s, 4), F(s, w), full, full))
    if q % 6 == 0 and q >= 12:
        w = 5*q//6
        for s in (1, -1):
            out.append((q//6, w, F(s, 6), F(s, 6), F(s, w), full, full))
            for u, h in ((q//3, 1), (2*q//3, -1)):
                out.append((u, w, F(s*h, 3), F(s, 6), F(s, w), full, full))
            out.append((2*q//3, q//6, F(-s, 3), F(-s, 6), F(-s, 2*q//3), full, full))
            out.append((q//3, q//6, F(s, 3), F(-s, 6), 6*e-F(2*s, q*q), full, full))
    return out


def two_displaced(Q):
    for q in range(8, Q+1, 2):
        seen = {}
        for u, w, a, b, t, da, db in proof_pieces(q):
            for v in range(1, q):
                if v not in (u, w):
                    check(dist(v*t) >= F(1, q), ("stationary", q, u, w, v))
            check(inside(u*t+a+da[0], u*t+a+da[1], q), ("first", q, u, w, t))
            check(inside(w*t+b+db[0], w*t+b+db[1], q), ("second", q, u, w, t))
            seen.setdefault((u, w, a % 1, b % 1), []).append(da)
        want = (4 if q % 4 == 0 else 0)+(10 if q % 6 == 0 else 0)
        check(len(seen) == want, ("cases", q, len(seen), want))
        for parts in seen.values():
            check(min(p[0] for p in parts) == -F(1, q) and max(p[1] for p in parts) == F(1, q), ("parts", q))
    a = [HALF if v in (2, 4) else F(0) for v in range(1, 8)]
    check(not any(good(range(1, 8), a, F(r, 8), F(1, 8)) for r in range(8)), "grid obstruction q=8")
    check(good(range(1, 8), a, F(25, 48), F(1, 8)), "off-grid witness q=8")
    n = 0
    for u, w in combinations(range(1, 6), 2):
        for i, j in product(range(24), repeat=2):
            s = [F(0)]*5
            s[u-1], s[w-1] = F(i, 24), F(j, 24)
            check(reaches(range(1, 6), s, F(1, 6)), ("five", u, w, i, j))
            n += 1
    print("Theorem 4: all exceptional cases on [k], even q=8..%d; %d sample starts at k=5" % (Q, n))


# ---------- Proposition 5 ----------

def bounded_spread(Q):
    n = 0
    for q in range(16, Q+1, 2):
        cases = []
        if q % 4 == 0:
            for r in (q//4, 3*q//4):
                cases.append((4, q//2, r, HALF, HALF, 1))
            for s in (1, -1):
                cases.append((4, q//4, 3*q//4, F(s, 4), F(s, 4), s))
        if q % 6 == 0:
            for s in (1, -1):
                cases.append((6, q//6, 5*q//6, F(s, 6), F(s, 6), s))
                for h, g in product((1, -1), repeat=2):
                    cases.append((6, h*q//3 % q, g*q//6 % q, F(s*h, 3), F(-s*g, 6), -s*g))
        for seed in range(12):
            A = q*(1+seed*seed)+3*seed+1
            V = {}
            for x in range(1, q):
                lifts = range(A+(x-A) % q, 3*A+1, q)
                V[x] = lifts[(seed*x*x+7*x+seed) % len(lifts)]
            for m, u, w, a, b, sign in cases:
                still = [V[x] for x in range(1, q) if x not in (u, w)]
                z = min(v for v in still if m*v % q == 0)
                check(max(V.values()) <= 3*z, ("spread", q))
                t = F(m, q)+F(sign, q*z)
                check(all(dist(v*t) >= F(1, q) for v in still), ("spread stationary", q, seed, u, w))
                for v, c in ((V[u], a), (V[w], b)):
                    check(inside(v*t+c-F(1, q), v*t+c+F(1, q), q), ("spread displaced", q, seed, u, w))
                n += 1
    print("Proposition 5: %d exceptional cases on lifted systems, even q=16..%d" % (n, Q))


# ---------- Proposition 6 ----------

def classes():
    n = 0
    for q in (6, 10, 14):
        for m in range(40):
            V = [i+q*(m*i*i % 7) for i in range(1, q)]
            for t in (F(1, q), F(1, q)+HALF):
                for v in V:
                    d = dist(v*t)
                    if v % q != q//2:
                        check(F(1, q) <= d <= HALF-F(1, q), ("6a", q, v))
            w = V[q//2-1]
            check({dist(w*F(1, q)), dist(w*(F(1, q)+HALF))} == {F(0), HALF}, ("6a tie", q, w))
            n += 1
    for V in combinations(range(1, 15), 5):
        if any(v % 6 == 0 for v in V) or sum(v % 3 == 0 for v in V) > 1:
            continue
        for eps in product((0, 1), repeat=5):
            a = [F(e, 2) for e in eps]
            check(any(good(V, a, t, F(1, 6)) for t in (F(1, 3), F(5, 6))), ("6b", V, eps))
        n += 1
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        most = max(sum(min((3*(2*i)+3*c) % (6*p), -(3*(2*i)+3*c) % (6*p)) < p for i in range(p))
                   for c in range(2))
        check(most <= -(-p//3) and 2*(-(-p//3)) < p, ("6c", p, most))
    for V in ((1, 2, 3, 6, 9), (1, 4, 3, 6, 12), (1, 2, 5, 10, 15), (2, 3, 5, 10, 20), (1, 3, 7, 14, 21)):
        for m in range(60):
            a = [F((m*(3*i+1)+i*i) % 17, 17) for i in range(5)]
            check(reaches(V, a, F(1, 6)), ("6c", V, a))
            n += 1
    a = [F(i, 17) for i in (0, 8, 9, 7, 2)]
    check(not reaches((1, 2, 3, 4, 5), a, F(1, 6)) and reaches((1, 2, 3, 4, 5), a, F(11, 68)), "6c control")
    print("Proposition 6: %d exact cases, plus the failing start on [5] with value 11/68" % n)


if __name__ == "__main__":
    half_consecutive(400)
    controls()
    one_free_coordinate()
    grid_times(30)
    two_displaced(120)
    bounded_spread(60)
    classes()
    print("ALL CHECKS PASSED")
