"""Exact checks of the price of exposing an imperfect score."""

from collections import Counter
from fractions import Fraction as F
from itertools import product

# Analogues of the scoring table in bounds.md on bounded count laws.
# b is slow data, r the exact signal, u unused noise, n fresh noise.
# An arbitrary predictor reports a score possibly affected by n.
maxratio = F(0)
tests = positive = 0
for bias in (1, 2, 4):
    for pattern in range(256):
        joint = Counter()
        exposure = Counter()
        wrong = 0
        for b, r, u, n in product(range(2), repeat=4):
            weight = (1 + b + r) * (1 + u) * (bias if n == 0 else 1)
            change = (pattern >> (4 * r + 2 * u + n)) & 1
            k = 1 - r if change and r + n > 0 else r
            residual = r + n - k
            assert residual >= 0
            joint[b, u, k, residual] += weight
            exposure[b, u, k] += weight
            wrong += weight * (r != k)
        expected = Counter()
        for (b, u, k), w in exposure.items():
            expected[b, u, k, 0] += F(w * bias, 1 + bias)
            expected[b, u, k, 1] += F(w, 1 + bias)
        tv = sum(abs(joint[c] - expected[c]) for c in set(joint) | set(expected)) / F(2)
        assert tv <= 2 * wrong
        if wrong:
            maxratio = max(maxratio, tv / wrong)
        tests += 1
        positive += tv > 0
print(
    "conditional table tests",
    tests,
    "nonzero distances",
    positive,
    "max ratio",
    maxratio,
)
