"""Exhaustive small conditional laws and entropy decomposition diagnostics."""

from collections import Counter, defaultdict
from itertools import product
from math import exp, gcd, log, sqrt


def entropy(weights):
    total = sum(weights)
    return sum(x * log(total / x) for x in weights if x) / total


def local_laws():
    laws = set()
    for choice in product(range(9), repeat=5):
        laws.add(tuple(choice.count(i) for i in range(9)))
    count = 0
    for w in sorted(laws):
        x = [sum(w[i : i + 3]) / 5 for i in (0, 3, 6)]
        y = [sum(w[i::3]) / 5 for i in range(3)]
        diff = sum(a * abs(i // 3 - i % 3) for i, a in enumerate(w)) / 5
        half = entropy(w) - (entropy(x) + entropy(y)) / 2
        q = max(0, 1 - max(a + b for a, b in zip(x, y)) / 2)
        for p in (2, 5, 31, 97, 1013):
            for shift in (0, 1):
                z = exp(shift) / sqrt(p)
                if z >= 1:
                    continue
                reference = sum(
                    sqrt(x[i] * y[j]) * z ** abs(i - j)
                    for i, j in product(range(3), repeat=2)
                )
                assert half + diff * log(z) <= log(reference) + 1e-11
                assert log(reference) <= (2 * sqrt(2 * q) + 2 * q) * z / (1 - z) + 1e-11
                count += 1
    print("conditional laws", len(laws), "tilted inequalities", count)


def chain():
    primes = (2, 3, 5)
    labels = {2**i * 3**j * 5**k: (i, j, k) for i, j, k in product(range(3), repeat=3)}
    samples = conditional = 0
    for height in (2, 3, 5, 7, 10, 20, 50, 150, 450):
        pairs = Counter(
            {
                (labels[a], labels[b]): (1 + a % 5) * (1 + b % 5)
                for a, b in product(labels, repeat=2)
                if height / 2 < max(a, b) // gcd(a, b) <= height
            }
        )
        marginal = Counter()
        for (x, y), mass in pairs.items():
            marginal[x] += mass
        total = sum(pairs.values())
        info = 2 * entropy(marginal.values()) - entropy(pairs.values())
        half = entropy(pairs.values()) - entropy(marginal.values()) - log(height)
        for order in ((0, 1, 2), (2, 1, 0), (1, 0, 2)):
            local_info = local_half = 0
            for position, index in enumerate(order):
                pasts = defaultdict(Counter)
                for (a, b), mass in pairs.items():
                    past = tuple((a[j], b[j]) for j in order[:position])
                    pasts[past][a[index], b[index]] += mass
                for w in pasts.values():
                    x = Counter()
                    y = Counter()
                    diff = 0
                    for (i, j), mass in w.items():
                        x[i] += mass
                        y[j] += mass
                        diff += mass * abs(i - j)
                    marginal_sum = entropy(x.values()) + entropy(y.values())
                    joint = entropy(w.values())
                    fraction = sum(w.values()) / total
                    local_info += fraction * (marginal_sum - joint)
                    local_half += fraction * (joint - marginal_sum / 2)
                    local_half -= log(primes[index]) * diff / (2 * total)
                    conditional += 1
            assert local_info <= info + 1e-11
            assert local_half >= half - 1e-11
            samples += 1
    print("chain decompositions", samples, "conditional tables", conditional)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    local_laws()
    chain()
