"""Finite checks of cubature, the frequency gap and marked relation counting."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def check(ok, context):
    if not ok:
        raise ArithmeticError(context)


def grid_duals():
    # Uniform within each count. Check every pattern of forced zeros/nonzeros.
    for degree, dim in enumerate((2, 6, 11, 19, 28, 40, 53, 69), 1):
        weights = [comb(dim, j) * degree ** (dim-j)
                   - (-1)**j * comb(degree+1, j) * degree**dim
                   for j in range(dim+1)]
        check(weights[0] == 0 and min(weights) == 0, ("mass", degree))
        for s in range(degree+1):
            for z in range(s+1):
                lhs = sum(w * comb(j, z) * comb(dim-j, s-z)
                          for j, w in enumerate(weights))
                rhs = comb(dim, s)*comb(s, z)*degree**(s-z)*(degree+1)**(dim-s)
                check(lhs == rhs, ("pattern", dim, s, z))
    for m in range(2, 35):
        g = [F((-1)**s, comb(m-1, s)) for s in range(m)]
        for s in range(1, m):
            beta = sum(F((-1)**j * comb(m-1-s, j), s+j+1) for j in range(m-s))
            check(m*(-1)**s*beta == g[s], ("beta", m, s))
            check(s*g[s-1]+(m-s)*g[s] == 0, ("insertion", m, s))


def kernel(n, j):
    return F(max(0, n-abs(j)), n)


def flat(n, j):
    return 2*kernel(2*n, j)-kernel(n, j)


def band(n, j):
    return sum(F(weight, 2)*kernel(n, j+sign*freq*n)
               for weight, freq in ((2, 2), (1, 3)) for sign in (-1, 1))


def filter_checks():
    for j in range(-5, 6):
        check(flat(1, j) == (j == 0)+(abs(j) == 1), ("initial", j))
    for power in range(9):
        n = 2**power
        for j in range(-4*n, 4*n+1):
            check(abs(j) > n or flat(n, j) == 1, ("plateau", n, j))
            check(flat(2*n, j)-flat(n, j) == band(n, j), ("increment", n, j))
            check(abs(j) <= n or band(n, j) == 0 or abs(j) < 4*n, "support")
            check(abs(j) >= n or not band(n, j), "gap")


def sign_mixture():
    # P = |sum a_v e(v.x)|^2.  The signed label law is integrated by
    # rational Fourier convolution, independently of the derivative formula.
    amp = {(0, 0, 0): 4, (2, 0, 0): -3, (-1, 1, 1): 1,
           (0, 0, -2): 2, (0, -2, 0): 1}
    coeff = {}
    for v, a in amp.items():
        for w, b in amp.items():
            j = tuple(x-y for x, y in zip(v, w))
            coeff[j] = coeff.get(j, 0)+a*b
    degree = max(sum(map(abs, j)) for j in coeff)
    for n in (1, 2, 4):
        def rho(j):
            return F(j == 0) + F(abs(j) == 1, 8)

        def factor(label, j):
            if label == 0:
                return rho(j)-F(1, 2*n)*kernel(n, j)
            return F(1, 4*n)*(kernel(n, j)+F(label, 3)*band(n, j))

        def diff(fn):
            return sum(a*fn(j[i])*prod(rho(j[r]) for r in range(3) if r != i)
                       for j, a in coeff.items() for i in range(3))

        masses = {}
        for labels in product((-1, 0, 1), repeat=3):
            mass = sum(a*prod(factor(l, x) for l, x in zip(labels, j))
                       for j, a in coeff.items())
            check(mass >= 0, ("mixture", n, labels))
            masses[labels] = mass
        base = sum(a*prod(map(rho, j)) for j, a in coeff.items())
        count = sum(w*sum(map(abs, ls)) for ls, w in masses.items())
        signed = sum(w*sum(ls) for ls, w in masses.items())
        check(sum(masses.values()) == base, "mixture total")
        check(count*2*n == diff(lambda j: kernel(n, j)), "count identity")
        check(signed*6*n == diff(lambda j: band(n, j)), "sign identity")
        for mask in product((0, 1), repeat=3):
            law = {ls: w for ls, w in masses.items() if tuple(map(abs, ls)) == mask}
            active = [i for i in range(3) if mask[i]]
            for h in range(degree//n+1, len(active)+1):
                for subset in combinations(active, h):
                    value = sum(w*prod(ls[i] for i in subset) for ls, w in law.items())
                    check(value == 0, ("Walsh degree", n, mask, subset))


def interpolation():
    for h in range(1, 14):
        nodes = [F(2*j-h, h) for j in range(h+1)]
        for y in (F(5, 4), F(33), F(257)):
            weights = []
            for j, x in enumerate(nodes):
                others = [v for v in nodes if x != v]
                den = prod(x-v for v in others)
                check(abs(den) == F(2, h)**h*factorial(j)*factorial(h-j), "den")
                weights.append(prod(y-v for v in others)*F(1, den))
            check(sum(map(abs, weights)) <= (3*(1+y))**h, "extrapolation")
            for p in range(h+1):
                check(sum(w*x**p for w, x in zip(weights, nodes)) == y**p, "moment")
    for d in range(1, 10001):
        level = (d-1).bit_length()+1
        cap = 2**(level-1)
        m = 10**6*d*level**2
        u = F(1, 32*cap)
        scale = 1000*d*level  # sqrt(dm) at the threshold
        check(3*(1+32*cap) <= 2**(7*level), "log envelope")
        check(4*(60*level*scale+448*d*level) <= m, "near tail")
        check(8*(20*level*scale*u+7*level*d) <= m, "far tail")
        check(64*m*u >= 10**6, "tail start")

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def collisions():
    # Simultaneously eliminate the mark and force balance in Step 10.
    speeds = (1, 2, 4, 8, 16, 32, 64)
    rows = [tuple(2*(i == j)-(i+1 == j) for j in range(len(speeds)))
            for i in range(len(speeds)-1)]
    check(all(dot(r, speeds) == 0 for r in rows), "input rows")
    seen = {}
    for coeff in product(range(3), repeat=len(rows)):
        v = tuple(dot(coeff, col) for col in zip(*rows))
        key = (sum(v), v[-1])
        if key in seen:
            diff = tuple(x-y for x, y in zip(v, seen[key]))
            check(any(diff) and not diff[-1] and not sum(diff)
                  and not dot(diff, speeds), "two records")
            break
        seen[key] = v
    else:
        raise ArithmeticError("missing balanced collision")

    # Construct t+1 actual distinct completions at a shared divisor.
    for b in (2, 3, 7, 11, 16, 31, 53):
        anchors = (b+1, 2*b-1)
        vecs = ((1, 1), (2, b+2), (b+3, 3))
        vals = tuple(dot(c, anchors)//b for c in vecs)
        check(len(set(vals)) == 3 and all(dot(c, anchors) == b*x
              for c, x in zip(vecs, vals)), ("input", b))
        j = 1
        while j**3 < b**2:
            j += 1
        seen = {}
        for mult in product(range(j+1), repeat=3):
            tag = tuple(dot(mult, col) % b for col in zip(*vecs))
            if tag in seen:
                r = tuple(x-y for x, y in zip(mult, seen[tag]))
                c = tuple(dot(r, col) for col in zip(*vecs))
                check(any(r) and all(x % b == 0 for x in c), ("mod", b))
                check(dot(r, vals) == dot([x//b for x in c], anchors), "quotient")
                check(max(map(abs, c)) <= 3*j*(b+3), "quotient height")
                break
            seen[tag] = mult
        else:
            raise ArithmeticError(("missing common-divisor collision", b))


def marked_counts():
    for speeds in ((1, 3, 4, 7), (1, 2, 4, 8, 16), (2, 5, 13, 37)):
        for mark in ((), (speeds[1],), (11,)):
            for size in (1, 2, 3):
                for block in combinations(speeds, size):
                    for h in (1, 2, 3):
                        anchors = block[:-1]+mark
                        box = range(-h, h+1)
                        rows = [r for r in product(box, repeat=len(anchors)+1)
                                if dot(r, anchors+block[-1:]) == 0]
                        anchor_count = sum(dot(c, anchors) == 0 for c in
                                           product(range(-2*h, 2*h+1), repeat=len(anchors)))
                        for q in range(1, h+1):
                            count = sum(r[-1] == q for r in rows)
                            check(count <= anchor_count, ("multiplicity", block, mark, q))
                        # Independent finite Fourier average on a period larger than
                        # all dot products: kernel products have nonnegative modes.
                        v = anchors+block[-1:]
                        modulus = h*sum(v)+1
                        mass = [0]*modulus
                        mass[0] = 1
                        for x in v:
                            mass = [sum((h+1-abs(j))*mass[(i-j*x) % modulus]
                                        for j in box) for i in range(modulus)]
                        check(mass[0] == sum(prod(h+1-abs(j) for j in r) for r in rows),
                              ("marked modes", v, h))
    for n in range(32):
        for h in range(17):
            value = sum((-1)**i*comb(n, i) for i in range(h+1))
            check(value == ((-1)**h*comb(n-1, h) if n else 1), "truncation")


def private_columns():
    # Maximality and private columns, checked on the full balanced box.
    for v in ((1, 2, 3, 4, 5, 6), (1, 4, 7, 13, 19), (1, 3, 4, 7, 8, 9)):
        indices = set(range(len(v)))
        rows = []
        for r in product(range(-2, 3), repeat=len(v)):
            if any(r) and sum(map(abs, r)) <= 4 and sum(r) == dot(v, r) == 0:
                rows.append((r, {i for i in indices if r[i]}))
        core = set()
        for i in sorted(indices):
            if not any(s <= core | {i} for _, s in rows):
                core.add(i)
        check(indices-core, "nontrivial outsider list")
        for i in indices-core:
            row = next(r for r, s in rows if s-core == {i})
            w = [F(-row[j], row[i]) for j in sorted(core)]
            check(sum(w) == 1 and dot(w, [v[j] for j in sorted(core)]) == v[i],
                  "affine reconstruction")


if __name__ == "__main__":
    grid_duals()
    filter_checks()
    sign_mixture()
    interpolation()
    print("PASS grid cubature, zero insertion, Fourier bands, sign tilt and extrapolation")
    collisions()
    marked_counts()
    private_columns()
    print("PASS two-record and divisor collisions, marked moments and affine pivots")
