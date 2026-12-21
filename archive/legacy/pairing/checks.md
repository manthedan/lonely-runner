# Finite checks

[Main results and proof index](README.md)

Use standard Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_lifts.py
python3 -IB check_terms.py
```

The [first script](check_lifts.py) tests 70,560 displacement and residue settings, including 49,264 comparisons at equal states and 3,736 instances with a numerator gcd divisible by a prime above the cutoff. It checks 53,820 interval overlaps. The extension tests use 1,756 candidate relations, with 12,009 successful and 94,661 unsuccessful congruence tests, including 8,856 successes at nontrivial pair-to-triple gcd ratio. The sign and determinant calculations use 3,236 pairs of extensions with nonzero determinant. The script also checks 125 equal-slope pairs, 2,868 cases of a new common prime at distinct labels and 22 cases where a direction collision contributes a noncommon prime.

The [second script](check_terms.py) checks scaling of the three errors at 1,482 parameter choices. It tests 30,400 instances of the bound after matching the divisor retained in the state, 133 weighted collision sums and 1,196 expansions of moments counting distinct prime factors. These diagnostics address finite identities. The estimates for growing scales require the proof.
