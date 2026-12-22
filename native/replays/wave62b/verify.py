"""Exact finite certificates. The six-file replay also runs outside the checkout."""
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def primes(n):
    return [p for p in range(2, n + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def clears(v, p, a, denominator):
    return all(denominator * min(x*a % p, -x*a % p) > p for x in v)


def first(v, bound, denominator):
    return next(((p, a) for p in primes(bound) for a in range(1, p//2 + 1)
                 if clears(v, p, a, denominator)), None)


def cyclic(v, m):
    return len({(x-y) % m for x in v for y in v if x != y}) == len(v)*(len(v)-1)


def sieve(k, bound):
    """Increasing prefixes. Bit j of the difference mask denotes distance j."""
    m = k*k
    tests = [(p, a) for p in primes(bound) for a in range(1, p//2 + 1)]
    masks = [sum(1 << i for i, (p, a) in enumerate(tests) if clears([x], p, a, k))
             for x in range(m+1)]
    # A cyclic lift forbids simultaneous differences j and m-j.
    reverse = [int(format(x, "010b")[::-1], 2) for x in range(1024)]
    width = 10*((m+10)//10)
    def is_cyclic(d):
        rev = 0
        for shift in range(0, width, 10):
            rev = (rev << 10) | reverse[(d >> shift) & 1023]
        return not (d & (rev >> (width-1-m)))

    counts, cycles = Counter(), Counter()
    last, last_cycle, dead = [], [], []
    def visit(v, d, live):
        if len(v) == k:
            p = tests[(live & -live).bit_length()-1][0] if live else 0
            counts[p] += 1
            if not p:
                dead.append(v)
            if p == bound:
                last.append(v)
            if is_cyclic(d):
                cycles[p] += 1
                if p == (37 if k == 7 else 79):
                    last_cycle.append(v)
            return
        lo = v[-1]+1 if v else 1
        free = (1 << (m+2-k+len(v))) - (1 << lo)
        for y in v:
            free &= ~(d << y)
        while free:
            bit = free & -free
            free -= bit
            x = bit.bit_length()-1
            new = d
            for y in v:
                new |= bit >> y
            visit(v+(x,), new, live & masks[x])
    visit((), 0, (1 << len(tests))-1)
    return counts, cycles, last, last_cycle, dead


def closed_cover(v):
    # Certificate at just the claimed threshold, including every touching endpoint.
    arcs = sorted((Fraction(5*j-1, 5*x), Fraction(5*j+1, 5*x))
                  for x in v for j in range(x+1))
    right = Fraction(0)
    for a, b in arcs:
        check(a <= right, "gap in closed cover")
        right = max(right, b)
    check(right >= 1 and min(min(x % 5, -x % 5) for x in v) == 1, "tight fifth")


def sharp():
    a = (1, 3, 4, 14, 22)
    b = (2, 7, 13, 23, 25, 38, 42)
    dead5 = [(1, 3, 4, 12, 16), (1, 3, 4, 12, 18), (1, 3, 9, 12, 19)]
    check(cyclic(dead5[1], 27), "cyclic equality")
    for v in dead5:
        closed_cover(v)
    for v, m in ((a, 25), (b, 49), *[(z, 25) for z in dead5]):
        check(max(v) <= m and len({x-y for x in v for y in v if x > y})
              == len(v)*(len(v)-1)//2, "ordinary Sidon")
    check(cyclic(a, 25) and first(a, 79, 5) == (79, 35), "cutoff 79")
    check(first(b, 53, 7) == (53, 6) and first(b, 29, 8) == (29, 6), "cutoff 53")
    counts, cycles, last, last_cycle, dead = sieve(5, 79)
    check(sum(counts.values()) == 14126 and sum(cycles.values()) == 1500
          and last == last_cycle == [a] and dead == dead5 and not cycles[0], "five")
    counts, cycles, last, last_cycle, dead = sieve(7, 53)
    check(sum(counts.values()) == 2685848 and sum(cycles.values()) == 4802
          and last == [b] and not dead and max(cycles) == 37 and cycles[37] == 4, "seven")
    for v in last_cycle:
        check(cyclic(v, 49) and first(v, 37, 7)[0] == 37, "cyclic cutoff 37")
    print("Sharp cutoffs verified for 14126 and 2685848 ordinary sets, including 1500 and 4802 cyclic sets.")


def lift(s, m, b):
    return tuple((x-b-1) % m + 1 for x in s)


def reflection(s, m):
    k = len(s)
    band = [p for p in primes(2*k) if 6*k <= 5*p and 10*p <= 19*k]
    total = Counter()
    for lo in range(0, m, 4):
        cuts = range(lo, min(m, lo+4))
        lists = {b: {x+b for x in lift(s, m, b)} for b in cuts}
        common = set.intersection(*lists.values())
        union = set.union(*lists.values())
        check(len(union)+len(common) == 2*k, "block changes")
        # Positive-difference energy of the common list, allowing one wrap.
        mult = Counter(x-y for x in common for y in common)
        check(sum(n*n for n in mult.values()) <= 3*k*k, "energy")
        slots = 0
        hit = Counter()
        for p in band:
            holes = set(range(p)) - {x % p for x in union}
            w = Counter(x % p for x in common)
            conv = [sum(w[(j-z) % p] for z in holes) for j in range(p)]
            # Convolution second moment by autocorrelations, no complex numbers.
            rhs = sum(sum(w[i]*w[(i+h) % p] for i in range(p)) *
                      sum((i+h) % p in holes for i in holes) for h in range(p))
            check(sum(x*x for x in conv) == rhs, "moment")
            bad = set()
            for b in cuts:
                v = lift(s, m, b)
                g = sum(clears(v, p, a, k) for a in range(1, p))
                residues = {x % p for x in v}
                exact = sum(u not in residues and -u % p not in residues
                            for u in range(1, p)) if 0 not in residues else 0
                check(g == exact, "adaptive inverse")
                if 0 in residues:
                    total["zero"] += 1
                    continue
                both = sum((2*b-z) % p in holes for z in holes)
                check(both <= g+1 and conv[2*b % p] >= len(holes)-both-(len(union)-len(common)),
                      "reflection defect")
                if 100*g < k:
                    bad.add(b % p)
                    hit[b] += 1
                    total["reflection"] += 1
                else:
                    total["success"] += 1
            slots += len(bad)
        e = sum(hit.values())
        check(e*e <= slots*(e+len(hit)*(len(hit)-1)), "slot packing")
    return total


def taper(s, m):
    # Check convolution without wrap and the common support at small model widths.
    for h in range(1, 8):
        conv = Counter(i+j for i in range(h+1, m-h+1) for j in range(h))
        check(sum(conv.values()) == (m-2*h)*h and min(conv) > h and max(conv) <= m,
              "taper mass and tails")
        check(max(conv.values()) == h and all(conv[i] == h for i in range(2*h, m-h+1)),
              "taper plateau")
        for c in range(0, m, h):
            cuts = range(c, min(m, c+h))
            lists = [{x+b for x in lift(s, m, b)} for b in cuts]
            weight = {x+c: conv[x] for x in lift(s, m, c) if conv[x]}
            check(set(weight) <= set.intersection(*lists), "fixed weighted entries")
            loss = h*len(set.union(*lists)) - sum(weight.values())
            ends = sum(x < 2*h or x > m-h for x in lift(s, m, c))
            moving = sum(x <= h for x in lift(s, m, c))
            check(0 <= loss <= h*(ends+moving), "weight deficit")


def controls():
    # A perfect cyclic difference set and a noncyclic ruler.
    s = (1, 2, 4, 14, 33, 37, 44, 53)
    check(cyclic(s, 57), "perfect differences")
    taper(s, 57)
    total = reflection(s, 57) + reflection((2, 7, 13, 23, 25, 38, 42), 49)
    check(total == {"zero": 97, "reflection": 23, "success": 92}, "all regimes")
    print("Prime-cut regimes", dict(total))
    path = Path(__file__).resolve()
    if len(path.parents) > 2 and (path.parents[2] / "oracle.py").is_file():
        sys.path.insert(0, str(path.parents[2]))
        import oracle
        for v in ((1, 3, 4, 12, 16), (1, 3, 4, 12, 18), (1, 3, 9, 12, 19)):
            check(oracle.exact_L(v)[0] == Fraction(1, 5), "shared oracle")
        for v, _ in oracle.CANONICAL_SETS.values():
            witness = first(v, 4*len(v), len(v))
            if witness:
                p, a = witness
                check(min(oracle.dist_to_int(Fraction(x*a, p)) for x in v) >
                      Fraction(1, len(v)), "canonical rational witness")


if __name__ == "__main__":
    controls()
    sharp()
