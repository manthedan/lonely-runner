"""Exact finite checks for sparse dilations and the horizontal test."""

from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def winner(W, v, n):
    return not any(w < v and (n * w) % v == 0 for w in W)


def incidences(W, p):
    out = {}
    for v in W:
        for n in range(p * v):
            if winner(W, v, n):
                center = F(n, p * v)
                assert center not in out
                out[center] = (v, n)
    return out


def check_overlap():
    primes = (2, 3, 5, 7, 11)
    lists = [tuple(i for i in range(1, 9) if m >> (i - 1) & 1) for m in range(1, 256)]
    lists.extend([(6, 10, 15, 21, 22, 30), (2, 3, 6, 15, 30, 42, 66)])
    found = 0
    cases = 0
    losses = 0
    for W in lists:
        a = {p: incidences(W, p) for p in primes}
        delta = {}
        for p in primes:
            delta[p] = sum(
                F(winner(W, v, n) - winner(W, v, p * n), v) for v in W for n in range(v)
            )
            assert delta[p] >= 0
        assert sum(delta[p] / p for p in primes) ** 2 <= len(W) ** 2 * sum(
            F(1, p) for p in primes
        )
        overlap = {}
        for p, q in combinations(primes, 2):
            cases += 1
            hit = F(0)
            for t in a[p].keys() & a[q].keys():
                v, n = a[p][t]
                w, ell = a[q][t]
                assert q * w * n == p * v * ell
                if w < v:
                    assert not winner(W, v, q * n)
                elif v < w:
                    assert not winner(W, w, p * ell)
                else:
                    assert n % p == 0
                hit += F(1, max(p * v, q * w))
                found += 1
            assert hit <= delta[p] + delta[q] + F(len(W), p)
            overlap[p, q] = hit
        for pset in (primes[:3], primes):
            candidates = {}
            for p in pset:
                for t, (v, n) in a[p].items():
                    candidates.setdefault(t, []).append(p * v)
            loss = sum(
                sum(F(1, x) for x in labels) - F(1, min(labels))
                for labels in candidates.values()
            )
            assert loss <= sum(overlap[e] for e in combinations(pset, 2))
            losses += 1
    print(
        f"{len(lists):,} lists, {cases:,} prime pairs, {found:,} common centers, {losses:,} union losses"
    )


def check_orientation():
    rows = 0
    for p in (2, 3, 5, 7):
        for d in (1, 2, 3):
            for row in product(range(p), repeat=d + 1):
                if not row[-1]:
                    continue
                for v in range(p):
                    n = (v * row[-1]) % p
                    assert (n == 0) == (v == 0)
                    rows += 1

    gaps = 0
    for p in (1, 2, 3, 5, 7, 11):
        for h in (F(101, 100), F(102, 100)):
            for drift in (F(-1, 400), F(0), F(1, 400)):
                for shear in (F(-1, 2200), F(0), F(1, 2200)):
                    for m in range(-10, 11):
                        error = h * F(m, p) + shear
                        assert (abs(p * error + drift) <= 1) == (m == 0)
                        gaps += 1
    print(f"{rows:,} vertical residues, {gaps:,} gap checks")


def check_turnover():
    passed = 0
    for x, u, v, t in product(range(20), repeat=4):
        if u > x or not x or x - u + v + t < 1:
            continue
        assert u <= x - 1 + u * (v + t)
        passed += 1
    print(f"{passed:,} departure inequalities")


if __name__ == "__main__":
    check_overlap()
    check_orientation()
    check_turnover()
