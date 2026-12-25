"""Exact finite regressions for the Wave 81B proof. The limits need the proof."""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    here = Path(__file__).parent
    sys.path[:0] = [str(here), str(here / ".." / "..")]
    import oracle

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

gcd, lcm = oracle.gcd, oracle.lcm


def check(value, *description):
    if not value:
        raise ValueError(description)


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@lru_cache(None)
def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n) if d < n)


def energy(labels):
    counts = Counter(x + y for x in labels for y in labels)
    return sum(n*n for n in counts.values())


def intervals(labels, scale):
    """Track the surviving labels after largest-center deletion on every cell."""
    changes = defaultdict(list)
    w = F(1, scale)
    for v in labels:
        for n in range(v + 1):
            center = F(n, v)
            left = max(F(0), center - w*F(1, v))
            right = min(F(1), center + w*F(1, v))
            changes[left].append((center, v, 1))
            changes[right].append((center, v, -1))
    active = defaultdict(set)
    exposure = Counter()
    first = winners = cross = hit_measure = mass = event = F(0)
    cut = max(1, len(labels)//5)
    prev = F(0)
    for t, updates in sorted(changes.items()):
        length = t - prev
        prev = t
        if active:
            hit_measure += length
            victim = min(active, key=lambda z: (-len(active[z]), z))
            raw = sum(map(len, active.values()))
            remaining = raw - len(active[victim])
            pairs = raw*raw - sum(len(group)**2 for group in active.values())
            check(raw*remaining <= pairs <= 2*raw*remaining, "different centers")
            first += length*raw
            winners += length*len(active)
            cross += length*pairs
            if remaining >= cut:
                event += length
                mass += length*remaining
                for center, group in active.items():
                    if center != victim:
                        for v in group:
                            exposure[v] += length
        for center, v, sign in updates:
            if sign == 1:
                active[center].add(v)
            else:
                active[center].remove(v)
                if not active[center]:
                    del active[center]
    check(not active and prev == 1, "interval partition")
    check(1-hit_measure == oracle.exact_p_N(labels, scale), "oracle miss")
    check(first == 2*w*len(labels), "raw intensity")
    check(winners == 2*w*oracle.exact_k_eff(labels), "least winner intensity")
    check(cross <= first**2, "pair integral")
    check(sum(exposure.values()) == mass >= cut*event, "exposure mass")
    return len(changes)-1, len(exposure)


def calibrate():
    # G = V is tight. Its limiting x = y = 1 violates the P > 0 conclusion.
    for N in (4, 8, 16, 32):
        grid = list(range(1, N))
        check(oracle.exact_p_N(grid, N) == 0, "consecutive grid P=0", N)
        check(4 * F(len(grid), N) - 1 > 1, "positive-miss hypothesis needed", N)
    check(oracle.verify_g2_barrier_exact(), "pair model")
    check(oracle.verify_f_kill_mass(), "mass model")
    check(oracle.verify_239_240_exact(), "old obstruction")
    cases = list(oracle.CANONICAL_SETS.values()) + [([1, 3, 4, 7], 4)]
    box = [i + 12*j for i, j in product(range(1, 4), repeat=2)]
    check(oracle.exact_k_eff(box)*F(2, 10) == F(43458473, 28787850) > F(188, 125),
          "supercritical square")
    check(oracle.exact_p_N(box, 10) == F(71047619, 431817750), "square miss")
    cells = marked = 0
    for labels, n in cases + [(box, 10)]:
        for scale in sorted({n, len(labels)+1}):
            c, x = intervals(labels, scale)
            cells += c
            marked += x
    check(marked > 0, "nonempty exposure tests")
    return cells, marked


def rescaling():
    """Step 12, including wraps of the second coordinate on a short side."""
    tests = wraps = 0
    for j, i, a, b in product((-3, -2, -1, 1, 2, 3), range(-8, 9),
                               range(3), range(11)):
        beta = F(a, 3)
        y1 = beta + F(i, 1000)
        y2 = F(b, 11)
        possible = set()
        for n in range(-12, 13):
            lift = (n-i*beta)*F(1, j)
            if abs(i*y1+j*y2-n) < F(1, 4):
                possible.add(lift)
                check(i*beta+j*lift == n, "rational center")
                wraps += int(lift < 0 or lift >= 1)
        check(len(possible) <= 1, "unique lifted rational")
        tests += 1
    check(wraps > 0, "nontrivial wraps")
    # Step 18, the two nearest integers are independent of the steps.
    for length, height, w in ((3, 2, 8), (7, 3, 11), (9, 1, 10)):
        v = 4*length*w + 1
        centers = Counter()
        for i, j in product(range(-length, length+1), range(1, height+1)):
            x = i+v*j
            check(abs(F(x, v)-j) < F(1, w), "independent return")
            centers[F(j, x)] += 1
        check(max(centers.values()) <= height, "off-axis multiplicity")
        for r, length_grid in product(range(1, 40), (5, 17, 80)):
            n = sum((i+v*j) % r == 0 and i+v*j <= r*length_grid
                    for i, j in product(range(-length, length+1), range(1, height+1)))
            check(n <= 2*height + 8*F(length_grid, w), "grid obstruction")
    return tests, wraps


def forced_divisors():
    """Positive convolution majorants and multiplicities before projection."""
    cases = 0
    for labels in ({1, 2, 5, 8}, {12, 15, 19}, {5, 9, 10, 17, 18}):
        sums = Counter({0: 1})
        for k in range(1, 5):
            sums = Counter(x+y for x in sums.elements() for y in labels)
            large = {x+y for x in sums for y in labels}
            weights = Counter(u-x for u in large for x in sums.elements())
            check(all(weights[z] == len(labels)**k for z in labels), "majorant on U")
            check(sum(weights.values()) == len(large)*len(labels)**k, "zero coefficient")
            # Clearing the convolution denominator gives an exact Fourier identity
            # in the integer group ring modulo q.
            for q in (7, 9, 12):
                folded = Counter()
                for v, w in weights.items():
                    folded[v % q] += w
                freq = Counter(v % q for v in large)
                for _ in range(k):
                    freq = Counter((v-x) % q for v in freq.elements() for x in labels)
                check(freq == folded, "modular convolution")
                cases += 1
    for R in range(2, 13):
        W = 80*R
        calls = Counter(r*j for r in range(R, 2*R) for j in range(1, W//(8*r)))
        check(len(calls) > 0 and max(calls) <= W, "multiplier range")
        for d, multiplicity in calls.items():
            check(multiplicity <= len(divisors(d)), "divisor cost")
            check(any(R <= a < 2*R for a in divisors(d)), "forced prefix")
    return cases


def lifting():
    """Steps 28–30 and 42, with nonunit content and distinct lifted centers."""
    tests = nonunit = 0
    for d in range(2, 27):
        for digit in range(d):
            y = F(3, 13)
            t = (y+digit)*F(1, d)
            groups = defaultdict(dict)
            for v in range(1, 70):
                n = (v*t + F(1, 2))//1
                if abs(v*t-n)*d > 2:
                    continue
                z = d*n - digit*v
                f = gcd(v, d)
                content = gcd(v, z)
                u, a = v//content, z//content
                mod = d//f
                check(content % f == 0 and abs(y*v-z) <= 2, "projected width")
                check(gcd(u, mod) == 1 and (a+digit*u) % mod == 0, "unit chart")
                groups[mod][F(n, v)] = (u, a)
                for e in divisors(mod):
                    j = digit % e
                    check((z+j*v) % e == 0, "descent divisibility")
                    check(abs(v*(y+j)*F(1, e) - (z+j*v)//e) <= F(2, e), "return")
                tests += 1
                nonunit += int(f > 1 and content > f)
            for mod, group in groups.items():
                for (u, a), (v, b) in combinations(group.values(), 2):
                    det = u*b-v*a
                    check(det != 0 and det % mod == 0, "different lifted centers")
    check(nonunit > 0, "nontrivial content")
    return tests, nonunit


@lru_cache(None)
def direction(q, x, y):
    return min((a*x % q, a*y % q) for a in range(q) if gcd(a, q) == 1)


def conductors():
    """Check Step 39 on all directions and the shared divisor in Step 41."""
    count = identities = 0
    for q in range(1, 25):
        classes = {direction(q, a, b) for a, b in product(range(q), repeat=2)
                   if gcd(a, b, q) == 1}
        images = {m: [direction(m, *x) for x in classes] for m in divisors(q)}
        for m, ys in images.items():
            size = m
            for p in divisors(m):
                if len(divisors(p)) == 2:
                    size = size//p*(p+1)
            check(len(set(ys)) == size, "projective count")
            check(len(set(Counter(ys).values())) == 1, "uniform fibers")
        def project(vector, level):
            result = [F(0)]*len(classes)
            for m in divisors(level):
                group = Counter()
                for y, value in zip(images[m], vector):
                    group[y] += value
                weight = F(mobius(level//m)*len(group), len(classes))
                result = [v + weight*group[y] for v, y in zip(result, images[m])]
            return result
        vector = [F((x+1)*(y+2), 1+x+y) for x, y in classes]
        components = {d: project(vector, d) for d in divisors(q)}
        check(list(map(sum, zip(*components.values()))) == vector, "conductor sum")
        for d, section in components.items():
            for e in divisors(q):
                want = section if d == e else [0]*len(section)
                check(project(section, e) == want, "orthogonal conductor", d, e, q)
                count += 1
    for x, y in product(range(1, 33), repeat=2):
        q, s = lcm(x, y), gcd(x, y)
        for m in divisors(q):
            a, b = gcd(x, m), gcd(y, m)
            check(lcm(a, b) == m, "lcm of restrictions")
            check(F(m, q) == F(a, x)*F(lcm(s, b), y), "shared prefix")
            check(F(m, q) <= s*F(a, x)*F(b, y), "interior weight")
            identities += 1
    return count, identities


def stationary_patterns():
    """Recurrence and the mesh translation, with nonconstant decreasing weights."""
    patterns = 0
    for n in range(1, 9):
        increments = [F(2*(n-i), n*(n+1)) for i in range(n)]
        b = [sum(increments[:j], F(0)) for j in range(n+1)]
        for word in product((0, 1), repeat=n):
            places = [j for j, bit in enumerate(word) if bit]
            if not places:
                continue
            for i in range(1, n+1):
                lag = sum(min(j for j in range(n) if word[(s+i+j) % n])
                          for s in places)
                check(lag <= i*word.count(0), "stationary return inequality", word, i)
            selected = sum(increments[i] for i in places)
            turns = [b[i-places[0]] for i in places] + [F(1)]
            gaps = [v-u for u, v in zip(turns, turns[1:])]
            check(sum(gaps) == 1, "end gap")
            check(all(g >= increments[i] for g, i in zip(gaps, places[1:])),
                  "concave translation")
            old = [g-increments[i] for g, i in zip(gaps, places[1:])] + [gaps[-1]]
            check(sum(old) <= 1-selected+increments[0], "unselected mass")
            square = sum(g*g for g in gaps)
            check(square <= sum(g*g for g in old)+2*increments[0], "restoration cost")
            check(2*sum(g*(1-v) for g, v in zip(gaps, turns[1:])) == 1-square,
                  "sweep identity")
            patterns += 1
    return patterns


def sweep_certificates():
    """Test all interval subcollections on four prescribed observations."""
    windows = [set(range(start, end+1)) for start in range(4) for end in range(start, 4)]
    count = 0
    for mask in range(1, 1 << len(windows)):
        chosen = [w for i, w in enumerate(windows) if (mask >> i) & 1]
        if len(set().union(*chosen)) != 4:
            continue
        spanning = sum(0 in w and 3 in w for w in chosen)
        pairs = 0
        for i in range(1, 4):
            left = [w for w in chosen if 0 in w and i-1 in w and i not in w]
            right = [w for w in chosen if 0 not in w and i in w]
            pairs += len(left)*len(right)
        check(int(spanning > 0)+pairs >= 1, "departure versus arrival")
        count += 1
    return count


def offsets(n):
    values = [2*n*n*i + i*i for i in range(1, n+1)]
    check(len({x+y for x in values for y in values}) == n*(n+1)//2, "Sidon offsets")
    check(energy(values) == 2*n*n-n, "offset energy")
    return values


def dilution():
    counts = []
    for ell in range(2, 5):
        m = 2**ell
        B = 1 << (8*ell**3).bit_length()
        N, I, J = m*m*ell+1, 30*m, 2*m*B
        d = I*next(t for t in range(1, N+1) if t**4 >= N)
        inner = offsets(ell)
        check(2*max(inner) < B, "no digit carries")
        pairs = [(30*a+1, B*b+c) for a, b, c in
                 product(range(m), range(m, 2*m), inner)]
        labels = [i+d*j for i, j in pairs]
        check(len(set(labels)) == N-1, "distinct speeds")
        check(2*min(labels) >= d*J and max(labels) <= d*J, "band")
        check(energy(labels) == ((2*m**3+m)//3)**2*(2*ell**2-ell), "dilution energy")
        for i, j in pairs:
            check(gcd(i, 30) == 1, "pre-sieving")
            if gcd(i, j) > 1:
                check(gcd(i, j) >= 7, "excluded small primes")
        if ell <= 3:
            check(250*oracle.exact_k_eff(labels) > 188*N, "dilution mass")
        counts.append(len(labels))
    return counts


def rectangles():
    tests = 0
    for I, J in product(range(1, 16), repeat=2):
        ray = sum(F(oracle.euler_phi(gcd(i, j)), gcd(i, j))
                  for i in range(1, I+1) for j in range(1, J+1))
        check(ray == sum(F(mobius(r)*(I//r)*(J//r), r) for r in range(1, min(I, J)+1)),
              "ray inversion")
        tests += 1
    check(sum(F(1, x**3) for x in range(1, 5)) > F(7, 6), "zeta lower bound")
    for x in (F(1, 3), F(1, 2)):
        check(4*x-1 > (2*x*F(6, 7))**2, "rectangle obstruction")
    for m in (2, 3, 4):
        v, n = m**12, 3*m*m
        G = [i+v*j for i, j in product(range(1, m+1), repeat=2)]
        X = [v*(m//2)+c for c in offsets(n)]
        N = 4*m*m+1
        check(len(set(G+X)) == N-1, "hybrid size")
        check(energy(X) == 2*n*n-n, "hybrid residual")
        for x, g in product(X, G):
            j, i = divmod(g, v)
            det = j*(x-v*(m//2))-i*(m//2)
            check(det > 0 and det % gcd(x, g) == 0, "cross gcd")
        check(250*oracle.exact_k_eff(G+X) > 188*N, "hybrid mass")
        check(any(oracle.exact_K_at_M(G+X, N, q) for q in range(N, 2*N)),
              "strict hybrid miss")
    return tests


def missing_cone():
    """Large divisors and amplification along a signed primitive direction."""
    tests = 0
    for r in (2, 3, 4):
        I, enlarge = 6, 16
        base = 8*I*enlarge+1
        steps = [base**j for j in range(r)]
        def speed(indices):
            return sum(u*i for u, i in zip(steps, indices))
        aux = [-1]*(r-1)+[2]
        A = speed(aux)
        N = I**r+1
        t = F(1, A)
        near = 0
        for indices in product(range(1, I+1), repeat=r):
            v = speed(indices)
            check(v < 4*A and 4*gcd(A, v) < A, "no common large denominator")
            n = (v*t+F(1, 2))//1
            if abs(v*t-n) > F(2, N):
                continue
            chain = set()
            for j in range(4):
                z = [i+j*a for i, a in zip(indices, aux)]
                b = speed(z)
                check(max(map(abs, z)) <= 2*I and b == v+j*A, "symmetric box")
                check(abs(b*t-(n+j)) <= F(3, N), "amplified return")
                check(b-(n+j)*A == v-n*A != 0, "unequal centers")
                chain.add(abs(b))
            check(len(chain) == 4, "distinct amplified speeds")
            near += 1
        check(near > 0, "nonempty amplification", r)
        tests += near
    return tests


def shifted_pairs():
    """Step 67, including the peak error at shifts aligned with the center grid."""
    tests = excess = 0
    for z, b, delta, k in product(range(1, 13), range(1, 13),
                                   (F(1, 3), F(1, 5)), range(-5, 6)):
        N = 17
        d = gcd(z, b)
        spacing = F(d, z*b)
        shift = F(k, 9)
        left = delta*F(1, N*z)
        right = F(1, N*b)
        radius = (left+right)//spacing + 2
        near = shift//spacing
        mass = F(0)
        for j in range(near-radius, near+radius+1):
            x = j*spacing-shift
            mass += d*max(F(0), min(left, x+right)-max(-left, x-right))
        mean_product = 4*delta*F(1, N*N)
        check(mass <= mean_product + 2*d*min(left, right), "trapezoid excess")
        check(mass <= mean_product + F(2*d, N*max(z, b)), "shifted collision cost")
        excess += int(mass > mean_product)
        tests += 1
    check(0 < excess < tests, "nonconstant shifts")
    return tests, excess


def auxiliary_gcd():
    """Large rational matches and expansion of a two-dimensional divisibility class."""
    tests = expansions = 0
    for base in (101, 127):
        # L=9 proper, and reduced ratios at most three cross multiply inside it.
        points = [(i, j) for i, j in product(range(-5, 0), range(1, 6)) if gcd(i, j) == 1]
        speeds = [i+base*j for i, j in points]
        for b in range(1, 901):
            check(sum(max(b, z) <= 3*gcd(b, z) for z in speeds) <= 1,
                  "one short rational match", base, b)
            tests += 1
        for d in range(1, 25):
            values = {0} | {x for x in speeds if x % d == 0}
            if len(values) < 3:
                continue
            sums = {0}
            for _ in range(9):
                sums = {x+y for x in values for y in sums}
            check(3*len(sums) >= len(values)*28, "interior triangles")
            check(len(sums) <= 1+9*max(values)//d, "multiple occupancy")
            expansions += 1
    check(expansions > 0, "nonempty multidimensional groups")
    return tests, expansions


if __name__ == "__main__":
    for test in (calibrate, rescaling, forced_divisors, lifting, conductors, stationary_patterns,
                 sweep_certificates, dilution, rectangles, missing_cone,
                 shifted_pairs, auxiliary_gcd):
        print(test.__name__, test())
    print("Wave 81B exact finite checks passed")
