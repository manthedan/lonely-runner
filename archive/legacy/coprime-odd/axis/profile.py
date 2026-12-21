"""Exact rank and Fourier profile checks for axis/profile.md."""

from fractions import Fraction as Q
from math import factorial
from pathlib import Path

SCALE = 10**7
PI_A = Q("3.1415926")
PI_B = Q("3.1415927")
ETA = Q(1, 5)
THETA = Q(1, 12)
BETA = Q(12, 31)


def trig(x, sine):
    assert 0 <= x <= 1
    lo, hi = 0, 0
    for k in range(11):
        j = 2*k + int(sine)
        a, b = (PI_A*x)**j/factorial(j), (PI_B*x)**j/factorial(j)
        if k < 10:
            lo += -b if k % 2 else a
        hi += -a if k % 2 else b
    return lo, hi


def coarse():
    n = 9
    h = list(range(n))
    s = list(range(n, 2*n))
    variables = 2*n
    weights, entries = [], []
    for i in range(n):
        c = trig(Q(2*i+1, 2*n), False)[1]
        weights.append(c)
        entries.append({h[i]: Q(11, 12), s[i]: Q(1, 12)})
    constraints = []

    def add(pairs, bound):
        row = [0]*variables
        for j, a in pairs:
            row[j] += a
        constraints.append((row, bound))

    add([(j, -x/n) for item in entries for j, x in item.items()], -Q(1, 3))
    for i in range(n):
        for j in range(i, n):
            k = n - i - j - 2
            if k >= 0:
                add([(v[r], a) for v in (h, s)
                     for r, a in [(i, 1), (j, 1), (k, Q(1, 2)), (k+1, Q(1, 2))]], 4)
    for v, start in [(h, 0), (s, 2*n//3)]:
        for i in range(start, n-1):
            add([(v[i+1], 1), (v[i], -1)], 0)
    obj = [0]*variables
    for c, item in zip(weights, entries):
        for j, a in item.items():
            obj[j] = c*a/n
    box = [(0, 1)]*n + [(1, 1)]*(2*n//3) + [(0, 1)]*(n//3)
    return obj, 0, box, constraints


def sine_coeff(p):
    a, b = trig(Q(1, p), True)
    out = []
    for i in range(p):
        t = trig(Q(i+1, p), True)[1] - trig(Q(i, p), True)[0]
        out.append(t / (p * (a if t >= 0 else b)))
    return out


def system(k, length, lo, hi, compressed=False):
    p = 3*k+1
    assert length <= lo <= hi <= p
    constraints = []

    def add(pairs, bound):
        row = [0]*p
        for j, a in pairs:
            row[j] += a
        constraints.append((row, bound))

    for i in range(p-1):
        add([(i+1, 1), (i, -1)], 0)
    for i in range(k+1):
        for j in range(i, length):
            t = p-i-j
            if not j <= t < p:
                continue
            if t < lo:
                add([(i, 1), (j, 1), (t, 1)], Q(7, 6))
            elif t >= hi:
                add([(i, 1), (j, 1), (t, 11)], 2)
            else:
                add([(i, 1), (j, 1), (t, Q(31, 6))], 2)
    obj = [0]*k + [1]*(p-k)
    base = 0
    if compressed:
        assert k == 16
        add([(i, -1) for i in range(p)] + [(0, BETA)], -Q(p, 3) + BETA)
        for i in range(1, p):
            obj[i] += Q(12, 19)
        base = Q(12, 19) * (Q(2, 3) - k)
    else:
        add([(i, -1) for i in range(p)], -Q(p, 3))
        if p in (13, 19):
            c = sine_coeff(p)
            add([(i, -x) for i, x in enumerate(c)], -Q(".14"))
    box = [(ETA, 1)]*length + [(THETA, ETA)]*(lo-length)
    box += [(0, ETA)]*(hi-lo) + [(0, THETA)]*(p-hi)
    return obj, base, box, constraints


def value(data, coeffs):
    obj, base, box, constraints = data
    row = obj.copy()
    for i, a in coeffs.items():
        assert 0 <= i < len(constraints) and a >= 0
        c, b = constraints[i]
        base += b*a
        row = [x-a*y for x, y in zip(row, c)]
    return base + sum(x*(lo if x < 0 else hi) for x, (lo, hi) in zip(row, box))


def cases():
    for p in [13, 19, 31, 37, 43, 61, 67, 73, 79]:
        k = p//3
        for length in range(k, (p if p < 31 else 2*k+1)+1):
            yield k, length, False
    for length in range(16, 26):
        yield 16, length, True


def verify():
    needed = {
        (k, length, z)
        for k, length, _ in cases() for z in range(length, 3*k+2)
    }
    checked = 0
    coarse_check = False
    for line in Path(__file__).with_name("profile.dat").read_text(encoding="ascii").splitlines():
        ks, ls, low, high, *pairs = line.split()
        k, length, lo, hi = map(int, (ks, ls, low, high))
        weights = {int(t): Q(int(w), SCALE) for t, w in (pair.split(":") for pair in pairs)}
        if k == 0:
            a = weights[0]
            b = value(coarse(), weights) + (PI_B/4 + PI_B**2/24)/81
            assert 0 <= a < Q("1.43") and b < Q(".095")
            u = PI_B / 31
            assert (b+(1+a)/62)/(1-u**2/6) < Q(".14")
            coarse_check = True
            continue
        for z in range(lo, hi+1):
            needed.remove((k, length, z))
        bound = value(system(k, length, lo, hi, compressed=k == 16), weights)
        assert bound < Q("1.12" if k == 4 else "1.43")
        checked += 1
    assert coarse_check and not needed
    print(checked, "profile certificates and the continuous Fourier bound passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
