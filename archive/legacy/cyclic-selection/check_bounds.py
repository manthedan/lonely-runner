"""Independent strict linear arithmetic for the uniqueness of the site on a facet. Standard Python."""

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


A, B, C, s, t, a, b = [var(i) for i in range(1, 8)]
box = [
    pos(A),
    pos(B),
    pos(C),
    nn(1 - A),
    nn(1 - B),
    pos(1 - C),
    pos(A + C - 1),
    pos(B + C - 1),
    pos(s),
    pos(t),
    pos(A + C - s),
    pos(B + C - t),
    pos(A - s + t),
    pos(B + s - t),
]

# If x is at least the supported point (1,1), then x-w has both
# coordinates below C,1 and the respective independent caps A,B.
proves(
    box + [nn(s - 1), nn(t - 1)],
    pos(C + 1 - s),
    pos(C + 1 - t),
    pos(A + 1 - s),
    pos(B + 1 - t),
)

# Both below one. Exclude cheap cases first.
proves(
    box + [pos(1 - s), pos(1 - t), nn(s + t - 1 - C)],
    pos(s - C),
    pos(t - C),
    pos(A + s - 1),
    pos(B + t - 1),
    pos(s + t - 1),
)

# Equality on one axis, permitting A,B<=1 so that both orders work.
edge = box + [nn(s - 1), nn(1 - s), pos(1 - t)]
proves(edge + [nn(t - C)], pos(B + t - 1))
proves(edge + [pos(C - t)], pos(A + t - 1))

# A site on the far side. After the fractional-parts split the first
# portion has coordinates (a,b), the other (s-a,t-b), both feasible.
far = box + [pos(s - 1), pos(1 - t)]
proves(far, pos(s - t), pos(1 - s + t), pos(1 + C - s))
pieces = far + [nn(a - b), nn(b), nn(s - t - a + b), nn(t - b)]
proves(pieces, pos(A + C - a), pos(B + C - b), pos(A - a + b), pos(B + a - b))
proves(pieces + [nn(a - 1)], pos(C - s + a), pos(1 - s + a), pos(1 + C - s + a - t + b))
proves(
    pieces + [pos(1 - a), pos(1 - s + a), nn(s + t - 2 * a - 2 * b)], pos(1 + C - a - b)
)

# Removal of a cheap site with color nonzero.
small = box + [pos(B + C - 1 - t)]
proves(small, pos(C - t), pos(1 - t))
extra = A + C - 1 - t
proves(small + [pos(s - t)], pos(A - s + t), pos(A - extra), nn(1 - extra - t))

print("Strict or weak inequalities", total)
