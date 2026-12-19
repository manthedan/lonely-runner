"""Check likelihood products, ordered deletion, and the second moment inequality."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def lengths(probabilities, word):
    """Use rounded binary costs to make all square comparisons exact."""
    return [
        ((q.denominator - 1) // q.numerator).bit_length() if v else 0
        for q, v in zip(probabilities, word, strict=True)
    ]


def prefixes(law):
    weights = Counter()
    for word, w in law.items():
        assert w > 0
        for k in range(len(word) + 1):
            weights[word[:k]] += w
    return {
        word: [Q(weights[word[: k + 1]], weights[word[:k]]) for k in range(len(word))]
        for word in law
    }


def audit(law):
    order = range(len(next(iter(law))))
    base = prefixes(law)
    total = sum(law.values())
    shifts = {}
    for p in order:
        active = {k: w for k, w in law.items() if k[p] > 0}
        if not active:
            continue

        def down(k, p=p):
            return (*k[:p], k[p] - 1, *k[p + 1 :])

        sub = prefixes({down(k): w for k, w in active.items()})
        rate = Q(sum(active.values()), total)
        average = 0
        for k, w in active.items():
            shifted = sub[down(k)]
            assert shifted[p + 1 :] == base[k][p + 1 :]
            ratios = [a / b for a, b in zip(base[k], shifted, strict=True)]
            assert prod(ratios) == rate
            average += w * prod((1 + r) / 2 for r in ratios)
            shifts[p, k] = lengths(shifted, down(k))
        assert average <= sum(active.values())

    pairs = moments = comparisons = 0
    for k, probs in base.items():
        w = lengths(probs, k)
        info = sum(w)
        relevant = [p for p in order if (p, k) in shifts]
        for p, q in combinations(relevant, 2):
            assert shifts[p, k][q] == w[q]
            pairs += 1
        for threshold in (1, 3, 6):
            chosen = [p for p in relevant if sum(shifts[p, k]) >= threshold]
            if len(chosen) < 2:
                continue
            moments += 1
            totals = {p: sum(shifts[p, k]) for p in chosen}
            value = 2 * sum(
                Q(shifts[p, k][q] * shifts[q, k][p], totals[p] * totals[q])
                for p, q in combinations(chosen, 2)
            )
            assert value * min(totals.values()) <= 2 * info
            error = max(
                sum(abs(a - b) for a, b in zip(w, shifts[p, k], strict=True))
                for p in chosen
            )
            if info > error:
                assert value * (info - error) ** 2 <= info**2 + 2 * error * info
                comparisons += 1
    return len(shifts), pairs, moments, comparisons


def examples():
    for alphabet, n in ((2, 7), (3, 4), (4, 3)):
        words = list(product(range(alphabet), repeat=n))
        yield {word: 1 for word in words}
        for seed in range(1, 10):
            law = {}
            for word in words:
                code = sum((3 * i + 1) * (seed + v) ** 3 for i, v in enumerate(word, 1))
                weight = (code * seed + prod(1 + v for v in word)) % 19
                if weight > 3:
                    law[word] = weight
            yield law


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    totals = tuple(map(sum, zip(*(audit(law) for law in examples()), strict=True)))
    assert min(totals) > 0
    for key, value in zip(
        (
            "Likelihood products",
            "Unchanged later costs",
            "Ordered second moments",
            "Perturbation comparisons",
        ),
        totals,
        strict=True,
    ):
        print(key, value)
