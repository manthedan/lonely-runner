"""Exact example for the printed note. Uses only the included project oracle and stdlib.
Check every binary assignment independently by two methods. Then reconstruct the
entire change of the even example up to endpoints from four specified intervals.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[2].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N


def check(condition, *data):
    if not condition:
        raise ArithmeticError(data)


def sweep(n, speeds):
    """Sweep all ordered endpoints once, maintaining the speeds active between them."""
    events = defaultdict(list)
    for v in sorted(speeds):
        for k in range(v + 1):
            left = max(F(0), F(n*k-1, n*v))
            right = min(F(1), F(n*k+1, n*v))
            events[left].append((True, v))
            events[right].append((False, v))
    active = set()
    start = F(0)
    for stop, changes in sorted(events.items()):
        if stop > start:
            yield frozenset(active), start, stop
        for entering, v in changes:
            if entering:
                check(v not in active, v, stop)
                active.add(v)
            else:
                active.remove(v)
        start = stop
    check(start == 1 and not active, n)


def reflected(q, h, a, b):
    lo, hi = F(42*h+a, 42*q), F(42*h+b, 42*q)
    return [(lo, hi), (1-hi, 1-lo)]


def coalesce(pieces):
    result = []
    for a, b in sorted(pieces):
        if result and result[-1][1] == a:
            result[-1] = (result[-1][0], b)
        else:
            result.append((a, b))
    return result


def compare(step):
    n = 42
    q = tuple(n - step*i for i in range(1, 6))
    original = set(range(1, n))
    fixed = original.difference(q)
    menu = {t*v for v in q for t in (2, 3)}
    check(len(menu) == 10 and min(menu) >= n)
    unchanged_doubles = {2*v for v in q[1:]}
    covered_by = Counter()
    added, removed = [], []
    for hits, left, right in sweep(n, original | menu):
        if not fixed.isdisjoint(hits):
            continue
        covered_by[hits.intersection(menu)] += right-left
        if not unchanged_doubles.isdisjoint(hits):
            continue
        was_bad, now_bad = 2*q[0] in hits, 3*q[0] in hits
        if was_bad and not now_bad:
            added.append((left, right))
        if now_bad and not was_bad:
            removed.append((left, right))
    prices = {}
    for bits in product((2, 3), repeat=5):
        insertions = {t*v for t, v in zip(bits, q)}
        whole = fixed.union(insertions)
        check(len(whole) == n-1 and original.isdisjoint(insertions))
        score = sum((w for s, w in covered_by.items() if s.isdisjoint(insertions)), F(0))
        check(score == exact_p_N(whole, n), q, bits)
        prices[bits] = score
    all_double = (2, 2, 2, 2, 2)
    one_triple = (3, 2, 2, 2, 2)
    delta = prices[one_triple] - prices[all_double]
    new = sum((b-a for a, b in added), F(0))
    gone = sum((b-a for a, b in removed), F(0))
    check(delta == new-gone, delta)
    check(len(prices) == 32 and min(prices.values()) > 0)
    best = [s for s, p in prices.items() if p == min(prices.values())]
    if step == 1:
        check(best == [all_double] and delta == F(34523, 33131280))
    else:
        check(best == [one_triple] and delta == -F(89, 257040))
        check((new, gone) == (F(1, 5040), F(1, 1836)))
        check(coalesce(added) == reflected(40, 13, F(1, 3), F(1, 2)))
        check(coalesce(removed) == reflected(34, 15, F(1, 2), F(8, 9)))
    print("Omitted", q, "unique best multipliers among 32", best[0])
    print("Before", prices[all_double], "after", prices[one_triple])
    print("Admitted", new, "excluded", gone, "change", delta)


if __name__ == "__main__":
    compare(1)
    compare(2)
    print("Checked 64 full races and the four changed intervals up to endpoints.")
