"""Optional SAT stress test of the proposed list in README section 2.

Requires python-sat with CaDiCaL 1.9.5 support. No part of the proof
uses a SAT answer. Members are residues 0,...,n-1, variables 1,...,n.
"""

from math import gcd

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def middle(n):
    return set(range(n//3 + 1, n - n//3))


def models(n):
    # The first divisor congruent to 2 mod 3 is necessarily prime.
    p = next((d for d in range(5, n + 1, 3) if n % d == 0), None)
    if p:
        arc = middle(p)
        yield {i for i in range(n) if i % p in arc}
        return

    k = n//3
    arc = middle(n)
    for mask in range(4):
        s = arc.copy()
        if mask & 1:
            s.remove(2*k)
            s.add(k)
        if mask & 2:
            s.remove(k + 1)
            s.add(2*k + 1)
        yield s

    if n % 7 == 0 and n > 7:
        def inner(j):
            return {k + 1 + j, 2*k - j}

        def outer(j):
            return {k - j, 2*k + 1 + j}

        yield (arc - inner(0)) | outer(2)
        yield (arc - inner(1)) | outer(2)
        yield (arc - inner(0) - inner(2)) | outer(0) | outer(2)
        m = n//7
        if m % 7:
            inside = middle(m)
            ends = {m//3, m - m//3}
            yield {i for i in range(n) if i % m in inside or
                   (i % 7 == 0 and i % m in ends)}


def check(n):
    units = [a for a in range(1, n) if gcd(a, n) == 1]
    sets = {frozenset(a*x % n for x in s) for s in models(n) for a in units}
    size = len(next(iter(sets)))
    ordinary = 0
    for s in sets:
        if len(s) != size:
            raise ValueError((n, s))
        triples = [(a, b) for a in s for b in s if (a+b) % n in s]
        if any(gcd(a, b, n) == 1 for a, b in triples):
            raise ValueError((n, s, triples))
        ordinary += not triples

    with Solver(name='cadical195') as solver:
        for a in range(n):
            for b in range(a, n):
                if gcd(a, b, n) == 1:
                    solver.add_clause([-(x+1) for x in {a, b, (a+b) % n}])
        solver.append_formula(CardEnc.atleast(list(range(1, n+1)), size,
                              encoding=EncType.totalizer).clauses)
        # Scale any solution having a unit to contain 1. The list of
        # models is invariant under every such scaling.
        for a in units:
            solver.add_clause([-(a+1), 2])
        # Block each exact solution, leaving all strict supersets eligible.
        for s in sets:
            solver.add_clause([-(x+1) if x in s else x+1 for x in range(n)])
        if solver.solve():
            extra = {x-1 for x in solver.get_model() if 0 < x <= n}
            raise ValueError((n, extra))

    print(n, size, ordinary, len(sets) - ordinary, flush=True)
    return len(sets)


if __name__ == '__main__':
    print('order size ordinary nonordinary')
    ns = [n for n in range(5, 128) if gcd(n, 6) == 1]
    print('Total sets', sum(check(n) for n in ns))
