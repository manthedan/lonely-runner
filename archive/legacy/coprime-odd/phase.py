"""Rational bound for a connected projection with ell(f) positive on measure at least 2/3."""

from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Please use ordinary Python with assertions enabled.")

N = 36
SCALE = 10**8

TRIPLES = [
    (0, 0, 277703), (0, 23, 3054958), (0, 28, 15618), (0, 32, 8957),
    (0, 34, 3016), (1, 1, 295754), (1, 21, 1600550), (1, 24, 322027),
    (2, 2, 337342), (2, 3, 29252), (2, 6, 485391), (2, 19, 1376430),
    (2, 28, 204832), (3, 6, 48943), (3, 11, 738107), (3, 12, 533183),
    (3, 29, 185975), (4, 8, 2122851), (5, 7, 1426110), (5, 20, 2060226),
    (6, 7, 1051395), (6, 15, 2239418), (7, 23, 1795256), (7, 25, 269207),
    (8, 23, 2843054), (9, 11, 775177), (9, 23, 2852774), (10, 19, 1257340),
    (10, 23, 2211545), (11, 12, 966104), (13, 15, 1099202), (13, 16, 414501),
    (14, 17, 1731266), (16, 18, 3107217), (17, 17, 791798),
]
DECREASING = [
    12420080, 10809946, 9341556, 8005721, 6792242, 5689990,
    4686989, 3770506, 2927152, 2142981, 1403595, 694257,
]
MASS = 134863669

def cosine(i):
    t = Q(3141592, 10**6) * Q(2*i+1, 2*N)
    return sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(11))

def bound():
    mass = Q(MASS, SCALE)
    assert mass >= 0
    plain = [(cosine(i)+mass)/(7*N) for i in range(N)]
    h = [6*y for y in plain]
    s = plain.copy()
    cost = -mass/3
    for i, j, w in TRIPLES:
        k = N-2-i-j
        assert w >= 0 and 0 <= k < N-1 and 0 <= i < N and 0 <= j < N
        cost += Q(4*w, SCALE)
        for a in [h, s]:
            for u in (i, j):
                a[u] -= Q(w, SCALE)
            for u in (k, k+1):
                a[u] -= Q(w, 2*SCALE)
    for i, w in enumerate(DECREASING, 24):
        assert w >= 0
        h[i-1] += Q(w, SCALE)
        h[i] -= Q(w, SCALE)
    cost += sum(max(0, y) for y in h)
    cost += sum(s[:24])+sum(max(0, y) for y in s[24:])
    pi = Q(22, 7)
    return cost + (pi/4 + pi**2/24)/N**2

if __name__ == "__main__":
    val = bound()
    assert val < Q(129465, 1000000)
    print("Bound in millionths rounded up:", -((-val.numerator*10**6)//val.denominator))
