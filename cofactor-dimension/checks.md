# Finite diagnostics

[Main results and proof index](README.md)

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_split.py
python3 -IB check_relations.py
```

[The split checker](check_split.py) uses a cutoff of 90,000 for the displacement, a tested factor at most 360 and a prime interval $`(5,360]`$. It enumerates witnesses for both choices of the tested factor and both lower cutoffs on the second prime, checking determination by subsets or their complements and the enlargement of the first prime interval. It checks 213,348 factor choices and compares 20 interval counts with the proposed enumeration. Of the admissible displacements counted with repetition between tests, 77,978 have selected second prime above 360.

[The relation checker](check_relations.py) verifies the gcd identity and height inequalities in 165,122 triples, including 58,040 pair positions with both factors greater than one. It checks 18 finite comparisons with the independent fourth moment used in [the prime bound](primes.md). Both scripts use exact arithmetic.

The proofs do not depend on these finite ranges.
