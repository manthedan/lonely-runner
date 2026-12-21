"""Small integer checks for the spectral estimate in README.md."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt

if not __debug__:
    raise SystemExit("Enable assertions for the proof checker.")


def multipliers(triple):
    return [x/y for x, y in permutations(map(F, triple), 2)]


def residue(x, n):
    return (x.numerator * pow(x.denominator, -1, n)) % n


def upwards(a):
    return -((-a.numerator)//a.denominator)


def cos_upper(j, n=25):
    angle = F(2*314159, n*100000) * min(j % n, (-j) % n)
    return sum((-1)**r * angle**(2*r) / factorial(2*r) for r in range(7))


UNIT = 10**9
COS = [upwards(UNIT*cos_upper(j)) for j in range(25)]
DEN = 10**6


def square(S, a):
    return sum(COS[(a*(i-j)) % 25] for i, j in product(S, repeat=2))


def column_bounds():
    for mask in range(32):
        S = [j for j in range(5) if mask >> j & 1]
        u, v = square(S, 5), square(S, 10)
        assert 100*u <= 131*UNIT*len(S)
        assert 4*u+2*v <= 6*UNIT*len(S)
        assert 100*(8*u+2*v) <= 1086*UNIT*len(S)


def small_order(ratios):
    # For n=125 the reduced matrix has five rows in each block.
    edges = []
    for a in range(1, 5):
        block = []
        for m in range(a, 25, 5):
            block.append([(residue((1-q)*m/5, 25), residue(q*m, 25)//5)
                          for q in ratios])
        edges.append(block)
    checked = 0
    for k in range(2, 5):
        # Translation does not change the weights.
        for others in combinations(range(1, 25), k-1):
            Q = (0,) + others
            w = [isqrt(DEN**2 * square(Q, j) // (UNIT*k*k))+1
                 for j in range(25)]
            for block in edges:
                v = [1]*5
                for _ in range(16):
                    v = [sum(w[b]*v[l] for b, l in row) for row in block]
                assert (20*k)**16 * max(v) <= (6*DEN*(9*k+11))**16
                checked += 1
    return checked


if __name__ == "__main__":
    column_bounds()
    total = 0
    for triple in [(1, -4, 6), (1, -4, F(-3, 2))]:
        ratios = multipliers(triple)
        # A single projected anchor at order 125.
        powers = [next(d for d in range(125) if pow(6, d, 625) == residue(q, 625))
                  for q in ratios]
        for j in range(1, 125):
            assert sum(cos_upper(d*j, 125) for d in powers) < 6*F(99, 100)
        residues = [residue(q, 125) for q in ratios]
        assert sum(a*b*c*d % 125 == 1 for a,b,c,d in product(residues, repeat=4)) <= 122
        assert len(set(residue(q, 125) for q in ratios)) == 6
        r = [residue(q, 25) for q in ratios]
        assert sorted(r) in ([6, 6, 11, 16, 21, 21], [6, 11, 11, 16, 16, 21])
        total += small_order(ratios)
    print(f"Verified 32 column masks and {total} matrix bounds")
