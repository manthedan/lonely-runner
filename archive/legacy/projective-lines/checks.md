# Finite checks

[Results](README.md)

Use Python 3.10 or later with assertions enabled and run [the script](check.py).

~~~sh
python3 -IB check.py
~~~

* With rational inputs the script checks 6,364 real ratios including 980 negative parameters and 1,468 identities for the gap at a fixed mark difference.
* At the first five primes it checks 7,144 local interpolation identities after clearing denominators, including 488 tests with denominator the prime. It also checks 9,984 translations. The tests use integral outputs and reductions modulo the prime cubed.
* At the first four primes the script tests 83 nonzero linear forms on 2,953 form and column pairs. The count of zeros is the fraction $`1/(p+1)`$ at each form. It checks 14,118 instances of separation from an independent form at a zero.
* On a finite torus it tests the double count in [Lemma 2](triples.md#1-detecting-a-recurring-point) on 26,880 starts, obtaining 978 incidences and 20 starts with at least three occupied terms.

These finite identities do not establish the distributional or recurrence assertions.
