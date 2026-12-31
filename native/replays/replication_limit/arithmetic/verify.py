"""Phase 3 arithmetic review. Run standalone with python3 -OB -S."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, gcd, isqrt, prod
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    for base in (parent, parent / "base"):
        if (base / "native" / "oracle.py").is_file():
            sys.path.insert(0, str(base / "native"))
            break
    else:
        continue
    break
import oracle

cache = lru_cache(None)


def demand(ok, *why):
    if not ok:
        raise ArithmeticError(*why)


def control_oracle():
    for vs, n in oracle.CANONICAL_SETS.values():
        demand(oracle.exact_p_N(vs, n) == oracle.exact_p_N([2*v for v in vs], n), vs)
    a = [1, 3, 4, 7]
    demand(oracle.exact_L(a)[0] == F(1, 5) and oracle.exact_p_N(a, 5) == 0, a)
    demand(oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact()
           and oracle.verify_239_240_exact(), "barrier")
    print("Oracle dilation tests", len(oracle.CANONICAL_SETS), "and four barrier/equality checks")


def surviving(lo, hi, blocks):
    length = F(0)
    for l, h in sorted(blocks):
        if l >= hi:
            break
        length += max(0, l - lo)
        lo = max(lo, h)
    return length + max(0, hi - lo)


def race(N, colors, Q=1, huge=False, mark=None):
    # Direct finite test at h, without using j*Delta = t*(d-i) for the exact part.
    # Compute the word separately, checking incident rows if there is no wrap.
    inserted = {t*(N-i) for i, t in colors.items()}
    demand(min(inserted) >= N and len(inserted) == len(colors)
           and 2*max(colors) < N and max(colors.values()) < N-1, N, colors)
    total = F(0)
    word = F(0)
    seen = False
    for d, td in colors.items():
        q = N-d
        charts = [(f, False) for f in range(d, min(d*td, N))]
        charts += [(N-k, True) for k in colors if k < d]
        for f, pair in charts:
            if gcd(f, q) != 1:
                continue
            h = (-pow(f, -1, q)) % q
            delta = f-q if pair else f
            low, top = (F(d, f), F(1)) if pair else (F(0), F(d, f))
            exact, model = [], []
            for i, t in colors.items():
                speed = t*(N-i)
                residues = list(range((-h*speed) % q, (speed+q)//N+1, q))
                for j in residues:
                    exact.append((F(N*j-q, speed), F(N*j+q, speed)))
                j, rem = divmod(t*(d-i), delta)
                if not rem and 0 <= j <= t:
                    model.append((F(j-1, t), F(j+1, t)))
                    if huge:
                        demand(j in residues, "missing contact", N, i, d, f)
                    if (i, d, delta) == mark:
                        seen = True
                        demand(j in residues and 0 < j < t, "marked row", mark)
            total += F(2*N, q)*surviving(low, top, exact)
            word += 2*surviving(0 if pair else low, top, model)
    if huge:
        demand(seen and abs(word-total)*10**65 < 1, mark, word-total)
    else:
        original = {N-i for i in range(1, N) if i not in colors}
        true = oracle.exact_p_N([Q*v for v in original | inserted], N)*N*N
        demand(true == total, "finite price", N, colors, true, total)
    return total, word


def control_races():
    tests = []
    for N, depths, labels in ((21, (1, 2, 3), (2, 3, 5)), (32, (1, 4, 6), (2, 3)),
                              (51, (2, 4, 5, 8), (2, 4)), (97, (1, 7, 11), (2, 7))):
        for ts in product(labels, repeat=len(depths)):
            tests.append(race(N, dict(zip(depths, ts)), 2 if N == 21 else 1))
    a, b = (race(182, {2: t, 16: 2}) for t in (2, 3))
    savings = tuple(x-y for x, y in zip(a, b))
    demand(savings == (F(143, 249), F(11, 21)), savings)
    print("Exact ordinary races", len(tests)+2, "including N=182 finite and word savings",
          *savings, "other disagreements with word", sum(x != y for x, y in tests))
    # Force nonempty charts, both types, including composites and early cofactor stops.
    contacts = [(3, 2, 3, 1), (1, 3, 5, 3), (2, 11, 17, 13), (1, 8, 15, 7),
                (9, 140, 401, 1), (7, 3, 4, 1), (2, 5, 7, 2), (18, 2, 5, 5),
                (5, 13, 19, 17), (10, 3, 11, 1), (20, 9, 14, 3)]
    for i, u, v, n in contacts:
        d, delta = i+u*n, v*n
        N = delta*10**123+d+1
        colors = {i:v, d:6}
        if d > delta:
            colors[d-delta] = 8
        race(N, colors, huge=True, mark=(i, d, delta))
    print("Large-N exact charts", len(contacts), "marked contacts, absolute word errors < 10^-65")


def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n)+1))


P = tuple(p for p in range(3, 3001, 2) if prime(p))
I, MOD = P[:4], 1155
MASK = tuple(m for m in range(1, MOD+1) if MOD % m == 0)
LAMBDA = {p:F(p, p-1) for p in P}
D = {1:F(1297, 1000), 2:F(71, 40), 4:4, 8:35, 12:500, 20:264000}
A, Y, B0, EPS = F(51, 50), F(11, 8), F(193, 1000), F(1, 10000)
HALF, CUT = F(1, 2), F(129, 500)
BANDS = ((F(1, 3), HALF, 3), (F(1, 7), F(1, 3), MOD))
UNIT = 10**12


def over(n, d):
    return -((-n)//d)


@cache
def logunit(x):
    demand(1 <= x <= 2, "log argument", x)
    z = F(x-1, x+1)
    a = 2*sum(F(z**k, k) for k in range(1, 20, 2))
    b = a + F(2*z**21, 21*(1-z*z))
    return F(a*UNIT//1, UNIT), F(ceil(b*UNIT), UNIT)


@cache
def logs(x):
    demand(x >= 1, "log below one", x)
    e = 0
    while x > 2:
        x = F(x, 2)
        e += 1
    return tuple(a+e*b for a, b in zip(logunit(x), logunit(2)))


def J(t, r):
    return logs(F(r, t))[0] + F(1, r) - F(1, t)


def moment(p, k):
    return 1+F(LAMBDA[p]**k-1, p)


TAIL = {k:F(D[k], prod(moment(p, k) for p in I)) for k in D}


@cache
def zeta(u, start=3):
    return prod((LAMBDA[p] for p in P if start <= p <= u and u % p == 0), start=F(1))


@cache
def beta(m, b):
    return F(1, zeta(gcd(b, MOD)//gcd(gcd(b, MOD), m)))


@cache
def prob(mask):
    return F(prod(p-1 for p in I if mask % p), MOD)


def constants():
    demand(MOD == prod(I) and len(MASK) == 16 and sum(map(prob, MASK)) == 1, "mask")
    demand(logs(2)[0]-HALF > B0+EPS and A*D[1] < F(331, 250), "scale")
    demand(A*F(1, 400) < B0*(A-1), "tail allowance")
    demand(F(2*(2+logs(401)[1]), 401) < F(1, 25), "far attack")
    eta = prod(F(p-1, p) for p in P if p < 401)
    demand(eta > F(93, 500), "far density")
    for k, target in D.items():
        q = 10**6
        for p in P:
            factor = moment(p, k)
            q = over(q*factor.numerator, factor.denominator)
        bound = F(q*(3000-k), 10**6*(3000-2*k))
        demand(bound < target, "prime product", k, bound)
    shortfall = F(0)
    for m in MASK:
        w = zeta(m)
        shortfall += prob(m)*min(max(0, w-2)+w*(TAIL[1]-1),
                                  F(19**19*w**20*TAIL[20], 20**20*2**19))
    demand(shortfall < F(1, 200), "unfunded excess", shortfall)
    print("A1 orders", *D, "excess upper millionths", ceil(shortfall*10**6),
          "full filter lower millionths", eta*10**6//1)


def analytic_tail():
    demand(2*A*D[1]**2*(1+logs(3)[1]) < 8 and 4*(1+logs(14)[1]) < 16, "A9")
    demand(2*A*D[1]**2*(1+logs(2)[1]) < 6 and 4*(1+logs(12)[1]) < 14, "tighter sums")
    b = F(1)
    for v in range(3, 211):
        if v in P:
            b *= LAMBDA[v]
        demand(b**4 <= 16*v, "B_v", v)
    demand(sum(gcd(a, 210) == 1 for a in range(210)) == 48
           and F(48, 210) < F(1, 4) and (b*F(210, 162))**4 < 16*210, "Euler tail")
    for p0, c in ((2, 9), (3, 4), (5, 2)):
        maxima = [max(F((j+1)**4, p**j) for j in range(6))
                  for p in range(p0, 16) if prime(p)]
        demand(prod(maxima) <= c**4 and 7**4 < 2*6**4, "divisors", p0)
    demand(26**4 < 2**19 and F(9*(16*26+24), 26**3) < CUT, "original cutoff")
    demand(F(118+24*12, 12**3) < CUT, "smaller cutoff")
    print("A9 divisor tail from", 12**4, "including draft cutoff", 2**19)


def survivors():
    # All v>2 divisors. Coarse cost <= 6(1 + [v odd]B_{p0}) + 14[(v,6)=1].
    end = 12**4
    sums = [0]*end
    for v in range(3, end):
        p0 = next((d for d in range(2, isqrt(v)+1) if v % d == 0), v)
        cap = 6
        if v % 2:
            if p0 <= 210:
                cap += ceil(6*prod(LAMBDA[p] for p in P if p <= p0))
            else:
                cap += 12*(1+isqrt(isqrt(p0)))
            if v % 3:
                cap += 14
        for t in range(v, end, v):
            sums[t] += cap
    todo = [t for t in range(3, end) if t < 18 or sums[t] >= CUT*t]
    top = max(todo)
    demand(top <= P[-1], top)
    harmonic = [F(0)]
    weighted = [F(0)]
    for u in range(1, top):
        harmonic.append(harmonic[-1]+F(1, u))
        weighted.append(weighted[-1]+F(zeta(u), u))

    @cache
    def gross(v):
        base = weighted[v-1]-weighted[v//2-1]
        if v % 2:
            first = next(p for p in P if v % p == 0)
            base *= 1+prod(LAMBDA[p] for p in P if p <= first)
        val = 2*A*D[1]*base
        if gcd(v, 6) == 1:
            r = max(1, v//(7 if gcd(v, MOD) == 1 else 3))
            val += 4*(harmonic[v-1]-harmonic[r-1])
        return val

    fine = [t for t in todo if t < 18 or sum(gross(v) for v in range(3, t+1) if t % v == 0) >= CUT*t]
    print("A10 harmonic screens", len(todo), top, "then", len(fine), max(fine))
    return fine


@cache
def flags(m, u, v):
    # Forced or excluded small-prime factor; multiply independent probabilities.
    factors = {1:F(1)}
    for p in I:
        if m % p == u % p == 0:
            factors = {s*p:mass for s, mass in factors.items()}
        elif (m*u*v) % p:
            factors = {s*b:F(mass*h, p) for s, mass in factors.items()
                       for b, h in ((1, p-1), (p, 1))}
    return factors


@cache
def even_choice(s, z):
    return min(2*F(A*zeta(s)*z, 2)**k*TAIL[k] for k in D)


@cache
def even(m, u, v):
    return sum(mass*even_choice(s, zeta(u, 13)) for s, mass in flags(m, u, v).items())


@cache
def prefix(p):
    return prod((LAMBDA[q] for q in P if q < p), start=F(1))


@cache
def firstprime(v):
    return next(p for p in P if v % p == 0)


def cpk(p, k):
    return LAMBDA[p] if k == 2 else p*logs(LAMBDA[p])[1]


@cache
def stops(m, p0):
    left, answer = F(1), {}
    for p in I:
        if p >= p0:
            break
        if m % p:
            mass = F(left, p)
            answer[p] = mass
            left -= mass
    answer[p0] = left
    return answer


@cache
def odd(m, u, v, k, small_only=False):
    # Sum disjoint first-stop events. At p use the full prefix and ordinary suffix.
    # If p0>11 all stops after 11 are delayed to p0 for the upper bound.
    demand(v % 2 and v > 1 and k in (1, 2), "odd row", u, v, k)
    answer = 0
    for p, mass in stops(m, firstprime(v)).items():
        suffix = sum(probability*zeta(s, p+1)**k for s, probability in flags(m, u, v).items())
        answer += mass*prefix(p)**k*cpk(p, k)*suffix
    if small_only:
        return answer
    return answer*(A*zeta(u, 13))**k*TAIL[k]


def rows(t):
    for j in range(1, t):
        r = F(j, t)
        if r.denominator != 2:
            yield r.numerator, r.denominator, F(j-1, t), F(j+1, t)


def overlap(l, h, a, b):
    return max(0, min(h, b)-max(l, a))


def coarse_color(t):
    cost = 0
    for u, v, l, h in rows(t):
        w = F(overlap(l, h, HALF, 1), u)
        if w:
            cost += w*even(gcd(MOD, u), u, v)
            if v % 2:
                p = firstprime(v)
                cost += w*A*prefix(p)*cpk(p, 1)*D[1]*zeta(u, p)
        if v % 2:
            for a, b, g in BANDS:
                if gcd(g, v) == 1:
                    cost += F(Y*overlap(l, h, a, b)+2*overlap(l, h, 1-b, 1-a), u)
    return cost


def fine_colors():
    fine = [t for t in survivors() if t < 18 or coarse_color(t) >= CUT]
    print("A10 explicit band survivors", len(fine), *fine)
    return fine


@cache
def height(s):
    return min(2, zeta(s))


@cache
def slope(s):
    return max(1, F(sum((b-a)*beta(s, g) for a, b, g in BANDS), B0))


@cache
def partner(m, g):
    # Count one odd residue of each class mod 1155 in a period of length 2310.
    counts = Counter(gcd(m-h, MOD) for h in range(1, 2*MOD, 2) if gcd(m*g, h) == 1)
    weighted = {s:F(n*zeta(m), MOD) for s, n in counts.items()}
    demand(sum(weighted.values()) == beta(m, g), "partner density", m, g)
    for s in MASK:
        want = beta(m, g)
        for p in I:
            yes = 0 if m % p == 0 else F(1, p-1 if g % p == 0 else p)
            want *= yes if s % p == 0 else 1-yes
        demand(want == weighted.get(s, 0), "partner law", m, g, s)
    return weighted


@cache
def payments(m, g, y):
    return sum(w*height(s)*max(0, 1-slope(s)*y) for s, w in partner(m, g).items())


def income(m, t, left, right, far):
    if far:
        return left*F(93, 500)*zeta(m)*(J(2, t)-F(1, 25))
    money = left*(beta(m, 15)*J(2, 3)+beta(m, MOD)*J(3, min(7, t)))
    for a, b, g in BANDS:
        money += max(0, b-max(a, F(1, t)))*payments(m, g, right)
    return money


def gains_check():
    for m in MASK:
        required = sum((b-a)*sum(partner(m, g).values()) for a, b, g in BANDS)
        demand(required <= slope(m)*B0, "missing-site budget", m)
        demand(J(2, 3) > F(1, 25) and J(3, 4) > 0, "monotonic gains")
    knots = sorted({0, Y} | {F(1, slope(m)) for m in MASK})
    floor1 = min(income(m, 7, y, y, False) for m in MASK for y in knots)
    floor2 = min(income(m, 18, Y, Y, True) for m in MASK)
    demand(min(floor1, floor2) > F(259, 1000), "t>=18", floor1, floor2)
    print("A2-A3 all masks and payer budgets, knots", len(knots),
          "near/far floors for t>=18 (millionths)", floor1*10**6//1, floor2*10**6//1)


@cache
def integrate(a, b, c, y, s, width):
    # Fubini in z. Over a fixed z>a the length in r=x-y is
    # clip(a*y/(z-a)-s, 0, width), otherwise width.
    if b >= c or width <= 0:
        return F(0)
    if not y:
        return max(0, min(a, c)-b)*width
    cut = a+F(a*y, s+width)
    price = max(0, min(c, cut)-b)*width
    l, h = max(b, cut), min(c, a+F(a*y, s)) if s else c
    if h > l:
        price += a*y*logs(F(h-a, l-a))[1] - s*(h-l)
    return min(price, width*(c-b))


@cache
def charges(t, m):
    constant = 0
    dynamic = []
    for u, v, l, h in rows(t):
        w = overlap(l, h, HALF, 1)
        rate = F(beta(m, v), u)
        if w:
            constant += rate*even(m, u, v)*w
        if not v % 2:
            continue
        a = F(u, v)
        line = F(u, v-u)
        if w:
            dynamic.append(("base", rate, a, line, max(l, HALF), h,
                            odd(m, u, v, 1), odd(m, u, v, 2)))
        for z, e, g in BANDS:
            if gcd(g, v) != 1:
                continue
            factor = F(beta(m, v*g), u)
            if overlap(l, h, z, e):
                tag = "pair" if v % 5 == 0 else "low"
                dynamic.append((tag, factor, a, line, max(l, z), min(h, e), 0, 0))
            if overlap(l, h, 1-e, 1-z):
                dynamic.append(("high", factor, a, line, max(l, 1-e), min(h, 1-z), 0, 0))
    return constant, dynamic


def net(t, m, lo, hi, far=False):
    fixed, terms = charges(t, m)
    ans = income(m, t, lo, hi, far)-fixed
    for kind, rate, a, line, b, c, h1, h2 in terms:
        if kind == "base":
            start = lo*(1+line)
            budget = h1-min(A, start)
            if start:
                budget = min(budget, F(h2, 4*start))
            demand(budget >= 0, "moment deficit", t, m, lo)
            loss = (c-b)*budget if far else integrate(a, b, c, hi, line*hi, budget)
        elif kind == "high":
            loss = (c-b)*((2-Y) if far else min(2-lo, line*hi))
        elif far:
            continue
        elif kind == "pair":
            loss = (c-b)*max(0, min(1-lo, line*hi))
        elif kind == "low":
            loss = integrate(a, b, c, hi, F(0), Y-lo)
        else:
            raise ArithmeticError(kind)
        ans -= loss*rate
    return ans


def intervals(ts):
    closest = None
    distant = None
    count = depth = 0
    for t in ts:
        for m in MASK:
            gap = net(t, m, Y, Y, far=True)
            demand(gap > EPS, "far", t, m, gap)
            if distant is None or gap < distant[0]:
                distant = gap, t, m
            work = [(F(0), Y, 0)]
            while work:
                lo, hi, d = work.pop()
                gap = net(t, m, lo, hi)
                if gap > EPS:
                    if closest is None or gap < closest[0]:
                        closest = gap, t, m, lo, hi
                    count += 1
                    depth = max(depth, d)
                    continue
                demand(d < 10, "near unresolved", t, m, lo, hi, gap)
                delta = F(hi-lo, 3)
                work.extend((lo+i*delta, lo+(i+1)*delta, d+1) for i in range(3))
    print("A11 near ternary leaves", count, "depth", depth, "far checks", len(ts)*len(MASK))
    print("Smallest certified floor, millionths, t, mask, near interval",
          closest[0]*10**6//1, *closest[1:])
    print("Smallest far floor, millionths, t, mask", distant[0]*10**6//1, *distant[1:])


def check_residues():
    # Test both source parities; eligibility left unconditioned until actually counted.
    examples = [(1, 2), (1, 3), (3, 4), (3, 5), (1, 7), (5, 7), (7, 11), (10, 11),
                (11, 13), (8, 15), (9, 25), (15, 28), (17, 35), (33, 49), (35, 121)]
    checks, extra = 0, 0
    for m in MASK:
        for parity in (1, 2):
            src = m*parity
            for u, v in examples:
                demand(gcd(u, v) == 1, "not reduced", u, v)
                raw = [Counter(), Counter()]
                direct = Counter()
                for n in range(2*MOD):
                    delta = n*v
                    target = src-u*n
                    if gcd(delta, gcd(2*MOD, target)) != 1:
                        continue
                    s = gcd(target, MOD)
                    raw[delta % 2][s] += 1
                    if delta % 2:
                        p = next(p for p in P[:5] if delta % p == 0)
                        extra += int(v % p != 0)
                        direct[p, s] += 1
                normal = MOD*beta(m, v)*beta(1, m)
                law = {s:mass*normal for s, mass in flags(m, u, v).items()}
                demand(raw[0] == ({} if parity == 2 and v % 2 else law), m, u, v, "even")
                demand(raw[1] == (law if v % 2 else {}), m, u, v, "odd")
                if v % 2:
                    for k in (1, 2):
                        total = 0
                        for (p, s), cnt in direct.items():
                            B = prod(LAMBDA[r] for r in I if r < p and s % r)
                            total += cnt*cpk(p, k)*(zeta(s)*B)**k
                        demand(total == normal*odd(m, u, v, k, True), m, u, v, k)
                checks += 1
    # Quantify the effect of one wrong truncation for the m=1, u=1, v=7 row.
    omitted = logs(F(3, 2))[0]*(moment(5, 1)*moment(11, 1)-1)
    demand(omitted > 0, "later moments matter")
    print("A4-A6 mod 2310 parity/flag cases", checks, "earlier stops", extra,
          "omission loss lower millionths", omitted*10**6//1)


@cache
def crt_local(p, src, u, v):
    return Counter((gcd(p, src-u*n), p if v*n % p == 0 else 1) for n in range(p)
                   if gcd(p, gcd(src-u*n, v*n)) == 1)


@cache
def actual(p, s, k):
    pre = prod(LAMBDA[q] for q in P[:8] if q < p and s % q)
    val = prod(LAMBDA[q] for q in P[:8] if s % q == 0)
    return (pre*val)**k*cpk(p, k)


def check_large_flags():
    # CRT expansion through 23 without a stop-delay approximation.
    num = skipped = 0
    for bits in product((0, 1), repeat=8):
        src = prod(p for p, enabled in zip(P[:8], bits) if enabled)
        for u, v in ((13, 17), (17, 19), (13*17, 19*23), (3*5*13, 23**2), (2*17, 5*13)):
            demand(gcd(u, v) == 1, u, v)
            states = {(1, 1):1}
            for p in P[:8]:
                local = crt_local(p, src % p, u % p, v % p)
                update = Counter()
                for (s, stop), n in states.items():
                    for (flag, div), count in local.items():
                        update[s*flag, div if stop == 1 else stop] += n*count
                states = update
            size = sum(states.values())
            density = prod((q-1 if (src*v) % q == 0 else q) for q in P[:8])
            demand(size == density, "full density", u, v, src)
            skipped += int(any(11 < stop < firstprime(v) for s, stop in states))
            for k in (1, 2):
                total = sum(count*actual(p, s, k) for (s, p), count in states.items())
                demand(A**k*total <= size*odd(gcd(src, MOD), u, v, k), src, u, v, k)
            num += 1
    demand(skipped > 0, "no skipped stop")
    print("A6 exact CRT cases through 23", num, "with possible delayed stops", skipped)


def price_check():
    # Finite sieve truncation is valid only through the available product.
    times = 0
    for m in MASK:
        hits = Counter(next((p for p in I if f % p == 0), 1)
                       for f in range(1, 2*MOD, 2) if gcd(f, m) == 1)
        mass = sum(hits.values())
        available = {p:prod(LAMBDA[q] for q in I if q < p and m % q) for p in I}
        final = zeta(MOD//m)
        cuts = [HALF, F(1)]
        for p in I:
            if m % p:
                cuts.extend((available[p]*F(1+LAMBDA[p], 2), available[p]*LAMBDA[p]))
        for w in cuts:
            total = hits[1]+sum(hits[p]*min(1, max(0, F(p*available[p], w)-(p-1))) for p in I)
            demand(total == mass*min(1, F(1, w)), "weight", m, w)
            times += 1
        demand(hits[1]*final == mass and hits[1]*2*final > mass, m, "no crossing")
    print("Step 8 mean checks", times, "and", len(MASK), "controls beyond finite support")


if __name__ == "__main__":
    control_oracle()
    control_races()
    constants()
    analytic_tail()
    gains_check()
    price_check()
    check_residues()
    check_large_flags()
    intervals(fine_colors())
