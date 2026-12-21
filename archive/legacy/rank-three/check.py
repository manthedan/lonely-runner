"""Finite stress tests for the proof notes. Python >=3.10, standard library only."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise, product
from math import comb, factorial
from random import Random

rng = Random(261217)


def binom(n, k):
    return comb(n, k) if n >= 0 else (-1) ** k * comb(k - n - 1, k)


def compositions(total, n, limit):
    if n == 1:
        if total <= limit:
            yield (total,)
        return
    for x in range(max(0, total - (n - 1) * limit), min(total, limit) + 1):
        for rest in compositions(total - x, n - 1, limit):
            yield (x,) + rest


def missing_coefficient(counts, p):
    # Directly expand products after each possible deletion. Final entry is vertical.
    for omitted, times in enumerate(counts):
        if not times:
            continue
        want = p - 1 - counts[p] + (omitted == p)
        poly = [1] + [0] * want
        for c, m in enumerate(counts[:p]):
            for _ in range(m - (omitted == c)):
                for k in range(want, 0, -1):
                    poly[k] = (poly[k] + c * poly[k - 1]) % p
        if poly[want]:
            return False
    return True


def wronskians():
    checked = 0
    exceptional = 0
    for p in (2, 3, 5):
        for m in compositions(3 * p - 1, p + 1, 2 * p - 2):
            if m[-1] >= p:
                continue
            checked += 1
            missing = missing_coefficient(m, p)
            predicted = sum(x >= p + 1 for x in m[:-1]) == 2
            # The converse follows by expanding the two pth powers in the product.
            assert missing == predicted, (p, m, missing)
            exceptional += missing
    print(
        "All slope multiplicity lists for p = 2, 3, 5:",
        checked,
        "with all degree-(3p-2) coefficients missing:",
        exceptional,
    )


def sums_table(y, p):
    result = [(0, 0)]
    for a, b in y:
        result += [((c + a) % p, (d + b) % p) for c, d in result]
    return result


def projective_forms(p):
    return [(1, k) for k in range(p)] + [(0, 1)]


def linear_lift(y, p):
    # Solve for the linear labels, and simultaneously test all possible
    # nonzero mod-p functionals for a lift modulo p^2 by Gaussian elimination.
    n = len(y)
    forms = projective_forms(p)
    counts = [sum((u * a + v * b) % p == 0 for a, b in y) for u, v in forms]
    assert max(counts) <= 2 * p - 2
    partial = sums_table(y, p)
    basis = {}
    possible = set(range(len(forms)))
    for mask, s in enumerate(partial[1:], 1):
        if s != (0, 0):
            continue
        row = [(mask >> i) & 1 for i in range(n)]
        a = sum(bit * t[0] for bit, t in zip(row, y)) // p
        b = sum(bit * t[1] for bit, t in zip(row, y)) // p
        row += [(-u * a - v * b) % p for u, v in forms]
        for i in range(n):
            if row[i] == 0:
                continue
            if i in basis:
                row = [(r - row[i] * c) % p for r, c in zip(row, basis[i])]
            else:
                inv = pow(row[i], -1, p)
                basis[i] = [(r * inv) % p for r in row]
                break
        else:
            possible.difference_update(j for j, b in enumerate(row[n:]) if b)
        if len(basis) == n - 2 and not possible:
            break
    assert len(basis) == n - 2, (p, y, len(basis))
    if possible:
        assert n - max(counts) <= 2 * p - 2, (p, y, counts, possible)
    return bool(possible)


def check_lifts():
    checked = 0
    lifts = 0
    for p in (2, 3, 5):
        columns = list(product(range(p), repeat=2))[1:]
        forms = projective_forms(p)
        n = 3 * p - 1
        if p < 5:
            lists = combinations_with_replacement(columns, n)
        else:
            lists = [rng.choices(columns, k=n) for _ in range(100)]
        for y in lists:
            if any(
                sum((u * a + v * b) % p == 0 for a, b in y) > 2 * p - 2
                for u, v in forms
            ):
                continue
            lifts += linear_lift(y, p)
            checked += 1
        if p >= 3:
            y = [(1, 0)] * (p - 1) + [(p - 1, 0)] * (p - 1)
            y += [(0, 1)] * (p - 1) + [(0, p - 1)] * 2
            assert linear_lift(y, p)
            checked += 1
            lifts += 1
    print(
        "Tuples for linear-label rank and p^2 lifts:",
        checked,
        "admitting a nontrivial lift:",
        lifts,
    )


def check_fibers():
    checked = 0
    for p in (3, 5, 7, 11, 13, 17):
        for h in range(p + 1, 2 * p - 1):
            for trial in range(15):
                if trial == 0:
                    a = [1] * (p - 1) + [p - 1] * (h - p + 1)
                    g = [1] * (p - 1) + [-1] * (h - p + 1)
                    lam = 1
                else:
                    lam = rng.randrange(1, p)
                    a = [rng.randrange(1, p) for _ in range(h)]
                    g = [lam * u + p * rng.randrange(p) for u in a]
                # DP computes signed counts of the lifted residues. A separate
                # set records existence even when signed coefficients cancel.
                counts = {0: 1}
                for x in g:
                    previous = counts.copy()
                    for residue, count in previous.items():
                        key = (residue + x) % (p * p)
                        counts[key] = counts.get(key, 0) - count
                w = [0] * p
                fibers = [set() for _ in range(p)]
                for residue, mass in counts.items():
                    t = residue * pow(lam, -1, p) % p
                    fibers[t].add(residue)
                    w[t] = (w[t] + mass * (residue // p)) % p
                degree = 2 * p - 1 - h
                assert all(w[t] == 0 for t in range(p) if len(fibers[t]) == 1)
                assert sum(len(f) == 1 for f in fibers) <= degree
                for _ in range(degree):
                    w = [(y - x) % p for x, y in pairwise(w)]
                leading = comb(p - 1, h - p) * factorial(h - p) * comb(h, p) * lam**p
                for x in a:
                    leading *= x
                assert set(w) == {factorial(degree) * leading % p}
                assert w[0]
                checked += 1
    print("Fiber-polynomial leading coefficients:", checked)


def test_cancel(y, p, weights):
    """Check all Boolean monomials at all permitted binomial degrees."""
    n = len(y)
    d = len(y[0])
    top = n - d * (p - 1) - 1
    checks = 0
    for j in range(top + 1):
        entries = [0] * (1 << n)
        for mask, f in weights.items():
            entries[mask] = (-1) ** mask.bit_count() * binom(f, j)
        # Upper zeta transform. At mask R this sums over every superset.
        for i in range(n):
            step = 1 << i
            for first in range(0, 1 << n, 2 * step):
                for a in range(first, first + step):
                    entries[a] += entries[a + step]
        for mask, val in enumerate(entries):
            if mask.bit_count() + j <= top:
                assert val % p == 0, (p, n, j, mask, val)
                checks += 1
    return checks


def subset_sums(values):
    out = [0]
    for x in values:
        out += [s + x for s in out]
    return out


def check_cancellation():
    checks = 0
    cases = 0
    for p in (2, 3, 5):
        for n in (2 * p - 1, 2 * p, 2 * p + 2):
            y = [(rng.randrange(1, p),) for _ in range(n)]
            totals = subset_sums([x[0] for x in y])
            labels = subset_sums([rng.randrange(-9, 10) for _ in range(n)])
            weights = {i: labels[i] for i, s in enumerate(totals) if s % p == 0}
            checks += test_cancel(y, p, weights)
            cases += 1
        for _ in range(2):
            n = 3 * p - 1
            y = rng.choices(list(product(range(p), repeat=2))[1:], k=n)
            labels = subset_sums([rng.randrange(-9, 10) for _ in range(n)])
            weights = {
                i: labels[i] for i, t in enumerate(sums_table(y, p)) if t == (0, 0)
            }
            checks += test_cancel(y, p, weights)
            cases += 1
            # A single false lift by p on a zero row must break the degree-p test.
            row = min(set(weights) - {0})
            weights[row] += p
            assert (
                sum((-1) ** i.bit_count() * binom(s, p) for i, s in weights.items()) % p
                != 0
            )
        if p >= 3:
            # Outside correction is deliberately nonlinear. Only congruence
            # modulo p is used in this branch of the factorization.
            h = 2 * p - 2
            y = [(rng.randrange(1, p), 0) for _ in range(h)]
            y += [(rng.randrange(p), rng.randrange(1, p)) for _ in range(p + 1)]
            labels = subset_sums([rng.randrange(-9, 10) for _ in y])
            corrections = [0] + [
                p * rng.randrange(-7, 8) for _ in range((1 << (p + 1)) - 1)
            ]
            weights = {
                i: labels[i] + corrections[i >> h]
                for i, t in enumerate(sums_table(y, p))
                if t == (0, 0)
            }
            checks += test_cancel(y, p, weights)
            cases += 1
    print("Weighted binomial/Boolean monomial checks:", checks, "on", cases, "tuples")


def walk_lift():
    """Nontrivial synthetic examples of the cycle correction in lifting.md."""
    checked = 0
    for p in (17, 31, 101):
        e = p * 1000003
        width = (p + 3) // 4
        for _ in range(10):
            chars = [rng.randrange(1, p) * e // p for _ in range(2)]
            theta = [F(c) + F(rng.randrange(1, 8), p) for c in chars]
            cycles = set()
            walks = []
            for _ in range(15):
                g = (0, 0)
                stack = [(0, 0)]
                edges = []
                records = []
                for _ in range(3 * p):
                    delta = tuple(rng.randint(-p // 2 + 1, p // 2) for _ in range(2))
                    nxt = tuple((a + b) % p for a, b in zip(g, delta))
                    drift = rng.randint(-2, 2)
                    u = drift - sum(w * (t - c) for w, t, c in zip(delta, theta, chars))
                    records.append((delta, u, drift))
                    edges.append(
                        tuple(
                            w + a % width - b % width for w, a, b in zip(delta, g, nxt)
                        )
                    )
                    state = tuple(x // width for x in nxt)
                    if state in stack:
                        first = stack.index(state)
                        z = tuple(sum(a) for a in zip(*edges[first:]))
                        assert all(c % p == 0 for c in z)
                        assert all(abs(c) <= 16 * p for c in z)
                        cycles.add(z)
                        stack = stack[: first + 1]
                        edges = edges[:first]
                    else:
                        stack.append(state)
                    g = nxt
                walks.append(records)
            rows = sorted(cycles - {(0, 0)})
            x, y = rows[0]
            z, w = next((a, b) for a, b in rows if x * b - y * a)
            det = x * w - y * z

            def small(i, j, theta=theta, e=e):
                return (i * theta[0] + j * theta[1] + e // 2) % e - e // 2

            a, b = small(x, y), small(z, w)
            correction = ((w * a - y * b) / det, (x * b - z * a) / det)
            for i, j in rows:
                assert i * correction[0] + j * correction[1] == small(i, j)
            for sequence in walks:
                for delta, u, drift in sequence:
                    assert sum(x * y for x, y in zip(delta, correction)) + u == drift
                    checked += 1
    print("Signed edges verified after cycle correction:", checked)


def critical_examples():
    # The extremal basis tuple has length pq+2p-3. Adding any term produces
    # a zero sum, and all coefficients through e-p then vanish over F_p.
    cases = 0
    for p in (2, 3, 5, 7):
        for q in (1, 2, 4, 7, 11):
            e = p * q
            top = e - p
            stock = [(i, (-1) ** i * comb(e - 1, i)) for i in range(0, e, p)]
            base = [sum(c * comb(i, j) for i, c in stock) % p for j in range(top + 1)]
            assert not any(base[:-1])
            assert base[-1] == (-1) ** (q - 1) % p
            for t in range(e):
                extra = [
                    (i + t, (-1) ** (i + 1) * comb(e - 1, i))
                    for i in range(-t % p, e, p)
                ]
                # The other two basis coordinates contribute 1 mod p for every
                # choice of the added term since (-1)^i binom(p-1,i)=1 mod p.
                for j in range(top + 1):
                    assert (base[j] + sum(c * comb(i, j) for i, c in extra)) % p == 0
                assert any(i % e == 0 for i, _ in extra)
                cases += p * p
    print("Critical extensions of basis tuples:", cases)


if __name__ == "__main__":
    wronskians()
    check_lifts()
    check_fibers()
    check_cancellation()
    walk_lift()
    critical_examples()
    print("All finite checks passed.")
