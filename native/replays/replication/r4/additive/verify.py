"""Exact controls for L, S, T. The only imported project code is the shared oracle."""

import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import CANONICAL_SETS, exact_p_N

counts = Counter()


def check(truth, *context):
    if not truth:
        raise ValueError(context)


def primes_of(n):
    ans = []
    z = 2
    while z * z <= n:
        if n % z == 0:
            ans.append(z)
            while n % z == 0:
                n //= z
        z += 1
    if n > 1:
        ans.append(n)
    return tuple(ans)


def w(n, q):
    d = n - q
    return sum(F(2 * d, n * q * f) for f in range(d, n) if gcd(q, f) == 1)


def allocation(n, Q, H, k):
    """Exhaust finite allocations. Compare to independent marginal-savings enumeration."""
    prices = {q: w(n, q) for q in H}
    ps = {q: tuple(p for p in primes_of(Q) if q % p) for q in H}
    best = None
    greedy = None
    for S in combinations(H, k):
        cost = sum((prices[q] for q in S), F(0))
        cuts, choices = [], []
        for q in S:
            x = prices[q]
            options = [x]
            for p in ps[q][:k]:
                save = x * F(1, p)
                cuts.append(save)
                x -= save
                options.append(x)
            choices.append(options)
        val = cost - sum(sorted(cuts, reverse=True)[:k])
        greedy = val if greedy is None else min(greedy, val)
        for ix in product(*(range(len(row)) for row in choices)):
            if sum(ix) <= k:
                total = sum((row[t] for row, t in zip(choices, ix)), F(0))
                candidate = (total, S, ix)
                if best is None or candidate < best:
                    best = candidate
                counts["allocations"] += 1
    check(best[0] == greedy, "allocation", n, Q, H, k)
    return best


class Parts:
    """One representative per reflected piece. Evaluate one final speed in O(#pieces)."""

    def __init__(self, n, pieces):
        self.n = n
        self.pieces = tuple(pieces)
        D = lcm(n, *(x.denominator for ab in self.pieces for x in ab))
        self.D = D
        self.end = tuple((int(x * D), int(y * D)) for x, y in self.pieces)
        self.mass = F(2 * sum(b - a for a, b in self.end), D)

    def evaluate(self, v):
        D = self.D
        t = D // self.n
        span = D - 2 * t
        s = 0
        for a, b in self.end:
            u, x = divmod(v * a, D)
            z, y = divmod(v * b, D)
            s += (z - u) * span + min(span, max(0, y - t)) - min(span, max(0, x - t))
        return F(2 * s, D * v)

    def clip(self, v):
        n = self.n
        pieces = []
        for a, b in self.pieces:
            for i in range(v * a // 1, v * b // 1 + 1):
                start, stop = max(a, F(i * n + 1, n * v)), min(b, F(i * n + n - 1, n * v))
                if start < stop:
                    pieces.append((start, stop))
        out = Parts(n, pieces)
        check(out.mass == self.evaluate(v), "clip", self.n, v)
        return out

    def after(self, V):
        if not V:
            return self.mass
        rows = sorted(V)
        rest = self
        for v in rows[:-1]:
            rest = rest.clip(v)
        return rest.evaluate(rows[-1])

    def ceiling(self, budget):
        """If evaluating one row gives <=budget its speed is at most this."""
        n = self.n
        gap = self.mass * F(n - 2, n) - budget
        check(gap > 0, "height gap", n, self.mass, budget)
        return (F(4 * (n - 2) * len(self.pieces), n * n) / gap).__floor__()


class Race:
    def __init__(self, n, Q, H):
        self.n, self.Q, self.H = n, Q, tuple(sorted(H))
        self.L = n - min(H)
        check(4 * self.L < n and self.L > 0 and Q >= 1, "domain")
        self.fixed = [Q * i for i in range(1, n) if i not in H]
        cells = {}
        for q in self.H:
            d = n - q
            cells[q,] = []
            for f in range(d, n):
                if gcd(q, f) != 1:
                    continue
                h = (-pow(f, -1, q)) % q
                for j in range(Q):
                    lo = F(q * j + h, q * Q)
                    mid = lo + F(d, n * q * Q * f)
                    hi = lo + F(1, n * q * Q)
                    cells[q,].append((lo, mid))
                    if f in H and q < f:
                        cells.setdefault((q, f), []).append((mid, hi))
                        # Reflection changes the positive coordinate to f, and lift j to Q-1-j.
                        hp = (-pow(q, -1, f)) % f
                        base = F(f * (Q - 1 - j) + hp, f * Q)
                        check(
                            1 - hi == base + F(n - f, n * f * Q * q) and 1 - mid == base + F(1, n * f * Q),
                            "pair reflection",
                        )
                        counts["paired lifts"] += 1
        self.cells = {tag: Parts(n, x) for tag, x in cells.items()}
        self.all = Parts(n, [z for vals in cells.values() for z in vals])
        for tag, parts in self.cells.items():
            if len(tag) == 1:
                check(parts.mass == w(n, tag[0]), "w", tag)
            else:
                check(parts.mass < F(3, n * n), "pair mass")
        check(self.all.mass == exact_p_N(self.fixed, n), "fixed domain", n, Q, H)
        self.cache = {}

    def race(self, V, whole=True):
        key = tuple(sorted(V))
        if key in self.cache:
            return self.cache[key]
        n, Q = self.n, self.Q
        speeds = self.fixed + list(key)
        check(
            len(set(speeds)) == len(speeds) == n - 1 and all(self.legal(v) for v in V),
            "movers",
            n,
            Q,
            self.H,
            V,
        )
        costs = {tag: domain.after(key) for tag, domain in self.cells.items()}
        if whole:
            check(sum(costs.values()) == exact_p_N(speeds, n), "crosscheck", n, Q, self.H, V)
            counts["oracle full races"] += 1
        else:
            counts["extra tall races"] += 1
        self.cache[key] = costs
        return costs

    def legal(self, v):
        return type(v) is int and v > 0 and (v % self.Q != 0 or v >= self.n * self.Q)


def optimize(R, k, seed):
    """Exact unbounded 1 or 2 row search from a witness. No optimality assumed."""
    h = len(R.H)
    check(h in (1, 2) and sum(bool(v % R.Q) for v in seed) == k, "seed", k, seed)
    value = sum(R.race(seed).values())
    witness = tuple(sorted(seed))
    # At least one of the h rows must singly remove >= (start-value)/h.
    first = R.all.ceiling(R.all.mass - (R.all.mass - value) * F(1, h))
    last = branches = 0
    for u in range(1, first + 1):
        need = k - int(u % R.Q != 0)
        if not R.legal(u) or not 0 <= need < h:
            continue
        single = R.all.evaluate(u)
        if (R.all.mass - single) * h < R.all.mass - value:
            continue
        if h == 1:
            value, witness = min((value, witness), (single, (u,)))
            continue
        rest = R.all.clip(u)
        if need == 1 and u % R.Q == 0 and R.n == 2 * R.Q and primes_of(R.Q) == (R.Q,):
            # Every nonintegral row excludes exactly one lift almost everywhere.
            x = rest.mass * F(R.Q - 1, R.Q)
            check(all(rest.evaluate(t) == x for t in (1, 2, R.Q + 1, 10**80 + 1) if t % R.Q), "equal lifts")
            value, witness = min((value, witness), (x, (1, u)))
            counts["uniform lift branches"] += 1
            continue
        stop = rest.ceiling(value)
        last = max(last, stop)
        for v in range(1, stop + 1):
            if R.legal(v) and u != v and int(v % R.Q != 0) == need:
                branches += 1
                x = rest.evaluate(v)
                value, witness = min((value, witness), (x, tuple(sorted((u, v)))))
    check(value == sum(R.race(witness).values()), "optimum oracle", witness)
    print(
        "optimum N Q H k",
        R.n,
        R.Q,
        R.H,
        k,
        "price",
        value,
        "rows",
        witness,
        "bounds",
        first,
        last,
        "pair checks",
        branches,
    )
    return value


def tiny():
    examples = [
        (5, 2, (4,), [(16,), (1,)]),
        (6, 2, (5,), [(20,), (5,)]),
        (9, 2, (7, 8), [(28, 32), (7, 28), (1, 7)]),
        (9, 3, (7, 8), [(42, 48), (16, 42), (2, 7)]),
        (10, 5, (8, 9), [(80, 90), (1, 90)]),
        (11, 3, (9, 10), [(54, 60), (20, 54)]),
    ]
    for n, Q, H, seeds in examples:
        R = Race(n, Q, H)
        vals = [optimize(R, k, V) for k, V in enumerate(seeds)]
        for k, v in enumerate(vals):
            mk = allocation(n, Q, H, k)[0]
            err = (v - vals[0] - mk) * n * n
            check(-100 * k * R.L <= err <= 31 * k * R.L, "L1 true", n, Q, H, k)
            if k:
                print("true pi_k - pi_0 - M_k", n, Q, k, v - vals[0] - mk)
                if Q == 3 and k == 1:
                    check(v - vals[0] - mk == {9: -F(1, 2268), 11: F(2, 1485)}[n], "both signs")
        if n == 10:
            check(
                vals[1] == F(1094, 23625) < F(388, 7875) and counts["uniform lift branches"] > 0, "uniform"
            )
        if n == 5:
            check(vals[0] < sum(R.race([16]).values()), "doubles need not optimize")


def split(costs, S, mode):
    """Sum three disjoint portions. In the lower change D belongs to the middle."""
    A = B = C = F(0)
    for tag, c in costs.items():
        if len(tag) == 1 and tag[0] in S:
            A += c
        elif any(q in mode for q in tag):
            B += c
        else:
            C += c
    check(A + B + C == sum(costs.values()), "partition")
    return A, B, C


def ratio(v, Q):
    g = gcd(v, Q)
    return v // g, Q // g


@lru_cache(None)
def strips(R, q):
    n, Q = R.n, R.Q
    return Parts(n, ((F(t, q * Q), F(t * n + 1, q * Q * n)) for t in range(q * Q) if gcd(t, q) == 1))


@lru_cache(None)
def charge(R, v, q):
    n, Q = R.n, R.Q
    a, b = ratio(v, Q)
    U = strips(R, q)
    central = U.mass * min(F(1), F(b * q, a)) * F(1, b) if a % q == 0 else F(0)
    nonzero = U.mass - U.evaluate(v) - central
    check(0 <= nonzero <= F(12, n * n) and 0 <= central <= F(4, a), "charge", n, Q, v, q)
    counts["row strips"] += 1
    counts["nonzero costs"] += int(nonzero > 0)
    return central, nonzero


def assignments(R, V):
    H, n, Q = R.H, R.n, R.Q
    choices = []
    for v in V:
        a, b = ratio(v, Q)
        div = [q for q in H if a % q == 0]
        preferred = [q for q in div if b == 1 and 2 * (a // q) * (n - q) < n]
        check(len(preferred) <= 1, "preference")
        choices.append(preferred or div or [None])
        counts["multi-site rows"] += int(len(div) > 1)
        counts["boundary ell*d"] += int(any(b == 1 and 2 * (a // q) * (n - q) == n for q in div))
    for loc in product(*choices):
        assigned = dict(zip(V, loc))
        for v in V:
            off = sum(charge(R, v, q)[0] for q in H if q != assigned[v])
            check(off <= F(16 * R.L, n * n), "offsite", v, assigned)
            counts["offsite positive"] += int(off > 0)
        yield assigned


def select_integrals(R, at, zone, target):
    Q = R.Q
    orig = {v for v in at if v % Q == 0}
    chosen = set()
    for q in R.H:
        here = [v for v in orig if at[v] == q]
        if here and q not in zone:
            chosen.add(min(here))
        counts["repeated integral"] += int(len(here) > 1)
    check(len(chosen) <= target, "capacity")
    return orig, chosen


def fill(chosen, candidates, target):
    for v in sorted(set(candidates) - chosen):
        if len(chosen) < target:
            chosen.add(v)
    check(len(chosen) == target, "fill")


def protected(R, at, new, zone):
    # At every unchanged cell, even on pairs, any chosen coordinate gives this bound.
    gone = set(at) - new
    bill = F(0)
    for v in gone:
        for q in set(R.H) - zone:
            if at[v] == q:
                check(
                    v % R.Q == 0 and any(u <= v and at.get(u) == q and u % R.Q == 0 for u in new),
                    "unprotected",
                    v,
                    q,
                )
            c, z = charge(R, v, q)
            bill += z + (c if at[v] != q else 0)
    check(bill <= F(28 * len(gone) * R.L, R.n**2), "deletion")
    return bill


def costs(R, V):
    return R.race(V, whole=max(V) < 5000)


@lru_cache(None)
def opt(R, k):
    return allocation(R.n, R.Q, R.H, k)


def upper(R, at, k):
    n, Q, m = R.n, R.Q, len(R.H)
    M, S, J = opt(R, k)
    zone = set(S)
    orig, new = select_integrals(R, at, zone, m - k)
    check(len(orig) == m, "integral start")
    fill(new, orig, m - k)
    for q, j in zip(S, J):
        ps = [p for p in primes_of(Q) if q % p]
        for p in ps[:j]:
            v = Q * q // p
            check(v not in new and v % Q, "prime collision")
            new.add(v)
    fill(new, (1 + Q * i for i in range(2 * m + 1)), m)
    old = costs(R, orig)
    a, b, c = split(costs(R, new), zone, zone)
    check(a <= M and b <= F(3 * m * k, n * n), "L3 zone", R.H, at, k)
    check(c - split(old, zone, zone)[2] <= protected(R, at, new, zone), "L3 complement")
    check(a + b + c <= sum(old.values()) + M + F(31 * k * R.L, n * n), "L3")
    counts["upper"] += 1


def lower(R, at):
    n, Q, H, m = R.n, R.Q, R.H, len(R.H)
    k = sum(v % Q != 0 for v in at)
    M = opt(R, k)[0]
    old = costs(R, at)
    free = [q for q in H if all(at[v] != q or v % Q for v in at)]
    check(len(free) >= k, "not enough sites")
    for S in combinations(free, k):
        D = {at[v] for v in at if v % Q and at[v] is not None and at[v] not in S}
        union = set(S) | D
        a, b, c = split(old, S, union)
        strengthened = nonzero = integral = remote = F(0)
        for q in S:
            used = []
            for v in at:
                x, y = ratio(v, Q)
                center, nz = charge(R, v, q)
                nonzero += nz
                if y == 1:
                    if x % q == 0:
                        check(F(q, x) <= F(2 * (n - q), n), "unguarded integral", q, v)
                elif at[v] != q:
                    remote += center
                else:
                    p = primes_of(y)[0]
                    check(q % p, "ineligible")
                    used.append(p)
            counts["duplicated prime"] += int(len(used) > len(set(used)))
            integral += max((charge(R, v, q)[0] for v in at if v % Q == 0), default=F(0))
            strengthened += w(n, q) * prod(F(p - 1, p) for p in set(used))
        check(strengthened >= M and a >= strengthened - nonzero - integral - remote, "L4 pointwise")
        check(
            nonzero <= F(12 * m * k, n * n)
            and remote <= F(16 * R.L * k, n * n)
            and integral <= F(4 * R.L * k, n * n)
            and a >= M - F(32 * R.L * k, n * n),
            "L4 costs",
        )
        orig, new = select_integrals(R, at, union, m - len(union))
        doubles = {2 * q * Q for q in union}
        check(len(orig & doubles) <= len(D) and len(new | doubles) == len(new) + len(doubles), "L5 doubles")
        new |= doubles
        fill(new, orig, m)
        gone = set(at) - new
        check(len(gone) == k + len(D) - len(orig & doubles) <= 2 * k, "L5 changes")
        aa, bb, cc = split(costs(R, new), union, union)
        check(aa <= F(3 * R.L * len(union), n * n) and bb <= F(3 * m * len(union), n * n), "L5 zone")
        check(cc - c <= protected(R, at, new, union) <= F(56 * k * R.L, n * n), "L5 unchanged")
        check(aa + bb + cc <= a + b + c - M + F(100 * R.L * k, n * n), "L5 sum")
        counts["lower"] += 1
        counts["D existing double"] += int(bool(orig & doubles))
        counts["D full pressure"] += int(len(gone) == 2 * k and k > 0)
        counts["discarded positive D or pair"] += int(b > 0)


def directed():
    for n, Q, H, pool in [
        (5, 2, (4,), range(1, 26)),
        (9, 2, (7, 8), (1, 3, 5, 7, 9, 15, 21, 27, 49, 18, 20, 28, 32, 42, 48, 56, 112)),
        (9, 3, (7, 8), (1, 2, 7, 8, 16, 28, 56, 27, 36, 42, 48, 63, 72, 168)),
        (10, 2, (8, 9), (1, 9, 27, 20, 32, 36, 54, 90, 144)),
    ]:
        R = Race(n, Q, H)
        for tag, domain in R.cells.items():
            if len(tag) == 2:
                q, f = tag
                check((2 * f) % q != 0, "pair test setup")
                paid = domain.mass - domain.evaluate(2 * Q * f)
                check(paid == F(2, n * f) * (F(1, 2) - F(n - f, q)) > 0, "opposite central")
                counts["other-coordinate charges"] += 1
        for V in combinations((v for v in pool if R.legal(v)), len(H)):
            for at in assignments(R, V):
                if all(v % Q == 0 for v in V):
                    for k in range(len(H) + 1):
                        upper(R, at, k)
                lower(R, at)
    huge = 10**90 + 7
    for n, Q, H, lists in [
        (
            13,
            6,
            (10, 11, 12),
            [
                (120, 180, 144),
                (132, 198, 33),
                (198, 264, 33),
                (360, 33, 22),
                (60 * 6 * huge, 132, 144),
                (13 * huge, 33, 22),
            ],
        ),
        (13, 7, (10, 11, 12), [(60, 154, 168), (60, 20, 11), (420, 154, 210)]),
        (13, 17, (10, 11, 12), [(1, 60, 120), (60, 340, 374), (60 * huge, 340, 374)]),
        (14, 2, (11, 12, 13), [(143, 44, 52), (143, 11, 39), (286, 48, 52), (24 * 7, 44, 52)]),
        (
            17,
            12,
            (13, 14, 15, 16),
            [
                (78, 39, 26, 312),
                (78, 39, 26, 65),
                (468, 624, 336, 78),
                (312, 468, 336, 360),
                (78, 39, 336, 360),
                (78, 56, 312, 468),
            ],
        ),
    ]:
        R = Race(n, Q, H)
        for V in lists:
            for at in assignments(R, V):
                if all(v % Q == 0 for v in V):
                    for k in range(len(H) + 1):
                        upper(R, at, k)
                lower(R, at)
    for key in (
        "boundary ell*d",
        "other-coordinate charges",
        "duplicated prime",
        "D full pressure",
        "D existing double",
        "offsite positive",
        "repeated integral",
        "extra tall races",
    ):
        check(counts[key] > 0, "missing adversary", key)


def E(n, d):
    return sum(gcd(n - d, f) == 1 for f in range(d, (6 * d + 4) // 5))


def even_baseline(n, d):
    q = n - d
    return sum(F(2 * d - f, n * q * f) for f in range(d, 2 * d) if gcd(f, q) == 1)


def first_S(m, par):
    # Open right endpoint. To contain 36m+1 odd integers one needs width > 72m.
    lower = 360 * m + 1
    for n in range(7 * lower + 1, 7 * lower + 250):
        if n % 2 != par:
            continue
        chosen = [d for d in range(lower + (par - lower) % 2, (n - 1) // 7 + 1, 2) if E(n, d) > 36 * m]
        if len(chosen) >= m:
            return n, tuple(chosen[:m])
    raise ValueError(("no example", m, par))


def sharp():
    for n in (9, 11, 13):
        R = Race(n, 1, (n - 1,))
        p = optimize(R, 0, (2 * n - 2,))
        check((p < even_baseline(n, 1)) == (n == 13), "no E hypothesis")
    R = Race(32, 1, (30,))
    check(sum(R.race((60,)).values()) == sum(R.race((90,)).values()) == 0, "tie")
    for m in (1, 2, 3):
        for par in (1, 0):
            n, depths = first_S(m, par)
            H = [n - d for d in depths]
            print("first S1 m parity N depths E", m, par, n, depths, tuple(E(n, d) for d in depths))
            for d in depths:
                q = n - d
                check(q % 2 == 0 and 7 * max(depths) < n and E(n, d) > 36 * m, "S1 hypotheses")
                check(even_baseline(n, d) >= F(2 * E(n, d), 3 * n * n), "S2 saved term")
                for f in range(d, 2 * d):
                    if gcd(q, f) != 1:
                        continue
                    for e in depths:
                        for j in range(3):
                            # All possible contacts on these full cells, ignoring endpoints.
                            if (
                                (j * f - 2 * (d - e)) % q == 0
                                and (j * n - q) * f < 2 * (n - e) * d
                                and j * n + q > 0
                            ):
                                check(j == 0 and e == d, "foreign double")
                            counts["S1 congruences"] += 1
            order = sorted(H, key=lambda q: w(n, q))
            baseline = sum(even_baseline(n, n - q) for q in H)
            for k in range(m + 1):
                V = (
                    [2 * i for i in range(1, n) if i not in H]
                    + [4 * q for q in order[k:]]
                    + list(range(1, 2 * k, 2))
                )
                check(len(V) == len(set(V)) == n - 1 and sum(v % 2 for v in V) == k, "S2 movers")
                M = sum(w(n, q) for q in order[:k])
                # Certified mixed upper bound, without any finite optimizer assumption.
                upper_bound = M + sum(even_baseline(n, n - q) for q in order[k:])
                check(
                    baseline + M - upper_bound >= sum(F(2 * E(n, n - q), 3 * n * n) for q in order[:k]),
                    "S2",
                )
                counts["S2 budgets"] += 1
    # Finite examples in the longer family, with even N and no search over heights.
    for m in (1, 4, 9):
        L = 5004 * m
        n = 8 * L + 2
        good = [d for d in range(5000 * m, L + 1, 2) if 25 * E(n, d) >= d]
        check(len(good) >= m and all(E(n, d) > 36 * m and 100 * E(n, d) >= 3 * L for d in good), "S2 depth")
        print("long S2 m N qualifying", m, n, len(good))


def subsets(items):
    for t in range(len(items) + 1):
        yield from combinations(items, t)


@lru_cache(None)
def envelope(primes, nu):
    """Intersect all affine half-spaces, including all non-prefix choices."""
    lines = [(F(1) - len(S) * nu, prod((F(p - 1, p) for p in S), start=F(1)), S) for S in subsets(primes)]
    r = b = z = credit = F(0)
    used = set()
    for h, slope, S in lines:
        if h <= 0:
            continue
        lo, hi = F(0), F(h, slope)
        for h2, t, other in lines:
            if other == S:
                continue
            check(slope != t, "parallel prices")
            cross = F(h - h2, slope - t)
            if slope > t:
                hi = min(hi, cross)
            else:
                lo = max(lo, cross)
        if lo >= hi:
            continue
        check(S == primes[: len(S)] and all(p < 11 for p in S), "non-prefix or large choice", S)
        used.update(S)
        r += hi - lo
        b += len(S) * (hi - lo)
        z += slope * (hi**2 - lo**2)
        credit += 2 * h * (hi - lo) - slope * (hi**2 - lo**2)
    check(z == credit == r - nu * b and r >= 1, "integrals")
    return r, b, z, tuple(sorted(used))


def dual(g, odd):
    P = (2, 3, 5, 7, 11, 13) if g == 1 else (3, 5, 7, 11, 13)
    useful = (3, 5, 7) if odd or g == 2 else (2, 3, 5, 7)
    nu, r0, c0 = (
        (F(4865, 45992), F(15125, 11498), F(41127, 60500))
        if len(useful) == 3
        else (F(6415, 47571), F(10490170, 6992937), F(3024966, 5245085))
    )
    check(7 * nu < 1 < 11 * nu, "tail prime condition")
    # Tilt actual residue counts by reciprocal partial product. p=2 contributes to
    # the tilt for g=1 even when the allowed step is odd.
    period = prod(P)
    hist = Counter()
    for i in range(period):
        q = g * (period + 37 - i)
        eligible = tuple(p for p in P if q % p)
        hist[eligible] += 1
    normal = prod(1 + F(1, p * (p - 1)) for p in P)
    c_ratio = prod(1 + F(1, p * (p - 1)) for p in (2, 3, 5, 7, 11, 13)) * F(1, normal)
    check(c_ratio == F(1 if g == 1 else 3, 1 if g == 1 else 2), "tilt normalization")
    weights = {}
    for pattern in subsets(P):
        prob = F(hist[pattern], period) * prod(F(p, p - 1) for p in P if p not in pattern) * F(1, normal)
        check(prob == prod(F((p - 1) ** 2 if p in pattern else p, p * p - p + 1) for p in P), "tilt")
        weights[pattern] = prob
    check(sum(weights.values()) == 1, "law")
    z0 = None
    for omitted in (None,) + useful:
        R = B = Z = F(0)
        support = set()
        for pattern, prob in weights.items():
            available = tuple(p for p in pattern if (p != 2 or not odd) and p != omitted)
            r, b, z, used = envelope(available, nu)
            R += prob * r
            B += prob * b
            Z += prob * z
            support.update(used)
        if omitted is None:
            z0 = Z
            check(R == B == r0 and Z == R * (1 - nu) and support == set(useful), "two prices")
            CK = c_ratio * F(Z, R**2)
            check(CK == c_ratio * c0, "coefficient")
            print("dual g odd nu r=b CK required product", g, odd, nu, R, CK, prod(support))
        else:
            gap = c_ratio * F(z0 - Z, r0**2)
            check(gap > 0, "no strict gap", g, odd, omitted)
            print("  omit", omitted, "C times certified gap", gap)


def arithmetic():
    for g in (1, 2):
        for odd in (False, True):
            dual(g, odd)
        n = 19 * g
        H = tuple(n - g * i for i in range(1, 5))
        for Q in (1, 2, 3, 4, 6, 11, 105, 210, 2310, 2**70 * 3**50 * 5 * 7):
            for k in range(5 if Q > 1 else 1):
                M, S, J = allocation(n, Q, H, k)
                if Q == 210 and k == 2:
                    check(max(J) == 2 and set(S) != set(sorted(H, key=lambda q: w(n, q))[:k]), "pressure")
                    print("finite n Q M S rows", n, Q, M, S, J)
                if Q == 2**70 * 3**50 * 5 * 7:
                    check((M, S, J) == allocation(n, 210, H, k), "powers")
        n = 210 + g
        H = (210,)
        X = allocation(n, 210, H, 1)[0]
        Y = allocation(n, 2310, H, 1)[0]
        check(Y * 11 == X * 10 and X > Y, "11 useful at finite k")
    q, n, Q = 11, 13, 6
    R = Race(n, Q, (10, 11, 12))
    R.race((33, 11, 22))
    survive = F(sum(all((q * j + 1) % b for b in (2, 6, 3)) for j in range(Q)), Q)
    check(survive == F(1, 3) > F(5, 18), "shared divisibility")


def literal_dp(n, Q, H):
    """All lift divisibilities, including composite denominators and repetitions."""
    m = len(H)
    states = {(0, 0): F(0)}
    for q in H:
        masks = {0}
        for b in range(2, Q + 1):
            if Q % b == 0 and gcd(b, q) == 1:
                masks.add(sum(1 << z for z in range(0, Q, b)))
        union = {0}
        costs = []
        for j in range(m + 1):
            costs.append(w(n, q) * F(Q - max(t.bit_count() for t in union), Q))
            union = {x | y for x in union for y in masks}
        out = dict(states)
        for (s, r), value in states.items():
            for j in range(m - r + 1):
                key = (s + 1, r + j)
                v = value + costs[j]
                out[key] = min(v, out.get(key, v))
        states = out
    for k in range(m + 1):
        dp = min(states[k, r] for r in range(k + 1))
        check(dp == allocation(n, Q, H, k)[0], "literal DP", n, Q, H, k)
        counts["literal minima"] += 1


def harmonic():
    for g in (1, 2):
        for Q in (2, 4, 6, 12, 18, 25, 30, 60, 210):
            literal_dp(19 * g, Q, tuple(g * (19 - i) for i in range(1, 5)))
        for n in (64 * g, 105 * g, 211 * g):
            for k in (1, 3, 7):
                for i in range(1, 2 * k + 1):
                    q = n - g * i
                    beta = prod((F(p - 1, p) for p in primes_of(q)), start=F(1))
                    mark = prod(
                        (F(p - 1, p) for p in primes_of(n // g - i) if g == 1 or p != 2), start=F(1)
                    )
                    check(g * beta == mark, "parity normalization")
                    tail = sum((int(gcd(f, q) == 1) - beta) * F(1, f) for f in range(k, n))
                    check(abs(tail) <= F(2 ** len(primes_of(q)), k), "harmonic discrepancy")
                    counts["harmonic samples"] += 1


def extra():
    # Arbitrarily many lifts with more than one eligible original divisor.
    n, H = 9, (7, 8)
    unit = Race(n, 1, H).all.evaluate(14)
    for Q in (9, 27, 9**100):
        fixed = [Q * i for i in range(1, n) if i not in H]
        V = fixed + [14 * Q, 56]
        check(len(set(V)) == len(V) == n - 1 and gcd(Q, 56) == 1 and Q % n == 0, "high Q")
        # A full circle of Q equidistant lifts excludes 2Q/n points off endpoints.
        check(2 * (Q // n) * n == 2 * Q and all(56 % q == 0 for q in H), "many lifts")
        if Q < 100:
            check(exact_p_N(V, n) == unit * F(n - 2, n), "exact many lifts")
            counts["oracle full races"] += 1
        else:
            check(allocation(n, Q, H, 1)[0] == allocation(n, 3, H, 1)[0], "high Q price")
    # Small diagnostics for the auxiliary dense-terminal argument. For this finite
    # sample choose T bounded so the equality in the congruence is automatic.
    n, depths = 211, (1, 4, 6, 8, 9, 12)
    fixed = [q for q in range(1, n) if n - q not in depths]
    for T in (3, 5, 7):
        small = [T * (n - e) for e in depths]
        check(len(set(fixed + small)) == len(fixed + small) == n - 1, "dense movers")
        for d in depths:
            q = n - d
            short = F(4, 3 * T)
            U = Parts(n, ((F(h, q), F(h, q) + short * F(1, n * q)) for h in range(q) if gcd(h, q) == 1))
            for v in small + [10**80 + 1, 10**80 * q]:
                center = U.mass * min(F(1), F(q, v) * F(1, short)) if v % q == 0 else F(0)
                check(0 <= U.mass - U.evaluate(v) - center <= 12 * short * F(1, n * n), "short charge")
                counts["short charges"] += 1
            for f in range(d, (5 * d + 3) // 4):
                if gcd(q, f) != 1 or any(f % p == 0 for p in range(2, T + 1)):
                    continue
                h = (-pow(f, -1, q)) % q
                I = Parts(n, [(F(h, q) + F(2, 3 * n * q), F(h, q) + F(3, 4 * n * q))])
                for e in depths:
                    for t in range(2, T + 1):
                        check(I.evaluate(t * (n - e)) == I.mass, "reserved small interval")
                        counts["reserved contacts"] += 1


def main():
    for V, n in CANONICAL_SETS.values():
        check(0 <= exact_p_N(V, n) <= 1, "oracle")
    tiny()
    directed()
    sharp()
    arithmetic()
    harmonic()
    extra()
    for name, value in sorted(counts.items()):
        print(name, value)
    print("PASS")


if __name__ == "__main__":
    main()
