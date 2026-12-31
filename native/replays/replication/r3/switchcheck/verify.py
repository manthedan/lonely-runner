"""Independent controls on physical races and a rational certificate for heights.md."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N, exact_L, dist_to_int


def need(ok, *info):
    if not ok:
        raise ArithmeticError(info)


HALF, THIRD = Q(1, 2), Q(1, 3)
CUT = 315
DELTA = Q(19, 100)
MARGIN = Q(1, 300)


def primes_to(k):
    return [p for p in range(2, k+1) if all(p % j for j in range(2, p))]


def log_pair(z, steps=24):
    need(z >= 1)
    a = Q(z-1, z+1)
    lower = 2*sum(Q(a**j, j) for j in range(1, 2*steps, 2))
    return lower, lower + Q(2*a**(2*steps+1), (2*steps+1)*(1-a*a))


def own_lower(t, b):
    return DELTA*(log_pair(Q(t, b), 12)[0] + Q(1, t) - Q(1, b))


def rows(u, c):
    for h in range(1, (u+1)//2):
        g = gcd(h, u)
        a, d = h//g, u//g
        rho = Q(1, 2*a) * (Q(2, 3) if c and d % 3 == 0 else 1)
        lam = Q(u, u-2*h)
        b = Q(2*h, u)
        lo, hi = Q(2*h-1, u), Q(2*h+1, u)
        # Only this one row per u may consume the low part of the triple credit.
        reduced = Q(c, 6) if u in (5, 15) and (a, d) == (1, 5) else rho
        yield rho, reduced, lam, b, lo, hi


def bands(lo, hi):
    return max(0, hi-max(lo, HALF)), max(0, min(HALF, hi)-max(lo, THIRD))


def mesh(records, gamma, base, step_den):
    end = 200

    def derivative_upper(left, right):
        total = 0
        for rho, reduced, lam, b, lo, hi in records:
            if right is None or right > lam:
                s = max(left, lam)
                cap = min(hi, b*Q(s, s-1))
                total += rho*bands(lo, cap)[0]
            if right is None or right > 3*lam:
                s = max(left, 3*lam)
                cap = min(hi, b*Q(s, s-3))
                total += (reduced if left >= 9 else rho)*THIRD*bands(lo, cap)[1]
        f = Q(1, 6) + (Q(2, 3*(right-1)) if right is not None else 0)
        return total - gamma*f

    peak = acc = base
    for j in range(3*step_den, end*step_den):
        slope = derivative_upper(Q(j, step_den), Q(j+1, step_den))
        acc += slope*Q(1, step_den)
        peak = max(peak, acc)
    need(max(3*row[2] for row in records) <= end)
    tail = derivative_upper(Q(end), None)
    need(tail < 0, records, tail)
    return peak


def certificate():
    delta = prod(Q(p-1, p) for p in primes_to(CUT) if p != 2)
    need(delta > DELTA)
    need(own_lower(4, 3) > MARGIN and own_lower(3, 2) > MARGIN)
    need(own_lower(CUT, 3) > Q(1, 6)+MARGIN)
    need(12**3 < 8*315 and 2048**2 > 160**3)
    lo, hi = log_pair(Q(2))
    need(lo > Q(2, 3) and hi < Q(7, 10))
    need((THIRD + Q(77, 20))*Q(2, 160) < Q(1, 18))
    # Each summand rounded UP, never down.
    scale = 10**8
    peak = (0, 0)
    for t in range(CUT+1, 2048):
        bound = 0
        for h in range(1, (t+1)//2):
            g = gcd(h, t)
            if (t//g) % 2:
                bound += (scale*g+h*t-1)//(h*t)
        need(18*bound < scale, t, bound)
        peak = max(peak, (bound, t))
    print("H rough density >", DELTA, "tail through 2047 peak upper", Q(peak[0], scale), "at", peak[1])
    count = 0
    minimum = (1, 0, 0)
    for c, gamma in ((0, HALF), (1, THIRD)):
        extra = []
        for u in range(5, CUT+1, 2):
            records = list(rows(u, c))
            base = env = 0
            for rho, _, lam, _, low, high in records:
                broad, narrow = bands(low, high)
                base += max(0, 3-lam)*rho*broad
                env += rho*(broad+THIRD*narrow)
            peak = base
            if env > gamma*Q(1, 6):
                extra.append(u)
                peak = mesh(records, gamma, base, 8 if (u, c) == (15, 1) else 4)
            margin = own_lower(u, 3)-peak
            need(margin > MARGIN, u, c, peak, margin)
            minimum = min(minimum, (margin, u, c))
            count += 1
        print("H integral envelopes needing subdivision, type", c, extra)
    print("H pairs", count, "minimum certified margin >", MARGIN, "smallest bound at", minimum[1:])


def speeds(N, depths, choices):
    need(len(depths) == len(set(depths)) == len(choices))
    need(all(0 < d < N and t >= 2 and t*d <= N for d, t in zip(depths, choices)))
    V = [v for v in range(1, N) if N-v not in depths]
    V.extend(t*(N-d) for d, t in zip(depths, choices))
    need(len(V) == len(set(V)) == N-1)
    need(all(v % N for v in V) == all(t*d < N for d, t in zip(depths, choices)))
    return V


def contact_cost(N, depths, choices, wrap):
    """Use inverses modulo q directly. No assumption that the integer congruence lifts."""
    need(N > 2*max(depths) and len(depths) == len(choices))
    total = Q(0)
    for d, own in zip(depths, choices):
        q = N-d
        cells = [(f, Q(1, own), Q(d, f), 2)
                 for f in range(d, own*d) if gcd(f, q) == 1]
        cells += [(N-e, max(Q(1, own), Q(d, N-e)), Q(1), 1)
                  for e in depths if e != d and gcd(N-e, q) == 1]
        for f, start, end, mult in cells:
            inv = pow(f, -1, q)
            blocks = []
            for e, t in zip(depths, choices):
                if e == d:
                    continue
                v = t*(N-e)
                for j in range(v*inv % q, t+1, q):
                    a = max(start, Q(j*N-q, v))
                    b = min(end, Q(j*N+q, v))
                    if a >= b:
                        continue
                    blocks.append((a, b))
                    if mult == 2 and N % 2 == 0 and all(x % 2 == 0 for x in depths):
                        k, rem = divmod(j*f-t*(d-e), q)
                        need(not rem and j >= 2 and j % 2 == 0 and -2*t*max(depths) < k*N <= N)
                        if 3*max(choices)*max(depths) < N-max(depths):
                            need(k == 0)
                        wrap.add(k)
            cursor = start
            for a, b in sorted(blocks):
                total += Q(mult, N*q)*max(0, a-cursor)
                cursor = max(cursor, b)
            total += Q(mult, N*q)*max(0, end-cursor)
    return total


def binary(N, tt):
    """Independent evaluation of Y2, in units of p."""
    total = Q(0)
    for l, t in enumerate(tt, 1):
        q = N-2*l
        own = sum((Q(2*l, f)-Q(1, t) for f in range(2*l, 2*l*t) if gcd(f, q) == 1), Q(0))
        for i in range(1, (l-1)//3+1):
            if tt[i-1] == 3 and gcd(3*(l-i), q) == 1:
                own -= Q(2*l, 3*(l-i))-HALF
                if t == 3:
                    own -= HALF-Q(N+2*l, 3*(N-2*i))
        total += Q(2, N*q)*own
    return total


def actual():
    wrap = set()
    count = zeros = boundary = 0

    def compare(N, depths, tt):
        nonlocal count, zeros, boundary
        V = speeds(N, depths, tt)
        p = exact_p_N(V, N)
        need(p == contact_cost(N, depths, tt, wrap), N, depths, tt, p)
        if depths == tuple(range(2, 2*len(tt)+1, 2)) and not N % 2 and max(tt) <= 3 and N > 20*len(tt):
            need(p == binary(N, tt))
        if p == 0:
            need(exact_L(V)[0] == Q(1, N))
            zeros += 1
        boundary += int(any(t*d == N for t, d in zip(tt, depths)))
        count += 1
        return p

    for N in range(21, 33):
        p = [compare(N, (1, 2), t) for t in product((2, 3), repeat=2)]
        need(p[0]+p[3]-p[1]-p[2] == Q(int(N%2 != 0)-int((N-2)%3 != 0), 3*N*(N-2)))
    degree = sum((-1)**t.count(2)*compare(60, (1, 2, 3, 5), t) for t in product((2, 3), repeat=4))
    need(degree == Q(47, 584100))
    for N, D, menu in ((32, (2,), (2, 3)), (71, (1, 3, 5), (2, 4)),
                       (81, (2, 5), (2, 5)), (84, (2, 4, 6, 8), (2, 3)),
                       (78, (2, 4), (2, 3, 4, 5, 6))):
        table = {tt: compare(N, D, tt) for tt in product(menu, repeat=len(D))}
        if len(menu) == 2 and gcd(*(N-d for d in D)) > 1:
            for tt in table:
                ones = [j for j, u in enumerate(tt) if u == menu[1]]

                def entry(chosen):
                    return table[tuple(menu[int(j in chosen)] for j in range(len(D)))]

                base = entry([])
                predicted = base + sum(entry([j])-base for j in ones)
                for j in ones:
                    for k in ones:
                        if j < k:
                            diff = entry([j, k])+base-entry([j])-entry([k])
                            need(diff <= 0)
                            predicted += diff
                need(predicted == table[tt])
    for N, tt in [(194, (15, 3)), (284, (15, 9, 7)), (172, (9, 6, 3)), (156, (12, 5)),
                  (152, (11, 2)), (40, (19, 9, 6, 4)), (40, (20, 10, 6, 4)),
                  (40, (12, 3, 6, 2)), (58, (28, 14, 9, 7, 5)), (66, (33, 16, 11, 8)),
                  (100, (49, 24, 16, 12, 9, 8, 7)), (46, (6,))]:
        compare(N, tuple(range(2, 2*len(tt)+1, 2)), tt)
    need({-1, 0, 1} <= wrap and zeros and boundary)
    print("Physical N-1 races", count, "zeros", zeros, "slab equalities", boundary, "k observed", sorted(wrap))
    print("X degree-four coefficient", degree)


def threshold_signs():
    aa = log_pair(Q(3, 2))
    bb = log_pair(Q(2))
    sums = [Q(0), Q(0)]
    for c, gamma, lower in ((0, HALF, 243576440), (1, THIRD, 220847231)):
        endpoints = [Q(lower+k, 10**9) for k in (0, 1)]
        for k, y in enumerate(endpoints):
            logs = log_pair(Q(1-y, 2*y))
            diff = (aa[1-k]-Q(1, 6)-Q(c, 36))*y - gamma*(Q(1-3*y, 6)+Q(2*y, 3)*logs[k])
            need(diff < 0 if k == 0 else diff > 0, c, k)
            sums[k] += (1+2*c)*gamma*(THIRD*log_pair(Q(1, 1-y))[k]-Q(y, 4))
        print("Y root type", c, "strictly between billionths", lower, lower+1)
    low = Q(sums[0], 2*bb[1]-1)
    high = Q(sums[1], 2*bb[0]-1)
    need(Q(114030, 10**6) < low < high < Q(114031, 10**6))
    need(aa[1]-Q(1, 6) < THIRD and aa[0]-Q(1, 6) > Q(7, 90))
    need(log_pair(Q(5, 2))[0] > Q(3, 10)+Q(7, 50)+Q(4, 15))
    need(log_pair(Q(5, 3))[0] > Q(2, 15)+Q(1, 25)+THIRD)
    need(Q(8, 45)+Q(1, 10)-THIRD == -Q(1, 18))
    need(Q(1, 12)+Q(1, 18)+Q(bb[0], 5) > Q(1, 4))
    need(Q(5, 2)**4 > 18)
    print("Y saving strictly between millionths 114030 114031 and Z numerical bounds verified")


def finite_credit():
    N, m, i, l = 2000, 21, 1, 6
    depths = tuple(range(2, 2*m+1, 2))
    q = N-2*l
    omega = Q(N+2*l, 3*(N-2*i))-THIRD
    need(omega == Q(7, 2997))
    for z, after in ((THIRD+HALF*omega, False), (THIRD+2*omega, True)):
        for f in (15, 25):
            h = (-pow(f, -1, q)) % q
            x = Q(h+Q(z, N), q)
            for t in (5, 3):
                tt = [2]*m
                tt[i-1], tt[l-1] = t, 3
                V = speeds(N, depths, tt)
                bad = [v for v in V if dist_to_int(x*v) <= Q(1, N)]
                hit = (f == 25 and t == 5) or (f == 15 and t == 3 and after)
                need(bad == ([t*(N-2*i)] if hit else []), f, t, z, bad)
    need(gcd(11, 46-2) == 11 and 6 < 11 < 12)
    print("Z6 literal low credit misses width", omega, "at N=2000 i=1 l=6, eight point checks")


def slow_growth():
    for m in (2, 6, 12, 24, 48):
        N = 2 + prod(primes_to(6*m))
        D = tuple(range(2, 2*m+1, 2))
        need(N > 38*m)
        need(all(gcd(f, N-2) > 1 for f in range(2, 10)))
        need(all(gcd(3*(l-1), N-2*l) > 1 for l in range(4, m+1)))
        for t in (2, 3):
            tt = [t]+[2+int((N//2-l)%3 == 0 or 6*l < m) for l in range(2, m+1)]
            before = contact_cost(N, D, tt, set())
            need(before == binary(N, tt))
            tt[0] = 5
            need(before > contact_cost(N, D, tt, set()))
        print("Z8 primorial control m", m, "N bits", N.bit_length())
    N = 212
    D = (2, 4)
    binary_min = min(binary(N, tt) for tt in product((2, 3), repeat=2))
    gap = binary_min - exact_p_N(speeds(N, D, (5, 2)), N)
    need(gap == Q(107, 23150400))
    print("Z8 at N=212 binary gap", gap)
    for m in range(3, 8):
        N = 2*m + 2**(2*m+10)
        t = 2**m
        need(2*m*t < N)
        excess = sum((Q(2*m, f)-Q(1, t) for f in range(2*m+1, 2*m*t, 2)), Q(0))
        need(excess >= Q(m*(m-1), 4))
    print("H exceptional raw lengths checked for m from 3 to 7")


def positive_contacts(N, l, V):
    """U2 via j classes, including the all-F case d=q. This is independent of contact_cost."""
    q = N-2*l
    d = gcd(q, V)
    step = q//d
    count = 0
    for j in range(d, V//N+2, d):
        if gcd(j, q) != d:
            continue
        rem = ((V//d)*pow(j//d, -1, step)) % step
        first = 2*l + (rem-2*l) % step
        for f in range(first, N, step):
            if gcd(f, q) != 1:
                continue
            count += 1
            v, r = divmod(V-j*f, q)
            need(r == 0 and V % gcd(2*v, j) == 0)
            a = max(Q(0), Q(j*N-q, V))
            b = min(Q(2*l, f), Q(j*N+q, V))
            if a < b:
                yield f, j, v, a, b
    need(count <= V//N+1)


def arbitrary_heights():
    reduced = wraps = cases = 0
    for N, tt in [(24, (65, 2)), (26, (81, 24)), (40, (80, 75, 60)),
                  (50, (2, 51, 52)), (32, (132, 36, 4)), (36, (2, 8, 72, 10)),
                  (38, (190, 180, 170, 3)), (48, (6, 3, 19, 23, 9))]:
        m = len(tt)
        extra = [t*(N-2*i) for i, t in enumerate(tt, 1)]
        race = [j for j in range(1, N) if N-j not in range(2, 2*m+1, 2)] + extra
        need(len(set(race)) == N-1 and min(extra) > N)
        total = Q(0)
        for l, own in enumerate(tt, 1):
            q = N-2*l
            effective = min(V//q for V in extra if V % q == 0)
            if effective < own:
                reduced += 1
                need(effective*2*m >= N-2*m)
            hits = {}
            for V in extra:
                weight = Q(0)
                for f, j, v, a, b in positive_contacts(N, l, V):
                    hits.setdefault(f, []).append((a, b))
                    weight += Q(N, q)*(b-a)
                    wraps += int(j >= q)
                need(weight <= 2 + Q(2*N, V))
            for f in range(2*l, min(N, 2*l*effective)):
                if gcd(f, q) != 1:
                    continue
                left = Q(1, effective)
                right = Q(2*l, f)
                for a, b in sorted(hits.get(f, [])):
                    total += Q(2, N*q)*max(0, a-left)
                    left = max(left, b)
                total += Q(2, N*q)*max(0, right-left)
        need(total == exact_p_N(race, N), N, tt, total)
        cases += 1
    need(reduced and wraps)
    print("U unrestricted full races", cases, "off-diagonal reductions of the j=0 threshold", reduced,
          "positive hits with j>=q", wraps)


def high_controls():
    # U4 second moment at a deliberately smooth V.
    for m in (125, 1331, 4096):
        N = prod(primes_to(127))
        V = N*64
        primes = [p for p in primes_to(128) if p > 2 and p**3 <= m and V%p == 0]
        h = sum(Q(1, p) for p in primes)
        square = 0
        for l in range(1, m+1):
            q = N-2*l
            X = sum(q%p == 0 for p in primes)
            need(gcd(q, V) >= 2**X)
            square += (X-h)**2
        need(Q(square, m) <= h+Q(3*len(primes)**2, m))
    # Non-multiples are allowed in U3. Recount the candidates via the v,j classes.
    B = 3
    m = 36
    N = 1302
    counts = []
    for V in (N*16+1, N*25+7, N*27, N*48-2, N*71+103):
        u = Q(V, N)
        first = set()
        second = set()
        for l in range(1, m+1):
            for f, j, v, a, b in positive_contacts(N, l, V):
                if b > THIRD:
                    need(f < 2*B*m and 2*B*j > u and j <= 2*u)
                    need(abs(v-u)*(N-2*m) <= (2+4*B)*u*m)
                    first.add((l, f, j, v))
        for j in range(1, V//N+2):
            for v in range(-2*V//N, 3*V//N+1):
                g = gcd(2*v, j)
                if V % g:
                    continue
                step = j//g
                rem = ((v*N-V)//g*pow(2*v//g, -1, step))%step
                for l in range(1+(rem-1)%step, m+1, step):
                    q = N-2*l
                    f, rem2 = divmod(V-v*q, j)
                    need(rem2 == 0)
                    if not 2*l <= f < min(N, 2*B*l) or gcd(f, q) > 1:
                        continue
                    if max(THIRD, Q(j*N-q, V)) < min(Q(2*l, f), Q(j*N+q, V)):
                        second.add((l, f, j, v))
        need(first == second, V, first ^ second)
        counts.append(len(first))
    need(min(counts) > 0)
    print("U smooth moments through m=4096 and independent progressions, candidate counts", counts)


def free_insertions():
    cases = ((48, (49, 51, 53, 57)), (78, (78, 152, 216)),
             (36, (544, 109, 272)), (150, (181, 434, 1234, 850, 1848)),
             (212, (1050, 416)), (126, (372, 244, 240, 241, 253)),
             (120, (122, 348, 343, 224, 330)), (96, (97, 276, 180, 176)))
    absent = losses = shared = 0
    for N, inserts in cases:
        m = len(inserts)
        D = tuple(range(2, 2*m+1, 2))
        original = [v for v in range(1, N) if N-v not in D]
        race = original + list(inserts)
        need(min(inserts) >= N and len(set(race)) == len(race) == N-1)
        norm = Q(N*N, 2*m*m)
        direct = norm*exact_p_N(race, N)
        p = gross = Q(0)
        thresholds = []
        for l in range(1, m+1):
            q = N-2*l
            cutoff = max((Q(q, V) for V in inserts if V%q == 0), default=Q(0))
            absent += int(not cutoff)
            thresholds.append(cutoff)
            weight = Q(N, q*m*m)
            hits = {}
            for V in inserts:
                for f, j, v, a, b in positive_contacts(N, l, V):
                    hits.setdefault(f, []).append((a, b))
            for f in range(2*l, N):
                if gcd(f, q) > 1:
                    continue
                stop = Q(2*l, f)
                gross += weight*max(0, stop-cutoff)
                cursor = cutoff
                for a, b in sorted(hits.get(f, [])):
                    p += weight*max(0, a-cursor)
                    cursor = max(cursor, b)
                p += weight*max(0, stop-cursor)
        need(gross-4 <= p <= gross and p == direct, inserts, p, direct)
        shared += sum(sum(V%(N-d) == 0 for d in D) >= 2 for V in inserts)
        # A5 itself works for small caps when 2Bm<N. Use the binary formula or direct clipping.
        for B in (3, 4, 5):
            if 2*B*m >= N:
                continue
            tt = tuple(a.denominator if a >= Q(1, B) else B for a in thresholds)
            unmatched = sum(a < Q(1, B) for a in thresholds)
            need(len(set((N-d)*t for d, t in zip(D, tt))) == m)
            other = norm*contact_cost(N, D, tt, set())
            need(other-p <= Q(4*unmatched, m))
            losses += int(other > p)
    need(absent and shared and losses)
    print("A arbitrary full races", len(cases), "rows without any multiple", absent,
          "speeds divisible by multiple holes", shared, "positive truncation losses", losses)


def irregular():
    rows = ((31, (1, 3, 4), (33, 54, 91)), (63, (1, 2, 5, 7), (124, 66, 123, 74)),
            (66, (1, 2, 4), (195, 128, 70)), (56, (1, 2, 3, 5), (129, 162, 311, 572)),
            (57, (1, 4, 5), (112, 106, 104)))
    double_cells = 0
    for N, D, inserts in rows:
        m = len(D)
        norm = Q(N*N, 2*m*m)
        base = [v for v in range(1, N) if N-v not in D]
        V = base + list(inserts)
        need(len(set(V)) == len(V) == N-1 and min(inserts) >= N)
        full = norm*exact_p_N(V, N)
        P = gross = Q(0)
        cutoffs = []
        for d in D:
            q = N-d
            lower = max((Q(q, v) for v in inserts if v%q == 0), default=Q(0))
            cutoffs.append(lower)
            for f in range(d, N):
                if gcd(f, q) != 1:
                    continue
                cap = Q(d, f)
                gross += norm*Q(2, N*q)*max(0, cap-lower)
                cells = [(0, cap, 2)]
                if N-f in D:
                    cells.append((cap, 1, 1))
                    double_cells += 1
                inv = pow(f, -1, q)
                for lo, hi, mult in cells:
                    bad = []
                    for v in inserts:
                        for j in range(v*inv % q, v//N+2, q):
                            a = max(lo, Q(j*N-q, v))
                            b = min(hi, Q(j*N+q, v))
                            if a < b:
                                bad.append((a, b))
                    cur = lo
                    for a, b in sorted(bad):
                        P += norm*Q(mult, N*q)*max(0, a-cur)
                        cur = max(cur, b)
                    P += norm*Q(mult, N*q)*(hi-cur)
        need(P == full and gross-4 <= P <= gross+1, N, D, inserts)
        for B in (2, 3):
            tt = tuple(a.denominator if a >= Q(1, B) else B for a in cutoffs)
            k = sum(a < Q(1, B) for a in cutoffs)
            alt = norm*exact_p_N(speeds(N, D, tt), N)
            need(alt-P <= Q(4*k, m))
    need(double_cells > 0)
    print("A irregular full races", len(rows), "oriented double cells", double_cells, "capped comparisons", 2*len(rows))


if __name__ == "__main__":
    actual()
    threshold_signs()
    finite_credit()
    slow_growth()
    arbitrary_heights()
    high_controls()
    free_insertions()
    irregular()
    certificate()
