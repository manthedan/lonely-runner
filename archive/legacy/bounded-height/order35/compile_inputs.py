"""Assemble exact line checks and the three-dimensional separation problem."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import sys


def require(ok):
    if not ok:
        raise ValueError("incomplete certificate")


def read_laws():
    laws = {}
    for row in Path(__file__).with_name("laws.txt").read_text().splitlines():
        p, e, digits, _, *terms = row.split()
        p, e = int(p), int(e)
        require(p in (5, 7) and 0 < e < (1 << p) and (p, e) not in laws)
        require([i for i in range(p) if e >> i & 1] == list(map(int, digits.split(","))))
        v = [tuple(map(F, term.split(":"))) for term in terms]
        require(len(v) > 0)
        for a, b in v:
            require(0 <= a <= 1 and 0 <= b <= F(1, 3))
        laws[p, e] = v
    for p in (5, 7):
        seen = set()
        for prime, e in laws:
            if p != prime:
                continue
            require(e not in seen)
            for t in range(1, p):
                seen.add(sum(1 << (i*t % p) for i in range(p) if e >> i & 1))
        require(seen == set(range(1, 1 << p)))
    return laws


def numbers(v):
    v = list(map(F, v))
    m = lcm(*(r.denominator for r in v))
    return [int(m*r) for r in v] + [m]


def line_checks(laws, stream):
    print(len(laws), file=stream)
    for (p, e), v in laws.items():
        print(p, 35//p, e, len(v), file=stream)
        for pair in v:
            print(*numbers(pair), file=stream)


def options(laws):
    groups = defaultdict(list)
    for (p, e), v in laws.items():
        groups[(p, e & 1, e.bit_count()-(e & 1))].append(v)

    choices = []

    def register(branches):
        key = tuple(sorted(set(tuple(sorted(set(branch))) for branch in branches)))
        require(key and all(key))
        if key not in choices:
            choices.append(key)
        return 1 << choices.index(key)

    # The expected prices under Haar and under Haar conditioned to be a
    # unit at 5, at 7, or at both. The unconditioned price is centered.
    base = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    atom = [register([[u]]) for u in base]
    line = {}
    for p in (5, 7):
        q = 35//p
        i, j = (1, 2) if p == 5 else (2, 1)
        for h, k in product(range(2), range(1, p)):
            def vector(a, b):
                return tuple(-(p*a-1)*r + p*(b-a)*F(q-1, q)*(s-t)
                             for r, s, t in zip(base[i], base[j], base[3]))

            def zero_line(a):
                return tuple(s+(p*a-1)*(s-t) for s, t in zip(base[j], base[3]))

            v = groups[p, h, k]
            line[p, 0, h, k] = register([[vector(a, b) for a, b in V] for V in v])
            line[p, 1, h, k] = register([[zero_line(a) for a, b in V if a == b] for V in v])
        for fixed, h in product(range(2), repeat=2):
            line[p, fixed, h, 0] = 0
    return choices, atom, line


def patterns(atom, line):
    totals = {}
    # e nonzero first coordinates meeting the zero column, f nonzero
    # second coordinates meeting the zero row. Maximal inner degrees
    # a,b in the six columns and c,d in the four rows.
    for e, f in product(range(5), range(7)):
        for a,b,c,d in product(range(5), range(5), range(7), range(7)):
            if (not e and d) or (e == 4 and c) or (not f and b) or (f == 6 and a):
                continue
            k = min(i*c+j*d+(6-f)*min(a,4-i-j)+f*min(b,4-i-j)
                    for i in (0,4-e) for j in (0,e))
            for h in range(2):
                m = line[5,0,0,a] | line[5,0,1,b] | line[7,0,0,c] | line[7,0,1,d]
                m |= line[5,1,h,e] | line[7,1,h,f]
                for bit, n in zip(atom, (k,f,e,h)):
                    if n:
                        m |= bit
                if m and k + e + f + h:
                    totals[m] = max(totals.get(m,0), k+e+f+h)
    keep = {}
    for m,t in sorted(totals.items(),key=lambda pair:(-pair[1],pair[0].bit_count())):
        if not any((m & other) == other for other in keep):
            keep[m] = t
    require(max(keep.values()) == 35)
    return keep


def dense_price(w):
    a, b, c, d = w
    t = 24*a+6*b+4*c+d
    return (F(28*(d-c),t), F(30*(d-b),t), F(24*(b+c-d-a),t))


def separation(laws, stream):
    choices, atom, line = options(laws)
    pat = patterns(atom, line)
    extras = [(33,(5,9,12,22)),(35,(10,19,23,44))]
    print(len(choices), len(pat), len(extras), file=stream)
    for branches in choices:
        print(len(branches), file=stream)
        for support in branches:
            print(len(support), file=stream)
            for v in support:
                print(*numbers(v), file=stream)
    for mask, cap in pat.items():
        print(mask, cap, file=stream)
    for k, w in extras:
        print(k, *numbers(dense_price(w)), file=stream)


if __name__ == "__main__":
    data = read_laws()
    with open(sys.argv[1], "w") as out:
        line_checks(data, out)
    with open(sys.argv[2], "w") as out:
        separation(data, out)
