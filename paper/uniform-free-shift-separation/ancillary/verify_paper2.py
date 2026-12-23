#!/usr/bin/env python3
"""Exact finite checks for Uniform separation for runners with a free common shift.

Run with python3 -OB verify_paper2.py (Python 3.9+, standard library only).
The residue trees and witnesses implement Section 4 and Appendix B. The
argument extending their finite tests to arbitrary diameters is in the text.
All arithmetic uses integers, fractions, or pairs representing Q(sqrt(2)).
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd, lcm, prod


def require(ok, message):
    # An explicit exception: unlike an assert statement, it survives python3 -O.
    if not ok:
        raise SystemExit("FAILED: " + message)


def norm(x):
    x %= 1
    return min(x, 1 - x)


# ------------------------------------------------------------- introduction
def shifted_witness():
    """Speeds 1,...,5 with phases (0,46,38,47,72)/94."""
    V, A, Q = (1, 2, 3, 4, 5), (0, 46, 38, 47, 72), 94
    # Candidates for a maximum: one distance peaks, or two agree, which means
    # v t + a = +-(w t + b) mod 1.
    times = set()
    for i, (v, a) in enumerate(zip(V, A)):
        for w, b in list(zip(V, A))[i:]:
            for sign in (1, -1):
                d = v - sign * w
                if d:
                    times.update(F(sign * b - a + Q * n, Q * d) % 1 for n in range(abs(d)))
    best = max(min(norm(v * t + F(a, Q)) for v, a in zip(V, A)) for t in times)
    require(best == F(15, 94) and best < F(1, 6), "shifted witness")
    return f"max_t min_i ||v_i t + alpha_i|| = {best} < 1/6"


# --------------------------------------------------------------- Independent progression checks
def mesh_gap(V, A, Q):
    """Largest gap over all times of {A[i]/Q + V[i]*t} on R/Z."""
    M = 420 * Q                      # 420 = lcm(1,...,7)
    a = [420 * x for x in A]
    times = set()
    for i, j in combinations(range(len(V)), 2):
        d = V[i] - V[j]
        for q in range(abs(d)):
            num = a[j] - a[i] + q * M
            require(num % d == 0, "collision time on the mesh")
            times.add((num // d) % M)
    best = 0
    for t in times:                  # all collision times
        p = sorted((x + v * t) % M for x, v in zip(a, V))
        g = max([y - x for x, y in zip(p, p[1:])] + [M - p[-1] + p[0]])
        best = max(best, g)
    return F(best, M)


def six_upper():
    value = mesh_gap([0, 1, 2, 3, 4, 5], [0, 2, 5, 19, 9, 0], 35)
    require(value == F(16, 35) and 3 * value == F(48, 35), "six-offset upper witness")
    return f"largest gap {value}, hence a_6 <= {3 * value}"


def six_grid():
    V, n = [0, 1, 2, 3, 4, 5], 8
    low = min(mesh_gap(V, [0] + [2 * j + 1 for j in c] + [0], 2 * n)
              for c in product(range(n), repeat=4))
    require(low == F(15, 32) and low >= F(101, 300) + F(1, n), "grid check")
    return f"minimum over {n ** 4} centres is {low} >= 101/300 + 1/8"


# ------------------------------------------------------- six runners: colours
def colour_lemma():
    """Without a full class and with sizes summing to at most 4, some
    translate leaves a colour uncarried."""
    subsets = [frozenset(c for c in range(3) if mask >> c & 1) for mask in range(8)]
    cases = 0
    for C in product(subsets, repeat=3):
        if max(map(len, C)) == 3 or sum(map(len, C)) > 4:
            continue
        require(any(all((c - m * r) % 3 not in C[r] for r in range(3))
                    for m in range(3) for c in range(3)), "colour lemma")
        cases += 1
    types = {tuple(sorted((x, y, 6 - x - y), reverse=True))
             for x in range(7) for y in range(7 - x)}
    require(types == {(6, 0, 0), (5, 1, 0), (4, 2, 0), (4, 1, 1), (3, 3, 0), (3, 2, 1), (2, 2, 2)},
            "class sizes")
    return f"{cases} colour patterns, {len(types)} class types"


def colour_margins():
    e = F(1, 300)
    w0, b = F(1, 3) + e, F(1, 3) - e
    require(3 * w0 == F(101, 100) and F(2, 5) > w0, "type (5,1)")
    require(1 + 5 * 18 * e < 2, "types (4,2) and (4,1,1)")
    # Lemma on triples: ceil(H/3)/H <= 1/2 for H >= 2, since (H+2)/(3H) <= 1/2 for H >= 4.
    require(all(2 * ((H + 2) // 3) <= H for H in range(2, 5)) and 2 * (4 + 2) <= 3 * 4,
            "triple lemma")
    require(F(2, 3) + 18 * e < 1, "type (3,3)")
    # Type (3,2,1): floor(bH)/H >= 1/7 for H >= 4, and b - 1/H >= 1/7 from H = 7 on.
    require(9 * e == F(3, 100), "core probability")
    require(all(b * H // 1 * 7 >= H for H in range(4, 7)) and b - F(1, 7) >= F(1, 7), "H >= 4")
    require(3 * b * b * F(1, 7) > 9 * e, "type (3,2,1), H >= 4")
    require(b * b * (1 - F(3 * e, 2 * b)) > 9 * e, "type (3,2,1), H = 3")
    require(0 < F(1, 2) - b < b and F(3, 2) * (2 * b - F(1, 2)) ** 2 > 9 * e,
            "type (3,2,1), H = 2")
    # Type (2,2,2).
    require(9 * (2 * w0 - w0 * w0) - 5 == 12 * e - 9 * e * e, "expected gain")
    require(24 * e - 18 * e * e < F(2, 25), "Fourier threshold")
    return "margins with e = 1/300 for all class types"


def pi_bound():
    """pi < 22/7: integrate x^4(1-x)^4/(1+x^2) = q(x) - 4/(1+x^2) over [0,1]."""
    q = [4, 0, -4, 0, 5, -4, 1]                      # 4 - 4x^2 + 5x^4 - 4x^5 + x^6
    p = [0] * 9
    for i, c in enumerate(q):
        p[i] += c
        p[i + 2] += c
    p[0] -= 4
    require(p == [0, 0, 0, 0, 1, -4, 6, -4, 1], "division identity")
    require(sum(F(c, i + 1) for i, c in enumerate(q)) == F(22, 7), "integral of q")
    return "0 < integral = 22/7 - pi"


# Moduli of Fourier terms are stored as coefficients of 1/pi^2. If c > 0 and
# pi < 22/7, then c/pi^2 > 49c/484.
def exceeds(c):
    return c * F(49, 484) > F(2, 25)


def term(m, n):
    """3 sigma(n) sigma(m-n) in units of 1/pi^2, for 3 | m and (m,n) != (0,0)."""
    require(m % 3 == 0 and (m or n), "term")
    # |sin(pi n/3)|^2 is 0 or 3/4, and it is the same for n and m-n. If 3 | n,
    # then n and m-n are multiples of 3, not both 0, and sigma vanishes on one.
    return F(9, 4 * abs(n * (m - n))) if n % 3 else F(0)


def fourier_exclusion():
    # Steps 1 and 2.
    require(term(0, 1) == F(9, 4) and exceeds(term(0, 1)), "smallest difference attained once")
    require(term(0, 2) * 4 == term(0, 1) and exceeds(term(0, 1) - 2 * term(0, 2)),
            "smallest difference attained twice")
    lead = term(3, 1)
    require(lead == term(3, 2) == F(9, 8) and exceeds(lead), "residues attained once")

    # Step 3. Starts 0, g1, g1+g2 in different classes modulo 3. The pair with
    # start a' contributes n' = n + a - a' at the frequency (3, 3(a+n)).
    def margin(starts, a, n):
        others = [n + a - x for x in starts if x != a]
        return lead - sum(term(3, k) for k in others)

    require(exceeds(F(3, 4) * lead), "quarter rule")
    # n(n-3) grows away from [0,3], so 1/14 bounds every term with n' <= -4 or n' >= 7.
    require(term(3, -4) == term(3, 7) == lead * F(1, 14) and F(2, 14) < F(1, 4), "large steps")
    survivors = []
    for g1, g2 in product(range(1, 41), repeat=2):
        starts = (0, g1, g1 + g2)
        if len({x % 3 for x in starts}) < 3:
            continue
        if not any(exceeds(margin(starts, a, n)) for a, n in ((starts[0], 1), (starts[2], 2))):
            survivors.append((g1, g2))
    require(survivors == [(1, 1), (2, 2)], "reduction to two sets")

    # Frequency (3,15) for the starts 0,2,4, that is, V = {0,2,3,4,5,7}.
    starts = (0, 2, 4)
    require({x + y for x in starts for y in (0, 3)} == {0, 2, 3, 4, 5, 7}, "excluded set")
    indices = [F(15 - 3 * x, 3) for x in starts]
    require(indices == [5, 3, 1], "indices at (3,15)")
    require(term(3, 3) == 0 and term(3, 5) == lead * F(1, 5), "relative sizes at (3,15)")
    bound = margin(starts, 4, 1)
    require(bound == F(9, 10) and exceeds(bound), "frequency (3,15)")
    require({x + y for x in (0, 1, 2) for y in (0, 3)} == set(range(6)), "remaining set")
    return "(g1,g2) = (2,2) excluded at (3,15): modulus >= 9/(10 pi^2) > 2/25"


# --------------------------------------------------------------- higher rank
def grid_two():
    """Equality for the 2 x 2 grid: 4 Gamma = 3/2."""
    # Both row gaps are linear between multiples of 1/2 and cross at odd quarters.
    values = [min(1 - norm(F(j, 4)), 1 - norm(F(j, 4) + F(1, 2))) for j in range(4)]
    require(max(values) == F(3, 4) and 2 * max(values) == 1 + F(2, 4), "2 x 2 grid")
    return "w = 3/4 and 4 Gamma = 3/2"


# --------------------------------------------------- the first unit window
class Root2:
    """a + b*sqrt(2) with rational a and b, compared exactly."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, other):
        other = lift(other)
        return Root2(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Root2(-self.a, -self.b)

    def __sub__(self, other):
        return self + -lift(other)

    def __rsub__(self, other):
        return lift(other) - self

    def __mul__(self, other):
        other = lift(other)
        return Root2(self.a * other.a + 2 * self.b * other.b, self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def sign(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return int(a > 0 or b > 0)
        if a <= 0 and b <= 0:
            return -1
        size = a * a - 2 * b * b                     # nonzero: sqrt(2) is irrational
        return (1 if size > 0 else -1) * (1 if a > 0 else -1)

    def __eq__(self, other):
        return (self - other).sign() == 0

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __gt__(self, other):
        return (self - other).sign() > 0

    def __ge__(self, other):
        return (self - other).sign() >= 0

    __hash__ = None


def lift(x):
    return x if isinstance(x, Root2) else Root2(x)


ROOT = Root2(0, 1)
S = Root2(0, F(1, 2))                                # 1/sqrt(2)
FLOOR = ROOT - 1


def weight(t, s):
    """f(t) = min(1, 2s - 1 + 2 min(t, 1-t))."""
    return min(lift(1), 2 * s - 1 + 2 * min(lift(t), 1 - lift(t)))


def covers_unit(intervals):
    end = lift(0)
    for left, right in sorted(intervals, key=lambda pair: Order(pair[0])):
        if left > end:
            return False
        end = max(end, right)
    return end >= 1


class Order:
    """Sort key for Root2 numbers."""

    def __init__(self, x):
        self.x = x

    def __lt__(self, other):
        return self.x < other.x


def window_floor():
    require(S * S == F(1, 2) and S * ROOT == 1, "s = 1/sqrt(2)")
    # The weight reaches 1 at t = 1-s < 1/2; the two corner triangles have total
    # area (1-s)(2-2s).
    require(weight(0, S) == 2 * S - 1 and weight(1 - S, S) == 1 and 1 - S < F(1, 2), "weight")
    require(1 - (1 - S) * (2 - 2 * S) == 2 * FLOOR, "integral of the weight")
    # 1 - (4s-2+2d)(1-d) = 2(d-(1-s))^2 >= 0: a quadratic identity in d, so
    # three values of d suffice.
    for d in range(3):
        require(1 - (4 * S - 2 + 2 * d) * (1 - d) == 2 * (d - (1 - S)) * (d - (1 - S)),
                "tangent line")
    # v-(n-2)-v/(n-1) = (n-2)(v/(n-1)-1), with v = (n-1)u.
    for n in range(2, 12):
        for u in range(2):                           # linear in u
            require((n - 1) * u - (n - 2) - u == (n - 2) * (u - 1), "endpoint identity")
    cases = 0
    for h in range(9, 64):
        v = F(h, 9)
        for j in range(17):
            fibre = [t for t in (F(9 * (17 * i + j), 17 * h) for i in range(h // 9 + 1))
                     if t <= 1]
            total = lift(0)
            for t in fibre:
                total = total + weight(t, S)
            require(total <= v, "fibre inequality")
            cases += 1
    # Equality for v = sqrt(2): two solutions with x + y = 1-s.
    for j in range(9):
        x = (1 - S) * F(j, 8)
        require(weight(x, S) + weight(x + S, S) == ROOT, "tight fibre")
    return f"kL_1 >= sqrt(2)-1: identities and {cases} exact fibre sums"


def window_sharp():
    """m runners of speed 1 and m of speed sqrt(2) cover [0,1]."""
    for m in range(1, 41):
        w = FLOOR * F(1, m)
        spans = [(1 - S + w * i, 1 - S + w * (i + 1)) for i in range(m)]
        require(spans[-1][1] == S, "unit speeds fill [1-s,s]")
        base = [(S * w * i, S * w * (i + 1)) for i in range(m)]
        require(base[-1][1] == 1 - S, "speed sqrt(2) fills [0,1-s]")
        spans += base + [(x + S, y + S) for x, y in base]           # period s
        require(covers_unit(spans), "sharp cover")
        require(2 * m * w * F(1, 2) == FLOOR, "value of the cover")
    return "covers with kw/2 = sqrt(2)-1 for k = 2, 4, ..., 80"


def window_pell():
    """Rational s = p/(2q) < 1/sqrt(2) from p^2 - 2q^2 = -1: a rational dual
    weight, and rational covers by distinct speeds with minimum 1."""
    p, q, fibres, covers = 1, 1, 0, 0
    for _ in range(3):
        p, q = 3 * p + 4 * q, 2 * p + 3 * q
        s = F(p, 2 * q)
        require(p * p - 2 * q * q == -1 and 2 * s * s < 1 and 2 * s > 1, "Pell equation")

        def dual(t):
            return min(F(1), 2 * s - 1 + 2 * min(t, 1 - t))

        for h in range(9, 55):
            v = F(h, 9)
            for j in range(17):
                points = [F(9 * (17 * i + j), 17 * h) for i in range(h // 9 + 1)]
                require(sum(dual(t) for t in points if t <= 1) <= v, "rational fibre inequality")
                fibres += 1
        lower = 1 - 2 * (1 - s) ** 2                 # <= kw for every cover
        require(lower < 2 * FLOOR and 2 * FLOOR - lower < F(1, q * q), "dual value")
        for m in range(1, 16):
            eps = F(1, q * q * m)
            w = max(F(2 * s - 1, m), F(1 - s, m * s))
            radius = w * F(1, 2) + eps
            spans, speeds = [], []
            for i in range(m):
                middle = F(2 * i + 1, 2 * m)
                for v0, c in ((F(1), 1 - s + middle * (2 * s - 1)), (F(1, s), middle * (1 - s))):
                    v = v0 + i * F(eps, m)
                    speeds.append(v)
                    # Phase -v0*c: the runner is within radius of 0 around t = c.
                    spans += [(F(z + v0 * c - radius, v), F(z + v0 * c + radius, v)) for z in (0, 1)]
            require(len(set(speeds)) == 2 * m and min(speeds) == 1, "distinct speeds")
            end = F(0)
            for left, right in sorted(spans):
                require(left <= end or end >= 1, "no hole in the perturbed cover")
                end = max(end, right)
            require(end >= 1, "perturbed cover")
            value = 2 * m * radius
            require(FLOOR <= value and value - FLOOR < F(4, q), "value of the perturbed cover")
            require(lower <= 2 * value, "duality")
            covers += 1
    return f"{fibres} rational fibre sums, {covers} covers by distinct speeds"


# --------------------------------------------------------------- Appendix A
def explicit_margin():
    """The numerical inequalities of Appendix A, at the extreme values allowed there."""
    kappa, eps = F(1, 10 ** 100), F(1, 10 ** 40)
    h, rho = kappa ** 2, kappa ** 6
    M = 2 * (rho + F(230) * kappa / eps)
    require(rho == F(1, 10 ** 600) and M < F(1, 10 ** 57), "constants")
    for P in (F(1, 10 ** 25), F(1, 10 ** 20)):      # monotone in P
        require(eps <= P * F(1, 10 ** 7) and M <= P ** 2 * F(1, 10 ** 6), "eps and M against P")

    # Turnover: coefficients of xi and constant terms, then the average over b.
    require(1 + h + 1 <= 3 and 1 + 2 <= 3, "bound for kappa U")
    require(3 + F(6) / kappa <= F(9) / kappa and 5 * h + 8 * kappa <= 13 * kappa, "turnover")
    require(rho * (1 + rho) <= 2 * rho, "integral of (b-1)g above 2")
    require(h + F(9) * rho / (kappa ** 3 * h) + 13 * kappa <= 23 * kappa, "mean turnover")
    require(F(10) / eps * 23 * kappa == F(230) * kappa / eps, "persistence")

    # Overtaking, arrival from behind (R >= 100 eps, u < r/R), and frozen pairs.
    require(1 - (1 - 2 * eps) ** 2 <= 4 * eps and 16 - 2 * 4 > 0, "overtaking")
    require(F(2) / (1 - 2 * eps) <= 4 and 2 * 4 < F(100, 4), "going back: f > 0")
    require((F(2) + 4 * eps) / (1 - 2 * eps) <= 5 and 4 + 2 * 5 < 16, "going back: y <= 2")
    require(1 + F(4, 100) + 10 * eps < 2, "arrival")

    # Crowding, sources, and the lemma on slow neighbours.
    require(150 ** 2 == 22500 and 2 * 100 ** 2 <= 150 ** 2, "crowding")
    require(F(1, 4) - F(2, 100) >= F(1, 5), "transported measure")
    require(F(1, 10 ** 6) + F(4 + 2, 100) + F(2, 20) < F(9, 10), "slow neighbours")

    # The step: sources of small and of large reach, and a single fastest runner.
    small = 1000 * (F(1 + 4, 10 ** 6) + F(2, 10 ** 5))
    large = F(1, 100) * (F(1 + 4, 10 ** 6) + 2)
    require(small == F(1, 40) and large <= F(1, 40), "the step")
    require(1000 * F(1 + 4, 10 ** 6) == F(1, 200), "few runners")

    # The runner that passes between two neighbours, and the conclusion.
    require(F(6, 1000) + F(1, 10 ** 6) + F(4, 1000) + F(1, 100) < F(1, 10), "exceptional events")
    P, P1 = F(2, 10 ** 20), F(1, 10 ** 25)           # largest P, smallest P1
    require(P <= F(1, 1000) and 6 * P <= F(1, 10) and 2000 * P <= 1, "size of P")
    require(45000 * 10 ** 5 + 2 * P <= 46 * 10 ** 8, "Lambda + 2")
    first = 4 * 46 * 10 ** 8 * 10 ** 9 * P
    second = F(4) * eps * 46 * 10 ** 8 / P1
    require(first == F(368, 1000) and second == F(184, 10 ** 7) and second <= F(1, 1000),
            "hypotheses of the last lemma")
    return "margin 10^-600/2 from kappa = 10^-100, eps = 10^-40"


PAIRS = tuple(combinations(range(6), 2))


# ---------- Exact evaluation of given phases ----------

def gap(points, circle):
    """Largest cyclic gap of integer points on a circle of integer length."""
    p = sorted({v % circle for v in points})
    return max([b - a for a, b in zip(p, p[1:])] + [p[0] + circle - p[-1]])


def largest_gap(V, phases, N):
    """Maximum over all times of the largest gap of phases/N + V t. It is attained when two points meet."""
    best = F(0)
    for i, j in combinations(range(len(V)), 2):
        d = V[j] - V[i]
        require(d > 0, "offsets must increase")
        for q in range(d):
            s = phases[i] - phases[j] + q * N  # points i and j meet at time s/(N d)
            best = max(best, F(gap([f * d + v * s for f, v in zip(phases, V)], N * d), N * d))
    return best


def planar_gap(P, phases, N):
    """The same maximum over t in the two-dimensional torus. The lines where two points meet cut it into cells on
    which all gaps are affine, so a vertex attains it, and every vertex lies in (1/L)Z^2."""
    steps = [(b[0] - a[0], b[1] - a[1]) for a, b in combinations(P, 2)]
    L = N * lcm(*[abs(a[0] * b[1] - a[1] * b[0]) for a, b in combinations(steps, 2) if a[0] * b[1] != a[1] * b[0]])
    return max(F(gap([f * (L // N) + p[0] * x + p[1] * y for f, p in zip(phases, P)], L), L)
               for x in range(L) for y in range(L))


# ---------- The collision test ----------

class Masks(dict):
    """Bit m of self[step][v][c] tells whether v + step m + e lies in (0, T) modulo Q
    for e in (-1,0), (0,1), (1,2) when c = 0, 1, 2, and for e = 0 when c = 3."""

    def __init__(self, Q, T):
        super().__init__()
        self.Q, self.T = Q, T

    def __missing__(self, step):
        Q, T = self.Q, self.T
        inside = (lambda y: 0 < y <= T, lambda y: y < T, lambda y: y < T - 1 or y == Q - 1, lambda y: 0 < y < T)
        self[step] = [tuple(sum(1 << m for m in range(Q) if test((v + step * m) % Q)) for test in inside)
                      for v in range(Q)]
        return self[step]


class Collision:
    """Points with offsets x, two of them together at time 0, seen at the times (r + H m)/(Q H), r in shifts, m mod Q.

    In units 1/Q a free point starts at a + eps with an integer cell a and 0 < eps < 1. survivor() decides
    whether some phases keep every cyclic gap below T/Q at all these times. Differences of eps are measured in 1/H."""

    def __init__(self, masks, x, H, shifts):
        Q = masks.Q
        self.masks, self.x, self.H, self.shifts = masks, x, H, shifts
        self.frames = [[[divmod(r * (x[l] - x[k]) % (Q * H), H) + ((x[l] - x[k]) % Q,) for l in range(6)]
                        for k in range(6)] for r in shifts]

    def cover(self, k, l, d, below, above):
        """Bits (time, shift) at which l can lie less than T/Q ahead of k, where d is the difference of cells.
        below and above tell whether eps_l < eps_k and eps_l > eps_k are possible. Neither means eps_l = eps_k."""
        Q, out = self.masks.Q, 0
        for n, frame in enumerate(self.frames):
            v, f, step = frame[k][l]
            m = self.masks[step][(v + d) % Q]
            part = 0 if below or above else m[1] if f else m[3]
            if below:
                part |= m[0] | (m[1] if f else 0)
            if above:
                part |= m[1] | (m[2] if f else 0)
            out |= part << n * Q
        return out

    def survivor(self, i, j, cells):
        """Search all cells, those of point l being cells[l] if given. Returns (cells, nodes, bounds on eps) or None."""
        Q, H = self.masks.Q, self.H
        W = Q * len(self.shifts)
        free = sorted((l for l in range(6) if l not in (i, j)), key=lambda l: len(cells.get(l, range(Q))))
        node = [0] * 6
        for n, l in enumerate(free):
            node[l] = n + 1
        # One field of W bits for each of i, j and the four free points. A cell vector needs every bit covered.
        base = self.cover(i, j, 0, False, False) | self.cover(j, i, 0, False, False) << W
        one = [{a: self.cover(i, l, a, False, True) | self.cover(j, l, a, False, True) << W
                | (self.cover(l, i, -a, True, False) | self.cover(l, j, -a, True, False)) << (n + 2) * W
                for a in cells.get(l, range(Q))} for n, l in enumerate(free)]
        two = {(n, o): [self.cover(free[n], free[o], d, True, True) << (n + 2) * W
                        | self.cover(free[o], free[n], -d, True, True) << (o + 2) * W for d in range(Q)]
               for n, o in combinations(range(4), 2)}
        full, ends, memo = (1 << 6 * W) - 1, (1 << 2 * W) - 1, {}
        for a, ma in one[0].items():
            for b, mb in one[1].items():
                mab = base | ma | mb | two[0, 1][(b - a) % Q]
                last = None
                for c, mc in one[2].items():
                    mabc = mab | mc | two[0, 2][(c - a) % Q] | two[1, 2][(c - b) % Q]
                    lack = ends & ~mabc
                    if lack not in memo:
                        memo[lack] = [d for d, md in one[3].items() if md & lack == lack]
                    if memo[lack] and last is None:
                        last = {d: md | two[0, 3][(d - a) % Q] | two[1, 3][(d - b) % Q] for d, md in one[3].items()}
                    for d in memo[lack]:
                        if mabc | last[d] | two[2, 3][(d - c) % Q] == full:
                            at = [0] * 6
                            for l, v in zip(free, (a, b, c, d)):
                                at[l] = v
                            bounds = [[0] * 5] + [[0 if u == v else H for v in range(5)] for u in range(1, 5)]
                            found = self.solve(bounds, self.clauses(at, node))
                            if found:
                                return at, node, found
        return None

    def clauses(self, at, node):
        """For each shift and point k: times at which k is covered for sure, and the masks of the undecided points."""
        out = []
        for frame in self.frames:
            for k in range(6):
                sure, literals = 0, []
                for l in range(6):
                    if l == k:
                        continue
                    v, f, step = frame[k][l]
                    m = self.masks[step][(v + at[l] - at[k]) % self.masks.Q]
                    if node[l] == node[k]:
                        sure |= m[1] if f else m[3]
                    elif not f and not node[k]:
                        sure |= m[1]  # positive free remainder
                    elif not f and not node[l]:
                        sure |= m[0]  # negative free remainder difference
                    else:
                        sure |= m[0] & m[1] & (m[2] if f else m[1])
                        literals.append((node[l], node[k], f, m))
                if sure != (1 << self.masks.Q) - 1:
                    out.append((sure, literals))
        return out

    def solve(self, D, clauses):
        """Branch on eps_u - eps_v < -f, in (-f, H-f), or > H-f, first where the fewest points are undecided.
        D is closed and D[u][v] bounds eps_u - eps_v strictly."""
        H, full, keep, fewest, pick = self.H, (1 << self.masks.Q) - 1, [], 6, None
        for clause in clauses:
            sure, literals = clause
            some, always, undecided = sure, sure, 0
            for literal in literals:
                u, v, f, m = literal
                low, high = -D[v][u], D[u][v]  # low < eps_u - eps_v < high
                first = 0 if low < -f else 1 if low < H - f else 2
                last = 2 if high > H - f else 1 if high > -f else 0
                either, both = m[first] | m[last], m[first] & m[last]
                if last - first == 2:
                    either |= m[1]
                    both &= m[1]
                some |= either
                always |= both
                if either != both:
                    undecided, choice = undecided + 1, literal
            if some != full:
                return None
            if always != full:
                keep.append(clause)
                if undecided < fewest:
                    fewest, pick = undecided, choice
        if not keep:
            return D
        u, v, f, _ = pick
        for branch in (((u, v, -f),), ((v, u, f), (u, v, H - f)), ((v, u, f - H),)):
            E = [row[:] for row in D]
            if all(tighten(E, a, b, bound) for a, b, bound in branch):
                found = self.solve(E, keep)
                if found:
                    return found
        return None


def tighten(D, a, b, bound):
    """Add eps_a - eps_b < bound to the closed strict system D. False if it becomes infeasible."""
    if D[b][a] + bound <= 0:
        return False
    if bound < D[a][b]:
        for row in D:
            y = row[a] + bound
            if y < row[b]:
                for z, distance in enumerate(D[b]):
                    if y + distance < row[z]:
                        row[z] = y + distance
    return True


# ---------- Normalization ----------

def placements(x, i, j, e, Q):
    """Shifting the base time by multiples of 1/e keeps i and j together, where e divides the difference of their
    offsets. Together with the reflection of all phases this puts one further point after another into a short arc
    behind i. Returns their allowed cells."""
    cells, step = {}, 1
    while len(cells) < 4:
        q, l = max((e // gcd(e, step * (x[l] - x[i])), l) for l in range(6) if l not in cells and l not in (i, j))
        if cells and q == 1:
            break
        cells[l], step = tuple(range(-(-Q // (q if cells else 2 * q)))), step * q
    return cells


def choices(x, Q, H):
    """Colliding pairs with their allowed cells, most restricted first."""
    out, quarter = [], -(-Q // 4)
    for i, j in PAIRS:
        e = gcd(x[i] - x[j], Q * H)
        cells = placements(x, i, j, e, Q)
        twins = [l for l in range(6) if l not in (i, j) and (x[l] - x[i]) % (Q * H) == 0]
        if e == Q * H and len(twins) == 1:
            cells[twins[0]] = tuple(a % Q for a in range(-quarter, quarter))
        out.append((i, j, cells))
    return sorted(out, key=lambda c: prod(len(c[2].get(l, range(Q))) for l in range(6)))


def four_in_arc(masks, x, M):
    """Settle four equal residues mod Q, which at some time lie in an arc 3/8 that starts with a collision."""
    Q, four = masks.Q, [l for l in range(6) if x.count(x[l]) == 4]
    if M > Q or not four:
        return False
    arc, other = tuple(range(3 * Q // 8 + 1)), next(l for l in range(6) if l not in four)
    cells = {four[2]: arc, four[3]: arc, other: (0,)}
    return Collision(masks, x, 1, (0,)).survivor(four[0], four[1], cells) is None


# ---------- Residue patterns ----------

def normal(x, M):
    """Representative of least spread of the multiset x mod M under units, translations and reordering."""
    best = None
    for u in range(1, M):
        if gcd(u, M) == 1:
            y = [v * u % M for v in x]
            for b in set(y):
                c = tuple(sorted((v - b) % M for v in y))
                best = min(best or (c[-1], c), (c[-1], c))
    return best[1]


def lifts(x, M):
    """Residues mod 2M above x mod M, not all of one parity, up to reordering, translation by M and, for even M, the
    unit 1 + M. For even M the first one is the trivial lift, x itself."""
    seen = set()
    for z in product((0, 1), repeat=6):
        y = tuple(sorted(v + M * a for v, a in zip(x, z)))
        if y not in seen and len({v % 2 for v in y}) == 2:
            for s, u in product((0, 1), (0, 1 - M % 2)):
                seen.add(tuple(sorted(v + M * ((a + s + u * v) % 2) for v, a in zip(x, z))))
            yield y


def killed(masks, x, H, shifts):
    """True if some colliding pair leaves no phases, so that w >= T/Q for all offsets congruent to u x + c mod Q H."""
    test = Collision(masks, x, H, shifts)
    return any(test.survivor(i, j, cells) is None for i, j, cells in choices(x, masks.Q, H))


def dead(masks, x, H, reach=1, final=False):
    """Try the times e/(QH), or j/4 + e/(2H) if Q = 6, with |e| <= reach, always modulo 1/Q.
    Unless the answer has to serve all larger H as well, try all times n/(QH) next."""
    if masks.Q % 2:
        few = {e % H for e in range(-reach, reach + 1)}
    else:
        few = {3 * (j * H // 2 + e) % H for j in (0, 1) for e in range(-reach, reach + 1)}
    return killed(masks, x, H, sorted(few)) or not final and len(few) < H and killed(masks, x, H, range(H))


def residues(limit, Q, H):
    """Integers congruent to the colours modulo the odd part of Q and to the 2-adic limit modulo the rest of QH."""
    odd = Q if Q % 2 else Q // 2
    N = Q * H // odd
    return tuple(p + N * ((c - p) * pow(N, -1, odd) % odd) for c, p in zip(*limit))


def residue_tree(Q, T, roots, settled, limits, top):
    """Follow all patterns mod Q 2^h up to h = top, dropping those that are settled or dead, then all nontrivial lifts
    of the limits for H = 2^h up to the first H from which on nothing changes. Returns the numbers of patterns met and
    left at each level, the numbers of lifts for each H, and the patterns that had to be followed one level further."""
    masks, counts, late, level = Masks(Q, T), [], [], roots
    for h in range(top + 1):
        M, H = Q << h, 1 << h
        known = {normal(residues(limit, Q, H), M) for limit in limits}
        alive = [x for x in sorted(level) if x in known or not settled(masks, x, M) and not dead(masks, x, H)]
        counts.append((len(level), len(alive)))
        level = {normal(y, 2 * M) for x in alive for y in lifts(x, M)} if h < top else ()
    for x in alive:
        if x not in known:
            require(all(dead(masks, y, 2 * H, 2) for y in lifts(x, M)), f"pattern {x} mod {M}")
            late.append((x, M))
    tail = {}
    for limit in limits:
        bound, H, final = (10 if Q % 2 else 30) * (max(limit[1]) - min(limit[1])), 1 << top, False
        while not final:
            H, final = 2 * H, 2 * H > bound
            x = residues(limit, Q, H)
            for y in lifts(x, Q * H // 2):
                if y != tuple(sorted(x)):
                    tail[H] = tail.get(H, 0) + 1
                    if not dead(masks, y, H, 1, final):
                        require(all(dead(masks, z, 2 * H, 2, final) for z in lifts(y, Q * H)), f"tail {y} mod {Q * H}")
                        late.append((y, Q * H))
    return counts, tail, late


# ---------- Rigid groups ----------

@lru_cache(maxsize=128)
def covers(N, half, move):
    """Three rigid arcs, lengths in units 1/144, half-lengths half, centres 0, y, z, where y, z advance by move/N per
    step: for all y, z some step puts the arcs into a closed semicircle. This condition is closed and changes only
    across lines y, z or y - z = 0 mod 3, so one point of each triangle between these lines is enough."""
    good = [(y, z) for y in range(-72, 72) for z in range(-72, 72) if {y % 3, z % 3} == {1, 2}
            and max(half[0], y + half[1], z + half[2]) - min(-half[0], y - half[1], z - half[2]) <= 72]
    step = 144 // N
    return len({((y - n * step * move[0]) % 144, (z - n * step * move[1]) % 144)
                for y, z in good for n in range(N)}) == 2 * 48 * 48


def rigid_groups(masks, x, M):
    """Settle a colour class of four that is constant mod 12, and three pairs of equal residues mod 24."""
    y = [v % 12 for v in x]
    if M % 12 == 0 and 4 in map(y.count, y):
        four = next(v for v in y if y.count(v) == 4)
        return covers(12, (27, 0, 0), tuple(v - four for v in y if v != four))
    y = [v % 24 for v in x]
    if M % 24 == 0 and set(map(y.count, y)) == {2}:
        a, b, c = set(y)
        return any(covers(24, (36, 18, 18), (v - u, w - u)) for u, v, w in ((a, b, c), (b, c, a), (c, a, b)))
    return False


# ---------- Data ----------

def colours(V):
    return tuple(sorted((sum(v % 3 == c for v in V) for c in range(3)), reverse=True))


AP, S456, S346, S347, S567, S367 = (tuple(map(int, word)) for word in "012345 012456 012346 012347 012567 013467".split())
# offsets, phases, denominator, largest gap, colour type
WITNESSES = (
    (AP, (0, 2, 5, 19, 9, 0), 35, F(16, 35), (2, 2, 2)),
    (S456, (0, 4, 6, 20, 9, 0), 26, F(6, 13), (2, 2, 2)),
    (S346, (0, 2, 3, 13, 7, 0), 15, F(7, 15), (3, 2, 1)),
    (S347, (0, 14, 25, 24, 23, 0), 30, F(7, 15), (3, 2, 1)),
    (S567, (0, 4, 9, 9, 4, 0), 17, F(8, 17), (2, 2, 2)),
    (S367, (0, 114, 93, 143, 14, 0), 175, F(86, 175), (3, 3, 0)),
    ((0, 1, 3, 4, 6, 9), (0, 10, 222, 67, 135, 0), 261, F(15, 29), (4, 2, 0)),
    ((0, 1, 2, 3, 6, 9), (0, 34, 370, 9, 462, 0), 909, F(157, 303), (4, 1, 1)),
)
# offsets, Q, T, H, colliding pair: the collision test at the times n/(QH) proves w >= T/Q
LOWER = ((AP, 35, 16, 1, (0, 1)), (S456, 13, 6, 2, (0, 2)), (S346, 15, 7, 2, (0, 5)), (S347, 15, 7, 12, (3, 5)),
         (S567, 17, 8, 2, (0, 1)), (S367, 175, 86, 3, (0, 5)))
# limits (colours, 2-adic pattern): for odd Q the pattern itself, for Q = 6 the patterns of the classes 0 | 1 | 2 mod 3
REPEATED = ((0, 0, 0, 1, 1, 2), (0, 1, 1, 2, 2, 3))
LIMITS6 = tuple(tuple(zip(*((c, int(p)) for c, part in enumerate(text.split("|")) for p in part.split()))) for text in (
    "-1 -1 -1 | 0 0 0", "-1 -1 -1 | 0 0 3", "-1 -1 0 | -1 0 0", "-1 0 0 | -1 0 0", "-1 0 0 | 0 0 1", "-2 -1 0 | -1 0 1",
    "-2 1 1 | 0 0 0", "-3 0 0 | -1 -1 2", "-3 0 0 | -2 -2 1", "-4 -1 2 | -3 0 3", "0 0 0 | -1 0 0",
    "-1 -1 0 0 | -1 0", "-1 0 0 0 | 0 0", "-1 0 0 1 | 0 0", "-2 1 1 1 | 0 0",
    "-1 -1 0 0 | -1 | 0", "-2 -2 1 1 | -1 | 0"))


# ---------- Section 4 checks ----------

def four_small():
    """For each primitive four-set of diameter at most 8, find a meeting
    from which the grid of eighths or sixteenths forces a gap >= 5/8."""
    def forces(V, N, i, j):
        a, b = (v for v in V if v not in (i, j))
        # The free phases have distinct nonzero fractional parts in units
        # of 1/N. Only their order matters, so use 1/3 and 2/3.
        for r, s, h in product(range(N), range(N), (1, 2)):
            if all(gap((3*m*i, 3*m*j, 3*(m*a+r)+h, 3*(m*b+s)+3-h), 3*N) < 15*N//8
                   for m in range(N)):
                return False
        return True

    sets = [(0,) + v for v in combinations(range(1, 9), 3) if gcd(*v) == 1]
    require(len(sets) == 52, "four-set count")
    for V in sets:
        require(any(forces(V, N, i, j) for N in (8, 16) for i, j in combinations(V, 2)), f"four-set {V}")
    print("Four offsets: 52 primitive sets of diameter at most 8")


def noncollinear():
    """the pentagon, line partitions of six points, and sharp examples."""
    def split(edges):
        if not edges:
            return [frozenset()]
        a, rest = edges[0], edges[1:]
        return [s | {frozenset((a, b))} for b in rest if not set(a) & set(b) for s in split([e for e in rest if e != b])]

    standard = [[(1, 4), (2, 3)], [(0, 1), (2, 4)], [(0, 2), (3, 4)], [(0, 3), (1, 2)], [(0, 4), (1, 3)]]
    require(all((sum(a) - sum(b)) % 5 == 0 for a, b in standard), "pentagon classes")
    images = {frozenset(frozenset(tuple(sorted(p[v] for v in e)) for e in pair) for pair in standard)
              for p in permutations(range(5))}
    require(set(split(list(combinations(range(5), 2)))) == images and len(images) == 6, "pentagon labellings")

    def partitions(n, top):
        return [(m,) + rest for m in range(min(n, top), 0, -1) for rest in partitions(n - m, m)] if n else [()]

    odd = {parts for parts in partitions(6, 5) if sum(n * (n - 1) // 2 for n in parts) % 2}
    require(odd == {(4, 2), (3, 1, 1, 1), (2, 2, 2), (2, 1, 1, 1, 1)}, "six points")
    require(set(partitions(5, 4)) == {(4, 1), (3, 2), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1,) * 5}, "five points")
    require(largest_gap((0, 1, 2), (0, 1, 0), 4) == F(3, 4), "three offsets")
    require(largest_gap((0, 1, 3, 4), (0, 1, 3, 0), 8) == F(5, 8), "four offsets")
    require(largest_gap((0, 1, 2, 3, 4), (0, 0, 0, 1, 0), 2) == F(1, 2), "five offsets")
    for P, value in (([(a, b) for a in range(2) for b in range(2)], F(3, 4)),
                     ([(a, b) for a in range(2) for b in range(3)], F(1, 2)),
                     ([(a, b) for a in range(3) for b in range(3 - a)], F(1, 2))):
        require(planar_gap(P, [a * b % 2 for a, b in P], 2) == value, f"planar example {P}")
    print("pentagon, line partitions, sharp grids 2x2, 2x3 and triangle")


def exact_values():
    """witnesses and lower bounds for single sets."""
    for V, phases, N, value, kind in WITNESSES:
        require(largest_gap(V, phases, N) == value and colours(V) == kind, f"witness {V}")
    for V, Q, T, H, (i, j) in LOWER:
        require([w for U, _, _, w, _ in WITNESSES if U == V] == [F(T, Q)], f"value {V}")
        cells = placements(V, i, j, V[j] - V[i], Q)
        require(Collision(Masks(Q, T), V, H, range(H)).survivor(i, j, cells) is None, f"lower bound {V}")
    values = [3 * w for _, _, _, w, _ in WITNESSES]
    require(values == sorted(values) == [F(a, b) for a, b in (
        (48, 35), (18, 13), (7, 5), (7, 5), (24, 17), (258, 175), (45, 29), (157, 101))], "values of 6 Gamma")
    print("6 Gamma =", *(f"{3 * w} {list(V)}," for V, _, _, w, _ in WITNESSES[:6]), "and upper bounds",
          *(f"{3 * w} {list(V)}" for V, _, _, w, _ in WITNESSES[6:]))


def trees():
    """every V below the threshold T/Q is an affine image of a limit with distinct entries."""
    def roots(Q, wanted):
        return {normal((0,) + rest, Q) for rest in combinations_with_replacement(range(Q), 5) if wanted((0,) + rest)}

    def three_classes(x):
        return len(set(x)) > 2

    def coloured(x):
        return len({v % 2 for v in x}) == 2 and colours(x) in ((3, 3, 0), (4, 2, 0), (4, 1, 1))

    for Q, T, wanted, settled, limits, top, below, met in (
            (13, 6, three_classes, four_in_arc, [(P, P) for P in REPEATED + (AP,)], 3, [AP],
             [(126, 13), (243, 5), (56, 4), (40, 3)]),
            (17, 8, three_classes, four_in_arc, [(P, P) for P in REPEATED + (AP, S346, S347, S456)], 4,
             [AP, S346, S347, S456], [(282, 22), (558, 9), (110, 7), (84, 7), (84, 6)]),
            (6, 3, coloured, rigid_groups, LIMITS6, 3, [S367], [(19, 17), (111, 42), (310, 29), (219, 18)])):
        counts, tail, late = residue_tree(Q, T, roots(Q, wanted), settled, limits, top)
        require(counts == met, f"counts {counts}")
        require([tuple(sorted(p - min(P) for p in P)) for _, P in limits if len(set(P)) == 6] == below, f"limits mod {Q}")
        for y, M in late:
            H = M // 6
            exception = residues(((0, 0, 0, 1, 1, 1), (-1, -1, H - 1, 0, 0, H)), 6, H)
            require(Q == 6 and normal(y, M) == normal(exception, M), f"late pattern {y} mod {M}")
        print(f"w < {T}/{Q} only for", *map(list, below), f"with patterns met, left mod {Q}*2^h:", *counts)
        print(f"    nontrivial lifts of {len(limits)} limits dead for H = 2^h: {tail}, one level later: {len(late)}")


def controls():
    """the collision test against an exhaustive search and against direct evaluation, and small sets directly."""
    def exhaustive(x, Q, T, H, i, j):
        """A nonempty region cut out by the strict difference inequalities contains phases in (1/(5QH))Z with distinct
        nonzero residues mod 5."""
        R = Q * H
        free = [l for l in range(6) if l not in (i, j)]
        for cells in product(range(R), repeat=4):
            for order in permutations((1, 2, 3, 4)):
                p = [0] * 6
                for l, c, o in zip(free, cells, order):
                    p[l] = 5 * c + o
                if all(gap([a + 5 * n * v for a, v in zip(p, x)], 5 * R) < 5 * T * H for n in range(R)):
                    return True
        return False

    tested = alive = 0
    for Q, T, H, x, chosen in (
            (5, 2, 1, (0, 1, 2, 3, 4, 5), PAIRS[:5]), (5, 2, 1, (0, 1, 1, 2, 2, 3), PAIRS[:7]),
            (5, 2, 1, (0, 1, 1, 1, 2, 3), PAIRS[:7]), (5, 2, 1, (0, 0, 1, 2, 3, 4), PAIRS[:5]),
            (3, 1, 2, (0, 1, 2, 3, 4, 5), PAIRS[:2]), (5, 2, 2, (0, 1, 2, 3, 3, 4), ((0, 1), (1, 2)))):
        for i, j in chosen:
            result = Collision(Masks(Q, T), x, H, range(H)).survivor(i, j, {}) is not None
            require(result == exhaustive(x, Q, T, H, i, j), f"control {Q, T, H, x, i, j}")
            tested, alive = tested + 1, alive + result

    masks, half = Masks(17, 8), Masks(6, 3)
    for V, (i, j) in product((AP, S456, S346, S347), PAIRS):
        test = Collision(masks, V, 2, (0, 1))
        at, node, D = test.survivor(i, j, {})  # turned into rational phases and evaluated directly
        eps = [F(0)]
        for u in range(1, 5):
            eps.append(F(max(eps[v] - D[v][u] for v in range(u)) + min(eps[v] + D[u][v] for v in range(u)), 2))
        phase = [F(at[l] * 2 + eps[node[l]], 34) for l in range(6)]
        for n in range(34):
            p = sorted({(a + F(v * n, 34)) % 1 for a, v in zip(phase, V)})
            widest = max([b - a for a, b in zip(p, p[1:])] + [p[0] + 1 - p[-1]])
            require(widest < F(8, 17), "survivor fails direct evaluation")

    def survives(table, V, levels):
        return all(Collision(table, V, H, range(H)).survivor(i, j, placements(V, i, j, V[j] - V[i], table.Q))
                   for H in levels for i, j in PAIRS)

    small = [V for V in combinations(range(9), 6) if V[0] == 0 and gcd(*V) == 1 and V <= tuple(V[5] - v for v in V[::-1])]
    require([V for V in small if survives(masks, V, (1, 2, 4, 6))] == [AP, S346, S347, S456], "small sets below 8/17")
    require([V for V in small if colours(V) in ((3, 3, 0), (4, 2, 0), (4, 1, 1)) and survives(half, V, (1, 2, 4, 8))]
          == [S367], "small sets below 1/2")
    print(f"Controls: {tested} exhaustive comparisons ({alive} alive), 60 survivors replayed as rational phases,",
          f"{len(small)} sets of diameter at most 8 tested directly")


CHECKS = (
    ("Shifted witness", shifted_witness),
    ("Independent upper bound for a_6", six_upper),
    ("Coarse grid for {0,...,5}", six_grid),
    ("Colour lemma", colour_lemma),
    ("Colour margins", colour_margins),
    ("pi < 22/7", pi_bound),
    ("Fourier exclusion", fourier_exclusion),
    ("2 x 2 grid", grid_two),
    ("Unit window, lower bound", window_floor),
    ("Unit window, sharpness", window_sharp),
    ("Unit window, Pell approximants", window_pell),
    ("Appendix A constants", explicit_margin),
)

if __name__ == "__main__":
    for title, check in CHECKS:
        print(f"ok  {title}: {check()}", flush=True)
    four_small()
    noncollinear()
    exact_values()
    trees()
    controls()
    print("PASS: all checks passed. a_6 = 48/35, attained only by six-term progressions.")
