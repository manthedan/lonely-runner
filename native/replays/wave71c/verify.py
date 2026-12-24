"""Rational certificates for switch matching and simultaneous core tests."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def check(ok, label):
    if not ok:
        raise ValueError(label)


C = (1, 2, 3, 6)
W = (2, 2, 1, 1)


def cls(i):
    return (i % 2 == 0) + 2*(i % 3 == 0)


def strips(J):
    # A common denominator divisible by every shell and quadrature denominator.
    base = 1
    for j in range(1, J+1):
        base *= j
    base *= 128
    rows = []
    for j in range(1, J):
        n = 128
        while n > 1 and n*j*j >= 256:
            n //= 2
        check(base % (n*j*(j+1)) == 0, "quadrature grid")
        step = base//(n*j*(j+1))
        for h in range(n+1):
            rows.append((j, base//(j+1)+h*step, step*(1 if h in (0, n) else 2)))
    return base, rows


BASE, ROWS = strips(120)


def support(z, cap):
    # For d>=3 only positive parts enter. The cap is nonpositive in the reward.
    scale = BASE
    for x in z + cap:
        scale *= x.denominator
    cost = [int(v*scale) for v in z]
    ceiling = [int(v*scale) for v in cap]
    p = [0] + [cost[d % 6]//d for d in range(1, 120)]
    check(all(p[d]*d == cost[d % 6] for d in range(1, 120)), "shell grid")
    total = 0
    for j, x, w in ROWS:
        t = x*(scale//BASE)
        odd = max(t-p[1], -ceiling[1])
        even = max(t-p[2], -ceiling[2]//2) if j >= 2 else 0
        for d in range(3, j+1, 2):
            if t > p[d]:
                odd += t-p[d]
        for d in range(4, j+1, 2):
            if t > p[d]:
                even += t-p[d]
        total += w*max(0, odd+max(0, even))
    tail = sum(F((1-x)**2, 1+x) for x in z)
    return F(total, 2*scale*BASE) + F(max(0, F(7, 120)+F(tail, 6)-min(z[1], cap[1])), 120)


def pos(x, y):
    if x == y:
        return max(0, x)
    return F(max(0, y)**2-max(0, x)**2, 2*(y-x))


def certify(R, m, X, Y, c, n=60):
    R, c = F(R), F(c, 1000)
    X, Y = [[F(v, 1000) for v in row] for row in (X, Y)]
    slopes = [F(R*y-x, R-1) for x, y in zip(X, Y)]
    def Z(a):
        return [x+(a-1)*v for x, v in zip(X, slopes)]
    def mean(T):
        return F(sum(w*x for w, x in zip(W,T)), 6)
    def test(a, b):
        A, B = Z(a), Z(b)
        fac = F(1, a+b)
        g = mean([pos(c-y, c-y+b-1) for y in B])
        L = a*b-F(m*(b*mean(A)+a*mean(B)), 2)
        S = F(0)
        for i, j in product(C, repeat=2):
            if cls(i) & cls(j):
                continue
            z = [(A[cls(i*d)]+B[cls(j*d)])*fac for d in range(6)]
            cap = [(c+B[cls(j*d)])*fac for d in range(6)]
            S += W[cls(i)]*W[cls(j)]*support(z, cap)
        return fac*(L-F(m*m*(a-b)*g, 4)) - m*m*F(608, 1000)*(a+b)*S/96
    check(0 < c <= 1, "interpolation price")
    check(all(0 <= v <= 1 for v in slopes) and all(0 < v < 1 for v in X+Y), "prices")
    margin = F(1)
    for k in range(n+1):
        x = 1+F(k, n)*(R-1)
        for a,b in [(x,F(1)),(R,x)]:
            margin = min(margin, test(a, b))
    check(margin > F((R-1)**2, 2*n*n), "length interpolation")
    print("R", R, "excluded", m, "mesh margin above", int(margin*10**6), "millionths")


REFERENCE = (
    "000000000000004030202000101010101000a09080706050403020201010101010100000"
    "00000060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000000000020200000101010101010100000000000000000000000"
    "000040403030202020101010101010101010000000000000000000000000000040003020"
    "202000101010101010101000000000000000a00080706050404030302020201010101010"
    "1010101000a0908070605040302020101010101010000000000000000000007262514141"
    "313100202000101010101010101000000000000000000081716151414030302020201010"
    "101010101010100000000000000000000000625100413131202020001010101010101010"
    "00000000000000a2000072625141413030202020101010101010101010aa0000000000a4"
    "a39382726251414131312020201010101010101010100000000000000000000000000000"
    "002000000000001010101010101000000000000000000000003000202020000010101010"
    "101010101010000000000000000000000030000020200000000010101010101010100000"
    "000000006050004030302020202010101010101010101010101000000000000000500040"
    "303020202020001010101010101010101010"
)
MOVES = [(437, 0, 0), (90, 0, 0), (276, 0, 0), (413, 0, 0), (212, 0, 0), (317, 0, 0), (391, 1, 0), (110, 0, 0), (212, 6, 1)]

def witness():
    mass = {1: F(13*9, 160), 2: F(13*11, 160)}
    check(sum(mass.values()) == F(13, 8), "majorant cost")
    types = list(product(mass, C))
    cells = []
    for (a,i),(b,j) in combinations_with_replacement(types, 2):
        if cls(i) & cls(j):
            continue
        B, A = F(a+b, 2), F(b-a, 2)
        cuts = sorted({F(k, 12) for k in range(6*(a+b)+1)} |
                      {F(s, d) for d in range(1, 11) for s in (A, B)})
        for x, y in zip(cuts, cuts[1:]):
            cells.append((a,i,b,j,x,y))
    check(len(REFERENCE) == 2*len(cells) == 972, "contact cells")

    def column(k, f, g):
        a,i,b,j,x,y = cells[k]
        check(0 <= g <= f <= 10 and 2*y*f <= a+b and 2*y*g <= b-a, "orders and matching")
        q = F(6079, 10000)*mass[a]*mass[b]*W[cls(i)]*W[cls(j)]*(y-x)
        q *= F(1 if (a,i)==(b,j) else 2, 24*a*b)
        v = [F(0)]*9
        for d in range(1, f+1):
            w = int(d <= g)
            v[(a-1)*4+cls(d*i)] += F(q*(1+w), 2*d)
            v[(b-1)*4+cls(d*j)] += F(q*(1-w), 2*d)
            v[-1] += F(q*(1-w)*(x+y), 2)
        return v

    rows = [column(k, int(REFERENCE[2*k], 11), int(REFERENCE[2*k+1], 11))
            for k in range(len(cells))]
    target = [F(mass[a]*W[cls(i)], 6*a) for a,i in types]+[F(1)]
    rhs = [t-sum(v) for t,v in zip(target, zip(*rows))]
    moves = [[x-y for x,y in zip(column(k,f,g), rows[k])] for k,f,g in MOVES]
    system = [list(v)+[b] for v,b in zip(zip(*moves), rhs)]
    for i in range(9):
        j = next(j for j in range(i,9) if system[j][i])
        system[i], system[j] = system[j], system[i]
        system[i] = [F(x, system[i][i]) for x in system[i]]
        for h in range(9):
            if h != i:
                system[h] = [x-system[h][i]*y for x,y in zip(system[h],system[i])]
    sol = [r[-1] for r in system]
    check(min(sol) >= 0, "move weights")
    left = [F(1)]*len(cells)
    for w,(k,_,_) in zip(sol,MOVES):
        left[k] -= w
    check(min(left) >= 0, "reference weights")
    check([sum(a*b for a,b in zip(v,sol)) for v in zip(*moves)] == rhs, "incidences and volume")
    print("13/8 direct matching passed", len(cells), "cells")

    # Compare long incidences on terminal faces and on matched switches.
    jumps = [{} for i in C]
    def add(i,x,y,density):
        row = jumps[cls(i)]
        row[x] = row.get(x,F(0))+density
        row[y] = row.get(y,F(0))-density

    table = [(k,int(REFERENCE[2*k],11),int(REFERENCE[2*k+1],11)) for k in range(len(cells))]
    equal = set()
    for weight,(k,f,g) in zip(left+sol,table+MOVES):
        a,i,b,j,x,y = cells[k]
        if a == b and weight > 0 and f > 0:
            equal.add(a)
        mult = 1 if (a,i)==(b,j) else 2
        q = F(weight*mult*mass[a]*mass[b]*W[cls(i)]*W[cls(j)], 24*a*b)
        for d in range(1,f+1):
            if b == 1:
                continue
            speed = F(b-a if d<=g else a+b, 2)
            density = F(q*speed, d*d)
            lo, hi = F(x*d,speed), F(y*d,speed)
            add(d*j, lo, hi, -density if d<=g else density)
            if a == 2:
                add(d*i, lo, hi, density)
    check(equal == {1, 2}, "both homogeneous terminal families")
    for row in jumps:
        tail = density = last = F(0)
        check(max(row) == 1, "terminal support")
        for t in sorted(row,reverse=True):
            tail += density*(last-t)
            density -= row[t]
            last = t
            check(t == 1 or tail > 0, "strict tail dominance")
        check(density == 0 and tail > 0, "total dominance")
    print("Strict terminal time dominance passed for all four long classes")


def cores():
    eta, limit, c = F(1, 10000), F(232, 10000), F(1, 40)
    check(limit**2 > F(16*eta, 3), "averaged cutoff")
    root, neg = F(1, 100), F(142, 10000)
    check(root**2 == eta and neg**2 >= 2*eta, "negative gaps")
    beta = F(39, 100)
    check(F(1, 2)-3*limit-4*root-4*eta >= beta, "two successors")
    lower = F(F(beta, 2)-F(beta**2, 8)-c, 3)
    upper = limit+neg+eta+F(2*eta, c)
    check(lower > upper, "divisible edges")
    print("core contradiction", lower, ">", upper)


if __name__ == "__main__":
    zeta = sum(F(1, d*d) for d in range(1, 201))
    check(F(6079, 10000)*(zeta+F(1, 200)) < 1 < F(608, 1000)*(zeta+F(1, 201)),
          "Haar normalization")
    check(F(313, 200) < F(8195, 5184) < F(1581, 1000) < F(159, 100) < F(321, 200),
          "both separate tests")
    witness()
    cores()
    certify(2,F(321,200),[550,280,320,220],[660,420,490,290],260,20)
    certify(F(5,2),F(159,100),[485,273,305,214],[658,450,515,325],250,32)
    certify(3,F(1581,1000),[425,265,290,208],[654,479,539,360],240)
