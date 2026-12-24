"""Exact finite certificates for the mod-six endpoint and clipped-core tests."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def check(ok, label):
    if not ok:
        raise ValueError(label)


def pos(a, b: F, x: F, y: F):
    return F(max(0, a*y-b)**2 - max(0, a*x-b)**2, 2*a)


def support(z, J=80):
    # Keep implications to 1, and from every even index to 2.
    area = F(0)
    for j in range(1, J):
        x, y = F(1, j+1), F(1, j)
        odds = [1] + [d for d in range(3, j+1, 2) if z[d%6] <= d*x]
        evens = [d for d in range(2, j+1, 2) if d == 2 or z[d%6] <= d*x]
        cuts = sorted((F(z[d%6], d), d) for d in range(3, j+1)
                      if d*x < z[d%6] < d*y)
        a, e = len(odds), len(evens)
        b = sum(F(z[d%6], d) for d in odds)
        c = sum(F(z[d%6], d) for d in evens)
        for t, d in cuts + [(y, 0)]:
            w = max(x, min(t, F(c, e))) if e else t
            area += pos(a, b, x, w) + pos(a+e, b+c, w, t)
            if d % 2:
                a += 1
                b += t
            else:
                e += 1
                c += t
            x = t
    tail = sum(F((1-v)**2, 1+v) for v in z)
    return area + F(max(0, F(7, J) + F(tail, 6) - z[1]), J)


C = (1, 2, 3, 6)
W = {1: 2, 2: 2, 3: 1, 6: 1}
Z = [F(i, 100) for i in (21, 59, 36, 44, 36, 59)]
LO, HI = F(6079, 10000), F(608, 1000)


def primitive(i, j):
    return not (i%2 == j%2 == 0 or i%3 == j%3 == 0)


def kernel(r: F):
    total = F(0)
    for i, j in product(C, repeat=2):
        if primitive(i, j):
            z = [F(r*Z[i*d%6]+Z[j*d%6], r+1) for d in range(6)]
            total += W[i]*W[j]*support(z)
    result = F(HI*total*(r+1)**2, 96*r)
    if r > 1:
        for x, y in product(Z, repeat=2):
            result += F(max(0, r*x-y)**2 - max(0, r*x-y-r+1)**2, 288*r)
    return result


def dual():
    H = sum(F(1, i*i) for i in range(1, 201))
    check(LO*(H+F(1, 200)) < 1 < HI*(H+F(1, 201)), "normalization")
    check(sum(W[i]*W[j] for i, j in product(C, repeat=2) if primitive(i, j)) == 24,
          "primitive weights")
    base = kernel(F(1))
    check(base < F(114556, 10**6), "equal kernel")
    for r, m, cap in [(F(6, 5), F(13, 8), 118972), (F(2), F(633, 400), 146651),
                      (F(5, 2), F(31, 20), 168861), (F(3), F(759, 500), 192846)]:
        k = kernel(r)
        check(k < F(cap, 10**6), "mixed kernel")
        value = F(sum(Z)*m, 6) + F((114556+cap)*m*m, 2*10**6)
        check(value < 1, "dual")
        print("R", r, "excluded cost", m, "upper bound", value)


def separate():
    for r, m, c, lower in [(F(2), F(313, 200), F(191, 1000), F(39, 25)),
                           (F(5, 2), F(307, 200), F(19, 100), F(38, 25)),
                           (F(3), F(301, 200), F(189, 1000), F(1501, 1000))]:
        V = F(m*m*(r-1)**2, 8*r)
        U, z = m*m+V, F(41, 100)
        check(6*c > 1 and 5*c < 1, "threshold tail")
        X = sum(F(1-d*c, d*d) for d in range(1, 6))
        Y = sum(F(1-d*d*c*c, 2*d*d) for d in range(1, 6))
        check(U*HI*X-V*z <= m and U*LO*Y-V*z*z/2 >= 1, "separate witness")
        check(lower*z+F(lower*lower, m*m)*(U*F(1343, 10000)+V*z*z/2) < 1, "lower")
    check(F(313, 200) < F(8195, 5184) < F(633, 400), "strict separation")


def cls(a):
    return (2 if a%2 == 0 else 1)*(3 if a%3 == 0 else 1)


def basis_solution(cols, target, indices):
    n = len(target)
    check(len(indices) == len(set(indices)) == n, "basis size")
    rows = [[cols[j][i] for j in indices] + [target[i]] for i in range(n)]
    for i in range(n):
        j = next(k for k in range(i, n) if rows[k][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [F(x, rows[i][i]) for x in rows[i]]
        for k in range(n):
            if i != k and rows[k][i]:
                rows[k] = [a-rows[k][i]*b for a, b in zip(rows[k], rows[i])]
    solution = {k: row[-1] for k, row in zip(indices, rows)}
    check(min(solution.values()) >= 0, "nonnegative mixture")
    check([sum(x*cols[k][i] for k, x in solution.items()) for i in range(n)] == target,
          "Palm balance, volume and boxes")
    return solution


def flow(m: F, masses, indices):
    types = list(product(masses, C))
    blocks = []
    for (a, i), (b, j) in combinations_with_replacement(types, 2):
        if not primitive(i, j):
            continue
        for sign in ([1, -1] if a != b else [1]):
            speed = F(abs(a+sign*b), 2)
            cuts = ([F(1), F(0), F(1, 8), F(1, 5), F(1, 4), F(1, 3), F(1, 2),
                     F(1, 10), F(3, 20)] if sign > 0 else [F(0), F(1), F(1, 2), F(1, 4), F(3, 4)])
            block = []
            for c in cuts:
                row = [F(0)]*(len(types)+1)
                for d in range(1, 11):
                    weight = F(masses[a]*masses[b]*W[i]*W[j], a*b*24*d*d)
                    t = max(0, 1-d*c) if sign > 0 else c
                    u = max(0, 1-d*d*c*c) if sign > 0 else c*c
                    for (A, I), (B, _) in {((a, i), (b, j)), ((b, j), (a, i))}:
                        idx = types.index((A, cls(d*I)))
                        row[idx] += weight*speed*t*(1 if sign > 0 or A < B else -1)
                        row[-1] += F(sign*weight*speed*speed*u, 2)
                block.append(row)
            blocks.append(block)
    cols = [row+[F(k == h) for h in range(len(blocks))]
            for k, block in enumerate(blocks) for row in block]
    target = [F(masses[a]*W[i], 6*a) for a, i in types] + [F(1)] + [LO]*len(blocks)
    check(sum(masses.values()) == m, "letter cost")
    basis_solution(cols, target, indices)
    print("mod-six Palm projection", m, len(target), "exact equations")


def witnesses():
    # Degree five plus a geometric upper bound on the exponential remainder.
    term = partial = F(1)
    for i in range(1, 6):
        term *= F(7, 4*i)
        partial += term
    check(partial + term*F(7, 24)*F(4, 3) < 6, "Palm discrepancy")
    flow(F(13, 8), {1: F(13, 16), 2: F(13, 16)},
         [0, 5, 14, 16, 22, 28, 41, 49, 56, 57, 59, 65, 69, 73, 79, 86, 87, 93,
          106, 111, 123, 124, 134, 136, 139, 144, 148, 150, 152, 162, 164, 167,
          179, 185, 192, 205, 210])
    flow(F(7, 4), {1: F(7, 4)}, [5, 6, 13, 14, 18, 19, 20, 27, 28, 37])


def cores():
    eps, s, delta = F(1, 2**220), F(1, 2**80), F(1, 2**64)
    check(F(1, 8)-2*eps > F(1, 10) and F(1, 10)*(1-F(2, 64))-F(1, 64) > F(1, 20),
          "interior variance")
    check((F(1, 16)-2*eps)*(1-F(2, 64))-F(1, 64) > F(1, 25), "long group")
    check(625*(F(2, 2**14)+4*eps) < F(1, 4), "large cutoff")
    check(F(1, 8*2**14) == F(1, 2**17), "large intensity")
    check(1+80*2*(800+F(1600*eps, s)) < 2**19, "intensity cap")
    loss = eps+F(2*eps, delta)
    check(F(1, 4)-(800*s+1600*eps) > F(1, 8), "small cutoff")
    check(1-2*delta > F(1, 2), "shrink")
    check(F(1, 2)-(1-2*delta)*(F(1, 2)-800*s-1600*eps-loss)+F(8*loss, s)
          < F(1, 2**55), "residual loss")
    check(F(1, 2**17)*F(1, 2**19)*F(1, 32**2)*F(1, 4)
          - F(8*4*eps, 32*delta*s) > F(1, 2**55), "missing pairs")


if __name__ == "__main__":
    dual()
    separate()
    witnesses()
    cores()
    print("Wave 70C exact certificates passed")
