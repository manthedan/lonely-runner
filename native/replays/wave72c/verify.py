"""Exact window certificate. Run with or without optimization."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

D = 22
ETA = F(9, 4000)
K = [0, F(2)] + [F(201, 200)] * (D - 1)
G = F(6079, 10000)
PENALTY = 2*G*sum(F(1, d*K[d]) for d in range(1, D+1))
E = 4*ETA*sum(F(K[d], d) for d in range(1, D+1))
KNOTS = [(F(0), F(-222, 1000)), (F(7, 50), F(21, 100)),
         (F(14, 27), F(33, 100)), (F(1), F(395, 1000))]


def check(cond, label):
    if not cond:
        raise AssertionError(label)


def weight(x):
    return F(1) if x == 0 else max(F(27, 100), min(F(1), F(7, 50*x)))


def margin(left, right):
    x, p = left
    y, q = right
    a, b = weight(x), weight(y)
    def mass(d):
        if y == 1:
            return F(3, 4) if d == 1 else F(1)
        return 1-max(0, 1-F(d*(x+y), 2))**2
    gain = G*sum(F(mass(d), d*d) for d in range(1, D+1))
    return a*b*gain-PENALTY*x*y*a*a*b*b-x*a*a-y*b*b-E+p*q


def main():
    check(G*(sum(F(1, d*d) for d in range(1, 201))+F(1, 200)) < 1,
          "primitive density")
    check(min(K[1:]) >= 1+2*ETA, "deletion prices")
    check([weight(x) for x, p in KNOTS] == [1, 1, F(27, 100), F(27, 100)],
          "weight knots")
    margins = [margin(i,j) for i,j in combinations_with_replacement(KNOTS, 2)]
    print([int(10**6 * t) for t in margins])
    check(min(margins) > F(6, 1000), "window inequalities")
    print("Excluded cost", F(3, 2)+ETA, "common budget", F(3, 4)+F(ETA, 2))


C = (1,2,3,6)
W = (2,2,1,1)


def cls(i):
    return (i % 2 == 0)+2*(i % 3 == 0)


def quadrature(J, res):
    base = res
    for j in range(1, J+1):
        base *= j
    rows = []
    for j in range(1, J):
        n = res
        while n > 1 and n*j*j >= 2*res:
            n //= 2
        check(base % (n*j*(j+1)) == 0, "quadrature grid")
        step = base//(n*j*(j+1))
        for h in range(n+1):
            rows.append((j, base//(j+1)+h*step, step*(1 if h in (0, n) else 2)))
    return base, rows


J = 100
BASE, ROWS = quadrature(J,256)


def support(z, cap):
    scale = BASE
    for q in z+cap:
        scale *= q.denominator
    cost = [int(v*scale) for v in z]
    low = [0]+[-int(cap[d]*scale)//d for d in range(1,4)]
    p = [0]+[cost[d%6]//d for d in range(1,J)]
    check(all(p[d]*d == cost[d%6] for d in range(1,J)), "shell grid")
    total = 0
    for j, x, w in ROWS:
        t = x*(scale//BASE)
        one = max(t-p[1],low[1])
        two = max(t-p[2],low[2]) if j>=2 else 0
        three = max(t-p[3],low[3]) if j>=3 else 0
        both = 0
        for d in range(4,j+1):
            if t<=p[d]:
                continue
            if d%6==0:
                both += t-p[d]
            elif d%3==0:
                three += t-p[d]
            elif d%2==0:
                two += t-p[d]
            else:
                one += t-p[d]
        total += w*max(0,one+max(0,two,three,two+three+both))
    free = [F((1-x)**2,6*(1+x))+F(1,J) for x in z]
    a,b,c = [max(F(1,J)-F(z[d],d),-F(cap[d],d)) for d in range(1,4)]
    a += free[1]+free[5]
    b += free[2]+free[4]
    c += free[3]
    return F(total,2*scale*BASE)+F(max(0,a+max(0,b,c,b+c+free[0])),J)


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
    check(margin > F(9, 10000), "mesh margin")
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

def incidence():
    # Wave 71C reference prefixes and all alternative support cells.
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


    earliest = F(1)
    for k,(a,i,b,j,x,y) in enumerate(cells):
        top = max([int(REFERENCE[2*k], 11)]+[f for z,f,g in MOVES if z == k])
        for d in range(1, top+1):
            if (a == 1 and cls(i*d) != 3) or (b == 1 and cls(j*d) != 3):
                earliest = min(earliest, F(2*d*x, a+b))
    check(earliest == F(1, 12), "first possible facing incidence")
    n, T = 8192, 1024
    harmonic = sum(F(1,d) for d in range(1,n+1))
    a, b = mass[1], F(mass[2],2)
    prob = F(sum(W[cls(i)]*W[cls(j)] for i,j in product(C, repeat=2)
                 if not (cls(i) & cls(j)) and i != 6), 24)
    check(prob == F(11,12), "primitive classes")
    def deficit(h):
        check(n*h <= T, "window")
        return 2*harmonic*h-F(n*h*h,T)
    gain = a*a*deficit(earliest)+2*a*b*prob*deficit(F(3*earliest,2))
    check(G*gain > (a+b)*(1+2*T*harmonic*F(13,2000000)), "incidence floor")
    print("Short incidence before", earliest, "must exceed", F(13,2000000))


if __name__ == "__main__":
    main()
    check(F(608,1000)*(sum(F(1,d*d) for d in range(1,201))+F(1,201)) > 1,
          "primitive upper bound")
    certify(F(5,2),F(1601,1000),[454,283,283,283],[660,440,518,322],283,48)
    incidence()
