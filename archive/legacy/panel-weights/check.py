"""Exact residue, transport, and recovery checks for Panel Weights."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def primes():
    """Deactivating in increasing order, including a proper subset of digits."""
    actions = prefixes = branches = 0
    for mods in ((2, 3, 5, 7), (4, 3, 25), (8, 9, 5), (9, 25)):
        base = tuple(next(p for p in (2, 3, 5, 7) if m % p == 0) for m in mods)
        length = prod(mods)
        for active in product((0, 1), repeat=len(base)):
            law = [F(1) for _ in range(length)]
            bias = F(1)
            done = []
            for m, p, a in zip(mods, base, active):
                if not a:
                    continue
                actions += 1
                done.append(p)
                bias *= F(p, p - 1)
                out = [F() for _ in law]
                from_nonunit = [F() for _ in law]
                for i, w in enumerate(law):
                    if i % p:
                        out[i] += w
                    else:
                        for k in range(m):
                            j = (i + k * (length // m)) % length
                            if j % p:
                                branches += 1
                                out[j] += w / (m - m // p)
                                from_nonunit[j] += w / (m - m // p)
                for j, w in enumerate(out):
                    prefixes += 1
                    assert w == bias * all(j % r for r in done)
                    assert from_nonunit[j] * p == w
                law = out
    print("deactivation, density tests, branches", actions, prefixes, branches)


def crossing():
    """(12) and (13) at the chosen prime of the partner, modulo q^2."""
    tests = successes = inverse = higher = signed = 0
    for q, e in product((3, 5, 7, 11), (1, 2)):
        m = q**e
        for g, u, p in product((1, 2, 4), (-8, -2, 1, 2, 8), (13, 17)):
            gamma = m * g
            for extra, z0 in product((1, 2, 3), (1, 2, q + 1)):
                z = q ** (e + extra) * z0
                k = p * pow(u, -1, max(m, q * q))
                for l, n in product(range(q), range(1, q)):
                    lp = k * l + m * (n - l)
                    pos = (
                        k * q * n + (z // m) * pow(g, -1, q * q) * (lp - k * q * l)
                    ) % (q * q)
                    test = (n + (z // (m * q)) * pow(g, -1, q) * (1 - q) * l) % q
                    tests += 1
                    signed += u < 0
                    higher += extra > 1
                    assert pos % q == 0
                    assert pos // q == k * test % q
                    if not pos:
                        assert extra == 1 and not test
                        successes += 1
                    if extra == 1:
                        got = 0
                        for a in range(m):
                            v = (
                                n
                                + a * (z // m)
                                + (z // (m * q))
                                * pow(g, -1, q)
                                * (1 - q)
                                * (l + a * (gamma // m))
                            ) % q
                            got += v == 0
                        assert q * got == m
                        inverse += 1
    print(
        "crossings, successes, inverse, higher, negative",
        tests,
        successes,
        inverse,
        higher,
        signed,
    )


def restoring():
    """Joint transition at one prime and congruence on the copies."""
    tests = activations = double = high = transports = 0
    for p, e in product((5, 7, 11, 13), (1, 2)):
        m = p**e
        for count in (1, 2):
            for ha, hb in ((0, 0), (1, 0), (0, 1)):
                labels = (2 * p**ha, 3 * p**hb, 1, 4)

                def nums(t, labels=labels):
                    return (labels[0] * t + 1, labels[1] * t + 2, t, 4 * t - 4)

                def displacements_ok(p=p, labels=labels, nums=nums):
                    v = nums(0)
                    return all(
                        (a * d - b * c) % p
                        for (a, b), (c, d) in combinations(zip(labels, v), 2)
                    )

                if not displacements_ok():
                    continue
                high += ha or hb
                out = [0] * m
                starts = 0
                lift = p ** (e - 1)
                for i in range(m):
                    v = nums(i)
                    if any(x % p == 0 for x in v[2 : 2 + count]):
                        continue
                    starts += 1
                    out[i] += (p - count) * lift
                    for slot in range(2, 2 + count):
                        found = 0
                        for a in range(m):
                            j = (i + a) % m
                            w = nums(j)
                            if w[slot] % p:
                                continue
                            found += 1
                            activations += 1
                            double += count == 2
                            out[j] += 1
                            for k in range(4):
                                if k != slot:
                                    assert w[k] % p

                            for scale in (-3, 1, 2):
                                shift = scale * a % m
                                for k in (2, 3):
                                    old = scale * v[k]
                                    new = old + labels[k] * shift
                                    assert (scale * w[k] - new) % m == 0
                                    if k != slot:
                                        assert gcd(new, m) == 1
                                    transports += 1
                        assert found == lift
                assert starts == lift * (p - count)
                assert out == [starts] * m
                assert F(starts, m) * F(p, p - 1) ** count <= 1
                tests += m
    print(
        "restored residues, activations, two classes, high cases, transports",
        tests,
        activations,
        double,
        high,
        transports,
    )


def candidates():
    """Test the two maxima with all graphs on six possible assigned primes."""
    primes = (2, 3, 5, 7, 11, 13)
    edges = list(combinations(primes, 2))
    systems = checks = partners = 0
    for mask in range(1, 1 << len(edges)):
        g = [edge for i, edge in enumerate(edges) if mask >> i & 1]
        # Give each prime the largest forbidden set consistent with (19).
        bad = {
            q: prod(p for p in primes if p <= q and (p, q) not in g)
            for q in set(sum(g, ()))
        }

        def safe(e, bad=bad):
            return {q for q, b in bad.items() if gcd(prod(e), b) == 1}

        systems += 1
        first = {p for p, q in g}
        m = max(first)
        chosen = next(e for e in g if e[0] == m)
        assert first - {m} <= safe(chosen)
        for p in first:
            second = {b for a, b in g if a == p}
            q = max(second)
            assert second - {q} <= safe((p, q))
            partners += len(second)
            checks += 1
    print("systems, small-prime tests, partner labels", systems, checks, partners)


def centers():
    tests = 0
    equality = 0
    for a in product(range(6), repeat=6):
        total = sum(a)
        m = max(a)
        rhs = total**2 - sum(x * x for x in a)
        lhs = (total - m) ** 2
        assert lhs <= rhs
        tests += 1
        equality += lhs == rhs
    print("center mass inequalities, equality", tests, equality)


if __name__ == "__main__":
    primes()
    crossing()
    restoring()
    candidates()
    centers()
