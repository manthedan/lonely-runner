"""Exact replay. All interval endpoints remain rational."""
from fractions import Fraction as F
from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("certificate failure")


def witness(speeds, time):
    D = len(speeds)+1
    check(all(0 < a < b for a,b in zip(speeds,speeds[1:])))
    arcs = sorted((F(D*m-1, D*v), F(D*m+1, D*v))
                  for v in speeds for m in range(2+int(time*v)))
    right = F(0)
    for lo, hi in arcs:
        if lo >= right:
            break
        right = max(right, hi)
    check(right == time)
    check(min(min(t % 1, (-t) % 1) for t in (v*time for v in speeds)) == F(1, D))
    return speeds[0]*time


def family():
    # The endpoint coefficients are multiplied by 1/(5*v).
    def expressions(n):
        d, a, b, c = (11*n, 24*n+1, 36*n+1, 99*n+1)
        # Cross-products for each consecutive overlap and final clearance.
        arcs = [(1,d),(11,c),(6,b),(6,a),(26,c),(11,b),(31,c)]
        return ([u*y-(v-2)*x for (u,x),(v,y) in zip(arcs, arcs[1:])] +
                [v*x-u*y for (u,x),(v,y) in zip(arcs, arcs[1:])] +
                [31*x-l*c for x,l in zip((d,a,b),(1,6,11))] +
                [h*c-31*x for x,h in zip((d,a,b),(4,9,14))])
    check(all(y >= x > 0 for x,y in zip(expressions(2), expressions(3))))
    for n in (2, 3, 10, 100, 10000):
        check(witness((11*n,24*n+1,36*n+1,99*n+1), F(31,5*(99*n+1))) == F(341*n, 5*(99*n+1)))
    print("Four-speed family certified, limit", F(341,495))


def grid():
    widths = []
    for i in range(30,81):
        for j in range(i,210):
            arcs = sorted((F(30*(5*m-1), v+1), F(30*(5*m+1), v))
                          for v in (i,j) for m in range(1,6))
            r, width = F(1), F(0)
            for lo,hi in arcs:
                width = max(width, min(lo,F(10,3))-r)
                r = max(r,hi)
            widths.append(max(width,F(10,3)-r))
    check(len(widths) == 7905 and min(widths) == F(2,13))
    print("Grid cells, minimum gap", len(widths), min(widths))


def restrict(A,i,j,q):
    if q*A[j][i] <= 1:
        return None
    if q >= A[i][j]:
        return A
    return [[min(A[l][m], A[l][i]*q*A[j][m]) for m in range(len(A))] for l in range(len(A))]


def chains(A,i,u):
    yield u*A[0][i]
    k = len(A)
    for j in range(1 if k == 4 else 0,k):
        if i == j:
            continue
        for n in range(1,24 if k == 4 else 30):
            v = (k+1)*n+1
            if v-2 >= u*A[j][i]:
                break
            if v*A[i][j] <= u:
                continue
            B = restrict(A,i,j,F(u,v-2))
            if B:
                C = restrict(B,j,i,F(v,u))
                if C:
                    yield from chains(C,j,v)


def four():
    grid()
    bounds = (F(1),F(8),F(13),F(32))
    A = [[F(1) if i <= j else bounds[i] for j in range(4)] for i in range(4)]
    results = list(chains(A,0,1))
    check(len(results) == 759 and max(results) == F(31,9))
    print("Chain nodes, supremal endpoint in laps", len(results), max(results)/5)
    family()


def five():
    A = [[F(1 if i <= j else 16) for j in range(5)] for i in range(5)]
    results = list(chains(A,0,1))
    check(len(results) == 3333 and max(results) == F(95,11))
    print("Five-speed nodes, supremum below ratio 16",len(results),max(results)/6)

    def speeds(n):
        return (9139*n, 20995*n+1, 26455*n+1, 34595*n+2, 45695*n+1)

    def differences(n):
        p,a,b,c,e = speeds(n)
        arcs = [(1,p),(7,e),(7,c),(7,b),(7,a),(13,c),(19,e),
                (13,b),(19,c),(7,p),(37,e),(19,a),(25,b)]
        return ([u*y-(v-2)*x for (u,x),(v,y) in zip(arcs, arcs[1:])] +
                [v*x-u*y for (u,x),(v,y) in zip(arcs, arcs[1:])] +
                [25*x-l*b for x,l in zip((p,a,c,e),(7,19,31,43))] +
                [h*b-25*x for x,h in zip((p,a,c,e),(11,23,35,47))])
    check(all(y >= x > 0 for x,y in zip(differences(1),differences(2))))
    check(F(25*9139,6*26455) == F(95,66))
    for n in (1,2,10,10000):
        V = speeds(n)
        check(witness(V,F(25,6*V[2])) == F(25*9139*n,6*(26455*n+1)))


def mask(i,j):
    return sum(1 << b for b in range(7) if (j+i*b)%7 in (0,6))


def boxes(types, stop):
    cells = [((F(0),F(7)),)*4]
    counts = []
    for l in range(1,stop+1):
        if l%7 == 0:
            continue

        def cuts(i,x,y):
            for j in range(int(x*l), -(-y*l//1)):
                yield (max(x,F(j,l)),min(y,F(j+1,l))),mask(i,j)
        new = []
        for cell in cells:
            for parts in product(*(cuts(i,*p) for i,p in zip(types,cell))):
                covered = mask(1,0)
                for _,bits in parts:
                    covered |= bits
                if covered == 127:
                    new.append(tuple(p for p,_ in parts))
        cells = new
        counts.append(len(cells))
    check(not cells)
    print("Digit cells",types,counts)


def mod49(types):
    survivors = []
    for ds in product(range(7), repeat=4):
        speeds = (1,)+tuple(i+7*d for i,d in zip(types,ds))
        if all(any((v*m+6)%49 <= 12 for v in speeds)
               for m in range(1,49) if m%7):
            survivors.append(speeds)
    check(len(survivors) == (12 if types[-1] == 3 else 0))
    for speeds in survivors:
        check(any(all((2*v*m+(49 if i>=3 else 0)+13)%98 > 26
                      for i,v in enumerate(speeds))
                  for m in range(1,49) if m%7))
    print("Mod 49", types, len(survivors), "before half shift, zero after")


def six():
    for n in range(2,15):
        good = sum(7*min(i,n-i)>n for i in range(n))
        middle = sum(n<7*min(i,n-i)<2*n for i in range(n))
        check(2*good >= n and (2*good != n or n == 2))
        check(2*middle <= n and (2*middle != n or n == 4))
    for pair,stop in [((1,1),11),((1,2),6),((3,3),10)]:
        types = (1,1)+pair
        mod49(types)
        boxes(types,stop)



def window(j,D,gamma):
    b = gamma/2
    B = -(-(16*j/b**(j+1))//1)
    A = B**j
    for m in range(2,j+1):
        A *= m
    eps = F(1,100*D*A**4)
    U = 4/(eps*b**j)
    check(2*j/(b*B)+(U*eps)**(-2) < b**j)
    check(8*A*A*eps < F(1,D*A) and 4*A <= U)
    return min(b,F(1,4*D*A)),U


def constants():
    gamma,_ = window(5,7,F(1,5)-F(1,7))
    _,bound = window(6,7,gamma)
    check(bound < 2**34695)
    _,direct = window(6,7,F(1,42))
    check(direct < 2**1320)
    print("Six-speed bounds below 2^34695 and (using five-speed clearance) 2^1320")
    for k in range(2,9):
        gamma = F(1,2)-F(1,k+1)
        for j in range(2,k+1):
            gamma,_ = window(j,k+1,gamma)
            if gamma.denominator.bit_length() > 5000:
                break

if __name__ == "__main__":
    four()
    five()
    six()
    constants()
