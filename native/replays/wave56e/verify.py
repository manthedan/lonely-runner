"""Exact rational experiments and finite lemmas for Wave 56E."""
import sys
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, lcm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, dist_to_int


def check(test, label):
    if not test:
        raise ValueError(label)


def width(V, A, D, limit=1):
    num, den = 0, 1
    for i, j in combinations(range(len(V)), 2):
        h = V[j]-V[i]
        for n in range(h):
            t = A[i]-A[j]+D*n
            q = D*h
            y = sorted((v*t+h*a) % q for v, a in zip(V, A))
            g = max(y[0]+q-y[-1], max(b-a for a, b in zip(y, y[1:])))
            if g*den > num*q:
                num, den = g, q
                if num*limit.denominator >= den*limit.numerator:
                    return limit
    return Fraction(num, den)


def families(k):
    yield tuple(range(k))
    yield tuple(range(k//2))+tuple(range(k//2+1, k+1))
    yield tuple(3*(i//2)+i%2 for i in range(k))
    yield tuple((k+2)*(i//4)+i%4 for i in range(k))
    yield tuple(2**i for i in range(k))
    yield tuple(46*i+(i*i % 23) for i in range(k))


def samples(seed):
    while True:
        seed = (6364136223846793005*seed+1442695040888963407) % (1 << 64)
        yield seed >> 16


def search():
    rng = samples(5605)
    tests = 0
    for k in range(6, 21):
        D = 60*k
        for i, V in enumerate(families(k)):
            score = min(Fraction(1, 2), Fraction(3, k))
            for _ in range(48):
                A = [0, 0]+[next(rng) % D for _ in range(k-2)]
                score = width(V, A, D, score)
                tests += 1
                check(score*k > 2, (V, A))
            if i == 0:
                A = [0, 0]+[next(rng) % D for _ in range(k-2)]
                w = width(V, A, D)
                for step in (D//4, D//8, D//16, D//32, 1):
                    for j in range(2, k):
                        for sign in (-1, 1):
                            B = A.copy()
                            B[j] = (B[j]+sign*step) % D
                            z = width(V, B, D, w)
                            if z < w:
                                w, A = z, B
                check(w*k > 2 and w == width(V, A, D), (V, A))
    print("No crossing in", tests, "rational trials and 15 AP descents")


def forest():
    count = 0
    for n in range(2, 8):
        for V in permutations(range(n)):
            for X in (list(range(n)), [i*i for i in range(n)]):
                b = n*n+1
                edges = 0
                for i, j in combinations(range(n), 2):
                    d = V[j]-V[i]
                    Y = [((x-X[i])*d+(v-V[i])*(b-X[j]+X[i]))*(1 if d > 0 else -1)
                         for x, v in zip(X, V)]
                    if any(0 <= y <= b*abs(d) for l, y in enumerate(Y) if l not in (i, j)):
                        continue
                    edges += 1
                    for p in range(n):
                        for q in range(n):
                            if Y[p] <= 0 and Y[q] >= b*abs(d) and (p, q) != (i, j):
                                check((b-abs(X[q]-X[p]))*abs(d) <
                                      (b-X[j]+X[i])*abs(V[q]-V[p]), "cut maximum")
                check(edges < n, (V, X))
                count += 1
    print("Lifted forest and strict cuts", count)


def profile(V, A, D):
    # Independent pushforward by affine gap segments between successive collision times.
    k = len(V)
    knots = {Fraction(0), Fraction(1)}
    for i, j in combinations(range(k), 2):
        h = V[j]-V[i]
        knots.update(Fraction(A[i]-A[j]+n*D, D*h) % 1 for n in range(h))
    changes = {}
    times = sorted(knots)
    for l, r in zip(times, times[1:]):
        t = Fraction(l+r, 2)
        X = sorted(((v*t+Fraction(a, D)) % 1, v) for v, a in zip(V, A))
        for (x, v), (y, u) in zip(X, X[1:]+[(X[0][0]+1, X[0][1])]):
            z = abs(u-v)
            h = Fraction((r-l)*z, 2)
            for sign in (1, -1):
                key = y-x-sign*h
                changes[key] = changes.get(key, 0)+Fraction(sign, z)
    heights = sorted(changes)
    check(heights[0] == 0 and heights[-1] == width(V, A, D), "collision width")
    g = mass = moment = 0
    rows = []
    for a, b in zip(heights, heights[1:]):
        g += changes[a]
        rows.append((a, b, g, mass, moment))
        mass += g*(b-a)
        moment += Fraction(g*(b*b-a*a), 2)
    check((mass, moment) == (k, 1), "total gap moments")
    cap = 0
    for a, b, g, mass, moment in reversed(rows):
        cap = max(g, cap)
        for x in (a, b):
            twice = 2*(x*mass-moment)+g*(x-a)**2
            check(twice >= cap*x*x, (V, A, x))
    check((heights[-1]*k == 2 if k == 2 else heights[-1]*k > 2), "strictness")


def profiles():
    rng = samples(56)
    count = 0
    for k in range(2, 9):
        for _ in range(12):
            V = sorted(sorted(range(12), key=lambda i: next(rng))[:k])
            A = [next(rng) % 6 for _ in V]
            profile(V, A, 6)
            profile(V, [0]*k, 1)
            count += 2
    for V, _ in CANONICAL_SETS.values():
        V = sorted(set(V))[:7]
        check(width(V, [0]*len(V), 1) == 1, "canonical collision")
        if V[-1]-V[0] <= 40:
            profile(V, [v*v for v in V], 7)
            count += 1
    print("Exact continuous density profiles", count)


def six():
    V = (0, 1, 2, 4, 5, 6)
    A = (0, 0, 1, 12, 6, 13)
    check(width(V, A, 14) == Fraction(13, 28), "six upper witness")
    profile(V, A, 14)
    for r, s, u in ((5, 1, 0), (4, 2, 0), (4, 1, 1), (3, 3, 0), (3, 2, 1), (2, 2, 2)):
        for A in product(range(3), repeat=6):
            groups = A[:r], A[r:r+s], A[r+s:]
            if all(len({(x+i*t) % 3 for i, G in enumerate(groups) for x in G}) == 3
                   for t in range(3)):
                m = [len(set(G)) for G in groups]
                check(m[0] == 3 if r >= 4 else 3 in m if s == 3 else
                      m[0] >= 2 if r == 3 else sum(m) >= 5, (groups, m))
    eps = Fraction(1, 90)
    p = (Fraction(2, 3)-30*eps)*3*eps
    check(p == eps and Fraction(p, 27)*Fraction(3, 2) == Fraction(1, 1620), "six")
    for n in range(3, 201):
        check(5*(n//3) >= n and 2*((n+2)//3) <= n, "triple branches")
    print("Six-offset residue splits", 6*3**6)


def phi(d):
    return sum(gcd(i, d) == 1 for i in range(d))


def endpoints():
    for N in (12, 24, 48):
        for v in range(1, 2*N+2):
            if v % 4 == 2:
                continue
            prices = {}
            for q in range(4, 2*N+1, 4):
                units = [i for i in range(q) if gcd(i, q) == 1]
                for i in units:
                    phase = Fraction(-v*i, q) % 1
                    check(dist_to_int(phase+Fraction(v*i, q)) == 0, "alignment")
                    d = phase.denominator
                    for sign in (-1, 1):
                        m = d*v*sign//q
                        prices[phase, m] = prices.get((phase, m), 0)+Fraction(1, 2*len(units))
            for (p, m), price in prices.items():
                d = p.denominator
                check(price == Fraction(1, 2*phi(d)), "endpoint unit price")
                if m >= 1-d:
                    J = [j for j in range(m, m+2*d+1) if gcd(j, d) == 1]
                    L = lcm(*J)
                    fits = L > 0 and v % L == 0 and d*v % (4*L) == 0 and d*v <= 2*N*min(map(abs, J))
                    check(all((p, j) in prices for j in J) == fits, "window test")
    cost = Fraction(1, 64)+(Fraction(1, 2)-Fraction(1, 32))*(Fraction(1, 8)+Fraction(1, 240))
    for d in range(3, 512):
        f = phi(d)
        if f >= 16:
            continue
        count = Fraction(1, 2*256**2)
        if d % 4 == 0:
            count += Fraction(2, 256*d)
        for x in range(1-d, 257):
            if gcd(x, d) != 1:
                continue
            J = [abs(y) for y in range(x, x+2*d+1) if gcd(y, d) == 1]
            L = lcm(*J)
            check(len(J) == 2*f+1, "unit window")
            count += Fraction(min(d, min(J)), 2*d*L)
            if d % 4 == 0:
                count += Fraction(min(J), d*L)
        cost += (Fraction(1, 2*f)-Fraction(1, 32))*count
    check(cost < Fraction(1, 10), "saving ceiling")
    print("Endpoint bound below 1/10, direct row prices OK")


if __name__ == "__main__":
    forest()
    profiles()
    six()
    endpoints()
    search()
