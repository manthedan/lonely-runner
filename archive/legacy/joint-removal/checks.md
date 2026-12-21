# Finite checks

[Theorems](README.md) · [Sampling](sampling.md) · [Limits](limits.md) · [Minimization](minimum.md) · [Bounds](bounds.md)

Run the [script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The affine averages give 32 exponent changes, 25,404 cell inclusions and 28,965 translation bounds. The latter use both extreme exponents and an interior exponent at each prime.
* There are 575,532 tests of clipping sums over separate clusters, including 387,572 where an inner clipping is active. The pair calculation gives zero for 7,961 of the underlying cluster pairs.
* Among 19,525 lists of rates in residue cells, exactly 19,500 have positive square deficit. In a separate test of occupancies at two times, 5,321 cases have a strictly larger count after splitting into cells.
* Of 123,420 comparisons inside bins of rates and test integrals, 117,654 compare distinct vectors. All are within the required one-sided tolerance.
* The integer excess inequality holds on 14,714 configurations, with 1,827 equalities and 14,007 cases of excess at both positions. The endpoint comparison is checked with rational arithmetic.

These are arithmetic and finite configuration tests. The limiting statements and the conclusions for arbitrary processes use the proofs above.
