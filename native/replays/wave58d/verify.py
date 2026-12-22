"""Finite checks for Wave 58D. The limiting argument is in the blueprint."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent if HERE.parent.name == "replays" else HERE.parent))
from oracle import exact_p_N


def check(ok, label):
    if not ok:
        raise ValueError(label)


def gap(z, d):
    z = sorted(z)
    return max(b-a for a, b in zip(z, z[1:] + [z[0]+d]))


def score(v, a, q):
    # Piecewise affine gaps attain their maxima at pair collisions.
    best = Fraction(0)
    for i, j in combinations(range(len(v)), 2):
        h = v[j]-v[i]
        for m in range(h):
            t = a[i]-a[j]+m*q
            width = gap([(u*t+h*b) % (h*q) for u, b in zip(v, a)], h*q)
            best = max(best, Fraction(len(v)*width, 2*h*q))
    return best


def search():
    sets = [list(range(n)) for n in range(6, 21)]
    sets += [[i+j*m for j in range(3) for i in range(3)] for m in (5, 10, 30)]
    sets += [[i+4*j+16*l for l, j, i in product(range(2), repeat=3)]]
    scores = []
    for v in sets:
        best = min((score(v, [i*i*h % q for i in range(len(v))], q), h, q)
                   for q in range(3, 14) for h in (1, 2))
        scores.append(str(best[0]))
        print("size, diameter, upper bound, h, q", len(v), v[-1], *best)
    check(scores == ("3/2 35/22 8/5 9/5 125/66 11/6 2 13/6 29/13 435/182 232/91 "
                     "493/182 36/13 38/13 40/13 87/40 441/200 447/200 15/7").split(), scores)
    check(score([0, 1, 2, 4, 5, 6], [0, 0, 1, 12, 6, 13], 14) == Fraction(39, 28), "six")


def forest():
    # Work on circumference k. Independently integrate the deficit and
    # its pushforward expression at generic b over all time/window cells.
    for v, a in [([0, 1, 2], [0, 0, 1]), ([0, 2, 5, 6], [0, 1, 3, 4]),
                 ([0, 1, 2, 3, 4], [0, 0, 0, 5, 0])]:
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
                    t = Fraction(Fraction(x, k)+Fraction(a[i]-a[j], 10)+m, h) % 1
                    events.add(t)
                    if x == b:
                        rel = [(k*((u-v[i])*t+Fraction(z-a[i], 10))) % k
                               for l, (u, z) in enumerate(zip(v, a)) if l not in (i, j)]
                        check(all(y not in (0, b) for y in rel), "generic expansion")
                        if all(y > b for y in rel):
                            density += Fraction(1, k*k*abs(h))
        times = sorted(events)
        deficit = push = joins = Fraction(0)
        for l, r in zip(times, times[1:]):
            t = Fraction(l+r, 2)
            z = [(k*(t*u+Fraction(p, 10))) % k for u, p in zip(v, a)]
            order = sorted(z)
            push += (r-l)*sum(max(0, 1-y+x) for x, y in zip(order, order[1:]+[order[0]+k]))
            ends = sorted(set(z+[(y-1) % k for y in z]+[0, k]))
            for c, d in zip(ends, ends[1:]):
                w = Fraction(c+d, 2)
                points = sorted(((y-w) % k, i) for i, y in enumerate(z) if (y-w) % k < 1)
                parts = {i: {i} for _, i in points}
                edges = 0
                for (x, i), (y, j) in combinations(points, 2):
                    shift = Fraction(b-y+x, k*(v[j]-v[i]))
                    if any((z[m]-z[i]+k*shift*(v[m]-v[i])) % k <= b
                           for m in range(k) if m not in (i, j)):
                        continue
                    check(j not in parts[i], "cycle")
                    union = parts[i] | parts[j]
                    for m in union:
                        parts[m] = union
                    edges += 1
                joins += (r-l)*(d-c)*edges
                deficit += (r-l)*(d-c)*(max(0, len(points)-1)-edges)
        check(2*joins == k*density and deficit == push-joins >= 0, "forest integral")


def acceleration():
    # I,J meet at zero. T is the next collision. B can vary at each step.
    for j, p, d, m in product((-7, 0, 4), range(1, 7), range(1, 20), range(7)):
        i = j+p
        D = 2+Fraction(d, 3)
        T = Fraction(D, p)
        t0 = Fraction(2, p)
        b = j+Fraction(p*m, 7)
        h = i+Fraction(2, T-t0)
        check(h*t0-(h-i)*T == j*t0, "H entry")
        new = (h-b)*(T-t0)
        check(2 < new <= D and new == D-(b-j)*(T-t0), "decreasing distance")
        check((T-t0)*D == (D-2)*T, "contraction")
        check((h-i)*(D-2) == 2*p, "speed jump")
    for n in range(2, 32):
        s = 2**n
        check(Fraction(6*s, s**5-2*s) < Fraction(12, s**4), "large jump")
        check(Fraction(12*2, 100) < 1, "tail absorption")


def grids():
    minima = []
    for n in range(2, 7):
        rows = [[gap([(i*t+a) % 24 for i, a in enumerate(p)], 24) for t in range(24)]
                for p in product((0, 12), repeat=n)]
        minimum = min(max(map(min, a, b)) for a, b in product(rows, repeat=2))
        minima.append(minimum)
        check(Fraction(n*minimum, 24) >= 1+Fraction(n, 4*(n-1)), "grid sample")
    check(minima == [18, 12, 12, 12, 12], minima)


def missed(n, v, p):
    # Exact ordinary cover complement. No alignment condition on the new odd speed.
    q = n+1
    speeds = [(x, 0) for x in range(2, 2*n+1, 2) if x not in (4, 8)]+[(v, p)]
    intervals = [(max(0, Fraction(i*q-a-1, q*x)), min(1, Fraction(i*q-a+1, q*x)))
                 for x, a in speeds for i in range(x+1)]
    uncovered = end = Fraction(0)
    for x, y in sorted(intervals):
        if x <= y:
            uncovered += max(0, x-end)
            end = max(end, y)
    return uncovered+1-end


def unaligned():
    best = []
    for n in range(4, 13):
        check(exact_p_N(range(2, 2*n+1, 2), n+1) == 0, "seed")
        for v in range(1, 4*n, 2):
            speeds = [x for x in range(2, 2*n+1, 2) if x not in (4, 8)]+[v]
            check(missed(n, v, 0) == exact_p_N(speeds, n+1), "oracle agreement")
        best.append(str(min(missed(n, v, p) for v in range(1, 4*n, 2) for p in range(n+1))))
    check(best == "1/6 2/15 142/1155 157/1680 1291/19656 239/5040 5/88 7639/161568 13/264".split(), best)
    print("minimum uncovered measures", *best)


if __name__ == "__main__":
    search()
    forest()
    acceleration()
    grids()
    unaligned()
    print("Wave 58D finite checks passed")
