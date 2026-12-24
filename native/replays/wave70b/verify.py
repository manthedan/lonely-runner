"""Exact Wave 70B certificates. The optimizer only proposes integer weights."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(value, detail):
    if not value:
        raise ArithmeticError(detail)


def hit(a, q, n):
    x = a % q
    return x*n < q or (q-x)*n <= q


def examples():
    for h in (8, 16, 32, 64):
        n = 4*h
        check(all(any(hit(u*a, n, n) for u in range(1,n,2))
                  for a in range(1,n,2)), "one shell endpoint")
        check(all(any(hit(u*a, n, n-1) for u in range(1,2*h,2))
                  for a in range(1,n,2)), "one shell")
        b = 2*h
        exps = list(range(0,b+1,2))+list(range(b+1,2*b,2))
        odds = [pow(3,-i,8*b) for i in exps]
        check(len(set(odds)) == b+1, "two shells size")
        for q in (4*b,8*b):
            check(all(any(hit(u*a,q,8*b//3) for u in odds)
                      for a in range(1,q,2)), "two shells")
    for k in (19,20,31):
        check(oracle.exact_L(range(1,k+1))[0] == F(1,k+1), "consecutive")
    print("Uniform barriers and consecutive equality passed")


def endpoint():
    for n in (20,21):
        for j in range(1,9):
            t = 1 << j
            q = 64*t
            counts = [sum(hit(a,q,n) for a in range(i,q,64))
                      for i in range(1,64,2)]
            check(sum(counts)*128 <= 13*32*t, "deep mean")
            if t >= 8:
                check(max(counts)*8 <= t, "deep projection")
            else:
                check(max(counts)==1 and sum(counts)==3*t, "small projection")
        check(all(sum(hit(a,q,n) for a in range(1,q,2))==c
                  for q,c in [(16,0),(32,2),(64,4),(128,6)]), "hit counts")
    s = [frozenset((i+x)%16 for x in (0,1,11)) for i in range(16)]
    check(all(len(a & b)<=1 for a,b in combinations(s,2)), "triple intersections")
    check(all(not (s[i] & s[i+8]) for i in range(8)), "antipodes")
    # Enumerate t=1 projections. A zero-cost entry on shell one means t=1/2.
    for entry in (0,1):
        rep = (0,1,3,5,7,10,12,14) if entry else (0,1,3,5,7,8,10,12,14)
        expected = {tuple(sorted((i+a)%16 for i in rep)) for a in range(16)}
        found = set()
        for z in combinations_with_replacement(range(16),9-entry):
            if len({i%8 for i in z}) != 8:
                continue
            holes = set(range(16))-set(z)-{(i+1)%16 for i in z}
            if len({i%8 for i in holes}) <= entry:
                check(len(holes)==entry, "unique missing lift")
                found.add(z)
        check(found == expected and len(found)==16, "endpoint orbits")
        outsiders = [pow(3,-i,64) for i in rep] + [2*pow(3,-9,32)]*entry
        v = outsiders+[16*(2*i+1) for i in range(11)]
        check(all(any(hit(u*a,q,21) for u in outsiders)
                  for q in (32,64) for a in range(1,q,2)), "canonical covers")
        check(oracle.exact_L(v)[0] > F(1,20), "canonical continuous test")
    for q in (6,12,24,48,96):
        for u in range(1,q,2):
            for a in range(1,q//3,2):
                lifts = [i for i in range(a,q,q//3) if i%3]
                for n in (20,21):
                    actual = sum(hit(u*i,q,n) for i in lifts)
                    if u%3:
                        pred = int(q>=24 and u*a%(q//3) in (1,q//3-1))
                    else:
                        pred = 2*int(q==96 and (u//3)*a%32 in (1,31))
                    check(actual==pred, "odd twist")
    print("Both endpoint orbits, canonical clearances and tripled grid passed")


def exceptional_line():
    for e in (1,3,5):
        check(5*3**e % 256 not in (7,249) and 7*3**e % 256 not in (5,251),
              "log separation")
    for b in (16,32,64,128):
        u = set(range(1,b,2)) | set(range(b+2,2*b,2))
        for e in range(1,b,2):
            check(len(u & {(x+e)%(2*b) for x in u})==e-1, "overlap")
        if b==16:
            logs = {}
            for i in range(2*b):
                x = pow(3,i,8*b)
                logs[min(x,8*b-x)] = i
            for deleted in (None,0,b):
                s = set(range(2*b))-u-{deleted}
                counts = [sum((i-logs[h])%(2*b) in s for h in (1,3,5,7))
                          for i in range(2*b)]
                check(sum(v<2 for v in counts)==(2 if deleted is None else 4),
                      "third shell holes")
    print("Exceptional line projection and separation passed")


def digits():
    for j in range(1,9):
        # Every shifted edge-product pattern on a fixed interval is equiprobable.
        for gap in range(1,j):
            outputs = [0]*(1 << (j-gap))
            for x in range(1 << j):
                outputs[(x ^ (x >> gap)) % len(outputs)] += 1
            check(set(outputs)=={1 << gap}, "shift products")
    for b in (8,16,32,64):
        for n in range(2*b+1,4*b):
            a = F(2*b,n)
            for i,r in product(range(b.bit_length()),range(-5,6)):
                x = a*F(2)**(i+r)
                check((x+F(1,2))//1-x == x%1-(2*x)%1, "difference")
                check(2*(x%1)-(2*x)%1 == (2*x//1)%2, "digit")
    print("Binary identities and finite shift independence passed")


def weights(b, n, w, cap):
    shells = [1 << j for j in range(b.bit_length()-w)]
    # Dictionary rows are common-denominator numerators with RHS last.
    rows = []
    for j in range(1-len(shells), cap+1):
        t, d = 1 << max(j,0), 1 << max(-j,0)
        row = [d*(2*((4*b*l*t+n*d)//(2*n*d))-int(l>1 and l*t==d))
               for l in shells]
        rows.append(row+[2*t])
    rows.append([4*b*l*(2 << cap)+n for l in shells]+[2*n*(2 << cap)])
    basis = list(range(len(shells),len(shells)+len(rows)))
    free = list(range(len(shells)))
    cost = [-l for l in shells]+[0]
    den = 1
    for step in range(512):
        if min(cost[:-1]) >= 0 or b*cost[-1]*2 > (n-2)*den:
            break
        i = cost.index(min(cost[:-1]))
        j = min((F(r[-1],r[i]),basis[k],k) for k,r in enumerate(rows) if r[i]>0)[2]
        a = rows[j]
        pivot = a[i]
        def transform(r):
            z = [(v*pivot-u*r[i])//den for v,u in zip(r,a)]
            z[i] = -r[i]
            return z
        cost = transform(cost)
        rows = [transform(r) for r in rows]
        rows[j] = a
        a[i] = den
        free[i],basis[j] = basis[j],free[i]
        den = pivot
    vals = [rows[basis.index(i)][-1] if i in basis else 0 for i in range(len(shells))]
    return shells, vals, den


def certify(b,n,w):
    cap = 6
    ls, y, den = weights(b,n,w,cap)
    check(den>0 and min(y)>=0, "weight signs")
    mass = sum(l*v for l,v in zip(ls,y))
    check(4*b*mass*(2 << cap)+n*sum(y) <= 2*n*(2 << cap)*den, "tail")
    delta = 2*b*mass-(n-2)*den
    if delta<0:
        return False
    exact = {l for l,v in zip(ls,y) if v>0}
    for j in range(1-len(ls),cap+1):
        num, div = 1 << max(j,0), 1 << max(-j,0)
        cost = 0
        for l,v in zip(ls,y):
            rounded = (4*b*l*num+n*div)//(2*n*div)
            cost += v*div*(2*rounded-int(l>1 and l*num==div))
        check(cost<=2*num*den, "finite column")
        if cost==2*num*den and div>1:
            exact.discard(div)
    return delta>0 or len(exact)>=2


def finite():
    total = 0
    for i in range(3,14):
        b = 1 << i
        for n in range(2*b+6,4*b,2):
            check(certify(b,n,2), ("odd majority", b,n))
            total += 1
    print(total, "odd-majority weight certificates including the unbounded tail")


if __name__ == "__main__":
    examples()
    endpoint()
    exceptional_line()
    digits()
    finite()
