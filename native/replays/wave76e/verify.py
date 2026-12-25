"""Wave 76E. Exact gate joining, controls and finite grid identities."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, *context):
    if not ok:
        raise ValueError(context)


def controls():
    samples = oracle.CANONICAL_SETS
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)))
    check(oracle.verify_packet_actions(samples, oracle.exact_k_eff)[-1] > 0)
    check(oracle.verify_packet_prefix(samples)[1] > 0)
    # A single center at t=1 with three different first eligible letters.
    check([min(v for v in (1, 2, 3) if (-v) % d == 0)
           for d in (1, 2, 3)] == [1, 2, 3])
    for n in (11, 24, 53):
        for step in (F(2, 3), F(5), F(39, 8)):
            labels = [step*i for i in range(1, 2*n+1) if (step*i).denominator == 1]
            check(all(v % step.numerator == 0 and v <= 2*n*step.numerator
                      for v in labels))
        for R in (1, 3, 9):
            anchors = (6, 7, 30)
            near = {v for g in anchors for v in range(1, 100*n)
                    if max(F(v, g).as_integer_ratio()) <= R}
            check(len(near) <= len(anchors)*R*R)
            grids = set(anchors) | (set(range(1, 100*n))-near)
            for g in anchors:
                check(sum(max(F(v, g).as_integer_ratio()) <= R for v in grids)
                      <= len(anchors))
        for C, primes in [(4, (5, 7, 11, 13)), (10, (11, 13, 17, 19))]:
            density = F(1)
            for p in primes:
                density *= F(p-1, p)
            for h in (F(1), F(13, 7)):
                covered = {h*p*j for p in primes for j in range(1, 2*n+1)}
                missed = [i for i in range(1, C*n+1) if h*i not in covered]
                check(missed == [i for i in range(1, C*n+1) if all(i % p for p in primes)])
                check(abs(len(missed)-C*n*density) <= 2**len(primes))
    print("Oracle packet actions, prefix elections, grids and sieve passed")


def regressions():
    # EX_W32A_SHEAR, full difference boxes, before and after shearing.
    c, dx, dz = F(2, 5), F(1, 500), F(1, 50)
    for gap, shear in [(F(1, 5), 0), (F(1, 5), 6), (F(1, 2), 0)]:
        lo, hi = gap-dx, gap+dx
        check(0 < lo and hi+c*(dz+shear*hi) < 1)
        check((hi <= c and shear*hi+dz <= 1) if not shear and gap < c
              else (lo > c or shear*lo-dz > 1))
    check(sum(F(1, i*i) for i in range(1, 11))+F(1, 10) < 1+2*c)
    # EX_W32A_DYADIC_CELLS, repaired index and third moment switch.
    for k in range(6):
        index = 2**k
        check(F(1, 2)*2*index*F(1, index) == 1)
    x, z = F(1, 100), 2
    check(F(1, 2) > F(1, 4) and z > 1 and 0 < x < F(1, 4) and z-200*x == 0)
    b = F(1, 4)
    cells = (1-b+b*b*F(1, 2), b-b*b, b*b*F(1, 2))
    check(sum(cells) == 1 and min(cells) > 0)
    check(cells[1]+2*cells[2] == b and 2*cells[2] == b*b and b**3 > 0)
    # EX_W35A_ADELIC_LATTICE_ND. Primitive rows multiplied by gcd shells.
    for dim in (2, 3, 4):
        for d in (2, 3, 6, 12):
            factors = [p for p in (2, 3) if d % p == 0]
            primitive = [v for v in product(range(d), repeat=dim)
                         if all(any(a % p for a in v) for p in factors)]
            counts = Counter()
            for k in range(1, d+1):
                if d % k:
                    continue
                weight = F(1, k**dim)
                for p in factors:
                    if (d//k) % p == 0:
                        weight *= 1-F(1, p**dim)
                for a, number in Counter(k*v[0] % d for v in primitive).items():
                    counts[a] += weight*F(number, len(primitive))
            check(all(counts[a] == F(1, d) for a in range(d)))
    # Dimension two, unit-window convention, W35A phase 2 Step 4.
    error = F(1, 20*4)
    bound = F(2)+F(1, 10)
    check(error*bound < F(1, 4)*(F(1, 2)-error))
    check((2-error-F(7, 4))*(F(1, 2)-error) > error*(bound+error))
    print("Shear, dyadic cells and adelic lattice controls passed")


GATES = (1, 2, 3)
IDS = range(3)
PAIRS = tuple(combinations(IDS, 2))
R = (2, 2, 3)
M = F(19, 10)
LAW = {1: F(877, 1400), 2: F(127, 1800), 3: F(1, 6),
       4: F(1, 12), 5: F(1, 24), 8: F(143, 12600)}
EPS = F(1, 10**7)


def geometry():
    # Positive absolute z in twelfths and residues modulo 36, with both signs.
    cells = Counter()
    private = Counter()
    fringe = {scale: Counter() for scale in (1, 2)}
    for a, v in product(range(1, 37), range(36)):
        mask = tuple(i for i, d in enumerate(GATES) if a <= 12*d and v % d == 0)
        cells[mask] += 1
        for d in GATES:
            if 8*d < a <= 12*d and v % d == 0 and (v//d) % 6 in (1, 5):
                check(mask == (d-1,))
                private[d-1] += 1
        for scale, counts in fringe.items():
            if 12*scale < a <= 18*scale and v % (6*scale) == 0:
                counts[mask] += 1
    check([cells[i,] for i in IDS] == [72*r for r in R])
    check([cells[p] for p in PAIRS] == [144, 72, 72] and cells[0, 1, 2] == 72)
    fractions = [F(private[i], cells[i,]) for i in IDS]
    for i, r in enumerate(R):
        if not fractions[i] == F(2, 3*r):
            raise AssertionError(("private Haar fraction", GATES[i], fractions[i]))
    check(fringe[1] == {(1, 2): 36} and fringe[2] == {(2,): 36})
    # The core of Q_{d,j} is uniform on the pair atom omitting d.
    omitted = [tuple(h for h in IDS if h != i) for i in IDS]
    hits = {scale: [F(counts[p], cells[p]) for p in omitted]
            for scale, counts in fringe.items()}
    return fractions, hits


def binlaw(n, p):
    coefficient = 1
    for j in range(n+1):
        yield j, coefficient*p**j*(1-p)**(n-j)
        coefficient = coefficient*(n-j)//(j+1)


def coupling(x, y, opposite):
    check(sum(x.values()) == sum(y.values()) == 1)
    if not opposite:
        return {(i, j): a*b for i, a in x.items() for j, b in y.items()}
    a, b = dict(x), dict(y)
    out = {}
    while a:
        i, j = min(a), max(b)
        w = min(a[i], b[j])
        out[i, j] = w
        a[i] -= w
        b[j] -= w
        if not a[i]:
            del a[i]
        if not b[j]:
            del b[j]
    check(not b)
    return out


def moment(table):
    return sum(i*j*w for (i, j), w in table.items())


def core_law():
    core = Counter()
    for size, weight in LAW.items():
        for n, a in binlaw(size, F(5, 6)):
            for i, b in binlaw(n, F(1, 5)):
                for j, c in binlaw(n-i, F(1, 4)):
                    for k, d in binlaw(n-i-j, F(2, 3)):
                        core[n, i, j, k] += weight*a*b*c*d
    check(sum(core.values()) == 1)
    return core


def private_laws(r):
    # k visible core points, i omitted core points, j private points.
    joint = defaultdict(Counter)
    for size, weight in LAW.items():
        for k, a in binlaw(size, F(6-r, 6)):
            joint[k][size-k] += weight*a
    tables = {}
    for k, row in joint.items():
        mass = sum(row.values())
        private = {j: F(w, mass) for j, w in row.items()}
        omitted = Counter()
        for j, w in private.items():
            for i, p in binlaw(j, F(r-1, r)):
                omitted[i] += w*p
        tables[k] = (mass, omitted, coupling(omitted, private, False),
                     coupling(omitted, private, True))
    e, f = [sum(row[0]*moment(row[t]) for row in tables.values()) for t in (2, 3)]
    alpha = F(e-r*(r-1)*M*M*F(1, 36), e-f)
    check(0 < alpha < 1 and 1000*alpha//1 == {2: 651, 3: 267}[r])
    out = defaultdict(dict)
    for k, (_, omitted, ind, anti) in tables.items():
        for (i, j), mass in ind.items():
            out[r, k, i][j] = F((1-alpha)*mass+alpha*anti.get((i, j), 0), omitted[i])
    check(all(sum(row.values()) == 1 and min(row.values()) > 0 for row in out.values()))
    return out


def joint_law():
    check(sum(LAW.values()) == 1 and min(LAW.values()) > 0)
    check(sum(i*w for i, w in LAW.items()) == M)
    check(sum(i*(i-1)*w for i, w in LAW.items()) == M*M)
    core = core_law()
    kernels = {**private_laws(2), **private_laws(3)}
    data = {}
    for state in core:
        n, *missing = state
        data[state] = [kernels[r, n-i, i] for r, i in zip(R, missing)]
    rates = {}
    for i, j in PAIRS:
        e, f = [sum(core[s]*moment(coupling(row[i], row[j], flag))
                    for s, row in data.items()) for flag in (False, True)]
        rates[i, j] = F(e-R[i]*R[j]*M*M*F(1, 36), e-f)
    check([1000*q//1 for q in rates.values()] == [379, 73, 73])
    residual = 1-sum(rates.values())
    check(residual > F(2, 5) and min(rates.values()) > 0)
    for state, row in data.items():
        n, a, b, c = state
        opposites = {p: coupling(row[i], row[j], True) for p in PAIRS for i, j in [p]}
        for x, y, z in product(*row):
            v = (x, y, z)
            w = residual*row[0][x]*row[1][y]*row[2][z]
            for (i, j), rate in rates.items():
                h = 3-i-j
                w += rate*opposites[i, j].get((v[i], v[j]), 0)*row[h][v[h]]
            yield (a, b, c, n-a-b-c, x, y, z), w*core[state]


def verify_law():
    fractions, hits = geometry()
    means = [M*F(t, 6) for t in (1, 1, 2, 1, *R)]
    first, second = Counter(), Counter()
    gate = [Counter() for _ in IDS]
    paid = {}
    total = 0
    support = set()
    for v, w in joint_law():
        check(w > 0)
        support.add(v)
        total += w
        for i, a in enumerate(v):
            first[i] += w*a
            for j in range(i+1):
                second[i, j] += w*a*(v[j]-int(i == j))
        for i in IDS:
            k = sum(v[:4])-v[i]
            j = v[4+i]
            gate[i][k, j] += w
            if v[i] == 1 and k == 0 and sum(v[4:]) == j and j in (1, 3):
                paid[i, j] = w*fractions[i]**j
    if not len(support) == 10563:
        raise AssertionError(("distinct joint states", len(support)))
    check(total == 1 and len(paid) == 6)
    for i in range(7):
        check(first[i] == means[i])
        for j in range(i+1):
            check(second[i, j] == means[i]*means[j])
    for i in IDS:
        target = {(k, size-k): w*p for size, w in LAW.items()
                  for k, p in binlaw(size, F(6-R[i], 6))}
        check(gate[i] == target and paid[i, 1] > 3*EPS and paid[i, 3] > EPS)
    signed = (1, -3, 3, -1)
    check(all(sum(w*j**k for j, w in enumerate(signed)) == 0 for k in range(3)))
    check(sum(w*j**3 for j, w in enumerate(signed)) == -6)
    # The unperturbed law covers every gate. For Q_{d,j}, the single
    # core point hits both other gates and only gate d can be void.
    coefficients = []
    for scale, probabilities in hits.items():
        target = GATES.index(scale)
        value = F(0)
        for i in IDS:
            for j, weight in enumerate(signed):
                gate_count = int(i != target) + j*int(i == target)
                if gate_count == 0:
                    value += EPS*weight*probabilities[i]
        coefficients.append(value)
    if not coefficients == [EPS/2, 0]:
        raise AssertionError(("void with fringe hit", coefficients))
    print(len(support), "joint states, all 28 factorial products, gate laws, signed costs passed")
    print("Void with fringe hit per chart hit, before and after doubling:", *coefficients)


if __name__ == "__main__":
    controls()
    regressions()
    verify_law()
