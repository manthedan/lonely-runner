# Finite checks

[Main results and proof index](README.md)

Run [check.py](check.py) with Python 3 from this directory.

```sh
python3 -IB check.py
```

The script uses exact integer and rational arithmetic with 2 and 3 as small primes. On 40,988 input tests and 54,434 sampled ordered pairs it checks the third-numerator criterion, the fractional displacement, all three determinants (14), the unchanged gcds, the factorization (18), recovery of the old time and the divisibility behind (15). The middle numerator is nonintegral in all output cases. They include 35,280 pairs using a nontrivial revealed divisor, 22,358 where a further large prime was available in the first predicted coefficient and 48,954 with unequal absolute coefficients. Both an inherited and a new prime occur in 13 cases.

The final test enumerates the divisor splitting on integers up to 1,500 and checks the comparison of exponents used with Hölder. The script tests finite identities and sample cases. The probability estimates and uniform limiting arguments are given in the proof.
