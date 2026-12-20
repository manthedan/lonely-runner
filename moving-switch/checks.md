# Finite checks

[Main results and proof index](README.md)

Run from this directory using Python 3.10 or newer.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses only standard-library integer and rational arithmetic. Its recorded output includes the following checks.

* Reconstruct the log weights in [the rough count (8)](weights.md) by counting each complementary integer and prime power. Verify equality separately for each prime over $`63`$ bands containing $`7\,122`$ rough integers.
* Check the expansion of [the restricted divisor moments](recovery.md#2-the-maximum-over-hit-pairs) through moment $`40`$ on $`14\,400`$ parameter choices.
* Enumerate candidate decompositions in [the recovery step](recovery.md#1-recovery-at-a-fixed-output-pair), including shared factors and factors exceeding the moving cutoff. Compare $`24\,462`$ recovered numerators and errors with the forward relations, including negative multipliers.
* Check $`38\,376`$ endpoint choices in the exponent margins of [the rough reduction](preparation.md#3-the-rough-version), including small-factor losses.

The [earlier tests](../fractional-switch/checks.md) address the unchanged simultaneous switch. The finite calculations do not verify the asymptotic estimates.
