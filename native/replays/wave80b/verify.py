"""Finite arithmetic regressions for Wave 80B, independent of optimization flags."""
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


def check(truth, *details):
    if not truth:
        raise ValueError(details)


def multiply(items):
    value = 1
    for item in items:
        value *= item
    return value


@lru_cache(None)
def divisors(x):
    return tuple(j for j in range(1, abs(x) + 1) if x % j == 0)


@lru_cache(None)
def primes(x):
    return tuple(p for p in divisors(x) if len(divisors(p)) == 2)


@lru_cache(None)
def mu(x):
    return 0 if any(x % (p*p) == 0 for p in primes(x)) else (-1)**len(primes(x))


def cross(v, n):
    x, y, z = v
    a, b, c = n
    return y*c-z*b, z*a-x*c, x*b-y*a


def dot(v, n):
    return sum(x*y for x, y in zip(v, n))


def pair_integrals():
    """Partition at every hit boundary, including radii admitting repeated labels."""
    count = lifted = 0
    for labels in ((2, 3, 4, 6, 7, 12), (3, 5, 6, 8, 9, 10, 11)):
        for w in (F(1, 8), F(2, 5), F(3, 4), F(5, 4)):
            hits = [(v, n, F(n, v)) for v in labels for n in range(-2, v+3)]
            endpoints = sorted({F(0), F(1)} | {
                end for v, n, _ in hits for end in ((n-w)/F(v), (n+w)/F(v))
                if 0 < end < 1})
            first = second = distinct = F(0)
            for lo, hi in zip(endpoints, endpoints[1:]):
                t = (lo+hi)*F(1, 2)
                group = [(v, n, z) for v, n, z in hits if abs(v*t-n) < w]
                centers = Counter(z for v, n, z in group)
                raw = len(group)
                remaining = raw - max(centers.values(), default=0)
                pairs = sum(a != b for _, _, a in group for _, _, b in group)
                check(raw*remaining <= pairs <= 2*raw*remaining, "pair sandwich")
                first += (hi-lo)*raw
                second += (hi-lo)*raw**2
                distinct += (hi-lo)*pairs
                count += 1
                for p in (2, 3, 5, 7):
                    branches = defaultdict(set)
                    for v, n, center in group:
                        if v % p == 0:
                            continue
                        j = -n*pow(v, -1, p) % p
                        z = (t+j)*F(1, p)
                        num = (n+j*v)//p
                        check((n+j*v) % p == 0 and abs(v*z-num) < w*F(1, p),
                              "inverse radius")
                        check(p*F(num, v)-j == center, "inverse center")
                        branches[j].add(center)
                        lifted += 1
                    check(sum(max(0, len(zs)-1) for zs in branches.values()) >=
                          len({z for v, n, z in group if v % p})-p, "branch loss")
            mean = 2*w*len(labels)
            diagonal = sum(2*w*F(gcd(v, u), max(v, u)) for v, u in product(labels, repeat=2))
            check(first == mean and second == diagonal+distinct, "exact raw moments")
            check(distinct <= mean**2 and 0 <= second-mean**2 <= diagonal, "variance")
    return count, lifted


def directions():
    """Keep the actual content, including when the projection prime divides m."""
    rows = pairs = repeated = 0
    for p, m, j, i in product((3, 5), (3, 5, 6, 10), range(3), range(3)):
        d, digit = p*m, j+m*i
        y = F(5, 13)
        t = (y+digit)*F(1, d)
        check(p*t-i == (y+j)*F(1, m), "lift setting")
        buckets = defaultdict(list)
        for v in range(1, 181):
            n = (v*t+F(1, 2))//1
            if abs(v*t-n)*d > 1:
                continue
            z = d*n-digit*v
            b = gcd(v, d)
            content = gcd(v, z)
            u, r = v//content, z//content
            mod = d//b
            check(abs(y*v-z) <= 1 and content % b == 0, "projected width")
            check(gcd(u, mod) == 1 and (r+digit*u) % mod == 0, "unit chart")
            for e0 in divisors(mod):
                a = digit % e0
                test = (y+a)*F(1, e0)
                num = (z+a*v)//e0
                check((z+a*v) % e0 == 0 and abs(v*test-num)*e0 <= 1, "descent")
            buckets[b].append((v, z))
            rows += 1
            repeated += int(m % p == 0 and b > 1)
        for b, bucket in buckets.items():
            for (v, z), (w, r) in combinations(bucket, 2):
                det = v*r-w*z
                if not det:
                    continue
                check(det % d == 0, "pair modulus")
                check(sum((z+l*v) % d == 0 for l in range(d)) == b, "digit fibers")
                pairs += 1
    check(repeated and pairs, "direction coverage")
    return rows, pairs, repeated


def colors():
    """Exhaust all colorings of a full list, including pairs outside the records."""
    for _, (values, _) in oracle.CANONICAL_SETS.items():
        for v in combinations(values, 3):
            bound = lcm(*(gcd(x, y) for x, y in combinations(v, 2)))
            check(bound == multiply(gcd(x, y) for x, y in combinations(v, 2))
                  // gcd(*v)**2, "median valuations", v)
    # Separate prime-power thresholds miss this product for every coloring.
    G = 2*3*5*7*11
    check(gcd(G, 2*G) == G > 11 and all(max(a for a in divisors(2*G)
          if primes(a) == (p,)) <= 11 for p in primes(G)), "cutoff failure")
    pool = [a for a in range(30, 61) if set(primes(a)) <= {2, 3, 5, 7, 11, 13}]
    buckets = defaultdict(list)
    for v in product(pool, repeat=3):
        if len(set(v)) < 3:
            continue
        bound = lcm(*(gcd(x, y) for x, y in combinations(v, 2)))
        if bound <= 12:
            buckets[bound].append(v)
    tested = incidences = outside = 0
    for bound, triples in buckets.items():
        roles = [set(v[i] for v in triples) for i in range(3)]
        excess = {x: set(primes(x//gcd(x, bound))) for x in pool}
        active = sorted(set().union(*(excess[x] for role in roles for x in role)))
        survives = Counter()
        best = 0
        for word in product(range(3), repeat=len(active)):
            color = dict(zip(active, word))
            kept = [{x for x in role if all(color[p] == i for p in excess[x])}
                    for i, role in enumerate(roles)]
            for i, j in combinations(range(3), 2):
                for x, y in product(kept[i], kept[j]):
                    check(bound % gcd(x, y) == 0, "cross pair", x, y, bound)
                    outside += 1
            batch = [v for v in triples if all(x in kept[i] for i, x in enumerate(v))]
            survives.update(batch)
            best = max(best, len(batch))
            tested += 1
        for v in triples:
            used = sum(len(excess[x]) for x in v)
            check(used == len(set().union(*(excess[x] for x in v))), "no conflict")
            check(F(survives[v], 3**len(active)) == F(1, 3**used), "color probability", v)
            incidences += survives[v]
        check(best*3**len(active) >= sum(survives.values()), "averaging")
    check(tested and incidences and outside, "color coverage")
    return len(buckets), tested, incidences, outside


def ramp(s):
    # Rational amplitudes suffice for the pointwise identity, which is algebraic.
    f = max(F(0), 1-128*oracle.dist_to_int(s))
    weight = min(F(1), max(F(0), (4*f*f-F(1, 4))*F(4, 3)))
    return f*weight


def taper():
    H, root = 256, 4
    bands = ((300, 301, 353, 413), (450, 307, 397, 461), (-300, -331, -419, -483))
    divisor_list = sorted(set().union(*(divisors(x) for band in bands for x in band)))
    check(root**4 == H, "ratio cutoff")
    for a, b, c in product(*bands):
        common = gcd(a, b, c)
        check(abs(a)//common == lcm(abs(a)//gcd(a, b), abs(a)//gcd(a, c)), "lcm")
        check(sum(mu(d) for d in divisors(common)) == int(common == 1), "mobius")
    nontrivial = primitive = active_errors = 0
    for denom in (7, 11, 150, 211, 257):
        for numer in range(denom):
            t = F(numer, denom)
            values = [{x: ramp(x*t) for x in band} for band in bands]
            support = [[x for x, val in tab.items() if val] for tab in values]
            exception = any(max(abs(x), abs(y)) >= root*gcd(x, y)
                            for i, j in combinations(range(3), 2)
                            for x, y in product(support[i], support[j]))
            direct = sum(multiply(values[i][v[i]] for i in range(3))
                         for v in product(*support) if gcd(*v) == 1)
            folded = F(0)
            for d in divisor_list:
                if not mu(d) or any(not band for band in support):
                    continue
                folded += mu(d)*multiply(sum(ramp((x//d)*(d*t % 1)) for x in band
                                             if x % d == 0) for band in support)
            check(direct == folded, "taper expansion", t)
            primitive += int(direct > 0)
            if not exception:
                check(folded == 0, "off common event", t)
                nontrivial += int(all(support))
            else:
                active_errors += 1
    check(nontrivial and primitive and active_errors, "both taper regimes")
    return nontrivial, primitive, active_errors



def cut_and_pullback():
    cuts = averages = 0
    for q, P in product(range(1, 61), (2, 3, 7, 11, 23)):
        coeff = {l: sum(mu(l//a) for a in divisors(l) if P*a <= q)
                 for l in divisors(q)}
        for v in range(1, 121):
            check(sum(coeff[l] for l in divisors(gcd(q, v))) ==
                  int(P*gcd(q, v) <= q), "label cut", q, v, P)
            cuts += 1
    # E is one common union of full mesh cells. Pull back along every
    # d in a band using all d branches. No boundary is rounded.
    for scale in (37, 64, 81):
        for D in (1, 2, 4, 8, 16):
            event = {0, 1, scale//3, scale-2}
            weights = [(i*i+7*i) % 19 for i in range(scale)]
            direct = F(0)
            counts = [F(0)]*scale
            for d in range(D, 2*D):
                direct += F(sum(weights[(i*d+j) % scale]
                                for i in event for j in range(d)), scale*d*D)
                for cell in range(scale):
                    counts[cell] += F(sum((cell+j*scale)//d in event
                                          for j in range(d)), D*d)
            check(sum(counts) == len(event), "transfer mass")
            check(dot(counts, weights) == direct*scale, "common pullback")
            averages += 1
    return cuts, averages


def records():
    distinct = total = 0
    # Enumerate numerator classes mod v at fixed v x n. On [0,1) the
    # first coordinate admits at most gcd(v) choices for the same normal.
    for v in ((6, 9, 12), (7, 8, 11), (8, 12, 16), (9, 11, 13)):
        counts = Counter()
        for n in product(*(range(x) for x in v)):
            raw = cross(v, n)
            if 0 in raw:
                continue
            check(dot(raw, v) == dot(raw, n) == 0, "normal")
            content = gcd(*raw)
            normal = tuple(x//content for x in raw)
            check(gcd(*normal) == 1 and dot(v, normal) == 0, "primitive record")
            counts[raw] += 1
            total += 1
        check(max(counts.values()) == gcd(*v), "record fibers", v)
        distinct += len(counts)
    return total, distinct


def exponent_tests():
    third, cap, gap = F(1, 3), F(3, 5), F(1, 15)
    cases = endpoints = 0
    for h0, w0, a0 in product(range(19), repeat=3):
        if not 1 <= a0 <= w0 or h0-a0 > 10:
            continue
        h, w, a = F(h0, 30), F(w0, 30), F(a0, 30)
        eps = F(1, 30)
        m, t = w-a, 1-w+a
        sigma = m-1-2*a
        check(t >= 1-cap+eps and sigma == 2*(1-w)-3*t, "tail scale")
        for i in (5, 17, 101):
            gamma = eps*F(1, i)
            q = t-gamma
            inv = w+q
            height = 1+h-inv
            mass = sigma+q
            check(q >= 1-cap+eps-gamma and inv == 1+a-gamma, "inverse width")
            check(mass == -gamma-2*a == 2*(1-inv)-3*gamma, "lifted tail scale")
            check(mass+1+h+inv == 2+height-3*gamma, "packing")
            check(height <= third+gamma and height-h <= -3*eps*F(1, 4), "fixed gap")
            if h-a == third:
                check(height > third and 3*height > 1, "pre-limit overshoot")
                endpoints += 1
            cases += 1
    for hp, scale in product(range(19), range(11)):
        h, p = F(hp, 30), F(scale, 30)
        K, Y, X = h+2*p, 1+h, 1+h+p
        check(K-X == p-1 and K-Y <= -F(1, 4) and K <= 2, "Q-cut budget")
        check(3*p <= 1 and h+p <= 1-gap and h+p+F(3, 100) < 1, "arc gap")
        check(h+p < 1-F(1, 40), "rough directions gap")
        for div in range(scale+1):
            d = F(div, 30)
            check(3*(p-d) <= 1 and d+p-1 < 0, "divisor scales")
        for j in range(1, 9):
            cprime = F(1, j)
            b = cprime*F(1, 5)
            check(2*b-cprime*F(1, 2) < 0, "exceptional set power saving")
    check(endpoints > 0, "cubic boundary")
    return cases, endpoints


def enlarged_boxes():
    tests = enlarged = collisions = 0
    for I, J, R in product(range(1, 10), range(1, 6), range(1, 6)):
        if I < J:
            continue
        c, d = 2*R*J+1, 2*R*I+1
        if gcd(c, d) != 1:
            continue
        r = pow(d, -1, c)
        s = (d*r-1)//c
        check(d*r-c*s == 1, "independent forms")
        for q in (1, 2, 3):
            time = F(r, q*c)
            check(R*(I*abs(r-q*c*time)+J*abs(s-q*d*time)) < F(1, 2), "rounding")
            seen = set()
            axis = set()
            for x, y in product(range(-R*I, R*I+1), range(-R*J, R*J+1)):
                label, digit = c*x+d*y, r*x+s*y
                check(abs(q*time*label-digit) < F(1, 2), "unique digit")
                check(label not in seen, "injectivity")
                seen.add(label)
                if not y and label > 0 and digit % q == 0:
                    axis.add(F(digit//q, label))
            check(len(axis) <= 1, "axis")
            enlarged += len(seen)
            tests += 1
        # Expanding by one more unit in the factor permits the kernel vector.
        x, y = R*I, -R*J
        check(c*x+d*y == c*(x-d)+d*(y+c) and abs(x-d) <= (R+1)*I
              and abs(y+c) <= (R+1)*J, "next expansion")
        collisions += 1
    return tests, enlarged, collisions


def residue(x, p):
    check(x.denominator % p, "unit denominator", x, p)
    return x.numerator * pow(x.denominator, -1, p) % p


def edge(x, p, label, modulus):
    I, y = divmod(p*x, modulus)
    Ip, yp = divmod(label*x, modulus)
    J, v = divmod(label*y, modulus)
    j, vp = divmod(p*yp, modulus)
    check(v == vp and label*I+J == p*Ip+j, "edge identity")
    return I, y, Ip, yp, J, j, v


def words():
    """The missing first r edge, forward digits and reverse carry decoding."""
    N0 = 1009
    big = (11, 13, 17, 19, 23, 29, 31, 37, 41)
    counts = Counter()
    misses = 0
    for n, shift, seed, factor in product((5, 6, 8), range(9), range(1, 150, 11), (1, 2, 3)):
        k, b = (n+1)//2, n % 2
        word = big[shift:]+big[:shift]
        prime, p = word[0], word[0]*factor
        rs, qs = list(word[1:k+1]), list(word[k+1:2*k+1])
        if b:
            rs[0] = 1
        r = [x if x == 1 else factor*x for x in rs]
        q = [x*(1+seed % 4) for x in qs]
        yp = seed
        j, v = divmod(p*yp, N0)
        digits, nodes, jr, jq, carries = [-j], [v], [], [], []
        for i in range(k):
            x = yp*pow(r[i], -1, N0) % N0
            I, y, Ip, yl, left, jl, vl = edge(x, p, r[i], N0)
            check(yl == yp and -jl == digits[-1] and vl == nodes[-1], "link")
            if b and not i:
                check((I, y, Ip, left) == (-digits[0], nodes[0], 0, 0), "odd start")
            I2, y2, Iq, yp, right, j, v = edge(x, p, q[i], N0)
            check(I2 == I and y2 == y, "shared original bin")
            carry = q[i]*left-r[i]*right
            check((-r[i]*j-q[i]*digits[-1]-carry) % prime == 0, "digit propagation")
            check(r[i]*v == q[i]*vl+N0*carry, "real propagation")
            z = F(v, N0)+F(prime*qs[i], 7)
            f, fp = (z+right)*F(1, q[i]), (z+j)*F(1, p)
            check((f+I)*F(1, p) == (fp+Iq)*F(1, q[i]), "same assignment")
            check((residue(f, prime)+I) % prime == (residue(fp, qs[i])+Iq) % qs[i] == 0,
                  "two prescriptions")
            digits.append(-j)
            nodes.append(v)
            jr.append(left)
            jq.append(right)
            carries.append(carry)
        A, B = multiply(q), multiply(r)
        C = sum(multiply(r[:i])*multiply(q[i+1:])*c for i, c in enumerate(carries))
        content = gcd(A, B, C)
        check(A*nodes[0]-B*nodes[-1]+N0*C == 0, "point")
        check(content % prime and (A*digits[0]-B*digits[-1]+C) % (content*prime) == 0,
              "primitive congruence")
        tail = C
        for i, c in enumerate(carries):
            if r[i] != 1:
                check((tail-multiply(q[i:])*jr[i]) % rs[i] == 0, "reverse branch")
            tail, rem = divmod(tail-c*multiply(q[i+1:]), r[i])
            check(not rem, "integral tail")
        check(not tail, "decoding")
        for h in [1, *rs, *qs]:
            values = [F(nodes[0], N0)+F(prime, h)]
            for i in range(k):
                values.append((values[-1]+jr[i])*F(q[i], r[i])-jq[i])
            check(A*values[0]-B*values[-1]+C == 0, "line equation")
            check(all(residue(z, prime) == c % prime for z, c in zip(values, digits)), "digits")
            for i in range(k):
                if (values[i+1]+jq[i]).numerator % qs[i]:
                    check(values[0].denominator % qs[i] == 0, "left charge")
                    misses += 1
                if r[i] != 1 and (values[i]+jr[i]).numerator % rs[i]:
                    check(values[-1].denominator % rs[i] == 0, "right charge")
                    misses += 1
        counts[n] += 1
    check(misses and len(counts) == 3, "path coverage")
    return dict(counts), misses


def margins():
    samples = active = 0
    for n in (5, 6, 8, 10, 12, 16):
        k, b = (n+1)//2, n % 2
        loss = max(k+1-b, 2*k-2)
        cap = F(n, 3*n-1)
        hn = F(n*(n-2)-loss, 3*n-1)
        if n == 5:
            check((k, b, loss, cap, hn) == (3, 1, 4, F(5, 14), F(11, 14)), "five-edge caps")
        else:
            check(F(2*k+2, 6*k+5) <= cap and F(4*k-7, 6) <= hn, "even caps")
        check(n-2-(3-F(1, n))*hn-loss*F(1, n) == 0 and loss > hn, "height identity")
        for beta in (F(1, 10*n), F(9, 10*n), F(999999, 1000000*n)):
            a = (3-beta)*hn
            check(F(6, 5)+1-(3-beta) < 0, "first factor length")
            for num in range(13):
                T = beta*F(num, 12)
                R = 2+a-2*T
                zeta = max(F(0), beta-2*T)
                for sigma in (F(0), zeta, T, T*F(1, 2)):
                    rho = max(zeta, sigma)
                    delta = rho if sigma > zeta else F(0)
                    w = min(T, rho)
                    g = 1+b*T+(2-b)*rho
                    for theta in {delta, rho, (rho+delta)*F(1, 2)}:
                        E = R+1-theta-b*(1-T)+k*(2+theta-T)
                        E0 = R-rho-delta-b*(1-delta)+k*(2+rho-delta)
                        check(E-E0 == 1-(k-b)*T-(k-1)*(rho-theta)+(k+1-b)*delta,
                              "projected path count")
                        for eta in {E-E0, 1+w}:
                            if eta < E-E0 or eta > 1+w:
                                continue
                            m = E-2*R+(2-b)*(rho+delta)-eta
                            u = eta-w
                            check(m+eta == n-1-a-(k-b-2)*T+(k-1)*theta+(2-b)*(rho+delta),
                                  "endpoint bound")
                            check(2*u-g >= 1-n*beta > 0, "prime margin")
                            check(m-2*(g-u) >= n-2-a-loss*beta > 0, "degree margin")
                            d = (g-u+min(u, m*F(1, 2)))*F(1, 2)
                            rich = (max(m*F(1, 2), g-u)+m-d)*F(1, 2)
                            check(g-u < d < u and 2*d < m and 2*rich > m and d+rich < m,
                                  "determinant thresholds")
                            check(2*eta > g+w, "restoration")
                            for z in (rho, T if b else rho):
                                check(1+z-eta < 1-T and 2*(1+z-eta) < 1+z, "lists")
                            ambiguous = -rho+2*(1+rho-eta)+1+(1-b)*rho+b*T
                            check(ambiguous == 2+g-2*eta < 2, "ambiguity")
                            active += 1
                        prescribed = 1+R+2-delta+(2-b)*(1-T)+(k-2)*(2+theta-T)
                        check(E-prescribed == delta+theta, "degree recovery")
                        if theta == 0:
                            check(R+2+1+(2-b)*(1-T)+(k-2)*(2-T) == E, "fixed edge")
                        samples += 1
    check(active >= 50, "admissible margins")
    return samples, active


def determinant(rows):
    """Fraction-free elimination with exact division."""
    a = [list(row) for row in rows]
    sign = last = 1
    for j in range(len(a)-1):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[j][j]
        for i in range(j+1, len(a)):
            for h in range(j+1, len(a)):
                a[i][h], rem = divmod(pivot*a[i][h]-a[i][j]*a[j][h], last)
                check(rem == 0, "determinant division")
        last = pivot
    return sign*a[-1][-1]


def valuations():
    line_cases = curve_cases = 0
    for degree in range(2, 8):
        monomials = [(i, j) for j in range(degree+1) for i in range(degree+1-j)]
        for p in (3, 5, 7):
            points = [(i, p*j+j % 2) for i, j in monomials]
            value = determinant([[x**i*y**j for i, j in monomials] for x, y in points])
            exps = sorted(j for _, j in monomials)
            groups = Counter(y % p for _, y in points)
            bound = sum(sum(exps[:size]) for size in groups.values())
            check(value != 0 and value % p**bound == 0 and bound > 0, "disjoint line minors")
            line_cases += 1
    # Smooth conic Y=X^2. Its tangent second derivative is 2 and each
    # residue class contributes choose(size,2), even with unit denominators.
    for length in range(4, 13):
        for denom in (1, 2, 11):
            xs = [F(15*i+i % 2, denom) for i in range(length)]
            deg = length
            rows = []
            for x in xs:
                y = x*x
                row = [(x**(i % 2)*y**(i//2))*denom**deg for i in range(length)]
                check(all(z.denominator == 1 for z in row), "clearing")
                rows.append([z.numerator for z in row])
            value = determinant(rows)
            check(value == denom**(deg*length)*multiply(y-x for x, y in combinations(xs, 2)),
                  "conic minor")
            for p in (3, 5):
                groups = Counter((residue(x, p), residue(x*x, p)) for x in xs)
                order = sum(t*(t-1)//2 for t in groups.values())
                check(value and value % p**order == 0 and order, "smooth class minor")
                for a, b in product(range(p), repeat=2):
                    check(sum((x*x-a*x-b) % p == 0 for x in range(p)) <= 2, "line section")
                curve_cases += 1
    return line_cases, curve_cases


def fixed_denominator():
    tests = 0
    for e0, common, seed in product((7, 11, 13), (1, 2, 3), range(1, 20)):
        start = n = seed % (e0-1)+1
        initial = u = F(10*seed, 7)
        A = B = 1
        for j in range(1, 6):
            a = 16+seed % 3
            b = 16+(j+seed) % 3
            n = a*n*pow(b, -1, e0) % e0
            v = F(a*common, 16*common)*u+(-1)**j
            u = F(16*common, b*common)*(v+1)
            A *= a
            B *= b
            check((A*start-B*n) % e0 == 0, "endpoint congruence")
            check(abs(A*initial-B*u) <= 2*j*18**j, "real endpoint")
            tests += 1
    return tests


if __name__ == "__main__":
    for routine in (pair_integrals, directions, colors, cut_and_pullback, records, taper, exponent_tests,
                    enlarged_boxes, words, margins, valuations, fixed_denominator):
        print(routine.__name__, routine())
    print("Wave 80B exact finite regressions passed.")
