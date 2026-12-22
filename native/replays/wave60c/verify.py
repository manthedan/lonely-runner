"""Wave 60C. All finite exclusions below use closed boxes and integer arithmetic."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd


def check(condition, label):
    if not condition:
        raise ValueError(label)


def collisions(v, alpha, q, threshold):
    """Is the maximum gap strictly above threshold for phases alpha/q?"""
    left, right = threshold.numerator, threshold.denominator
    for i, j in combinations(range(len(v)), 2):
        h = v[j] - v[i]
        period = q*h
        bound = left*period
        for z in range(h):
            t = alpha[i] - alpha[j] + z*q
            points = sorted((speed*t + h*p) % period for speed, p in zip(v, alpha))
            if (points[0]+period-points[-1])*right > bound:
                return True
            for x, y in zip(points, points[1:]):
                if (y-x)*right > bound:
                    return True
    return False


def exclude(v, target, levels):
    # Coordinates are lower endpoints in units 1/n. The first interior
    # phase is reduced using time steps 1/D followed by phase negation.
    kept = [(0, 0, 0, 0)]
    boxes = 0
    for depth in range(1, levels+1):
        n = 1 << depth
        limit = target + Fraction(1, n)
        new = []
        for lower in kept:
            for child in product(*[(2*x, 2*x+1) for x in lower]):
                if 2*child[0]*v[-1] > n*gcd(v[1], v[-1]):
                    continue
                boxes += 1
                center = (0, *(2*x+1 for x in child), 0)
                if not collisions(v, center, 2*n, limit):
                    new.append(child)
        kept = new
        if not kept:
            return depth, boxes
    raise ValueError(("unresolved box", v, kept[0]))


def six():
    ap = tuple(range(6))
    phase = (0, 2, 5, 19, 9, 0)
    goal = Fraction(16, 35)
    check(not collisions(ap, phase, 35, goal), "progression witness")
    sep = Fraction(1, 35*factorial(5)*5**5)
    check(collisions(ap, phase, 35, goal-sep), "active witness")
    depth, boxes = exclude(ap, goal-sep, 25)
    reps = 0
    other_depth = 0
    for d in range(6, 12):
        for interior in combinations(range(1, d), 4):
            if gcd(d, *interior) != 1 or interior > tuple(d-x for x in reversed(interior)):
                continue
            used, count = exclude((0, *interior, d), goal, 14)
            reps += 1
            boxes += count
            other_depth = max(used, other_depth)
    print("AP6 exact 16/35, depth", depth, "other sets", reps,
          "max depth", other_depth, "total boxes", boxes)


def colors():
    for sizes in product(range(4), repeat=3):
        if 3 in sizes or sum(sizes) >= 5:
            continue
        for sets in product(*(list(combinations(range(3), n)) for n in sizes)):
            check(any(len({(c+r*t) % 3 for r, row in enumerate(sets)
                           for c in row}) < 3 for t in range(3)), ("color sets", sets))
    e = Fraction(1, 300)
    b = Fraction(1, 3)-e
    check(1+5*18*e < 2 and Fraction(2, 3)+18*e < 1, "large groups")
    check(3*b*b*Fraction(1, 7) > 9*e, "large grid")
    check(all(7*(b*h // 1) >= h for h in range(4, 10)) and 10*(b-Fraction(1, 7)) > 1,
          "floor ratio")
    check(3*b*(b-2*e) > 9*e and 3*(2*b-Fraction(1, 2))**2 > 18*e, "small grids")
    cap = Fraction(2, 25)
    check(2*(12*e-9*e*e) < cap < min(Fraction(9, 80), Fraction(9*12, 80*14)),
          "isolated harmonics")
    print("three-color and Fourier inequalities OK")


def ranks():
    # Track huge powers by integer exponents, never building the final denominator.
    last = 100000
    u_exp = 3000000
    last_exp = 3+6*last
    check(2*u_exp > 3*last_exp+20, "200 u^2 <= P^3 / 10^15")
    check(100*u_exp == 300000000, "gap margin exponent")
    check(sum(6*j-1 for j in range(last))-4000000000 > last_exp+3, "rank contradiction")
    R = 10**8
    check(17*(2*R+1)+9 < 4000000000, "slope propagation")
    check(Fraction(101, R)+R*Fraction(3, 10**16) < Fraction(1, 10**5), "window loss")
    check(2*10**4 < 10**5, "selected count loss")
    check(Fraction(13200, 10**6) < 1, "rank supply")
    # Divide proposal costs by P^2. Use rho <= M <= P^3/10^15
    # and 2u <= P^2/10^15 for all levels.
    tiny = Fraction(1, 10**15)
    bad = tiny+4*(3*tiny+Fraction(2, 10**6))
    check(12+bad < 25 and Fraction(4, 10*400)-bad >= Fraction(1, 1100),
          "large d and successful weight")
    check(6*Fraction(2, 100)+2*(Fraction(2, 100)+tiny)+2*tiny+Fraction(2, 100)
          < Fraction(3, 10), "two neighbors")
    check(12*Fraction(2, 100)+Fraction(2, 100)+2*tiny < 1, "upper tail")
    check(2*801*tiny < Fraction(1, 4*10**6), "simultaneous earlier adjacency")

    print("finite rank and sampling budgets OK")


def transport():
    # Integrate the forest deficit directly over all time and origin cells.
    # Compare with the branch density including positive and negative speeds.
    for v, phase in [((0, 1, 2), (0, 0, 1)), ((0, 1, 3, 4), (0, 0, 0, 5)),
                     ((0, 1, 2, 3, 4), (0, 0, 0, 5, 0))]:
        k = len(v)
        b = Fraction(137, 89)
        events = {Fraction(0), Fraction(1)}
        density = Fraction(0)
        for i, j in product(range(k), repeat=2):
            if i == j:
                continue
            h = v[j]-v[i]
            for m in range(abs(h)):
                for x in (0, 1, b):
                    t = Fraction(Fraction(x, k)+Fraction(phase[i]-phase[j], 10)+m, h) % 1
                    events.add(t)
                    if x == b:
                        rel = [(k*((speed-v[i])*t+Fraction(a-phase[i], 10))) % k
                               for l, (speed, a) in enumerate(zip(v, phase)) if l not in (i, j)]
                        check(all(y not in (0, b) for y in rel), "generic expansion")
                        if all(y > b for y in rel):
                            density += Fraction(1, k*k*abs(h))
        joins = excess = Fraction(0)
        times = sorted(events)
        for start, end in zip(times, times[1:]):
            t = Fraction(start+end, 2)
            z = [(k*(t*speed+Fraction(a, 10))) % k for speed, a in zip(v, phase)]
            cuts = sorted(set(z+[(x-1) % k for x in z]+[0, k]))
            for c, d in zip(cuts, cuts[1:]):
                w = Fraction(c+d, 2)
                points = sorted(((x-w) % k, i) for i, x in enumerate(z) if (x-w) % k < 1)
                components = {i: {i} for _, i in points}
                edges = 0
                for (x, i), (y, j) in combinations(points, 2):
                    shift = Fraction(b-y+x, k*(v[j]-v[i]))
                    if any((z[m]-z[i]+k*shift*(v[m]-v[i])) % k <= b
                           for m in range(k) if m not in (i, j)):
                        continue
                    check(j not in components[i], "cycle")
                    union = components[i] | components[j]
                    for m in union:
                        components[m] = union
                    edges += 1
                joins += (end-start)*(d-c)*edges
                excess += (end-start)*(d-c)*max(0, len(points)-1)
        check(joins <= excess and 2*joins == k*density, "branch transport")
    print("direct forest integrals OK")


def unit_prices():
    for d in range(1, 81):
        phi = sum(gcd(j, d) == 1 for j in range(d))
        # At this displacement the window is strictly longer than 2d.
        s = 1-Fraction(1, 4*d)
        check(s*(2*d+1) > 2*d, "integer span")
        for x in range(-d, 3*d+1):
            count = sum(j != 0 and gcd(j, d) == 1 for j in range(x, x+2*d+1))
            check(count <= 2*phi+1, "endpoint price")
            if count > 2*phi:
                check(gcd(x, d) == 1 and (d > 1 or not x <= 0 <= x+2*d),
                      "full window")
    for q in range(4, 101, 4):
        units = [i for i in range(q) if gcd(i, q) == 1]
        for v in range(1, 101):
            d = q // gcd(q, v)
            counts = {}
            for l in units:
                p = Fraction(-v*l, q) % 1
                check(p.denominator == d, "reduced center")
                counts[p] = counts.get(p, 0)+1
            check(len(set(counts.values())) == 1 and len(counts) ==
                  sum(gcd(n, d) == 1 for n in range(d)), "projection")
    print("signed windows and unit projection OK")


def sweep():
    # Directly integrate unaligned hits near both endpoints. Compare with
    # the grid-center count and with the independent full-period estimate.
    for N in (19, 40, 63):
        r = Fraction(1, N+1)
        epsilon = Fraction(1, 7)
        for q in range(4, 2*N+1, 4):
            units = [i for i in range(q) if gcd(i, q) == 1]
            for v in (1, 4, N | 1, 2*q, 29*q+1, 2000*q+3):
                d = q // gcd(v, q)
                phi = sum(gcd(i, d) == 1 for i in range(d))
                width = Fraction(r*v*epsilon, q)
                for sign in (-1, 1):
                    start = Fraction(v+q, 97)+sign*Fraction(v*r, q)
                    start -= width if sign == 1 else 0
                    hits = Fraction(0)
                    for l in units:
                        lo = (start+Fraction(v*l, q)) % 1
                        hi = lo + width
                        amount = sum(max(0, min(hi, m+r)-max(lo, m-r))
                                     for m in range(2+hi//1))
                        check(amount <= 2*r*(1+width+2*r), "period estimate")
                        hits += amount
                    check(hits*phi <= len(units)*2*r*(1+d*(width+2*r)),
                          "swept grid centers")
    print("unaligned endpoint integrals OK")


if __name__ == "__main__":
    ranks()
    transport()
    colors()
    six()
    unit_prices()
    sweep()
