"""Exact regressions for ordered excursion costs and overlapping chart intervals."""
try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    import os
    import sys
    from pathlib import Path
    sys.path.insert(0, os.path.relpath(Path(__file__).parents[2]))
    import oracle

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def check(condition, *context):
    if not condition:
        raise ValueError(context)


def penalty(z):
    return (z-2)*(z-3) if z >= 5 else 0


def controls():
    check(oracle.verify_g2_barrier_exact() and oracle.verify_f_kill_mass())
    check(oracle.verify_239_240_exact() and oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(0 < oracle.exact_k_eff(speeds) <= len(speeds))
        if sum(speeds) < 10000:
            check(1-oracle.exact_p_N(speeds, n) <= F(2, n)*oracle.exact_k_eff(speeds))
    support = [(0, 0, 1), (0, 0, 4), (0, 1, 3), (0, 1, 4),
               (0, 2, 1), (0, 3, 1), (1, 1, 0)]
    law = [((i, j, c), F(w, 108)) for (a, b, c), w in
           zip(support, (27, 2, 9, 6, 3, 1, 6)) for i, j in ((a, b), (b, a))]
    check(sum(w for _, w in law) == 1)
    means = (F(1, 3), F(1, 3), F(5, 3))
    for i, x in enumerate(means):
        check(sum(w*v[i] for v, w in law) == x)
        for j, y in enumerate(means):
            check(sum(w*v[i]*(v[j]-(i == j)) for v, w in law) == x*y)
    for i in (0, 1):
        check(min(v[i]+v[2] for v, _ in law) == 1)
        check(sum(w*penalty(v[i]+v[2]) for v, w in law) == F(1, 3))
    print("Oracle controls and endpoint obstruction passed")


def kernel(a, b, d, h, u):
    if a == b:
        return max(h-d, 0)
    return 2*max(h+a*u-d, 0)


def paths():
    # Tiles with endpoints at a ground level and interior avoiding both grounds.
    for n in range(2, 9):
        for z in (1, 4):
            for word in product((1, -1), repeat=n):
                heights = [z]
                for j in word:
                    heights.append(heights[-1]+j)
                if heights[-1] not in (1, 4) or min(heights) < 1:
                    continue
                if any(i in (1, 4) for i in heights[1:-1]):
                    continue
                yield word, [min(i, j) for i, j in zip(heights, heights[1:])]


def jumps():
    tests = 0
    for i in range(1, 101):
        check(penalty(i) == (i-1)*(i-4)+2*(i not in (1, 4)))
        check(penalty(i+1)-penalty(i) == (2*(i-2+(i == 4)) if i >= 4 else 0))
        check(penalty(i+2)-penalty(i+1) >= penalty(i+1)-penalty(i))
    for h in range(2, 17):
        for u in range(1+h//2):
            for d in range(2*h+1):
                for a, b in product((1, -1), repeat=2):
                    k = kernel(a, b, d, h, u)
                    check(d+k >= (h if a == b else h+a*u))
                    check(2*d+k >= (h if a == b else 2*(h+a*u)))
                    if a == 1 and b == -1:
                        check(d+k+max(h, d) >= 2*h+2*u)
    h = 4
    for word, levels in paths():
        n = len(word)
        high = levels[0] == 4
        for u in range(3):
            if n >= 4 and not high:
                paid = sum(h if a == b else 2*(h+a*u) for a, b in zip(word, word[1:]))
                check(paid+u*sum(i-2 for i in levels)-n*h == (n-4)*h)
            # Distances, not absolute positions, govern the kernels. Include
            # coincident limiting jumps and excursions extending past h+u.
            for rest in combinations_with_replacement(range(8), n-1):
                t = (0,)+rest
                length = t[-1]
                value = 2*length+sum(u*(i-2)-h for i in levels)
                value += sum(kernel(word[i], word[j], t[j]-t[i], h, u)
                             for j in range(n) for i in range(j))
                check(value >= 0, levels, t, h, u)
                if high:
                    check(value >= u*sum(i-2+(i == 4) for i in levels))
                    check(value >= 3*n*u and value*(h+u) >= 6*u*length)
                tests += 1
    print("Ordered jump charges passed", tests)


def margins():
    third = F(1, 3)
    for c in (F(0), F(1, 24), F(1, 36), F(1, 18), F(1, 6)):
        check(2*third-third**2-(third+c)**2-(third-c)**2 == third-2*c*c)
        for m in (F(1), F(15, 8), F(2), F(41, 20), F(3)):
            check((m-2)**2-2*c*(m-2)-2*c*c == (m-2-c)**2-3*c*c)
    check((third-F(2, 24**2))*F(48, 47) == third+F(1, 282))
    check((third-F(3, 36**2))*F(369, 364) == third+F(1, 448))
    check(F(1, 36)*F(20, 41) == F(5, 369) and F(1, 20)**2 > F(1, 448))
    check(F(6, 18)*F(18, 7) == F(penalty(6), 14))
    check((third-F(3, 18**2))*F(14, 13) == third+F(11, 702))
    factor = (third+F(1, 20))*F(20, 6)
    tail = factor*(F(1, 100)+F(3, 400))
    check(factor == F(23, 18) and tail == F(161, 7200))
    check(12*factor > 1 and third+F(1, 100)-12*tail == F(3, 40))
    check(F(11, 2)*third+F(1, 24) == F(15, 8))
    check(F(1, 8)**2 > F(1, 288) == third*F(1, 48)-F(2, 24**2))
    print("Unit, cap and variable-length margins passed")


def runs():
    for modulus in (6, 30, 210):
        for v in range(1, modulus, 2):
            for j in range(1, 12):
                check({(r-j*v) % modulus for r in range(1, modulus, 2)}
                      == set(range((1-j) % 2, modulus, 2)))
    tests = 0
    for k in range(3, 15):
        for width in (200, 201, 297, 399):
            weights = [max(0, min(width, (k-j)*200+width)) for j in range(k+2)]
            budget = sum(w*w for w in weights[4::2])
            check(budget == width**2*((k-2)//2)+(width-200)**2*(k % 2))
            if k >= 4:
                check(sum(weights[5:]) == width*(k-4)+width-200)
            for tail in product((0, 1), repeat=k-2):
                bits = (0, 0, 0, 0)+tail
                blocks = [0]
                last = 0
                for j in range(4, k+2):
                    if bits[j]:
                        if not bits[j-1]:
                            blocks.append(0)
                        left = max(last, 200*j-width)
                        last = 200*min(j, k)
                        blocks[-1] += last-left
                extra = sum(weights[j]*bits[j if j % 2 else j-1] for j in range(5, k+2))
                diff = sum(w*w for w in blocks)-budget-extra**2
                check(diff <= 0 or diff**2 <= 4*budget*extra**2)
                tests += 1
    print("Odd residue phase and overlapping run bounds passed", tests)


def chart():
    c = F(201, 200)
    theta = c-1
    # Haar weights of divisibility patterns, retaining only primes through 31.
    ps = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    extra = mass = 0
    for bits in product((0, 1), repeat=len(ps)):
        rho = w = F(1)
        for p, bit in zip(ps, bits):
            w *= F(1 if bit else p-1, p)
            if bit:
                rho *= F(p-1, p)
        extra += 2*w*max(rho-F(37, 50), 0)
        mass += w
    check(mass == 1 and extra < F(121, 1000))
    base = F(96, 1000)+F(121, 1000)*theta
    check(base == F(96605, 10**6))
    low, high = F(300, 1000), F(329, 1000)
    ell = F(688, 1000)
    check(2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(4))-theta > ell)
    check(F(37, 100)*(1+low**2)+base < F(1, 2))
    check(F(1, 2)*(1+high**2) < (1+ell)*high)
    check(low*(1+F(25, 3)*F(74, 100)) > ell)
    for j in range(300, 329):
        lo, x = F(j, 1000), F(j+1, 1000)
        bound = (1+x*x)*F(1, 2)-ell*x+F(25, 3)*(F(37, 100)*(1+x*x)+base-F(1, 2))
        lower = F(lo, c)
        check(lower <= bound < F(1, 2))
        q = F(bound-lower, 1-bound-lower)
        check(F(theta, 3) < lo and c*F(1, 10)+c*q < lo)
        for k in range(4, 100):
            diff = k*lo-q*(c*(k-4)+theta)
            check(diff > 0 and diff**2 > c*c*((k-2)//2)+theta**2*(k%2), j, k)
    print("Strip winner bound and all prefix certificates passed")


def notch():
    c, a, b = F(201, 200), F(1, 2), F(51, 100)
    p = c*F(1, 2)
    unit, d, e = F(4, 15), F(2, 15), F(4, 15)
    old = F(1, 20)+(1-F(1, 20))*unit
    s = old+unit*(c-1)+(d-unit)*(b-a)
    pre = F(1, 20)+(a-F(1, 20))*unit+(p-a)*d
    even = F(1, 20)+(p-a)*e
    restored = d*(b-a)*F(1, 7)
    check(restored == F(1, 5250) and F(1, 20) < a*F(1, 7) < b*F(1, 7) < p)
    s += restored
    pre += restored
    even += 2*restored
    check(p*d <= pre and p*e > even and p*(d+e) <= pre+even)
    check(s == F(3187, 10500) and (d*c)**2 < 4*s-1 < F(1, 4))
    zeta = sum(F(1, k*k) for k in range(1, 201))
    hit = F(2, zeta+F(1, 200))*(F(5, 12)+F(7, 240))-(F(2, zeta)-1)*F(1, 9)-F(1, 400)
    check(hit-2*unit*(b-a) > F(1, 2))
    for n in (200, 400, 800):
        speeds = {i for i in range(1, 201*n//200+1) if 20*i <= n or
                  (i % 2 == 0 and oracle.gcd(i//2, 30) == 1 if n < 2*i and 100*i <= 51*n
                   else oracle.gcd(i, 30) == 1)}
        restored_indices = {j//7 for j in speeds if n < 2*j and 100*j <= 51*n and j % 7 == 0}
        if n == 800:
            check(58 in restored_indices and 58 not in speeds)
        speeds.update(restored_indices)
        check(all(i//j in speeds for i in speeds for j in range(1, i+1) if i % j == 0))
        x = 1-oracle.exact_p_N(sorted(speeds), n)
        check(x > F(1, 2) and x*x > F(4*len(speeds), n)-1)
    print("Nonmonotone chart controls passed")


if __name__ == "__main__":
    controls()
    jumps()
    margins()
    runs()
    chart()
    notch()
