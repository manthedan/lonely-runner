"""Exact finite checks of the dilation, sign lift, kernels and pinning identities."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, prod


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def falling(a, k):
    return prod(a - i for i in range(k))


def ratio(n, s, size, x):
    return Fraction(2**n * falling(size + x, s) * falling(size - x, n - s),
                    falling(2 * size, n))


def lift():
    # Smaller dummy populations suffice for the exact full moments.
    for n in range(1, 9):
        size = 2 * n + 3
        points = range(-size, size + 1)
        mass = [Fraction(comb(2 * size, size + x), 4**size) for x in points]
        for s in range(n + 1):
            dist = [p * ratio(n, s, size, x) for p, x in zip(mass, points)]
            check(min(dist) >= 0 and sum(dist) == 1, "pattern normalization")
            second = sum(x*x*p for x, p in zip(points, dist))
            check(4 * second == (2*s-n)**2 + 2*size-n, "second moment")
        # A monomial on r signs survives conditioning with degree <= r.
        for r in range(n + 1):
            vals = []
            for x in points:
                value = sum((-1)**(r-a) * comb(r, a) * comb(n-r, b)
                            * ratio(n, a+b, size, x)
                            for a in range(r+1) for b in range(n-r+1))
                vals.append(Fraction(value, 2**n))
            for _ in range(r + 1):
                vals = [b-a for a, b in zip(vals, vals[1:])]
            check(not any(vals), "weighted degree")
    for n in range(1, 65):
        size = 1024*n
        check(size*(1+size**2)*3**n * 2**(25*n) <= (63*n-3)*2**(64*n),
              "absolute tail slack")
        check(2**n * (size+size)**n <= 3**n * falling(2*size, n),
              "pattern envelope")
    check(Fraction(1, 2**25-1) < Fraction(1, 4), "summable errors")


def kernel(j, k):
    return sum(c * max(0, 1-Fraction(abs(k), h))
               for c, h in ((-2, j), (5, 2*j), (-2, 4*j)))


def bands():
    for exponent in range(7):
        top = 2**exponent
        weights = [2**i for i in range(exponent + 1)]
        check(sum(j*(1+exponent-i) for i, j in enumerate(weights)) <= 4*top,
              "discarded groups")
        check(sum(kernel(top, k) for k in range(-4*top, 4*top+1)) == 0,
              "vanishing kernel")
        for k in range(4*top+1):
            total = 0
            for j in weights:
                prev = kernel(j//2, k) if j > 1 else int(k == 0)
                band = Fraction(kernel(j, k)-prev, j)
                check(2*k >= j or band == 0, "band gap")
                total += j*band
            if k <= top:
                check(total == int(k != 0), "reproduction")
        # Evaluate the cosine recurrence at an imaginary angle, exp(u)=3/2.
        v = Fraction(3, 2)
        c = Fraction(v + 1/v, 2)
        a, b = 1, c
        for j in range(1, top+1):
            check(2*b == v**j + v**(-j), "imaginary extrapolation")
            a, b = b, 2*c*b-a


def inverse(m, s):
    return Fraction((-1)**s, comb(m-1, s))


def pinning():
    for m in range(2, 48):
        for s in range(m):
            moment = Fraction((-1)**s * m * factorial(s)*factorial(m-1-s),
                              factorial(m))
            check(moment == inverse(m, s), "inverse moment")
            if s:
                check((m-s)*moment + s*inverse(m, s-1) == 0, "pinned mode")
    # Conditional cosines after averaging odd quarters over either sign.
    law = {}
    for zeros, halves, weight in ((0, 1, 4), (0, 4, 1), (3, 1, 1)):
        orbit = set(permutations((0,)*zeros + (2,)*halves + (1,)*(5-zeros-halves)))
        for x in orbit:
            law[x] = Fraction(weight, 6*len(orbit))
    check(sum(law.values()) == 1 and min(law.values()) > 0, "orbit law")
    cosines = (1, 0, -1, 0)
    for k in combinations_with_replacement(range(4), 5):
        if sum(k) <= 3:
            val = sum(p * prod(cosines[(a*b) % 4] for a, b in zip(k, x))
                      for x, p in law.items())
            check(val == inverse(6, sum(a != 0 for a in k)), "quarter grid")


def separator():
    # Expand cosines into Laurent coefficients and restrict x_0=0.
    coeff = {}
    def add(c, indices):
        for signs in product((-1, 1), repeat=len(indices)):
            mode = [0]*3
            for i, sign in zip(indices, signs):
                mode[i] += sign
            key = tuple(mode)
            coeff[key] = coeff.get(key, 0) + Fraction(c, 2**len(indices))
    add(3, ())
    for i in range(3):
        add(-2, (i,))
        add(-1, (i, i))
        for j in range(i):
            add(2, (i, j))
    check(coeff[0, 0, 0] == Fraction(3, 2), "positive mean")
    check(max(sum(map(abs, k)) for k in coeff) == 2, "degree")
    # Add the squared difference of the other two cosines.
    add(1, (1, 1))
    add(1, (2, 2))
    add(-2, (1, 2))
    trace = {}
    for (_, y, z), c in coeff.items():
        trace[y, z] = trace.get((y, z), 0) + c
    check(not any(trace.values()), "restriction identity")


if __name__ == "__main__":
    lift()
    bands()
    pinning()
    separator()
    print("Wave 64A exact checks passed: sign lift, bands, pinning, m=6 cubature, m=3 separator.")
