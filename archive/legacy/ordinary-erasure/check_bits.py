"""Exact entropy checks on independently sampled blocks with dependent flags."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def entropy(symbol):
    """Return exp(number of rows times the Shannon entropy)."""
    n = len(symbol)
    return Fraction(n**n, prod(c**c for c in Counter(symbol).values()))


def information(first, second):
    return entropy(first) * entropy(second) / entropy(list(zip(first, second)))


def selected_divergence(symbol, auxiliary):
    """Return exp(number of rows times KL of selected bits under the product law)."""
    reference = Counter(bits(z) for z in range(6))
    counts = Counter((test, s) for s, test in zip(symbol, auxiliary) if s is not None)
    totals = Counter(test for s, test in zip(symbol, auxiliary) if s is not None)
    return prod(
        Fraction(c * 6, totals[test] * reference[s]) ** c
        for (test, s), c in counts.items()
    )


def bits(z):
    return (z % 2 == 0, z % 3 == 0)


def run():
    checked = dependent = singular_subsets = 0
    for length in (2, 3):
        words = list(product(range(6), repeat=length))
        raw = [tuple(map(bits, w)) for w in words]
        assert entropy(raw) == entropy([w[0] for w in raw]) ** length
        for a, b, threshold in product(range(1, 4), range(3), range(1, 6)):

            def flags(w, a=a, b=b, length=length, threshold=threshold):
                return tuple(
                    (a * w[t] + b * w[(t + 1) % length]) % 6 < threshold
                    for t in range(length)
                )

            flag_words = [flags(w) for w in words]
            selected = [
                tuple(x if f else None for x, f in zip(r, fs))
                for r, fs in zip(raw, flag_words)
            ]
            env = [tuple((w[t] + w[t - 1]) % 3 for t in range(length)) for w in words]
            first = [row[0] for row in selected]
            signal = [row[0] for row in env]
            f0 = [f[0] for f in flag_words]
            z0 = [row[0] for row in raw]
            conditional = entropy(list(zip(f0, z0))) / entropy(z0)

            # Dependence of the selected word costs at most the flag entropy.
            defect = entropy(first) ** length / entropy(selected)
            assert 1 <= defect <= conditional**length
            dependent += defect > 1
            mutual = information(first, signal)
            assert mutual**length <= defect * information(selected, env)

            # The selected product reference comparison with extra information.
            divergence = selected_divergence(first, signal)
            assert 1 <= divergence <= mutual * entropy(f0)
            singular_subsets += divergence > 1
            checked += 1
    assert dependent and singular_subsets
    print(
        f"{checked} flag laws, {dependent} dependent words, "
        f"{singular_subsets} positive conditional divergences"
    )


if __name__ == "__main__":
    run()
