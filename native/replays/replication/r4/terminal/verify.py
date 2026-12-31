"""Independent phase 4 checks. Run with python3 -OB -S verify.py."""
from collections import Counter
from fractions import Fraction as R
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N


def require(ok, *witness):
    if not ok:
        raise ArithmeticError(witness)


HALF = R(1, 2)
SMALL = (3, 5, 7)
REST = tuple(p for p in range(11, 114, 2) if all(p % j for j in range(3, p, 2)))
SIEVE = 105 * prod(REST)
MARGIN = R(1, 1000)


def gain_const(d):
    return R(1, 3) - R(1, 2*d)


def midpoint_log(x, parts=32):
    # Integral of 1/t from 1 to x, lower sum by convexity.
    delta = R(x-1, parts)
    return sum(R(2*delta, 2+(2*i+1)*delta) for i in range(parts))


@lru_cache(None)
def slope(d):
    ans = midpoint_log(R(3, 2)) - R(1, 6)
    ans += HALF*(midpoint_log(R(d, 3)) + R(1, d) - R(1, 3))
    require(ans > 0, d, ans)
    return ans


def bands(d):
    for j in range(1, d):
        center = R(j, d)
        u, v = center.numerator, center.denominator
        factor = prod((R(p, p-1) for p in SMALL if v % p), start=R(1))
        floor = HALF if gcd(v, 105) > 1 else R(1, 3) if gcd(v, SIEVE) > 1 else R(0)
        yield u, center, R(j-1, d), R(j+1, d), factor, floor


def coarse(d):
    total = R(0)
    for u, _, low, high, factor, floor in bands(d):
        upper = max(0, high-max(HALF, low))
        lower = max(0, min(HALF, high)-max(floor, low))
        total += R(factor*upper+lower, u)
    return total


def screen():
    # e^.7 > 2 from the degree-three partial sum, and 8.75 (1+18*.7)/512 < .3.
    require(sum((R(1), R(7, 10), R(49, 200), R(343, 6000))) > 2)
    require(R(35, 4)*(1+18*R(7, 10)) < 512*R(3, 10))
    require(gain_const(51) > R(301, 1000))
    extra = prod(R(p-1, p) for p in REST)
    require(extra > HALF)
    limit = 1 << 18
    scale = 10**6
    harm = [0]*limit
    rounded = [0]*limit
    acc = 0
    for v in range(3, limit, 2):
        # Upper bound for H_(v-1) in millionths, with no log evaluation.
        acc += (scale+v-3)//(v-2) + (scale+v-2)//(v-1)
        for d in range(v, limit, 2*v):
            harm[d] += acc
            rounded[d] += 10+7*v.bit_length()
    main = [d for d in range(3, limit, 2) if 35*harm[d]*3000 > 8*scale*(997*d-1500)]
    draft = [d for d in range(3, limit, 2) if d < 51 or 35*rounded[d] >= 24*d]
    require((len(draft), max(draft)) == (119, 945), len(draft), max(draft))
    need = [d for d in sorted(set(main+draft)) if coarse(d)+MARGIN > gain_const(d)]
    require(need == [3, 5, 7, 9, 11] and set(need) <= set(main) & set(draft))
    print("F2 density ppm", extra*scale//1, "harmonic screen", len(main), max(main),
          "draft screen", len(draft), max(draft), "after bands", need)
    return need


def roof(a, left, right, start, stop):
    # Simultaneous upper bound for all y in [left,right].
    # Use the largest cap AND largest numerator. On the curved part
    # integrate the chords of the convex reciprocal on a quadratic grid.
    if start >= stop or left == 1:
        return R(0)
    cap = 1-left
    height = a*right
    split = a + R(height, cap)
    area = cap*max(0, min(stop, split)-start)
    begin = max(start, split)
    if begin >= stop or not height:
        return area
    n = 16
    x = begin
    value = R(height, x-a)
    for k in range(1, n+1):
        w = begin + (stop-begin)*R(k*k, n*n)
        end = R(height, w-a)
        area += HALF*(w-x)*(value+end)
        x, value = w, end
    return area


def guaranteed(d, left, right):
    margin = gain_const(d)+slope(d)*left
    for u, a, lo, hi, factor, floor in bands(d):
        below = roof(a, left, right, max(lo, floor), min(HALF, hi))
        start = max(lo, HALF)
        over = R(0)
        if start < hi:
            pair_min = min(1-right, R(a*left, 1-a))
            upper_width = max(0, min(1-floor, hi)-start)
            removed = factor*(hi-start)-upper_width
            require(removed >= 0)
            over = factor*roof(a, left, right, start, hi) - removed*pair_min
        margin -= R(below+over, u)
    return margin


def certify(d):
    # Closed ternary intervals cover all y, including zero and one.
    todo = [(R(0), R(1), 0)]
    leaves = []
    while todo:
        left, right, depth = todo.pop()
        bound = guaranteed(d, left, right)
        if bound >= MARGIN:
            leaves.append((left, right, depth, bound))
            continue
        require(depth < 10, d, left, right, depth, bound)
        third = R(right-left, 3)
        for j in range(3):
            todo.append((left+j*third, left+(j+1)*third, depth+1))
    leaves.sort()
    require(leaves[0][0] == 0 and leaves[-1][1] == 1)
    require(all(a[1] == b[0] for a, b in zip(leaves, leaves[1:])))
    print("F3 chord certificate d", d, "leaves", len(leaves), "depth",
          max(row[2] for row in leaves), "margin ppm", min(row[3] for row in leaves)*10**6//1)


def residues():
    count = 0
    # Check all subsets of the small primes as factors of v.
    for v in (11, 3, 5, 7, 15, 21, 35, 105):
        factor = prod((R(p, p-1) for p in SMALL if v % p), start=R(1))
        for u in (1, v-1):
            for q in range(105):
                unit = prod(R(p-1, p) for p in SMALL)*105
                eligible = [h for h in range(1, 210, 2)
                            if gcd(h, gcd(105, q)) == 1 and gcd(gcd(105, v), q-u*h) == 1]
                reserve = sum(gcd(v*h, 105) == 1 for h in eligible)
                require(len(eligible) <= factor*unit and reserve <= unit)
                require(reserve == (0 if v != 11 else unit))
                count += 1
    print("D5 local residue counts", count)


def race(n, step, holes, new):
    require(len(holes) == len(set(holes)) == len(new), n, step, holes, new)
    require(min(holes) > 0 and max(holes)*2 < n and step > 0)
    original = set(range(step, n*step, step))
    require(min(new) > 0 and original.isdisjoint(new))
    speeds = original.difference(step*(n-i) for i in holes).union(new)
    require(len(speeds) == n-1, speeds)
    return speeds


def spans(n, step, q, h, sign, lift, v):
    # On t = (lift + (h + sign*z/n)/q)/step intersect the row with 0<z<1.
    rad = step*q
    modulus = n*rad
    start = n*v*(lift*q+h)
    end = start+sign*v
    first = -((rad-min(start, end))//modulus)
    last = (max(start, end)+rad)//modulus
    for integer in range(first, last+1):
        target = sign*(integer*modulus-start)
        left, right = max(0, R(target-rad, v)), min(1, R(target+rad, v))
        if left < right:
            yield left, right, target


def fraction_row(v, step):
    g = gcd(v, step)
    return v//g, step//g


def central_law(step, q, new):
    rows = [fraction_row(v, step) for v in new]
    return Counter(max([R(0)] + [min(1, R(q*b, a)) for a, b in rows
                                   if a % q == 0 and z % b == 0]) for z in range(step))


def contacts(n, d, f, holes, menu, pieces, stats):
    # Verify signed attacks directly on the X2 branches, for finite menus only.
    if not menu:
        return
    require((3*max(menu.values())+1)*max(holes) < n)
    cells = []
    if f < menu[d]*d:
        cells.append((0, R(d, f), f, 0))
    if n-f in holes and n-f < d:
        cells.append((R(d, f), 1, d-(n-f), n-f))
    for left, right, delta, e in cells:
        for i, t in menu.items():
            seen = [(z, w, target) for z, w, target in pieces[t*(n-i)] if z < right and left < w]
            j, mod = divmod(t*(d-i), delta)
            predicted = []
            if not mod and 0 <= j <= t:
                lo = max(0, R(n*j-(n-d), t*(n-i)))
                hi = min(1, R(n*j+(n-d), t*(n-i)))
                if max(lo, left) < min(hi, right):
                    predicted = [(lo, hi, n*j)]
            require(seen == predicted, n, d, i, f, e, seen, predicted)
            if not seen or i in (d, e):
                continue
            require(e < i < d and 0 < j < t)
            stats["interior"] += 1
            if delta % 2 == 0:
                continue
            power = t & -t
            require(j % power == 0 and power < t)
            odd = t//power
            a = R(j//power, odd)
            u, v = a.numerator, a.denominator
            h, rem = divmod(delta, v)
            require(not rem and h % 2 and u*h == d-i)
            require(gcd(h, n-i) == gcd(v, n-d) == 1)
            require((i > (v-u)*h) == bool(e))
            stats["odd delta"] += 1
            stats["even multiplier odd delta"] += int(power > 1)
            stats["pair attack"] += int(bool(e))
            stats["boundary"] += int(i == (v-u)*h)


def signed(n, step, holes, new, stats, menu=None):
    speeds = race(n, step, holes, new)
    require(not menu or step == 1)
    ordered, central, residual = Counter(), Counter(), Counter()
    for d in holes:
        q = n-d
        law = central_law(step, q, new)
        weight = R(1, n*q*step)
        for h in range(q):
            g = gcd(h, q)
            if g > 1:
                # At this center q/g has error z/g in units of 1/n.
                require(step*(q//g) in speeds)
                stats["reducible centers"] += 1
                continue
            for sign in (-1, 1):
                f = d+(-sign*pow(h, -1, q)-d) % q
                cap = R(d, f)
                other = n-f
                require(d <= f < n and gcd(f, q) == 1)
                # Independently enumerate every other original row on this signed cone.
                failures = [(v, lo, hi, target) for v in range(1, n) if v != q
                            for lo, hi, target in spans(n, 1, q, h, sign, 0, v)]
                require(failures == ([(f, cap, 1, n)] if cap < 1 else []), q, h, failures)
                observed = Counter()
                for lift in range(step):
                    pieces = {v: list(spans(n, step, q, h, sign, lift, v)) for v in new}
                    contacts(n, d, f, holes, menu, pieces, stats)
                    threshold = 0
                    cuts = {R(0), R(1), cap}
                    for v, clips in pieces.items():
                        for lo, hi, target in clips:
                            cuts.update((lo, hi))
                            if target == 0:
                                require(lo == 0)
                                threshold = max(threshold, hi)
                            else:
                                residual[d, v] += weight*(hi-lo)
                    observed[threshold] += 1
                    # Atomic intervals in z carry both the failing labels and the sign.
                    edges = sorted(cuts)
                    for lo, hi in zip(edges, edges[1:]):
                        if any(a <= lo and hi <= b for clips in pieces.values() for a, b, _ in clips):
                            continue
                        if hi <= cap:
                            ordered[d, 0, sign] += weight*(hi-lo)
                        elif other in holes:
                            ordered[d, other, sign] += weight*(hi-lo)
                require(observed == law, n, step, d, h, sign, new, observed, law)
                central[d] += weight*sum(count*max(0, cap-z) for z, count in law.items())
    bound = R(12, n*n)
    require(all(x <= bound for x in residual.values()))
    total = pair = R(0)
    for d in holes:
        one = 2*ordered[d, 0, 1]
        require(ordered[d, 0, 1] == ordered[d, 0, -1])
        require(0 <= central[d]-one <= sum(residual[d, v] for v in new))
        total += one
        for e in holes:
            if e >= d:
                continue
            equal = {ordered[i, j, s] for i, j in ((e, d), (d, e)) for s in (-1, 1)}
            require(len(equal) == 1, n, step, e, d, equal)
            pair += 2*ordered[d, e, 1]
    total += pair
    require(total == exact_p_N(speeds, n), n, step, holes, new, total)
    stats["signed races"] += 1
    stats["positive pair races"] += int(pair > 0)
    stats["primitive"] += int(gcd(*speeds) == 1)
    return total, pair, central


def projection(n, step, holes, new, stats, bound=3):
    price, _, _ = signed(n, step, holes, new, stats)
    choices = {i: min([t for t in range(2, bound+1) if t*step*(n-i) in new] or [0]) for i in holes}
    unmarked = sum(t == 0 for t in choices.values())
    m = len(holes)
    require(max(holes) == m and 2*bound*m < n)
    projected = [(choices[i] or 2)*step*(n-i) for i in holes]
    p = exact_p_N(race(n, step, holes, projected), n)
    k, extra = 0, R(0)
    for v in new:
        a, b = fraction_row(v, step)
        if b == 1:
            continue
        k += 1
        possible = [i for i in holes if a % (n-i) == 0 and a <= bound*b*(n-i)]
        require(len(possible) <= 1+R(m*bound*b, n-m))
        for i in possible:
            if choices[i]:
                extra += R(2*(bound*i+m), n*(n-i)*b)
                stats["marked fractional contacts"] += 1
    require(k <= unmarked)
    # 12 per discarded row, 4 each for singles and pairs at unmarked sites.
    require(p-price <= R(20*m*unmarked, n*n)+extra)
    stats["projection increases"] += int(p > price)
    stats["projection decreases"] += int(p < price)
    stats["projections"] += 1


def test_lifts():
    stats = Counter()
    for n in (19, 23, 26):
        holes = (1, 2, 3)
        for step in (2, 3, 6):
            for new in ((1, 2*step*(n-2), step*n+1),
                        (3*step*(n-1), 2*step*(n-1), step*(n+1)),
                        (step*n, step*n+1, step*n+2),
                        (2*step*(n-3), 3*step*(n-2), 2*step*(n-1))):
                projection(n, step, holes, new, stats)
    # Composite dependent denominators, a numerator shared by two holes,
    # and several central rows at a marked site.
    projection(19, 1, (1, 2, 3), (19, 34, 48), stats)
    projection(26, 12, (1, 2, 3), (25, 50, 75), stats)
    projection(19, 17, (1, 2), (17*2*18, 17*18+1), stats)
    projection(20, 17, (1, 2), (17*2*19, 19*18), stats)
    projection(25, 12, (1, 2, 3), (2*12*23, 23*3, 23*2), stats)
    projection(22, 2, (1, 2, 3), (1, 2*3*19, 7891), stats)
    # Negative controls. Common divisors exclude double failures and the last
    # small alias has a closed witness but no interval of strict success.
    for n, step, depths, new in ((24, 4, (2, 4), (1, 160)), (23, 1, (1, 3, 5), (44, 40, 36)),
                                 (8, 1, (2,), (12,))):
        value, pair, _ = signed(n, step, depths, new, stats)
        require(pair == 0 and (n != 8 or value == 0))
    for n, ts in ((47, (2, 3, 2, 3)), (81, (6, 2, 4, 3)), (98, (6, 3, 2, 2, 3)),
                  (127, (12, 2, 2)), (157, (9, 2, 2, 3, 5))):
        menu = dict(enumerate(ts, 1))
        signed(n, 1, tuple(menu), [t*(n-i) for i, t in menu.items()], stats, menu)
    require(min(stats[key] for key in ("primitive", "pair attack", "boundary", "even multiplier odd delta",
                                       "marked fractional contacts", "projection increases", "projection decreases")) > 0, stats)
    print("D2 D5 D8", sorted(stats.items()))


def odd_main(n, depths):
    return sum((R(2*d-f, n*(n-d)*f) for d in depths
                for f in range(d | 1, 2*d, 2) if gcd(f, n-d) == 1), R(0))


def pair_cell(n, d, e):
    return R(d+e, n*(n-d)*(n-e))


def doubled(n, depths, oracle=False):
    H = set(depths)
    require(len(H) == len(depths) and n > 7*max(H) and min(H) > 0)
    value = odd_main(n, H)
    # Parametrize even F by the missing helper, and pairs by their separation.
    for d in H:
        for i in range(1, d//2+1):
            if i not in H and gcd(2*(d-i), n-d) == 1:
                value += R(i, n*(n-d)*(d-i))
        for gap in range(1, d):
            e = d-gap
            if e in H and gcd(gap, n-d) == 1 and (gap % 2 or d-gap//2 not in H):
                value += pair_cell(n, d, e)
    if oracle:
        v = race(n, 1, H, [2*(n-d) for d in H])
        require(exact_p_N(v, n) == value, n, H, value)
    return value


def finite_positions():
    count = 0
    for n, L in ((30, 4), (37, 5), (39, 5), (43, 6)):
        for size in range(1, L+1):
            for H in combinations(range(1, L+1), size):
                doubled(n, H, True)
                count += 1
    print("P2 exact subset comparisons", count)
    for n, m, expected, ppm in ((45, 5, 4, -69681), (81, 9, 7, -57444), (92, 10, 9, 7126),
                                (100, 11, 11, 27858), (150, 14, 13, 68691)):
        base = doubled(n, range(1, m+1), n == 100)
        pts = set(range(1, m+2))
        best, index = min((doubled(n, pts-{i}), i) for i in range(m//2+1, m+1))
        require((index, 10**6*(base-best)//base) == (expected, ppm))
        if n == 100:
            require(best == doubled(n, pts-{index}, True))
            require(base-best == R(1614479873501801, 31428597849112464000))
        print("P2 finite N, kept depth, gain ppm", n, index, ppm)


def scores(n, L):
    # Directly sieve the factors in the consecutive interval.
    primes = []
    result = {d: R(d, L) for d in range(1, L+1)}
    for p in range(3, 10*L+1, 2):
        if any(p % x == 0 for x in primes if x*x <= p):
            continue
        primes.append(p)
        for d in range(n % p or p, L+1, p):
            result[d] *= R(p-1, p)
    return result


def larger_positions():
    for m, ppm in ((50, 17241), (100, 31568), (200, 27457), (400, 28880)):
        L = m+m//10
        n = 100*L*L+1
        weights = scores(n, L)
        moved = sorted(weights, key=weights.get)[:m]
        require(set(range(1, L//2+1)).issubset(moved))
        old = doubled(n, range(1, m+1))
        require(10**6*(old-doubled(n, moved))//old == ppm)
        print("P2 arithmetic placement m, saved ppm", m, ppm)


def completion():
    checks = extra = 0
    for n, step, L in ((24, 2, 3), (30, 1, 4), (31, 3, 4)):
        full = set(range(1, L+1))
        for B in combinations(sorted(full), 2):
            H = full-set(B)
            for k in range(1, len(H)+1):
                # Exactly k collisions on completion. Some other partners are missing.
                new = [2*step*(n-i) for i in (*B[:k], *sorted(H)[k:])]
                original = exact_p_N(race(n, step, H, new), n)
                revised = list(new)
                for i in B:
                    partner = 2*step*(n-i)
                    revised.append(partner if partner not in revised else step*(n+i))
                finished = exact_p_N(race(n, step, full, revised), n)
                E = {i for i in full if 2*step*(n-i) not in revised}
                require(not E.intersection(B) and len(E) == k)
                premium = sum(pair_cell(n, d, e) for e, d in combinations(sorted(full-E), 2)
                              if e in B or d in B)
                require(finished-original <= odd_main(n, B)+R(6*len(B)*len(E), n*n)+premium)
                checks += 1
                extra += int(finished > original)
    require(extra > 0)
    print("P3 collision completions", checks, "positive extra", extra)


def finite_tail():
    primes = (3, 5, 7, 11, 13)
    period = prod(primes)
    empirical = Counter(prod((R(p-1, p) for p in primes if i % p == 0), start=R(1))
                        for i in range(period))
    law = Counter()
    for bits in product((0, 1), repeat=len(primes)):
        v = prod((R(p-1, p) for p, on in zip(primes, bits) if on), start=R(1))
        law[v] += prod(R(1 if on else p-1, p) for p, on in zip(primes, bits))
    require(all(law[v]*period == c for v, c in empirical.items()) and sum(law.values()) == 1)
    require(sum(v*c for v, c in law.items()) == prod(1-R(1, p*p) for p in primes))
    for s in (1, 2, 5):
        moment = sum(R(c, v**s) for v, c in law.items())
        require(moment == prod(1+R(R(p, p-1)**s-1, p) for p in primes))
    # Solve a continuous X-mixture quantile, compare upper-tail integral with layer cake.
    for eta in (R(1, 100), R(1, 8), R(2, 3)):
        low = R(0)
        for high in sorted(law):
            mass = sum(c for v, c in law.items() if v >= high)
            slope_abs = sum(R(c, v) for v, c in law.items() if v >= high)
            cut = R(mass-eta, slope_abs)
            if low <= cut <= high:
                break
            low = high
        else:
            raise ArithmeticError(eta)
        require(sum(c*max(0, 1-R(cut, v)) for v, c in law.items()) == eta)
        tail = sum(R(c*(v*v-cut*cut), 2*v) for v, c in law.items() if v > cut)
        integral = sum(R(c*(v-cut)**2, 2*v) for v, c in law.items() if v > cut)
        require(eta-tail == eta*(1-cut)-integral)
        require(eta >= R(1, 8) or cut > HALF)
    print("P2 P4 exact prime law period", period, "negative moments and three mixture quantiles")


def extensions():
    # Disprove a finite all-double optimum with a single unrestricted change.
    for n, m in ((31, 3), (31, 4), (211, 7)):
        holes = range(1, m+1)
        p = doubled(n, holes)
        new = [n]+[2*(n-d) for d in range(2, m+1)]
        q = exact_p_N(race(n, 1, holes, new), n)
        blocked = sum(R(1, n*(n-d)) for d in range(1, m+1, 2))
        released = R(2, n*(n-1))*(R(1, n)+sum(R(1, f) for f in range(2, n-1) if gcd(f, n-1) == 1))
        delta = blocked-released-R(n-4, n*(n-1)*(n-2))
        require(delta == p-q > 0, n, m, delta, p-q)
        print("Finite optimum fails N, m, exact saving", n, m, delta)
    for m in (4, 6, 10, 20, 40):
        L = m+1
        P = prod(p for p in range(2, 2*L+1) if all(p % j for j in range(2, p)))
        P *= 100*L**4
        pts = set(range(1, L+1))
        n = P+m
        base = doubled(n, pts-{L})
        require(all(doubled(n, pts-{d}) > base for d in range(1, L)))
        n = P+L
        saving = doubled(n, pts-{L})-doubled(n, pts-{m})
        require(saving*n*n >= R(m, 32))
    print("One-site sign reversal in both families for five even m")
    for L in (4, 8, 16, 32):
        P = 100*L**4*prod(p for p in range(2, 10*L+1) if all(p % j for j in range(2, p)))
        n = P+L+1
        pts = set(range(1, L+1))
        weights = scores(n, L)
        require(max(weights, key=weights.get) == L)
        require(doubled(n, pts-{L}) > doubled(n, pts-{L-1}))
    print("Score policy strictly beaten for four even L with one unchanged depth")
    for m in (5, 6):
        n = 2**m+m
        holes = range(1, m+1)
        new = [1]+[4*(n-d) for d in range(1, m)]
        stats = Counter()
        actual, _, central = signed(n, 2, holes, new, stats)
        predicted = R(2*m, n*2**m)*sum(R(1, f) for f in range(m, n) if f % 2)
        require(central[m] == predicted and gcd(*race(n, 2, holes, new)) == 1)
        require(abs(actual-doubled(n, holes)-predicted) <= R(50*m, n*n))
    print("D1 exceptional-site terms in two primitive races")
    n = 19
    p, q = [exact_p_N(race(n, 1, (1, 2, 3), (v, 34, 48)), n) for v in (19, 36)]
    require(q > p)
    print("D8 projection need not decrease price", p, q)


if __name__ == "__main__":
    for multiplier in screen():
        certify(multiplier)
    residues()
    test_lifts()
    finite_positions()
    larger_positions()
    completion()
    finite_tail()
    extensions()
