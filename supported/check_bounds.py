"""Strict linear arithmetic for the facet arguments. Standard Python."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions required")


# An affine expression is one tuple, with the constant coefficient first.
class Form(tuple):
    def __add__(self, obj):
        return Form(x + y for x, y in zip(self, form(obj)))

    __radd__ = __add__

    def __sub__(self, obj):
        return self + (-form(obj))

    def __rsub__(self, obj):
        return form(obj) + (-self)

    def __neg__(self):
        return self * (-1)

    def __mul__(self, scalar):
        return Form(v * scalar for v in self)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * F(1, scalar)


def form(obj):
    return obj if isinstance(obj, Form) else Form([F(obj)] + [F(0)] * 10)


def var(i):
    return Form(F(j == i) for j in range(11))


# Constraints are (coefficients, strictness) representing f >= 0 or f > 0.
def pos(f):
    return form(f), True


def nn(f):
    return form(f), False


def feasible(cons):
    # Fourier-Motzkin elimination, preserving strict inequalities exactly.
    cur = list(cons)
    for j in range(10, 0, -1):
        low, up, rest = set(), set(), set()
        for f, strict in cur:
            a = f[j]
            if a == 0:
                rest.add((f, strict))
            elif a > 0:
                low.add((f / a, strict))
            else:
                up.add((f / (-a), strict))
        for lower, s in low:
            for u, t in up:
                rest.add((lower + u, s or t))
        cur = rest
    return all(f[0] > 0 if s else f[0] >= 0 for f, s in cur)


total = 0


def proves(premise, *conclusions):
    global total
    for f, strict in conclusions:
        assert not feasible([*premise, (-f, not strict)]), (premise, f, strict)
        total += 1


A, B, C, z, alpha, beta, a, b, c, t = [var(i) for i in range(1, 11)]
base = [
    pos(A),
    pos(B),
    pos(C),
    pos(1 - C),
    pos(alpha),
    pos(beta),
    pos(1 - alpha),
    pos(1 - beta),
    nn(A - alpha),
    nn(B - beta),
]
heavy = pos(alpha + beta + C - 2)
third = F(1, 3)

# Extra removal at a light facet. Take max(t, A-1).
light = [pos(A), nn(2 - A), nn(t), nn(1 - t), pos(A - t)]
proves(light, pos(A - t), nn(1 - t), nn(1 - (A - 1)))
proves(light + [nn(t - A + 1)], nn(1 - A + t))

# Off-facet triple in the projected-line argument. A mass strictly above
# two would force both projected primitive heights and the last multiplier
# to be one. The horizontal adjustment t fits both coefficients.
off = [pos(a), pos(b), pos(c), pos(1 - a), pos(1 - b), pos(1 - c), pos(a + b + c - 2)]
proves(
    off,
    pos(2 * (a + b) + (b + c) - 3),
    pos((a + b) + 2 * (b + c) - 3),
    pos(a + 2 * b + 2 * c - 3),
    pos(2 * b - (1 - a)),
)

# Replacing the diagonal by its third. The feasibility witness z denotes
# the amount in diagonal units of the old list, 0 <= z < C/3.
s = a
diag = base + [
    nn(2 - A),
    pos(1 - B),
    nn(z),
    pos(C - 3 * z),
    nn(s - z),
    nn(t - z),
    pos(A - s + z),
    pos(B - t + z),
    pos(s),
    pos(t),
]
proves(diag, pos(F(4, 3) - t), pos(s - t + 1), pos(2 - s + t))
for T in (third, 2 * third):
    for difference in (0, 1):
        state = diag + [
            nn(t - T),
            nn(T - t),
            nn(s - t - difference),
            nn(t + difference - s),
        ]
        assert feasible(state)
        # Use the existing z diagonally at (1/3,1/3).
        y = z
        proves(
            state,
            nn(y),
            pos(C - y),
            nn(third - y),
            pos(A - third + y),
            pos(B - third + y),
            pos(1 - (2 * third - y)),
        )
        proves(state + [heavy], pos(A + C - 1), pos(B + C - 1))


# Ray third. The open restrictions on the two axes are s-z<A/3, l-z<B.
ray = base + [nn(2 * third - A), nn(2 - B), nn(z), pos(C - z)]
for k in (1, 2):
    s = k * third
    for level in (1, 2):
        state = ray + [
            nn(s - z),
            nn(level - z),
            pos(A - 3 * (s - z)),
            pos(B - level + z),
        ]
        assert feasible(state)
        proves(state, pos(B - level + s), pos(B - level + C))
        if level == 2:
            # e>=2. Reuse z in the old box at (s,1), cost <= s+(1-z)/2.
            proves(
                state, pos(B - 1), pos(B - 1 + z), nn(1 - z), pos(1 - s - (1 - z) / 2)
            )
            proves(state + [heavy], pos(A + C - 1), pos(C - third))
            if k == 1:
                # There is room to choose z' just below min(C, 2/3),
                # satisfying z'>1/3 and z'>2/3-A.
                proves(state + [heavy], pos(C - third), pos(C - 2 * third + A), pos(A))
            else:
                proves(state, pos(1 - A - C + s))
        else:
            # Heavy simplification. Otherwise verify the projected-width
            # gain for each k and the cost bound before primitive reduction.
            state.append(nn(s - C))
            eta = k - 3 * C
            proves(
                state,
                nn(eta),
                pos(A - eta),
                pos(B - 1 + C),
                pos(3 * A - eta + k * (B - 1 + C) - (alpha + beta + C - 1)),
                pos(2 - (eta / 3 + 1 - C + C)),
            )
            proves(
                state + [heavy],
                pos(s - third),
                pos(C - third),
                pos(B - 2 * third),
                nn(1 - A - C + third),
            )

# The final heavy removal. Here B=beta, d>=1. The extra horizontal
# amount H=A+C-1-t, in units of u, costs H/d <= H if H>=0.
s = a
face = base + [
    heavy,
    nn(2 - A - C),
    pos(1 - B),
    nn(B - beta),
    nn(beta - B),
    pos(s),
    pos(t),
]
proves(face, pos(B + C - 1), pos(A + C - 1))
low = face + [pos(B + C - 1 - t)]
proves(low, pos(C - t), pos(1 - t))
remove = low + [pos(s - t), pos(A - s + t)]
proves(remove, pos(A - (A + C - 1 - t)), nn(1 - (A + C - 1 - t) - t))

# Last case. For A>1 choose a diagonal z in [0,min(s,t)] with
# z<C and z>t-B. Axis cost <= (s-z)/2 + (t-z).
last = [pos(A - 1), pos(B), pos(C), pos(1 - B), pos(1 - C)]
proves(
    last + [pos(B + C - third)],
    pos(C - (third - B)),
    pos(A - 2 * third),
    pos(1 - (2 * third / 2 + third)),
)
last += [nn(third - B - C), pos(t), pos(B + C - t), pos(s), pos(1 - s)]
proves(last, pos(C - t + B), pos(t - (t - B)), pos(1 - s / 2 - t), pos(third - t))
proves(
    last + [nn(t - B - s), pos(z - t + B), pos(C - z), nn(t - z)],
    pos(1 + s - z),
    pos(z - s),
    pos(1 - (1 + s - z) / 2 - t),
)
print("Strict and weak inequalities verified", total)
