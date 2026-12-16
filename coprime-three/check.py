"""Exact finite checks for the theorem on coprime sums at up to three primes.

Run python3 -IB check.py in the directory of the paper. This uses Python
3.10 or later and only the standard library. The matching search order
is a convenience. Every successful witness is independently recounted.
"""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path


def rectangles(p, q, r, s):
    """Highest score and mandatory positions in a p by q rectangle.

    Coordinates before centering are 0,...,p-1 and 0,...,q-1.
    Column r and row s are the two zero coordinates.
    """
    options = range(1 << p)
    regular = [v for v in options if not v & (v << 1)]
    current = {0: (0, 0)}
    for row in range(q):
        following = {}
        for new in (options if row == s else regular):
            old_legal = [
                (score, mask) for old, (score, mask) in current.items()
                if not (new & (old << 1)) and not (new & old & ~(1 << r))
            ]
            best = max(score for score, _ in old_legal)
            forced = -1
            for score, mask in old_legal:
                if score == best:
                    forced &= mask
            following[new] = (best + new.bit_count(), forced | (new << (p * row)))
        current = following
    n = max(score for score, _ in current.values())
    intersection = -1
    for score, mask in current.values():
        if score == n:
            intersection &= mask
    return n, {(i-r, j-s) for i in range(p) for j in range(q)
               if intersection & (1 << (i+p*j))}


def demand_supply(n):
    bad = [j for j in range(n) if gcd(j, n) > 1]
    demand = set(range(n)) - set(bad)
    for j, k in zip(bad, bad[1:]+[n]):
        if k-j == 4:
            demand.remove(j+2)
    supply = {j for j in range(n)
              if gcd(j, n) > 1 or gcd((j-1)*(j+1), n) == 1}
    return demand, supply


def find(n, d, demand, supply, seed, target):
    """Try a deterministic order, rerouting the unit demands as needed."""
    edges = {(min(i, j), max(i, j)) for i in supply if gcd(i, d, n) == 1
             for j in ((i+d) % n, (d-i) % n) if j in supply}
    ordered = sorted(edges)
    if seed:
        state = seed
        for k in range(len(ordered)-1, 0, -1):
            state = (1664525 * state + 1013904223) % (1 << 32)
            j = state % (k+1)
            ordered[k], ordered[j] = ordered[j], ordered[k]
    assigned = [-1]*n
    left = [2]*n
    adjacent = [[(i-1) % n, (i+1) % n] for i in range(n)]

    def allocate(i, seen):
        if i in seen:
            return False
        seen.add(i)
        for j in adjacent[i]:
            if j not in supply:
                continue
            if left[j]:
                left[j] -= 1
                assigned[i] = j
                return True
            for other in adjacent[j]:
                if assigned[other] == j and allocate(other, seen):
                    assigned[i] = j
                    return True
        return False

    for i in sorted(demand):
        assert allocate(i, set())
    chosen = []
    for edge in ordered:
        for _ in range(2):
            saved = assigned.copy(), left.copy()
            for j in edge:
                if left[j]:
                    left[j] -= 1
                elif not any(assigned[i] == j and allocate(i, set()) for i in adjacent[j]):
                    assigned, left = saved
                    break
            else:
                chosen.append(edge)
                if len(chosen) == target:
                    return chosen, assigned
                continue
            break
    return None


def check(n, d, target=18):
    demand, supply = demand_supply(n)
    for seed in range(2000):
        result = find(n, d, demand, supply, seed, target)
        if result is not None:
            break
    assert result is not None, (n, d)
    # Recheck every requirement on the final witness independently.
    chosen, assigned = result
    assert len(chosen) == target
    used = Counter()
    for i in demand:
        j = assigned[i]
        assert j in supply and (j-i) % n in (1, n-1)
        used[j] += 1
    for i, j in chosen:
        assert i in supply and j in supply
        assert d in {(i+j) % n, (i-j) % n, (j-i) % n}
        assert gcd(i, j, n) == 1
        used[i] += 1
        used[j] += 1
    assert max(used.values()) <= 2
    return seed


def coverage():
    """Read the tables in Section 6.7 and check every covering count."""
    parts = Path(__file__).with_name('type-III.md').read_text(encoding="utf-8").split(
        '    A                     B\n')
    assert len(parts) == 3
    for p, part in zip((7, 13), parts[1:]):
        tables = part.split('\n\n', 1)[0]
        assert len(tables.splitlines()) == p
        for n in (13, 19, 25):
            cover = [[0]*n for _ in range(p)]
            for a, line in enumerate(tables.splitlines()):
                left, right = line.split()
                for seq in [left, right]:
                    assert len(seq) == 19 and seq[5] == seq[11]
                for kind, seq in enumerate((left, right)):
                    for b, letter in enumerate(seq[:6]+seq[6:12]*((n-13)//6)+seq[12:]):
                        w = int(letter)
                        if not w:
                            continue
                        assert (a+kind) % p and (b+1-kind) % n
                        for i, j in [(a, b), (a+kind, b+1-kind), (a+1, b+1)]:
                            cover[i % p][j % n] += w
            for a, row in enumerate(cover):
                assert row[0] == 3*int(a in (1, p-1))
                assert set(row[1:]) == {5 if a in (0, 1, p-1) else 2}
            print('Checked coverage at', p, 'x', n)


def pairs_19():
    """Check the weights for the nineteen-row estimate in Section 6.4."""
    text = Path(__file__).with_name("type-III.md").read_text(encoding="utf-8")
    entry = "    4 1 4"
    weights = entry + text.split(entry, 1)[1].split("\n\n", 1)[0]
    terms = [int(t) for t in weights.split()]
    assert len(terms) % 3 == 0
    total = [0] * 16
    distances = [0] * 10
    for i, j, w in zip(*[iter(terms)] * 3):
        assert 0 <= j < i <= 14 and w >= 0
        for a in (i, i+1, j, j+1):
            total[a] += w
        distances[min(i-j, 19-i+j)] += w
    assert total == [25, 29] + [33]*12 + [29, 25]
    assert distances == [0] + [14]*9
    print("Checked all nine distances modulo 19.")


def high_unit():
    """Verify the small maximum in Section 6.5 with exact fractions."""
    w = Fraction(6 * 12 * 18, 5)
    best = max(((1+2*(a+b+c))/w
                + min(1, 4*a*b*c/w)*sum(Fraction(1, i) for i in (a, b, c)),
                (a,b,c))
               for a in range(2, 4) for b in range(2, 7) for c in range(2, 10))
    assert best == (Fraction(1271, 1296), (2, 4, 9))
    print("Checked high-label maximum", best[0])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Please run without -O so assertions are enabled.")
    coverage()
    pairs_19()
    high_unit()
    for p, q, r, s, expected in [(7, 13, 1, 11, 31), (7, 11, 1, 1, 26),
                                 (11, 11, 1, 1, 41)]:
        best, forced = rectangles(p, q, r, s)
        assert best == expected
        if q == 13:
            assert {(2, -2), (4, -4)} <= forced
        print(p, q, best, len(forced))
    for anchor in range(39):
        check(77, anchor, 8)
    print('All 39 eight-pair matchings verified.')
    count = 0
    for q in (13, 17, 19, 23, 29, 31, 37, 41, 43):
        n = 7*q
        maxseed = max(check(n, d) for d in range(n//2+1))
        count += n//2+1
        print('N', n, 'largest seed', maxseed)
    print('All', count, 'eighteen-pair matchings verified.')

    extra = 0
    for q in (13, 19, 31, 37, 43):
        n = 7*q
        if q == 13:
            bad = [j for j in range(n) if gcd(j, n) > 1]
            labels = {min(d, n-d) for j, k in zip(bad, bad[1:]+[n])
                      if k-j in (2, 4) for d in (j, k)}
        else:
            labels = range(n//2+1)
        for d in labels:
            check(n, d, 20)
            extra += 1
    print('All', extra, 'additional twenty-pair matchings verified.')
