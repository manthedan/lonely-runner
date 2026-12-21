"""W32A Phase 2: rational dual integrals and finite side conditions only."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path

root = Path(__file__).resolve().parent


def check(ok, what):
    if not ok:
        raise ValueError(what)


def integral(l, r, slope, intercept):
    l = max(l, intercept/slope)
    if l >= r:
        return F(0)
    return (r-l)*(slope*(r+l)/2-intercept)


def rational_dual(a, D):
    cuts = sorted({F(0)} | {z/i for i in range(1, D+1) for z in (F(1), a)})
    I = F(0)
    for l, r in zip(cuts, cuts[1:]):
        active = [1] + [i for i in range(2,D+1) if l*i >= a and r*i <= 1]
        I += integral(l,r,F(len(active)),sum(a/i for i in active))
    H = sum(F(1,i*i) for i in range(1,D+1))
    J = (1-a)**2/2
    check(I < H*J, "strict gain")
    return J - F(3,5)*(H*J-I)


def binary_dual(a):
    # h_j(s)=(2^(j+1)-1)s-(j+1)a or s-a when the predecessor is nonpositive.
    # Its positive part on dyadic shell j is the maximum of the affine prefix sums and zero.
    value = F(0)
    for j in range(5):
        l, r = F(1, 2**(j+1)), F(1, 2**j)
        value += integral(l,r,F(2**(j+1)-1), (j+1)*a)/2
    check(5*a >= 2, "all subsequent shells vanish")
    check(value == F(31449,224000), "binary integral")
    return value


def side_conditions():
    for line in (root/'inputs/phase1.sha256').read_text().splitlines():
        digest, name = line.split()
        check(sha256((root/name).read_bytes()).hexdigest() == digest, name)
    z = sum(F(1,i*i) for i in range(1,11))
    check(F(3,2)<z and z+F(1,10)<F(5,3), "zeta via integral tail")
    check(2*sum(F((-1)**(i+1),i) for i in range(1,12)) < F(3,2), "log bound")
    units = [k for k in range(30) if gcd(k,30)==1]
    C = F(1,5)+F(4,5)*F(len(units),30)
    check(C==F(31,75) and C+F(11,20)<1 and C<F(1,2), "chart example")
    for x in range(30):
        for y in range(30):
            if gcd(x,y,30)==1:
                check(any((y+j*x)%30 in units for j in range(30)), "unit row")
    for h in [F(1,2), F(1,4), F(1,16)]:
        p = [1-h+h*h/2,h-h*h,h*h/2]
        check(min(p)>=0 and sum(p)==1 and p[1]+2*p[2]==h and 2*p[2]==h*h, "cell")
    check(len((root/'blueprint_phase2.md').read_text().splitlines())<=100, "proof line cap")
    print("Phase 1 hashes, mixed-factor bounds, CRT and cell checks passed")


if __name__ == '__main__':
    side_conditions()
    a = F(2,5)
    for label, cost in [('full',rational_dual(a,48)), ('binary with both cosets',binary_dual(a))]:
        m = F(19,12)
        endpoint = a*m + cost*m*m*F(51,50)
        check(a*a/2 <= cost < F(143,1000) and a*m + F(143,1000)*m*m*F(51,50) < 1, "common bound")
        check(cost > 0 and endpoint < 1, label)
        print(label, "dual coefficient", cost, "strict slack >=", 1-endpoint)
