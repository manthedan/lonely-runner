"""Finite identities for Ordinary time entropy of the points with recurring gaps."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb
from random import Random


def entropy_factor(weights):
    """b**(mass times Shannon entropy in base b), for integer weights."""
    mass = sum(weights)
    ans = Fraction(mass**mass)
    for x in weights:
        ans /= x**x
    return ans


def check_rates():
    """Finite entropy identities at known sites with product kernels."""
    cases = pieces = perms = 0
    for n in range(1, 6):
        lanes = [(i * i + 2 * i) % 3 for i in range(n)]
        split = [[i for i in range(n) if lanes[i] == j] for j in range(3)]
        for laws in product(range(1, 4), repeat=n):
            weights = {}
            for word in product((0, 1), repeat=n):
                w = 1
                for x, s in zip(word, laws):
                    w *= s if x else 3 - s
                weights[word] = w
            full = entropy_factor(weights.values())
            by_lane = by_site = 1
            for indexes in split:
                projected = Counter()
                for word, w in weights.items():
                    projected[tuple(word[i] for i in indexes)] += w
                by_lane *= entropy_factor(projected.values())
                pieces += 1
            for s in laws:
                by_site *= entropy_factor((s, 3 - s)) ** (3 ** (n - 1))
            assert full == by_lane == by_site
            cases += 1
            for j in range(3):
                shifted = Counter()
                for word, w in weights.items():
                    vector = [0, 0, 0]
                    for lane, x in zip(lanes, word):
                        vector[(lane + j) % 3] += x
                    shifted[tuple(vector)] += w
                if j == 0:
                    base = entropy_factor(shifted.values())
                assert entropy_factor(shifted.values()) == base
                perms += 1
    print("Product words", cases, pieces, perms)


def check_lanes():
    trials = roots = letters = sites = 0
    rng = Random(312457)
    for p in (2, 3, 5):
        for k in (2, 3):
            n = p**k
            inv = pow(n, -1, 7)
            for _ in range(18):
                data = []
                for t in range((k + 1) * n * 3):
                    if rng.randrange(5) < 3:
                        # Multiples of one third on both sides of the boundaries.
                        data.append((t, rng.randrange(n**2), rng.randrange(7)))
                lists = [[] for i in range(n)]
                tiles = [[] for _ in range(n * k)]
                aligned = []
                for j, (t, z, x) in enumerate(data):
                    i = z % n
                    block = (t - 3 * i) // (3 * n)
                    # Direct tile membership after multiplying coordinates by n.
                    candidates = [
                        a
                        for a in range(n * k)
                        if (z - a) % n == 0 and 0 <= t - 3 * a < 3 * n
                    ]
                    if 0 <= block < k:
                        a = i + n * block
                        assert candidates == [a]
                        tiles[a].append((j, (x * inv) % 7))
                        lists[i].append(j)
                    else:
                        assert not candidates
                    if 3 * n <= t < 3 * n * k:
                        aligned.append(j)
                        assert len(candidates) == 1
                    sites += 1
                restored = []
                for i in range(n):
                    seq = [
                        (j, (color * n) % 7)
                        for a in range(i, n * k, n)
                        for j, color in tiles[a]
                    ]
                    assert seq == [(j, data[j][2]) for j in lists[i]]
                    restored.append([x for _, x in seq])
                trials += 1
                for root in aligned:
                    if data[root][0] >= 3 * n + 3:
                        break
                    cursor = [sum(j < root for j in seq) for seq in lists]
                    assert sum(cursor) <= root
                    out = []
                    for j in range(root, aligned[-1] + 1):
                        # Use only the next lane index, never the time.
                        i = data[j][1] % n
                        out.append(restored[i][cursor[i]])
                        cursor[i] += 1
                    assert out == [data[j][2] for j in range(root, aligned[-1] + 1)]
                    roots += 1
                    letters += len(out)
    print("Staggered blocks", trials, sites, roots, letters)


def thin(a, b, t):
    if b > a:
        return 0
    return comb(a, b) * t**b * (1 - t) ** (a - b)


def check_channels():
    inversions = pairs = 0
    for t in (Fraction(1, 8), Fraction(1, 3), Fraction(3, 4), Fraction(1)):
        test = {}
        for x, z in product(range(11), repeat=2):
            # Composition of binomial transforms T_(1/t) T_t on signed measures.
            answer = sum(thin(x, y, t) * thin(y, z, 1 / t) for y in range(11))
            assert answer == int(x == z)
            test[x, z] = answer
            inversions += 1
        for x, y, z, w in product(range(11), repeat=4):
            assert test[x, z] * test[y, w] == int((x, y) == (z, w))
            pairs += 1
    print("Channels", inversions, pairs)


def check_priorities():
    rng = Random(51342)
    rows = changes = inner = 0
    for n in range(2, 6):
        words = list(product(range(2), repeat=n))
        for _ in range(3):
            weight = {w: rng.randrange(1, 11) for w in words}
            mass = sum(weight.values())
            for target in range(n):
                scores = {}
                for order in permutations(set(range(n)) - {target}):
                    increments = []
                    prev = {}
                    for i in range(n):
                        seen = tuple(sorted(order[:i]))
                        if seen not in scores:
                            count = Counter()
                            wins = Counter()
                            keys = {}
                            for w, b in weight.items():
                                key = tuple(w[s] for s in seen)
                                keys[w] = key
                                count[key] += b
                                wins[key] += w[target] * b
                            scores[seen] = {
                                w: Fraction(wins[key], count[key])
                                for w, key in keys.items()
                            }
                        now = scores[seen]
                        if i:
                            increments.append({w: now[w] - prev[w] for w in words})
                            changes += 1
                        prev = now
                    total = 0
                    for j, a in enumerate(increments):
                        total += sum(weight[w] * a[w] ** 2 for w in words)
                        for b in increments[:j]:
                            assert not sum(weight[w] * a[w] * b[w] for w in words)
                            inner += 1
                    assert total <= mass
                    rows += 1
    print("Priorities", rows, changes, inner)


def check_ratios():
    primes = (2, 3, 5, 7)
    modulus = 210
    independent = forced = 0
    for z in range(modulus):
        for d in range(modulus):
            if all(z % p or d % p for p in primes):
                independent += 1
        for r in range(modulus):
            d = (r * z) % modulus
            for p in primes:
                if not z % p:
                    assert not d % p
            if all(z % p or d % p for p in primes):
                forced += 1
    expected = induced = 1
    for p in primes:
        expected *= p * p - 1
        induced *= p * (p - 1)
    assert (independent, forced) == (expected, induced)
    print("Prime tests", modulus**2, independent, forced)


if __name__ == "__main__":
    check_rates()
    check_lanes()
    check_channels()
    check_priorities()
    check_ratios()
