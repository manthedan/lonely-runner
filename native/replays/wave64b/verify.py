"""Exact phase search and regressions. No numerical sampling of time."""
from fractions import Fraction
from math import gcd, lcm


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def overlap(u, v, h, j, k):
    # For comb centers h/(2k), j/(2k), width 1/k.
    g = gcd(u, v)
    a, b = u // g, v // g
    d = (b*h - a*j) % (2*k)
    total = sum(max(0, min(2*min(a, b), a+b-abs(x)))
                for x in range(d-2*k*((a+b+d)//(2*k)), a+b+1, 2*k))
    return Fraction(total, 2*k*a*b)


def greedy(V):
    k = len(V)
    H = []
    for v in V:
        H.append(min(range(2*k), key=lambda j: sum(
            overlap(u, v, h, j, k) for u, h in zip(V, H))))
    return H


def bracket(V, H):
    k = len(V)
    scale = lcm(*V)
    unit = 32
    period = 2*k*unit*scale
    centers = [((2*k*i+h)*unit*(scale//v), scale//v)
               for v, h in zip(V, H) for i in range(-1, v+1)]

    def covered(r):
        right = 0
        for a, b in sorted((x-r*s, x+r*s) for x, s in centers):
            if a > right:
                return False
            right = max(right, b)
            if right >= period:
                return True
        return False
    lo, hi = unit-1, k*unit
    while hi-lo > 1:
        mid = (hi+lo)//2
        if covered(mid):
            hi = mid
        else:
            lo = mid
    return Fraction(lo, 2*unit), Fraction(hi, 2*unit)


def dyadic_bracket(H):
    # At trial r/(64*k), propagate the open survivor intervals under doubling.
    # Boundary points may be dropped since strict simultaneous avoidance is open.
    k = len(H)
    P = 64*k

    def survives(r):
        intervals = [(0, P)]
        for h in H:
            a = (32*h+r) % P
            b = a+P-2*r
            pieces = []
            for x, y in intervals:
                for d in (0, P):
                    l, u = max(x, a-d), min(y, b-d)
                    if l < u:
                        pieces.extend((max(0, 2*l-j), min(P, 2*u-j))
                                      for j in (0, P) if 2*l < j+P and 2*u > j)
            intervals = []
            for x, y in sorted(pieces):
                if intervals and x <= intervals[-1][1]:
                    l, r0 = intervals.pop()
                    intervals.append((l, max(y, r0)))
                else:
                    intervals.append((x, y))
        return bool(intervals)

    lo, hi = 0, P//2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if survives(mid):
            lo = mid
        else:
            hi = mid
    return Fraction(lo, 64), Fraction(hi, 64)


def doubling(H):
    # Choose a preimage at every stage, working from the last position.
    k = len(H)
    x = Fraction(0)
    for h in reversed(H):
        x = Fraction(x, 2)
        if abs((x-Fraction(h, 2*k)+Fraction(1, 2)) % 1-Fraction(1, 2)) < Fraction(1, 4):
            x += Fraction(1, 2)
    return k*min(min(y, 1-y) for y in
                 ((2**i*x-Fraction(h, 2*k)) % 1 for i, h in enumerate(H)))


def search():
    print("k and upper ends for kL (bracket width 1/64): AP rich shifted two-scale dyadic")
    for k in range(3, 31):
        rich = sorted((d for d in range(1, 1261) if 1260 % d == 0))[:k]
        grids = [list(range(1, k+1)), rich, list(range(k, 2*k)),
                 [i+1 for i in range((k+1)//2)]+[3*k*(i+1) for i in range(k//2)]]
        results = []
        for V in grids:
            require(len(set(V)) == k, "size")
            choices = ([0]*k, greedy(V), greedy(V[::-1])[::-1])
            for H in choices:
                records(V, H)
            results.append(min(bracket(V, H) for H in choices))
        geo = []
        for H in ([0]*k, [i*i % (2*k) for i in range(k)], list(range(k))):
            bounds = dyadic_bracket(H)
            require(Fraction(k, 4) <= doubling(H) <= bounds[1], "doubling")
            if k <= 10:
                require(bounds == bracket([2**i for i in range(k)], H), "dyadic sweep")
            geo.append(bounds)
        require(min(l for l, h in results) >= Fraction(47, 64), "search minimum")
        require(results[0][0] < Fraction(k, k+1) <= results[0][1], "AP bracket")
        print(k, *(str(h) for l, h in results), min(geo)[1])


def records(V, H):
    # Integer endpoint coordinates in units of 1/(2*lcm(V)) on x = k*t.
    k, scale = len(V), 2*lcm(*V)
    P = k*scale
    arcs = [((i*2*k+h-1)*(scale//(2*v)) % P, scale//v, v)
            for v, h in zip(V, H) for i in range(v)]
    last = -2*P
    frontier = []
    for t in (-P, 0, P):
        for l, width, v in sorted(arcs, key=lambda a: (a[0], -a[1])):
            if t+l+width > last:
                last = t+l+width
                frontier.append((t+l, last, v))
    jumps = [(l-e, i, j) for (_, e, i), (l, _, j) in zip(frontier, frontier[1:])
             if 0 <= l < P]
    holes = sum(max(0, d) for d, _, _ in jumps)
    duplicates = sum(max(0, -d) for d, _, _ in jumps)
    require(duplicates <= holes, "record overlaps")
    lost = sum(e-l for l, e, _ in frontier if 0 <= l < P)
    require(lost+holes-duplicates == P, "record totals")
    for R in (1, 3):
        delta = max(1, scale//(8*k))
        far = sum(max(i, j) > R*k*gcd(i, j) for _, i, j in jumps)
        bound = (Fraction(2*holes, delta)+Fraction(2*delta*sum(V)**2, scale*k)
                 +Fraction(k*max(V), R))
        require(far <= bound, "transition rate")


def grid_tests():
    # Integrate the product of two window averages on their common period k.
    # Changes of slope occur only at an endpoint or its translate by -T.
    tests = 0
    for k in (3, 6, 9):
        for u in range(1, 7):
            for v in range(u, 8):
                for h, j in [(0, 0), (u, v+3), (2*k-1, 1)]:
                    j %= 2*k
                    h %= 2*k
                    T = Fraction(k+1, 3)
                    def intervals(w, a):
                        return [(Fraction(2*k*i+a-1, 2*w), Fraction(2*k*i+a+1, 2*w))
                                for i in range(-1, 2*w+1)]
                    A, B = intervals(u, h), intervals(v, j)
                    def length(I, x, y):
                        return max(0, min(I[1], y)-max(I[0], x))

                    meet = sum(length(I, max(J[0], 0), min(J[1], k))
                               for I in A for J in B)
                    require(meet == k*overlap(u, v, h, j, k), "grid intersection")
                    cuts = {0, k}
                    cuts.update(x for I in A+B for t in I for x in (t, t-T) if 0 < x < k)
                    seq = []
                    for x in sorted(cuts):
                        seq.append((x, *(sum(length(I, x, x+T) for I in L) for L in (A, B))))
                    integral = sum((y-x)*(2*a*b+a*d+b*c+2*c*d)
                                   for (x, a, b), (y, c, d) in zip(seq, seq[1:]))
                    spacing = Fraction(k*gcd(u, v), u*v)
                    require(integral*k <= 6*T*(T+spacing), "window pair bound")
                    # Compare observed signed endpoint counts with the grid upper bound.
                    # Use a complete set of copies, including negative left endpoints.
                    starts = [l for l, _ in B if 0 <= l < k]
                    ends = [r for _, r in A if 0 <= r < k]
                    require((len(starts), len(ends)) == (v, u), "period counts")
                    near = sum(abs(r-l-t) <= T for r in ends for l in starts for t in (-k, 0, k))
                    require(near*k <= u*v*(2*T+spacing), "contact rate")
                    tests += 1
    return tests


def finite_window():
    # Lower approximants s to 1/sqrt(2) give exact dual inequalities.
    # For the upper cover allow a slightly larger width paying for both blocks.
    p, q = 1, 1
    cases = 0
    for _ in range(6):
        p, q = p+2*q, p+q
        if p*p > 2*q*q:
            continue
        s = Fraction(p, 2*q)
        require(2*s*s < 1 and s > Fraction(1, 2), "Pell approximation")
        def weight(t):
            return min(1, 2*s-1+2*min(t, 1-t))

        for h in range(9, 55):
            v = Fraction(h, 9)
            for j in range(17):
                xs = [Fraction(17*i+j, 17)*9*Fraction(1, h)
                      for i in range(h//9+1) if 9*(17*i+j) <= 17*h]
                require(sum(map(weight, xs)) <= v, "fiber weight")
                cases += 1
        for m in range(1, 16):
            eps = Fraction(1, q*q*m)
            w = max(Fraction(2*s-1, m), Fraction(1-s, m*s))
            # Verify coverage directly with different speeds, minimum one.
            spans = []
            for i in range(m):
                for v0, c in [(1, 1-s+Fraction(2*i+1, 2*m)*(2*s-1)),
                              (Fraction(1, s), Fraction(2*i+1, 2*m)*(1-s))]:
                    v = v0 + i*Fraction(eps, m)
                    r = Fraction(w, 2)+eps
                    for n in (0, 1):
                        spans.append((Fraction(n+v0*c-r, v), Fraction(n+v0*c+r, v)))
            end = 0
            for l, r in sorted(spans):
                if l <= end:
                    end = max(end, r)
            require(end >= 1, "perturbed real cover")
            require(1-2*(1-s)**2 <= 2*m*(w+2*eps), "dual and primal")
    return cases


def chains():
    from itertools import combinations
    checks = 0
    for A in ([12, 15, 16, 17, 19, 20, 21, 22], [14, 15, 21, 22, 25, 26]):
        r = 3
        cap = max(gcd(*t) for t in combinations(A, r))
        for a in range(1, 200):
            require(sum(gcd(a, v)**r > a**(r-1)*cap for v in A) < r,
                    "large common divisors")
            for b in (1, 2, 5, 7):
                if gcd(a, b) != 1:
                    continue
                for v in A:
                    ratio = Fraction(a, b*v)
                    require(max(ratio.as_integer_ratio())*gcd(a, v) == max(a, b*v),
                            "probe height")
                    checks += 1
        for i in A:
            for j in A:
                for l in A:
                    def height(x, y):
                        return max(x, y)//gcd(x, y)
                    require(height(i, l) <= height(i, j)*height(j, l), "two hops")
    return checks


if __name__ == "__main__":
    search()
    print("Grid pairs, finite fibers, rational probes:", grid_tests(), finite_window(), chains())
