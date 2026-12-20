"""Finite arithmetic and information checks for observing recurring points."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def residues():
    digits = shifts = aliases = 0
    for small, r, p in product((1, 2, 3, 4), (5, 7), (11, 13)):
        m = p * r
        words = set()
        for j in range(small * m):
            w = (j % small, j % r, j % p)
            assert w not in words
            words.add(w)
            digits += 1
            # Use both signs of the full shift in a common lift.
            for t in (-3, -1, 0, 1, 2):
                x = j + t * small * m
                assert (x - j) // m == t * small
                assert (x - j) % r == 0
                shifts += 1
            for u in range(-3, 4):
                a = j + u * r
                assert (a - j) % m == 0 if u % p == 0 else (a - j) % m != 0
                aliases += 1
        assert len(words) == small * r * p
    return digits, shifts, aliases


def convolution():
    samples = reversals = 0
    for left, width, step in product(range(-6, 8), range(1, 18), range(1, 12)):
        interval = range(left, left + width)
        probe = range(step)
        forward = Counter(u + v for u in interval for v in probe)
        backward = Counter(
            {
                t: sum(t in range(u, u + step) for u in interval)
                for t in range(left, left + width + step - 1)
            }
        )
        assert forward == backward
        assert sum(forward.values()) == width * step
        samples += width * step
        reversals += len(backward)
    return samples, reversals


def code(sample, keys, letters):
    """Return exp(sum of the negative log empirical conditional probabilities)."""
    nk = Counter(keys(x) for x in sample)
    ns = Counter((keys(x), letters(x)) for x in sample)
    return F(prod(t**t for t in nk.values()), prod(t**t for t in ns.values()))


def ternary_model():
    def make_word(j, s):
        return tuple(
            ((j + 2 * s) // (1 + (i % 4)) + (j % (i + 2)) + s * s * i + i) % 3
            for i in range(9)
        )

    return tuple((j, s, make_word(j, s)) for j in range(210) for s in range(3))


def reference_model(sample, bias):
    # The sample's original marginal is distorted by the digit selection.
    return [row for row in sample for _ in range(1 + (row[0] + row[1]) % bias)]


def likelihoods(sample, reference, modulus, with_residue):
    """Chronological reference code lengths in multiplicative form."""
    lengths = {}
    for i in range(9):

        def prefix(x, i=i):
            if with_residue:
                return x[0], x[2][:i]
            return x[2][i % modulus : i : modulus]

        d = Counter(prefix(x) for x in reference)
        n = Counter((prefix(x), x[2][i]) for x in reference)
        for x in sample:
            lengths[x, i] = F(d[prefix(x)], n[prefix(x), x[2][i]])
    return lengths


def information():
    sample = ternary_model()
    lanes = (2, 3)
    overlaps = entries = identities = 0
    for bias in (1, 2, 3, 4):
        reference = reference_model(sample, bias)
        ui = likelihoods(sample, reference, 1, False)
        vi = likelihoods(sample, sample, 1, True)
        for x in sample:
            # All transitions and overlaps are counted under the sampled law.
            assert x[0] % 2 == (x[0] % 6) % 2
            assert x[0] % 3 == (x[0] % 6) % 3
        pairs = [(x, i) for x in sample for i in range(9)]
        word_charge = prod(ui[key] / vi[key] for key in pairs)
        seen = [(x, i) for x, i in pairs if any((i - x[0]) % r == 0 for r in lanes)]
        twice = [(x, i) for x, i in pairs if (i - x[0]) % 6 == 0]
        union_charge = prod(ui[key] / vi[key] for key in seen)
        overlap_cost = prod(ui[key] for key in twice)
        assert 1 <= union_charge <= word_charge
        assert 1 <= word_charge
        wc = Counter(x[2] for x in sample)
        rc = Counter(x[2] for x in reference)
        divergence = prod(
            F(wc[x[2]] * len(reference), rc[x[2]] * len(sample)) for x in sample
        )
        assert word_charge <= divergence * 210 ** len(sample)
        total = excess = info = F(1)
        for r in lanes:

            def view(x, r=r):
                return x[2][x[0] % r :: r]

            hr = code(sample, lambda x, r=r: x[0] % r, view)
            given = code(sample, lambda x, r=r: x[0] % (r * 5 * 7), view)
            mi = hr / given
            separate = prod(
                hr / code(sample, lambda x, p=p, r=r: x[0] % (r * p), view)
                for p in (5, 7)
            )
            assert mi >= separate >= 1
            ur = likelihoods(sample, reference, r, False)
            keys = [(x, i) for x, i in pairs if (i - x[0]) % r == 0]
            upper = prod(ur[k] for k in keys)
            lower = prod(vi[k] for k in keys)
            assert upper >= hr and lower <= given
            total *= prod(ui[k] / vi[k] for k in keys)
            excess *= prod(ur[k] / ui[k] for k in keys)
            info *= mi
            entries += len(keys)
            identities += 1
        assert total <= union_charge * overlap_cost
        assert info <= excess * word_charge * overlap_cost
        overlaps += len(twice)
    return entries, overlaps, identities


def coverage():
    counts = 0
    miss_sets = 0
    for both, left, right in product(range(9), repeat=3):
        n0 = both + left
        nt = both + right
        assert left <= left * right + max(0, n0 - 1) + (nt == 0)
        if n0 and nt:
            assert left <= left * right + n0 - 1
        counts += 1
    for bits in range(1 << 16):
        n = bits.bit_count()
        # Tangent at n=2.
        assert n * (n - 1) >= 3 * n - 4
        miss_sets += 1
    q = F(1, 8)
    assert (16 * q * q - q) / 15 >= F(1, 120)
    for s in (F(1, 128), F(1, 1920)):
        assert s * (1 - s * 120) == F(1, 2048)
    return counts, miss_sets


if __name__ == "__main__":
    print("Residues", *residues())
    print("Intervals", *convolution())
    print("Information", *information())
    print("Coverage", *coverage())
