"""Exact audit of the exterior products and the ternary window extremum."""
from fractions import Fraction as F
from itertools import product


def check(condition, message):
    if not condition:
        raise ValueError(message)


def products():
    # CRT law of survival at one or both roots. The modulus at two is four.
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    u = t = F(1)
    for p in primes:
        for q in range(1, p):
            for a, b in ((q, 2*q), (0, -q)):
                check(sum((i-a) % p != 0 and (i-b) % p != 0
                          for i in range(p)) == p-2, "two roots")
        u *= F(p-1, p)
        t *= F(p-2, p)
    low = F(1, 4)
    m = low + (1-low)*u
    check(m == F(1339591, 2704156), "odd mean")
    check(low + (1-low)*u*F(3, 2) > F(5, 12), "unit mean")
    check(F(3, 4)+m*F(1, 2)+u*F(1, 256) < 1, "mass through 9/4")
    check(F(1, 176) < F(2, 5)*low*F(1, 8), "pressure gap")
    check(2*m+F(1, 2) >= F(4, 3), "ternary comparison")
    check(2*low+1 < 2, "four ray failure")
    law = ((1, 1, t), (1, low, u-t), (low, 1, u-t), (low, low, 1-2*u+t))
    check(all(p >= 0 for _, _, p in law), "probabilities")
    for q in (1, 3):
        values = []
        for upper in (False, True):
            cost = F(0)
            for v in range(4):
                for a, b, prob in law:
                    # First odd upper label, then odd upper predecessor if eligible.
                    z = a if upper or v % 2 == 0 else F(1, 2)
                    other = b if (q+v) % 4 == 2 and v % 2 else F(1, 2)
                    if v % 2 == 0:
                        other = b if v == 0 else F(1, 2)
                    cost += prob * max(0, z+other-1) * F(1, 8)
            values.append(cost)
        check(values == [(3*u+t)*F(1, 16), (2*u+t)*F(1, 8)], "positive remainders")
    const, slope = values[0], F(1, 4)+u*F(1, 64)+m*F(1, 4)-2*values[0]+values[1]*F(1, 2)
    check((const, slope) == (F(711747, 10816624), F(197882, 676039)), "contact")
    check(const == F(2349, 7400)*(F(1, 2)-slope), "root")
    check(const + slope*F(1, 4) - F(1, 8) == F(151197, 10816624), "endpoint")
    print("window contact gap at 9/4:", const+slope*F(1, 4)-F(1, 8))


def telescope():
    """Exhaust all masks at small heights after outward classification."""
    count = 0
    for n, d in ((4, 1), (5, 1), (6, 1), (6, 3)):
        q = 2*n+d
        slots = range(1, q//2+1)
        for bit in product((0, 1), repeat=q):
            if bit[0] or sum(bit) > n:
                continue
            z = {v: bit[v]+bit[q-v] for v in slots}
            B = {v: int(z[v] == 2) for v in slots}
            R = {v: B[v]-int(z[(q-v if v % 2 else v)//2] == 0) for v in slots}
            check(sum(R.values()) == sum(bit)-q//2, "signed identity")
            if any(R[v] < 0 and not (v % 2 == 0 and v <= 2*d or
                                      v % 2 and v <= d and bit[v]) for v in slots):
                continue
            lhs = sum(z[v] for v in slots if v % 2 == 0 and v <= d)
            lhs += sum(B[v] for v in slots if v % 2 == 0 and d < v <= 2*d)
            lhs += sum(max(0, R[v]) for v in slots if v > 2*d)
            check(lhs <= (d+1)//2, "all W telescope")
            count += 1
    return count


def dyadic():
    # j available even nodes and optional extra odd predecessor at j=1.
    for allowed, extra in product(range(2), repeat=2):
        prev, cur = 0, allowed
        for j in range(1, 101):
            if j <= 12:
                size = j + int(j == 1 and extra)
                optimum = max(sum(bits) for bits in product(range(2), repeat=size)
                              if not any(x*y for x, y in zip(bits, bits[1:]))
                              and (allowed or not bits[0])
                              and (allowed or size == j or not bits[1]))
                check(cur == optimum, "path enumeration")
            check(cur == (j+allowed)//2, "matching")
            prev, cur = cur, max(cur, 1+prev)
    # Uniform valuation j has weight 2^-j. Tail identity by shifting j by two.
    for e, target in ((0, F(2, 3)), (1, F(4, 3))):
        check(target == F(e, 2)+F(1, 4)+(1+target)*F(1, 4), "path sum")
    for q, h in product((1, 2), range(3)):
        check((q-h) % 3 or (q-2*h) % 3, "reflection alternative")
    for h in (1, 2):
        check(all(k*h % 3 in (1, 2) for k in (1, 2)), "forced zero class")
    # Normalize L=1. Necessity at the first split and intersection of two prices.
    x = F(1, 4)
    check((1-x)*F(1, 3) == F(2, 9)+F(1, 36), "first split")
    check(F(1, 3) > F(1, 6), "strict lower branch")
    x = F(11, 39)
    check(2-6*x == F(2, 3)-(1-x)*F(1, 2), "intersection")
    check(F(11, 95) == x*(1+2*F(11, 95))*F(1, 3), "height conversion")


def witness(b):
    a = (1-b)*F(1, 3)
    L = a+b
    lower = 2*L-6*b
    upper = 9*a*F(1, 8)-L*F(1, 2)
    slack = min(upper, L*F(1, 2))-max(0, lower)
    eps = slack*F(1, 100)
    P = max(0, lower)+slack*F(1, 2)
    check(0 < eps < min(b, F(1, 100)) and 0 < P < L*F(1, 2), "parameters")
    m0, m1 = L*F(1, 9), L*F(1, 9)+2*P*F(1, 9)
    mass = 1-m0-m1+(a+2*eps)*F(1, 3)+P*F(1, 6)
    check(mass < 1, "strict mass")
    check((a+2*eps)*F(1, 2)-3*m1*F(1, 2) >= (a+eps)*F(1, 8), "all pressure rows")
    check(L <= F(1, 2) and b <= L*F(1, 2), "pure range")
    return eps, P, mass


def cells(b):
    eps, P, mass = witness(b)
    a, L = (1-b)*F(1, 3), (1+2*b)*F(1, 3)
    C = 2+b
    end = C-L*F(1, 2)
    # Upper zero-class interval is the image of the first P units of the top band.
    def bit(x, i):
        if x < 1:
            if i % 2 or x > L:
                return 1
            k = 0
            while x <= L*F(1, 2):
                x *= 2
                k += 1
            return int(k % 2 != int(i % 3 != 0 and x > L*F(1, 2)+P))
        if i % 2 == 0:
            return 0
        if i % 3:
            return int(2-a-eps < x < 2+eps)
        return int(end-P < x < end)

    # Complete outward checks on h in (b,C/2). Below b only the pure edge
    # and the odd prefix matter, proved at every depth by the parity rule.
    cuts = {F(0), F(1), 2-a-eps, 2+eps, end-P, end, C}
    top = L
    while top >= b:
        cuts.update((top, top*F(L*F(1, 2)+P, L)))
        top *= F(1, 2)
    points = {b, C*F(1, 2)}
    for x in cuts:
        points.update(y for y in (x, x*F(1, 2), C-x, (C-x)*F(1, 2)) if b < y < C*F(1, 2))
    points = sorted(points)
    count = 0
    for left, right in zip(points, points[1:]):
        h = (left+right)*F(1, 2)
        for q, i in product((1, 5), range(6)):
            if h < 1:
                check(bit(h, i)+bit(2*h, 2*i) >= 1, "pure")
            if bit(h, i)+bit(C-h, q-i) == 0:
                if h < 1:
                    check(bit(2*h, 2*i)*bit(C-2*h, q-2*i), "signed edge")
                else:
                    check(C-2*h < b and bit(C-2*h, q-2*i), "odd prefix")
            count += 1
    return count


if __name__ == "__main__":
    products()
    print("classified finite masks:", telescope())
    dyadic()
    check(witness(F(1, 4)) == (F(1, 3200), F(1, 64), F(3109, 3200)), "named witness")
    for b in (F(0), F(11, 95)):
        a = (1-b)*F(1, 3)
        L = a+b+F(1, 100)
        check(a > 2*L*F(1, 3) and L < F(1, 2), "necessity ranges")
    for b in (F(0), F(1, 4)):
        A = (1-b)*F(1, 3)+F(1, 100)
        L = A+b
        check(2+b < F(7, 3) and L+F(7, 3) < 3 and L+F(7, 6) < 2-A, "mixed frame")
    # Piecewise affine price endpoints, including the open endpoint at equality.
    for b in (F(11, 95), F(1, 7), F(1, 4)):
        a = (1-b)*F(1, 3)
        L = a+b
        check(min(9*a*F(1, 8)-L*F(1, 2), L*F(1, 2)) >= max(0, 2*L-6*b), "affine price")
    cases = sorted({F(11, 95)+F(1, 10**9), F(1, 8), F(1, 7), F(1, 4)}
                   | {F(j, 1000) for j in range(116, 251)})
    print("signed edge checks:", sum(cells(b) for b in cases))
    print("epsilon, P, mass at 9/4:", witness(F(1, 4)))
