from fractions import Fraction as F
from itertools import combinations


def check(ok):
    if not ok:
        raise ValueError("certificate failed")


def scan(V, d, first=False):
    # Sweep rising endpoints. Jump across an open forbidden component.
    a, b = 1, V[0]
    simple = False
    while a < d*b:
        active = 0
        for v in V:
            r = a*v % (d*b)
            if r < b or r > (d-1)*b:
                a, b = d*((a*v+b)//(d*b))+1, v
                break
            if r == (d-1)*b:
                active += 1
        else:
            if first:
                return F(a*V[0], d*b)
            if not active:
                return 0
            simple |= active == 1 and sum(a*v % (d*b) == b for v in V) == 1
            # advance to next rising endpoint strictly later
            a, b = min(((d*((a*v-b)//(d*b)+1)+1, v) for v in V),
                       key=lambda p: F(*p))
    if first:
        raise ValueError("empty")
    return 1 if simple else 2


for k in range(3, 13):
    counts = [0]*3
    for V in combinations(range(1, 19), k):
        counts[scan(V, k+1)] += 1
    check(counts[2] == 0 and counts[1] == (6,6,5,3,4,2,2,1,1,1)[k-3])
    print(k, counts)

for k, target in enumerate((F(68,105), F(99,136), F(77,120)), 2):
    result = max((scan(V,k+1,True), V) for V in combinations(range(1,36), k))
    check(result[0] == target)
    print(k, result)

for k in range(8, 101):
    p = F(2,k)
    check(1-k*p+F(5,12)*k*(k-1)*p**2-F(1,12)*k*(k-1)*(k-2)*p**3
          == F(k-4,3*k*k))
    check(27 < k**2)
    check(2*3**3*k**54 < k**93)
    check(3*k**3*F(1,k**7) < F(1,6*k))
check(scan((10285,26740,35319,46187,61005),6,True) == F(39083,32088))
print("PASS")
