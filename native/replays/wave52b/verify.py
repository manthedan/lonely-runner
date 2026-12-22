"""Wave 52B. Exact torus, coverage and counting checks."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from heapq import merge
from math import gcd
import json
from pathlib import Path


def require(test, label):
    if not test:
        raise ValueError(label)


def gap(V, A, D):
    """Maximum cyclic gap for phases A/D at collision times."""
    best = Fraction(0)
    for i, j in combinations(range(len(V)), 2):
        h = V[j] - V[i]
        for n in range(h):
            t = A[i] - A[j] + n*D
            y = sorted((v*t + h*a) % (D*h) for v, a in zip(V, A))
            best = max(best, Fraction(max(b-a for a, b in zip(y, y[1:]+[y[0]+D*h])), D*h))
    return best


@lru_cache(maxsize=20000)
def det(M):
    if not M:
        return 1
    return sum((-1)**j * a * det(tuple(row[:j]+row[j+1:] for row in M[1:]))
               for j, a in enumerate(M[0]) if a)


def kernel(M):
    """Return denominator and residue vectors for Mx=0 mod one."""
    D = abs(det(M))
    if not D:
        return 0, ()
    n = len(M)
    solutions = {(0,)*n}
    for i in range(n):
        col = tuple((-1)**(i+j)*det(tuple(row[:j]+row[j+1:] for row in M[:i]+M[i+1:]))
                    for j in range(n))
        seed = tuple(solutions)
        for x in seed:
            while True:
                x = tuple((a+b) % D for a, b in zip(x, col))
                if x in solutions:
                    break
                solutions.add(x)
        if len(solutions) == D:
            break
    require(len(solutions) == D, "torus kernel")
    return D, solutions


def gamma(offsets):
    V = sorted(offsets)
    k = len(V)
    require(k and len(set(V)) == k, "nonempty distinct offsets")
    if k <= 2:
        return Fraction(1, 2), (0,)*k, 1
    V = [v-V[0] for v in V]
    V = [v//gcd(*V) for v in V]
    rows = []
    for i, j, l in combinations(range(k), 3):
        b = [0]*k
        b[i], b[j], b[l] = V[l]-V[j], V[i]-V[l], V[j]-V[i]
        g = gcd(*b)
        for sign in (-1, 1):
            rows.append(tuple(x//g for x in b[2:]+[sign*b[j]]))
    best, witness, den = Fraction(1), (0,)*k, 1
    seen = set()
    for M in combinations(rows, k-1):
        D, residues = kernel(M)
        for x in residues:
            if x[-1]*(k-1) < D or x[-1]*best.denominator >= D*best.numerator:
                continue
            g = gcd(D, *x[:-1])
            A = (0, 0)+tuple(a//g for a in x[:-1])
            d = D//g
            if (A, d) in seen:
                continue
            seen.add((A, d))
            w = gap(V, A, d)
            if w < best:
                best, witness, den = w, A, d
    return Fraction(best, 2), witness, den


H = (96, 120, 216, 432, 480, 720, 864, 1080, 1536)
B = (2160, 2400, 3000, 3240, 3840, 4320, 5400, 6912, 7776)


def covered(phases, width):
    """Exact length of the union on the time circle for positive integer speeds."""
    def arcs(v, phase):
        for j in range(-1, v+2):
            lo = Fraction(j-phase-Fraction(width, 2), v)
            yield max(lo, 0), min(lo+Fraction(width, v), 1)

    end = length = Fraction(0)
    for a, b in merge(*(arcs(v, phase % 1) for v, phase in phases.items())):
        if b > max(a, end):
            length += b-max(a, end)
            end = b
    return length


def cluster():
    for V in [(0, 1, 3, 4), (0, 1, 2, 3, 4), (0, 2, 3, 6, 11, 12)]:
        r = len(V)
        J = Fraction()
        for i in V:
            distances = [abs(i-j) for j in V if j != i]
            J = max(J, 2*sum(Fraction(gcd(a, b), max(a, b))
                             for a, b in combinations(distances, 2)))
        for M in (137, 241):
            width = Fraction(1, r)
            u = width-Fraction(max(V), 2*M+max(V))
            bound = Fraction(r*(r-1)**2*u**2, (r-1)*(r-2)*u+J+2*(r-1))
            phases = {M+v: Fraction((j*j+1) % 13, 13) for j, v in enumerate(V)}
            require(r*width-covered(phases, width) >= bound > 0, "cluster")
            # The fixed-phase translated orbit covers at rank-two width.
            w = gap(V, tuple((j*j+1) % 13 for j in range(r)), 13)
            h = gcd(M, gcd(*V))
            loss = Fraction(max(V)*h, gcd(*V)*(2*M+max(V)))
            require(covered(phases, w) == 1 and covered(phases, w-loss) < 1,
                    "translation control on selected strict examples")


def packets():
    cards = json.loads(Path(__file__).with_name("delta_objects.yaml").read_text())
    data = next(c["properties"] for c in cards["counterexamples"]
                if c["id"] == "EX_W52B_LOCAL_PACKETS")
    require(len(data) == 18, "packet count")
    rows = 0
    for i, rec in enumerate(data, 1):
        n, gain, deleted, groups = json.loads(rec)
        require(n == (H+B)[i-1] and gain == (i if i < 18 else 9), "profile")
        p = {}
        for a, h, speeds in groups:
            for v in speeds:
                require(v not in p and 0 <= a < 4, "duplicate or invalid label")
                p[v] = a, h
        require(len(set(deleted)) == len(deleted) and set(deleted).isdisjoint(p), "deletions")
        affected = deleted + [v for v in p if v % 2 == 0]
        require(max(affected) == 2*n and all(q % 4 == 0 for q in affected), "seed")
        require(len(affected)-len(p) == gain, "saving")
        for v in set(affected) | set(p):
            require(type(v) is int and v > 0, "speed")
            for prime in ((2, 3, 5) if i < 18 else (2, 3)):
                while v % prime == 0:
                    v //= prime
            require(v == 1, "support")
        if i <= 3:
            phases = {v: 0 for v in range(2, 2*n+1, 2) if v not in deleted}
            phases.update({v: Fraction(a*(n+1)+h, 4*(n+1)) for v, (a, h) in p.items()})
            require(len(phases) == n-gain and covered(phases, Fraction(2, n+1)) == 1,
                    "full circle")
        for q in affected:
            for j in (1, 3):
                rows += 1
                spans = sorted((Fraction((-4-h)*q, 4*v), Fraction((4-h)*q, 4*v))
                               for v, (a, h) in p.items()
                               if (4*v*j + a*q) % (4*q) == 0 and v <= 4*q)
                end = -1
                for lo, hi in spans:
                    if lo <= end:
                        end = max(end, hi)
                require(end >= 1, (n, q, j, end))
    print("18 local packets, signed rows", rows)


def profile():
    P = [(m*t, r*t) for m, ts in ((30, H), (6, B))
         for t in ts for r in range(1, m) if gcd(r, m) == 1]

    def count(n):
        return sum((n+a-b)//a for a, b in P)

    slope = sum(Fraction(1, a) for a, b in P)
    require(slope == Fraction(27209, 2916000) > Fraction(577511, 69984000), "density")
    require(1-slope == Fraction(2888791, 2916000), "limsup")
    require(5*H[-1] <= B[-1] < 5*B[0], "recursive splice")
    require(sum(108*2400//a for a, b in P) == 2410, "induction")
    failures = {}
    for h in range(2400):
        if count(108*h) < h:
            require(count(108*h-1) >= h-1, "fallback")
            failures[h] = next(n for n in range(107*h, 107*h+107) if count(n+h) >= h)
    require(failures == {6: 666, 25: 2735, 132: 14148}, "exception ranges")
    require(all(107*h//111 < h and (n-1)//111 <= h-1 for h, n in failures.items()), "uniform")
    require(count(666) == 5 and count(672) == 6, "sharp startup")
    print("density", slope, "finite exceptions", failures)


def band():
    # Rational enclosures, x=pi*w <= 1/25, p=sinc(x), q=sinc(2*x).
    x = Fraction(1, 25)
    p = 1-Fraction(x*x, 6)
    q = 1-Fraction(4*x*x, 6)
    c = Fraction(71, 50)
    require(c*(c-Fraction(x*x, 2)) > 2, "upper root")
    require(Fraction(7, 5)*p*(Fraction(1, 2)-Fraction(x*x, 24)) > Fraction(2, 3),
            "root above sqrt two")
    require(Fraction(7, 5)*q > 1 and 3*p > 2*c, "phase and path")
    require(c*(3*c-p-2*q) < 2*(p-Fraction(3*x, 4))**2, "three differences")
    print("PSD band enclosures passed")


def rank_two():
    require(gamma([0])[0] == gamma([-2, 3])[0] == Fraction(1, 2), "small ranks")
    require(gamma([-5, 1, 7])[0] == Fraction(3, 8), "triple")
    results = {}
    for n in range(3, 9):
        for a, b in combinations(range(1, n), 2):
            if gcd(a, b, n) == 1:
                V = (0, a, b, n)
                results[V] = gamma(V)[0]
    require(len(results) == 52, "four-set census")
    require([(V, r) for V, r in results.items() if 16*r <= 5] ==
            [((0, 1, 3, 4), Fraction(5, 16))], "four-set optimum")
    for V, r in [((0, 1, 2, 3), Fraction(1, 3)), ((0, 1, 3, 4), Fraction(5, 16))]:
        require(results[V] == r and gap(V, (0, 0, 0, 1), 2) == 2*r, "witness")
    require(gamma(range(5))[0] == Fraction(1, 4), "five consecutive")
    require(gamma((0, 1, 2, 3, 5))[0] == Fraction(13, 45), "five punctured")
    print("Gamma census passed, 52 primitive quadruples and two five-sets")


if __name__ == "__main__":
    packets()
    profile()
    band()
    cluster()
    rank_two()
