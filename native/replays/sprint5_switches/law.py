"""Boolean clauses for simultaneous index multiplications."""
from fractions import Fraction as F
from collections import defaultdict


def check(test, *details):
    if not test:
        raise ValueError(details)


def cells(n, multiplier):
    """Positive-length clauses (required, forbidden) with their exact total mass.

    Use either a common multiplier or a dict on any subset of the open upper half.
    """
    check(type(n) is int and n >= 3)
    sites = range(n//2+1, n)
    if type(multiplier) is int:
        check(multiplier >= 2)
        multiplier = {i: multiplier for i in sites}
    check(all(type(i) is int and i in sites and type(k) is int and k >= 2
              for i,k in multiplier.items()))
    speeds = [(0, j, j) for j in range(1,n)] + [(1, j, j*k) for j,k in multiplier.items()]
    events = defaultdict(list)
    active = [set(), set()]
    for phase, j, v in speeds:
        active[phase].add(j)
        for b in range(v):
            events[F(n*b+1, n*v)].append((phase,j,False))
            events[F(n*(b+1)-1, n*v)].append((phase,j,True))
    events[F(1)]
    previous = F(0)
    weights = defaultdict(F)
    bad = n-1-len(multiplier)
    for t in sorted(events):
        if bad == 0:
            A, B = active
            check(1 <= len(A) <= 2)
            if A.isdisjoint(B):
                weights[tuple(sorted(A)),tuple(sorted(B))] += t-previous
        for phase, j, enter in events[t]:
            if enter:
                active[phase].add(j)
            else:
                active[phase].remove(j)
            if phase == 0 and j not in multiplier:
                bad += 1 if enter else -1
        previous = t
    return dict(weights)


def evaluate(weights, removed):
    removed = set(removed)
    return sum((w for (A,B),w in weights.items()
                if removed.issuperset(A) and removed.isdisjoint(B)), F(0))


def coefficient(weights, indices):
    indices = set(indices)
    return sum((w*(-1)**(len(indices)-len(A)) for (A,B),w in weights.items()
                if set(A) <= indices <= set(A).union(B)), F(0))


def cap(k):
    check(type(k) is int and k >= 2)
    return 2+(2 if k == 3 else k//2)
