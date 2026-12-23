#!/usr/bin/env python3
"""Exact checks for "Uniform free-shift separation" (Appendix B and more).

Standard library only; integers and fractions.Fraction only, no floating point.
Numbers a + b*sqrt(2) are handled as pairs of fractions.
Run:  python3 -OB verify_paper2.py      (a few seconds; exit status 0 on success)

The functions six_upper and six_grid are the program printed in Appendix B. The
other checks cover the finite numerical claims in the text. General arguments
(compactness, Lipschitz bounds, Fourier expansion) are proved in the paper.
"""
from fractions import Fraction as F
from itertools import combinations, product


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


# --------------------------------------------------------------- Appendix B
def gap(V, A, Q):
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
    value = gap([0, 1, 2, 3, 4, 5], [0, 2, 5, 19, 9, 0], 35)
    require(value == F(16, 35) and 3 * value == F(48, 35), "six-offset upper witness")
    return f"largest gap {value}, hence a_6 <= {3 * value}"


def six_grid():
    V, n = [0, 1, 2, 3, 4, 5], 8
    low = min(gap(V, [0] + [2 * j + 1 for j in c] + [0], 2 * n)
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
def effective_exponents():
    """Powers of ten in the effective margin, handled as integer exponents."""
    K, R = 100000, 10 ** 8
    require(3000000 * 100 == 300000000, "rho = epsilon^100")
    require(all(10 ** (3 + 6 * n) >= 8000 * 10 ** (6 * n - 1) for n in range(1, 40))
            and 10 * 10 ** 3 >= 8000, "growth factor")
    total = sum(6 * n - 1 for n in range(K))
    require(total == 29999600000, "sum of the exponents")
    require(17 * (2 * R + 1) + len(str(2 * R)) <= 4 * 10 ** 9, "Theta")
    require(total - 4 * 10 ** 9 > (3 + 6 * K) + 3, "contradiction with the cap 800/P_K")
    return f"sum_(n<100000) (6n-1) = {total}"


CHECKS = (
    ("Shifted witness", shifted_witness),
    ("Appendix B, upper bound for a_6", six_upper),
    ("Appendix B, grid for {0,...,5}", six_grid),
    ("Colour lemma", colour_lemma),
    ("Colour margins", colour_margins),
    ("pi < 22/7", pi_bound),
    ("Fourier exclusion", fourier_exclusion),
    ("2 x 2 grid", grid_two),
    ("Unit window, lower bound", window_floor),
    ("Unit window, sharpness", window_sharp),
    ("Unit window, Pell approximants", window_pell),
    ("Appendix A exponents", effective_exponents),
)

if __name__ == "__main__":
    for title, check in CHECKS:
        print(f"ok  {title}: {check()}", flush=True)
    print(f"All {len(CHECKS)} checks passed.")
