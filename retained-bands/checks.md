# Finite checks

[Main results and proof index](README.md)

Run with Python 3.9 or later from this directory.

```sh
python3 -IB check_thresholds.py
python3 -IB check_outputs.py
```

[Threshold checks](check_thresholds.py) use rational values of $`\exp(\gamma)`$ and matching rational probabilities for the first four possible cut levels. They verify the probability comparison of boundary cases and first failures, the union bound for surviving prefixes, the numerator cap and its error in one prime gap, and the distinction between boundary and failure cases in products of prime powers.

[Output checks](check_outputs.py) use $`\exp(\gamma)=2`$, exhaust nonempty sublists of eight small integers for five reference divisors, and compute the pointwise exponent bounds from the actual column sums of (14). They verify one denominator works simultaneously over all positive outputs in each upper level set of the triple count.

These finite calculations are illustrations and are separate from the asymptotic and minimax arguments.
