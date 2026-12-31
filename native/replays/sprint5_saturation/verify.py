"""Exact finite replay of the sprint 5 saturation proof, from the base project root."""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path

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
    """Steps 6–9 with every finite failure explicitly counted."""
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
    paired = [v for v in second if valuation(v) % 2 and 6*v < 3*d+n]
    singles = [v for v in second if not valuation(v) % 2]
    check(all(2*d < 2*v and 4*v < q and 8*v < 3*n for v in paired), n, q, "pair window")
    cap = signed + odds + failures + ternary
    prefix_price = sum(int(q-v in labels)-1 for v in prefix)
    exact = prefix_price + sum(v in labels for v in prefix)
    exact += sum(b[v] for v in second) + sum(r[2*v] for v in paired)
    check(exact <= cap, "retained budget", n, q, exact, cap)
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


def bitlaw():
    primes = (3, 5, 7, 11)
    modulus = prod(primes)
    full = (1 << len(primes))-1
    def mask(x):
        return sum(1 << j for j, p in enumerate(primes) if x % p == 0)
    masks = [mask(x) for x in range(modulus)]
    families = []
    for row in range(1, 1 << (full+1), 2):
        a = {i for i in range(full+1) if row >> i & 1}
        if all((i ^ (1 << j)) in a for i in a for j in range(4) if i >> j & 1):
            families.append(a)
    check(len(families) == 167, "nonempty decreasing families")
    factor = prod(F(p*(p-2), (p-1)**2) for p in primes)
    counts = 0
    for bits in range(full+1):
        q = prod(p for j, p in enumerate(primes) if bits >> j & 1)
        pairs = Counter((masks[(q-v) % modulus], masks[(q-2*v) % modulus])
                        for v in range(modulus) if gcd(q, v) == 1)
        den = sum(pairs.values())
        for a in families:
            uncond = F(sum(i in a for i in masks), modulus)
            ua = F(sum(c for (i, j), c in pairs.items() if i in a), den)
            ta = F(sum(c for (i, j), c in pairs.items() if i in a and j in a and j % 2 == 0), den)
            ub = F(sum(i in a and i % 2 == 0 for i in masks), modulus)
            check(ua >= uncond and ub >= F(2,3)*uncond and ta >= uncond*ub*factor > 0, bits, a)
            counts += 1
    print("conditional bit laws", len(families), counts, factor)
    for s, positive in (((3,5), True), ((3,5,13), True), ((3,5,11), False), ((3,5,7), False)):
        r0 = prod(F(p-1,p) for p in s)
        theta = prod(F(p-2,p) for p in s)
        gap = 12*r0+theta-6
        check((gap > 0) == positive, s)
        print("protected primes", s, "gap", gap)
    for d in (F(1,100), F(1,9), F(1,6), F(1,4)):
        width = min(d, F(1,2)*(F(1,3)-d))
        check(6*width >= d and ((6*width == d) == (d == F(1,4))), "width", d)


def tail():
    primes = (3,5,7,11,13,17,19,23,29,31,37,41,43)
    check(set(primes) == {p for p in range(3,44,2) if all(p % j for j in range(2,p))}, "primes")
    loss = F(0)
    norm = 0
    den = prod(primes)
    for bits in product((0,1), repeat=len(primes)):
        mass = prod(1 if bit else p-1 for p, bit in zip(primes, bits))
        norm += mass
        a = prod(p-1 for p, bit in zip(primes, bits) if bit)
        b = prod(p for p, bit in zip(primes, bits) if bit)
        fail = F(1) if 2*a <= b else min(F(1), F(2*a,86*(2*a-b)))
        loss += F(mass,den)*fail
    check(norm == den and loss < F(1,10), "totient tail")
    print("totient tail probability upper bound < ", F(1+(loss*10000).__floor__(),10000))


if __name__ == "__main__":
    finite_checks(controls())
    escapes()
    bitlaw()
    tail()
