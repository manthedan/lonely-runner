"""Exact finite replay of the two exceptional prime sets, from the base project root."""
import json
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as o


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def controls():
    check(o.verify_f_kill_mass() and o.verify_g2_barrier_exact(), "barriers")
    o.verify_239_240_exact()
    o.verify_wave10_examples()
    check(o.exact_L([1, 3, 4, 7])[0] == F(1, 5), "1347")
    print("F_KILL incl two-sided, G2, 239/240, wave10, 1347 passed")
    examples = dict(o.CANONICAL_SETS)
    examples["1347"] = ([1, 3, 4, 7], 5)
    examples["n22"] = ([1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)], 22)
    for m in (1, 2, 3, 5, 11):
        examples["3m_" + str(m)] = ([*range(1, m), *range(4*m+1, 6*m+1)], 3*m)
    examples["sprint4_tight"] = (sorted((set(range(1, 74)) - {70, 72}) | {140, 144}), 74)
    print("control n size height_ok p(V) ordinary_misses")
    for name, (labels, n) in examples.items():
        mass = o.exact_p_N(labels, n)
        ordinary = sum(o.exact_K_at_M(labels, n, q) for q in range(1, 3*n) if q % n)
        fit = max(labels) <= 9*n//4
        print(name, n, len(labels), fit, mass, ordinary)
        if name in ("EX_CONSEC_12", "EX_DOUBLES_12", "sprint4_tight"):
            check(mass == ordinary == 0, name)
        if name == "sprint4_tight":
            check(o.exact_L(labels)[0] == F(1, n), name)
        if name == "n22":
            check(mass > 0 and ordinary > 0, name)
    for fun, expected in ((o.coprime_contacts, (5920, 5370, 2960, 2424, 5616)),
                          (o.unit_charges, (97, 25, 7376, 83)),
                          (o.third_payments, (79066, 21644, 10780, 10864, 483, 5325))):
        answer = fun()
        check(answer == expected, fun.__name__, answer)
        print(fun.__name__, *answer)
    return examples


def valuation(v):
    return (v & -v).bit_length() - 1


def clear_shift(n, q, h, labels, stats):
    """Strict gap at some |s|≤1 at inv(h)/q+s/(nq), checking closed contacts."""
    inv = pow(h, -1, q)
    spans = []
    for v in labels:
        e0 = inv*v % q
        for e in (e0, e0-q):
            if abs(e)*n > q+v:
                continue
            left, right = F(-q-e*n, v), F(q-e*n, v)
            spans.append((left, right))
    top = F(-1)
    for left, right in sorted(spans):
        if left > top:
            break
        if top == left:
            stats["contacts"] += 1
        top = max(top, right)
    if top >= 1:
        return False
    endpoint = min([F(1)] + [lo for lo, hi in spans if lo > top])
    witness = F(inv, q) + F(top+endpoint, 2*n*q)
    check(all(o.dist_to_int(v*witness) > F(1, n) for v in labels), n, q, h, witness)
    return True


def right(n, q, labels, stats):
    """Steps 4–8 with every finite failure explicitly counted."""
    d = q-2*n
    units = [v for v in range(1, q//2+1) if gcd(q, v) == 1]
    check(0 < d and 50*d <= 13*n and q % 2 and q not in labels, n, q)
    check(max(labels) <= 9*n//4 and n >= 8 and q*n > q + max(labels), "shift interval", q)
    z = Counter(w % q for v in labels for w in (v, -v))
    b = {v: max(0, z[v]-1) for v in units}
    r = {}
    failures = 0
    ternary = 0
    for h in units:
        v = min(2*h, q-2*h)
        r[v] = b[v] - int(z[h] == 0)
        if r[v] >= 0:
            continue
        stats["negative"] += 1
        if clear_shift(n, q, h, labels, stats):
            failures += 1
        elif h <= d or (v % 2 and v <= d and v in labels):
            stats["paid"] += 1
        else:
            check(n-d <= h and 4*h <= 3*n, "negative classification", n, q, h, v)
            ternary += 1
    signed = sum(gcd(v, q) == 1 for v in labels) - len(units)
    check(sum(r.values()) == signed, "signed sum")
    odds = sum(v <= d and v % 2 for v in units)
    prefix = [v for v in units if v <= d and v % 2 == 0]
    second = [v for v in units if d < v <= 2*d and v % 2 == 0]
    paired = [v for v in second if valuation(v) % 2 and 8*v < 4*d+n]
    singles = [v for v in second if not valuation(v) % 2]
    check(all(2*d < 2*v and 4*v < q and 8*v < 3*n for v in paired), n, q, "pair window")
    cap = signed + odds + failures + ternary
    prefix_price = sum(int(q-v in labels)-1 for v in prefix)
    exact = prefix_price + sum(v in labels for v in prefix)
    exact += sum(b[v] for v in second) + sum(r[2*v] for v in paired)
    check(exact <= cap, "retained budget", n, q, exact, cap)
    odd_terms = sum(z[u]-int(z[(q-u)//2]==0) for u in units if u%2 and u<=d)
    check(exact+odd_terms <= cap, "all retained terms", n, q, exact, odd_terms, cap)
    early = [v for v in prefix if valuation(v) % 2 and 2*v <= d]
    bases = early + [v//2 for v in singles] + paired
    check(len(set(bases + [2*v for v in bases])) == 2*len(bases), "disjoint costs")
    loss = sum(v not in labels and 2*v not in labels for v in bases)
    lower = prefix_price + len(early) + sum(q-v in labels for v in singles)
    lower += sum(q-v in labels and q-2*v in labels for v in paired)
    check(lower <= cap + loss, "reflected budget", n, q, lower, cap, loss)
    stats["orders"] += 1
    stats["nonprime"] += 2*len(units) != q-1
    stats["beyond"] += 4*d > n
    stats["ties"] += lower == cap + loss
    stats["pair_terms"] += len(paired)
    stats["pair_hits"] += sum(q-v in labels and q-2*v in labels for v in paired)
    stats["clear_shift"] += failures
    stats["ternary"] += ternary


def finite_checks(examples):
    stats = Counter()
    for labels, n in examples.values():
        if n >= 8 and max(labels) <= 9*n//4:
            for d in range(1, 13*n//50+1, 2):
                if 2*n+d not in labels:
                    right(n, 2*n+d, set(labels), stats)
    for n in range(8, 91):
        for d in range(1, 13*n//50+1, 2):
            q = 2*n+d
            h = 9*n//4
            choices = [range(1, n+1), range(2, 2*n+1, 2),
                       range(h-n+1, h+1), range(1, h+1),
                       (v for v in range(1, h+1) if (13*v*v+5*n*v+d) % 113 < 49)]
            for labels in choices:
                right(n, q, set(labels)-{q}, stats)
    for key in ("nonprime", "beyond", "ties", "pair_hits", "paid", "clear_shift", "contacts"):
        check(stats[key] > 0, key)
    print("shifted rows", *sorted(stats.items()))


def escapes():
    """All signed candidates in the outward-shift inequality, including equality."""
    tested = escape = boundary = 0
    for n in range(8, 131):
        hmax = 9*n//4
        for d in range(1, 13*n//50+1, 2):
            q = 2*n+d
            for h in range(1, q//2+1):
                if gcd(q, h) > 1:
                    continue
                for v in range(2*h-2*q, 2*h+q+1, q):
                    if abs(v) > hmax:
                        continue
                    tested += 1
                    if abs(v) <= d:
                        check(h <= d or (-d <= v < 0 and v == 2*h-q), "short escape")
                        continue
                    for e in range(3, 6):
                        for w in range(e*h-4*q, e*h+2*q+1, q):
                            if abs(w) > hmax or v*w >= 0 or (e*n-q)*abs(v) > d*abs(w):
                                continue
                            escape += 1
                            boundary += (e*n-q)*abs(v) == d*abs(w)
                            check((h <= d and v == 2*h) or
                                  (v == 2*h-q and n-d <= h and 4*h <= 3*n and w == 3*h),
                                  "outward contact", n, d, h, v, e, w)
    check(escape and boundary, "outward contacts")
    print("outward lift candidates, escapes, contacts", tested, escape, boundary)


def low_bits():
    cases = 0
    for u, lo, hi, other, minus, plus, extra, double in product((0,1), repeat=8):
        # Include possible extra signed lifts conservatively.
        zz = u+lo+hi+other
        aa = int(not (minus or plus or extra))
        rr = max(0, zz-1)-aa
        if rr < 0 and not u:
            continue
        h = zz-aa
        check(h >= max(lo, hi), "odd reflection")
        if u or double:
            bb = max(0, double+1-1)
            check(h+bb >= minus and h+bb >= plus+hi, "odd group")
        cases += 1
    print("retained odd inequalities", cases)


def capacities():
    for modulus, primes, k, b0, gap0, gap1 in (
            (105, (3,5,7), 57, F(5,44), F(19,12320), F(3,2240)),
            (165, (3,5,11), 85, F(27,148), F(17,3552), F(35,6336))):
        data = json.loads(HERE.joinpath("residues"+str(modulus)+".json").read_text())
        check(len(data) == k and prod(primes) == modulus, "table", modulus)
        r = prod(F(p-1,p) for p in primes)
        theta = prod(F(p-2,p) for p in primes)
        check(4*r-2+2*theta > 0 and 4*r-2-theta < 0, "two slopes")
        check(F(1,12) < b0 <= F(1,4) and 4*(2-4*r+theta)*b0 == theta, "root")
        for b, expected in ((b0,gap0), (F(1,4),gap1)):
            t = b-max(b*F(1,2), (b+F(1,4))*F(1,4))
            base = b*(4*r-2)*F(1,6)+theta*min(b,(F(1,4)-b)*F(1,2))*F(1,3)
            check(base+F(k,8*modulus)*t == expected > 0, "gap", modulus, b)
        for a, c in data:
            check(0 <= a < modulus and 0 <= c < modulus, "bounds")
            check(gcd(1-2*a,modulus) == gcd(1-2*c,modulus) == 1, "left label")
            check(gcd(1-a-c,modulus) > 1 and gcd(a+c,1-a,modulus) == 1, "unused and primitive")
        count = 0
        for q in range(1,4*modulus,2):
            if gcd(q,modulus)>1:
                continue
            inv = pow(2,-1,modulus)
            cols = [Counter() for j0 in range(4)]
            for a, c in data:
                for parity in (1,3):
                    x = q*(a+c)*inv % modulus
                    y = q*(1-a)*inv % modulus
                    x += ((2-x)*pow(modulus,-1,4) % 4)*modulus
                    y += ((parity-y)*pow(modulus,-1,4) % 4)*modulus
                    z, j = x+y, x+2*y
                    u, v = q-2*y, 2*z-q
                    check((u-q*a) % modulus == (v-q*c) % modulus == 0, "inverse")
                    check(gcd(x,y,4*modulus) == 1 and gcd(q-2*x,modulus) > 1, "membership")
                    check(gcd((q-2*u)*(q-2*v),modulus) == 1, "reflected hits")
                    check(x%4 == 2 and j%4 == 0 and y%2 and z%2 and u%4 != v%4, "parity")
                    for output,col in zip((x,y,z,j),cols):
                        col[output % (4*modulus)] += 1
                    count += 1
            check(all(max(col.values()) <= 2 for col in cols), "joint capacity", q)
        print("modulus K r theta b_min endpoint_gaps CRT_rows", modulus, k, r, theta, b0, gap0, gap1, count)


def marginals():
    cases = 0
    for p in (5,7,11,13,17,19,23,29,31,37,41,43):
        for avoid in (0,1):
            cols = [Counter() for _ in range(4)]
            for x, y in product(range(p),repeat=2):
                if not (x or y):
                    continue
                row = (x,y,(x+y)%p,(x+2*y)%p)
                zeros = row.count(0)
                check(zeros <= 1, "kernel lines")
                if avoid:
                    weight = int(not zeros)
                else:
                    weight = p-3 if zeros else p-4
                for v,col in zip(row,cols):
                    col[v] += weight
            for col in cols:
                check(len({col[j] for j in range(avoid,p)}) == 1 and col[1]>0, "marginal")
                check(not avoid or col[0] == 0, "unit marginal")
            cases += 1
    print("primitive marginal tests", cases)


def shear():
    s = F(51,100)
    t = (1-s*F(1,4))*F(16,17)
    check(min(t+s,2*t-s,2*s) > F(201,200), "shear slack")
    check(2+F(5,44)+2*F(1,11) > F(9,4), "height slack")
    stats = Counter()
    for n in (48,100,176,260,420):
        for d in range(1,n//4+1,2):
            if 44*d < 5*n:
                continue
            q = 2*n+d
            a = max(d//2,(4*d+n)//16)
            for u,v in product(range(a+1,d),repeat=2):
                if (u+v)%2 or (q-u)%2:
                    continue
                x,y = (u+v)//2,(q-u)//2
                if gcd(x,y) > 1:
                    continue
                z,j = x+y,x+2*y
                check(2*z-q == v and 2*j-2*q == v-u, "geometry")
                num, den = 100*n*pow(x,-1,y)-51, 100*n*y
                expected = {speed for speed in (x,y,z,2*z,j) if 4*speed <= 9*n}
                observed = set()
                for speed in range(1,9*n//4+1):
                    val = (speed*num) % den
                    ct = n*min(val,den-val)
                    if 200*ct <= 201*den:
                        check(speed in expected, "additional hit", n,d,x,y,speed)
                        stats["contacts"] += ct == den
                    if ct <= den:
                        observed.add(speed)
                check(observed == expected, "exact hits", n,d,x,y,observed,expected)
                stats["primitive"] += 1
                stats["five"] += len(expected) == 5
                stats["three"] += len(expected) == 3
                if x%4 == 2 and y%2 and gcd(q,x*y*z*j)==1:
                    stats["coprime"] += 1
                    for m in (105,165):
                        if gcd(m,q)==1 and gcd(m,(q-2*u)*(q-2*v))==1 and gcd(m,q-2*x)>1:
                            stats[str(m)] += 1
    for key in ("primitive","five","three","coprime","105","165"):
        check(stats[key] > 0, key)
    print("sheared denominators", *sorted(stats.items()))


if __name__ == "__main__":
    finite_checks(controls())
    escapes()
    low_bits()
    capacities()
    marginals()
    shear()
