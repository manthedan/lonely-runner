#!/usr/bin/env python3
"""Independent exact cross-audit. No target verifier or external packages required."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import lcm

H = F(1, 2)
SIGNS = (-1, 1)


def require(ok, *context):
    if not ok:
        raise ArithmeticError(context)


def norm(x):
    return min(x % 1, (-x) % 1)


def clear(lo, hi, d):
    """A whole closed real interval fits between consecutive open forbidden arcs."""
    return lo <= hi and (lo - d) % 1 + (hi - lo) <= 1 - 2*d


def level(V, A):
    # A peak requires an increasing and a decreasing active branch (possibly same tent).
    ts = {F(j-a-b, v+w) % 1 for v, a in zip(V, A) for w, b in zip(V, A)
          if v <= w for j in range(v+w)}
    return max(min(norm(v*t+a) for v, a in zip(V, A)) for t in ts)


def schedule(q):
    """Use modular arithmetic to form times. Signed v denotes required bit 1 (+) or 0 (-)."""
    if q < 6:
        D = 2*q*lcm(*range(1, q))
        for i in range(D):
            yield F(i, D), None
        return
    if q % 2 == 0:
        yield F(1, q), (-q//2,)
    if q % 2:
        yield F(1, 3*q), (1, 2)
        r = pow(q-2, -1, 2*q)
        yield F(r, 2*q), (q-2, -2)
    elif q % 8 == 4:
        x = q//4
        y = 2*x-1
        yield F(1, y), (y, 2*y)
        yield F(pow(4, -1, x), x) + F(4, 3*q*q), (x, 2*x, 2-q)
    elif q % 8 == 0:
        power = q & -q
        x = q//power
        yield F(3*q+1, 3*q*x), (x, 2*x)
        for i in range(1, power.bit_length()-3):
            y = x << i
            yield F(3*q+2, 6*y*q), (-y, 2*y)
        yield F(6*q+4, 3*q*q), (-q//4, q//2, q-1)


def requirements(V, q, t):
    """Test both choices by direct modular inequalities, with both endpoints included."""
    D = 2*t.denominator
    forced = set()
    for v in V:
        z = 2*t.numerator*v % D
        h = (z + D//2) % D
        zero = D <= q*z <= (q-1)*D
        half = D <= q*h <= (q-1)*D
        if not zero and not half:
            return None
        if not zero:
            forced.add(v)
        if not half:
            forced.add(-v)
    return forced


def covers(rows, variables):
    # Parallel truth table. Each bit is one assignment of the listed variables.
    size = 1 << len(variables)
    full = (1 << size)-1
    masks = {}
    for i, v in enumerate(variables):
        block = 1 << i
        m = ((1 << block)-1) << block
        while 2*block < size:
            m |= m << (2*block)
            block *= 2
        masks[v], masks[-v] = m, full ^ m
    seen = 0
    for row in rows:
        mask = full
        for s in row:
            mask &= masks[s]
        seen |= mask
    return seen == full


def half():
    for q,base in [(2,[F(0)]),(3,[F(0),F(1,6)]),(4,[F(1,12),F(1,4)]),
                   (5,[F(1,15),F(7,10)])]:
        rows = [requirements(range(1,q),q,t+h) for t in base for h in (0,H)]
        require(None not in rows and covers(rows,range(1,q)), "small formula",q)
    times = {}
    qs = set(range(2, 513)) | {2**i for i in range(10, 17)} | {
        12*65, 24*97, 48*127, 3*2**12, 5*2**13, 65535, 65538, 65540}
    for q in sorted(qs):
        V = range(1, q)
        rows = []
        T = []
        for t, signed in schedule(q):
            for flip in range(1 if signed is None else 2):
                s = (t+flip*H) % 1
                row = requirements(V, q, s)
                if signed is not None:
                    expected = {-v if flip and v%2 else v for v in signed}
                    require(row == expected, "time", q, s, row, expected)
                if row is not None:
                    rows.append(row)
                    T.append(s)
        coords = V if q <= 21 else sorted({abs(v) for row in rows for v in row})
        require(covers(rows, coords), "uncovered half start", q)
        if q >= 6:
            require(len(T) <= 2*q.bit_length(), "list length", q)
            if q%4 == 0:
                require(not covers(rows[2:], coords), "omission undetected", q)
        if q <= 12:
            times[q] = list(dict.fromkeys(T))
        if q <= 17:
            require(level(V, [0]*(q-1)) == F(1, q), "sharpness", q)
    require(requirements(range(1, 8), 8, F(1, 8)) == {-4}, "existential only")
    print("Half starts:", len(qs), "moduli through", max(qs), "full bit tables k=1..20")
    return times


def one_free(times):
    # For each fixed half pattern away from j, project the witness times to j.
    # A largest cyclic gap <= 1-2/q means no OPEN bad arc can contain the image.
    count = 0
    for q in range(4, 13):
        V = range(1, q)
        T = sorted(set(times[q]) | {-t % 1 for t in times[q]})
        rules = [(t, requirements(V, q, t)) for t in T]
        for j in V:
            for bits in product(SIGNS, repeat=q-2):
                fixed = {v*s for v, s in zip((v for v in V if v != j), bits)}
                Y = sorted({j*t % 1 for t, row in rules if row <= fixed | {j, -j}})
                require(Y and max(b-a for a,b in zip(Y, Y[1:]+[1+Y[0]])) <= 1-F(2,q),
                        "free coordinate", q, j, fixed)
                count += 1
    print("One real coordinate:", count, "whole circles, k=3..11")


def families(q):
    """Centres in units of 1/q. Use positive representatives for all speeds."""
    if q%4 == 0:
        x = q//4
        for w in (x, 3*x):
            yield 1, 2*x, w, 2*x, 2*x
        for s in SIGNS:
            yield 2, x, 3*x, s*x, s*x
    if q%6 == 0:
        x = q//6
        for s in SIGNS:
            yield 3, x, 5*x, s*x, s*x
            for h,g in product(SIGNS, repeat=2):
                yield 4, (2*h*x)%q, g*x%q, 2*s*h*x, -s*g*x


def grid():
    # Cells are singletons j/q or intervening open intervals, indexed 2j or 2j+1.
    # For each surviving r, add a Cartesian product of two sets of cells.
    count = 0
    for q in range(4, 65):
        if q == 5:
            continue
        D = 2*q
        full = (1 << D)-1
        ok = [full ^ sum(1 << ((-2*n+i)%D) for i in (-1,0,1)) for n in range(q)]
        V = range(1, q)
        want = {}
        for _,u,w,a,b in families(q) if q%2 == 0 else ():
            if w < u:
                u,w,a,b = w,u,b,a
            for i in (-1,0,1):
                row = (u,w,(2*a+i)%D)
                want[row] = want.get(row,0) | (full ^ ok[-b%q])
        if q%2 == 0:
            require((not want) == (q%12 in (2,10)), "empty families", q)
        zeros = [{v for v in V if r*v%q == 0} for r in range(q)]
        for u,w in combinations(V,2):
            images = {(r*u%q,r*w%q) for r,Z in enumerate(zeros) if Z <= {u,w}}
            # Group by second image. Complement of the union is the exact failure set.
            columns = {}
            for x,y in images:
                columns[y] = columns.get(y,0) | ok[x]
            rows = [full]*D
            for y,mask in columns.items():
                bad = full ^ ok[y]
                for i in range(D):
                    if (mask >> i)&1:
                        rows[i] &= bad
                if not any(rows):
                    break
            for i,bits in enumerate(rows):
                require(bits == want.get((u,w,i),0), "grid mismatch", q,u,w,i,bits)
            count += D*D
    print("Grid iff:", count, "real cell pairs, q=4 and q=6..64 including odd controls")


def grid_controls():
    require(norm(F(4,6)+F(2,5)) == F(1,15) < F(1,8) and
            norm(F(-4,6)+F(2,5)) == F(4,15), "R needs unshifted coordinates")
    require(min(norm(F(-v,6)+{4:F(2,5),6:H}.get(v,0)) for v in range(1,8)) >= F(1,8),
            "repaired R witness")
    for r in range(8):
        require(any((v*r+4*(v in (2,4)))%8 == 0 for v in range(1,8)), "grid",r)
    require(min(norm(v*F(25,48)+H*(v in (2,4))) for v in range(1,8)) == F(1,8),
            "off grid")
    # q=6, E3. Every lift changes each phase by an integer multiple of a half.
    for v,bit in product(range(1,6),range(2)):
        require(norm(F(v+6*bit,12)+F(v in (1,5),4)) >= F(1,6), "uniform lift", v)
    for q in (6,12,18,24,48):
        for kind,u,w,a,b in families(q):
            if kind != 4:
                continue
            def works(r,B):
                return all((v*r+{u:a,w:B}.get(v,0))%q != 0 for v in range(1,q))
            require(not any(works(r,b) for r in range(q)), "E4", q,u,w,a,b)
            require(any(works(r,-b) for r in (1,-1)), "E4 sign mutant", q,u,w,a,b)
    print("Grid controls: E4 sign reversal, [7] obstruction/rescue, uniform E3 off-grid time")


def test_rectangle(V, u, w, A, B, t):
    """V maps residues to actual speeds. Check entire closed phase intervals."""
    q = len(V)+1
    for r,v in V.items():
        lo,hi = A if r==u else B if r==w else (0,0)
        require(clear(v*t+lo,v*t+hi,F(1,q)), "interval",q,u,w,r,v,t,lo,hi)


def consecutive():
    counts = Counter()
    for q in list(range(8,194,2))+[256,384,512]:
        d = F(1,q)
        V = {r:r for r in range(1,q)}
        for kind,u,w,a,b in families(q):
            s = 1 if a>0 else -1
            A,B = ((a-1)*d,(a+1)*d), ((b-1)*d,(b+1)*d)
            if kind == 1 and 4*w == 3*q:
                trials = [(F(-1,w),(A[0],H)), (F(1,w),(H,A[1]))]
            else:
                if kind == 1:
                    t = 4*d+4*d*d/3
                elif kind in (2,3):
                    t = F(s,w)
                elif 6*w == 5*q:
                    t = F(1 if b>0 else -1,w)
                elif 3*u == 2*q:
                    t = F(s,u)
                else:
                    t = 6*d+2*d*d*(1 if b>0 else -1)
                trials = [(t,A)]
            for t,I in trials:
                test_rectangle(V,u,w,I,B,t)
                counts[kind] += 1
    print("Consecutive exceptional rectangles, k>=7:", dict(counts))


def gauge():
    n = 0
    for k in range(5,17):
        V = range(1,k+1)
        for u,w in combinations(V,2):
            for delta in (F(-7,19),F(1,k+1)):
                beta = {u:F(-2,9),w:F(3,8)}
                A = [(beta.get(v,0)-v*delta)%1 for v in V]
                hits = Counter((F(j-a,v)%1) for v,a in zip(V,A) for j in range(v))
                require(hits[delta%1] == k-2 and max(hits.values()) == k-2, "collision",k,u,w)
                for v,a in zip(V,A):
                    require((a+v*delta)%1 == beta.get(v,0)%1, "gauge",k,u,w,v)
                n += 1
        t = F(1,k+1)
        require(min(norm(v*t) for v in V) == t, "attainment", k)
    example = [F(i,94) for i in (0,46,38,47,72)]
    contacts = Counter(F(j-a,v)%1 for v,a in enumerate(example,1) for j in range(v))
    require(max(contacts.values())==1, "defect four")
    require(level(range(1,6), example) == F(15,94),
            "known shifted failure")
    print("Gauge:",n,"translated pairs and exact 15/94 control")


def spread():
    count = Counter()
    for q in range(14,98,2):
        special = {r for r in range(1,q) if 4*r%q == 0 or 6*r%q == 0}
        systems = []
        for off in (-1,0,1):
            # min V = q+1, max V = 3 min V + off. At +1 test the weaker hypothesis.
            V = {r:q+r for r in range(1,q)}
            V[3+off] = 3*(q+1)+off
            systems.append(V)
        # Force equality for any attainable special minimum, with very small
        # non-special entries where possible. Also exercise large irregular lifts.
        for base in (q, (10**10+7)*q):
            for i in special:
                z0 = base+i
                V = {r:(z0+(r-z0)%q if r in special else r) for r in range(1,q)}
                if 3*i%q not in (i,0):
                    V[3*i%q] = 3*z0
                systems.append(V)
                systems.append({r:3*z0-(3*z0-r)%q if r != i else z0 for r in V})
        for V in systems:
            top = max(V.values())
            require(all(v%q == r and v>0 for r,v in V.items()),"lift",q)
            require(all(top <= 3*V[r] for r in special),"hypothesis",q,top)
            count["systems"] += 1
            for kind,u,w,a,b in families(q):
                n = 4 if kind <= 2 else 6
                z = min(v for r,v in V.items() if r not in (u,w) and n*v%q == 0)
                require(top<=3*z, "spread",q)
                count["equality"] += int(top==3*z)
                count["weak only"] += int(top>3*min(V.values()))
                for s in SIGNS if kind == 1 else (1 if b>0 else -1,):
                    t = F(n*z+s,q*z)
                    test_rectangle(V,u,w,(F(a-1,q),F(a+1,q)),(F(b-1,q),F(b+1,q)),t)
                    count[kind] += 1
    require(count["equality"] and count["weak only"],"insufficient stress")
    V = {r:18+r for r in range(1,18)}
    V[3] = 57
    V[6] = 42
    require(max(V.values())==3*min(V.values()) and
            min(v for r,v in V.items() if r not in (3,15) and v%3==0)==27, "sign control z")
    point = (F(1,6),)*2
    test_rectangle(V,3,15,point,point,F(1,3)+F(1,486))
    require(norm(57*(F(1,3)-F(1,486))+point[0]) == F(4,81) < F(1,18),
            "wrong sign should fail")
    print("Spread:", dict(count))


def adaptive_five():
    # E3 on [5], 0<=a,b<=1/3. Each row is a convex polygon with affine witness.
    # Affinity makes the min and max at vertices sufficient for each runner.
    t0 = F(1,12)
    def box(x,y,X,Y):
        return list(product((x,X),(y,Y)))
    cases = [
        (box(t0,0,4*t0,4*t0), lambda a,b:t0),
        (box(0,t0,t0,4*t0), lambda a,b:5*t0),
        ([(0,0),(t0,0),(t0,t0),(t0/5,t0)], lambda a,b:2*t0-a),
        ([(0,0),(0,t0),(t0/5,t0)], lambda a,b:-2*t0-a)]
    for vertices,clock in cases:
        for v in range(1,6):
            Y = [v*clock(a,b)+{1:a,5:b}.get(v,0) for a,b in vertices]
            require(clear(min(Y),max(Y),F(1,6)), "adaptive",v,vertices,Y)


def lift_box(q,N):
    # Search fixed clocks i/D on closed subrectangles. The good-time mask
    # for a whole interval is computed before combining the two coordinates.
    M = 120
    D = q*M

    @lru_cache(None)
    def mask(v,lo=0,hi=0,h=1):
        # phases range from lo/(q h) to hi/(q h)
        return sum(1<<i for i in range(D)
                   if h*M <= (i*v*h+lo*M)%(h*D) <= h*(D-M)-(hi-lo)*M)

    @lru_cache(None)
    def partition(v,c,h):
        return [mask(v,l,l+2,h) for l in range((c-1)*h,(c+1)*h,2)]

    counts = Counter()
    scales = []
    for kind,u,w,a,b in families(q):
        # Simultaneous negation sends t to -t, leaving E1 invariant.
        if a < 0:
            continue
        for V in product(*(range(r,N+1,q) for r in range(1,q))):
            good = (1<<D)-1
            for r,v in enumerate(V,1):
                if r not in (u,w):
                    good &= mask(v)
            U,W = V[u-1],V[w-1]
            for h in (1,2,4,8):
                X,Y = partition(U,a,h),partition(W,b,h)
                if all(good & x & y for x in X for y in Y):
                    counts[h] += 1
                    break
            else:
                # These pairs reduce by dilation and possibly swapping 1,5.
                m = min(V)
                require(q==6 and kind==3 and sorted(V)==[m*i for i in range(1,6)]
                        and {U,W}=={m,5*m} and a==b==1, "uncertified",V,u,w,a,b)
                counts["adaptive"] += 1
                scales.append(m)
    require(sorted(scales) == ([1,5,7] if q==6 else []), "adaptive reductions", scales)
    require(sum(counts.values()) == {6:295245,8:49152}[q], "box count",q)
    print("All lifts q =",q,"max speed <=",N,"rectangles up to reflection:",dict(counts))


def classes():
    # All starts on each residue, allowing repetitions among ordinary residues.
    for q in range(2,403,4):
        for r in range(1,q):
            for v in (r,r+7*q):
                for e in (0,H):
                    n = sum(norm(v*t+e)>=F(1,q) for t in (F(1,q),F(1,q)+H))
                    require(n == (1 if 2*r==q else 2), "class a",q,v,e)
    for v,e in product(range(1,121),(0,H)):
        if v%6:
            n = sum(norm(v*t+e)>=F(1,6) for t in (F(1,3),F(5,6)))
            require(n == (1 if v%3==0 else 2), "class b",v,e)
    # Endpoints in the initial phase are multiples of 1/(6p). Include
    # every such point and an interior point of each complementary interval.
    for p in (3,5,7,11,13,17,19,23,29,31,37,43):
        D = 12*p
        spoiled = set()
        for v in range(1,p):
            for i in range(D):
                bits = sum(1<<j for j in range(p) if not 2*p <= (i+12*v*j)%D <= 10*p)
                require(bin(bits).count("1") <= (p+2)//3, "coset",p,v,i)
                spoiled.add(bits)
        require(all((x|y) != (1<<p)-1 for x in spoiled for y in spoiled),
                "two outside runners",p)
        for U in (1,2,p+1):
            V = (p,2*p,3*p,1,U+p)
            for i in range(9):
                A = [F(i*j+j*j,17) for j in range(5)]
                # Search thresholds at a right bad endpoint for the divided triple.
                d = F(1,6)
                ts = [F(h+d-A[v-1],v*p) for v in (1,2,3) for h in range(v)]
                t = next((s for s in ts if all(norm(v*s+a)>=d for v,a in zip(V[:3],A))),None)
                require(t is not None and any(all(norm(v*(t+F(j,p))+a)>=d for v,a in zip(V,A))
                                              for j in range(p)), "triple",V,A)
    require(level((1,2,3,4,6,9), (0,H,H,H,H,0)) == F(3,22) < F(1,7), "half failure")
    require(all(any(norm(a+F(j,2))<F(1,6) for a in (0,H)) for j in range(2)),
            "p=2 obstruction to coset counting")
    print("Half classes: all residue tests, 12 primes incl. repeated outside residues, controls")


if __name__ == "__main__":
    one_free(half())
    grid()
    grid_controls()
    consecutive()
    gauge()
    spread()
    adaptive_five()
    lift_box(6,53)
    lift_box(8,31)
    classes()
    print("ALL WAVE 49A CHECKS PASSED")
