# Exact checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled, run [the finite checks](check.py) using

~~~sh
python3 -IB check.py
~~~

* On 15 lists of overlapping intervals the script tests 1,680 levels, including the one-center radius bound (5) for levels at least one. It also sums the dyadic levels exactly, including their geometric tail towards zero.
* In 576 ordered pairs of rows, including 72 with equal denominators, it integrates in a fixed period and independently unfolds simultaneous integer translates. The two counts agree at every nonzero displacement. There are 14,926 contributions to the unfolded sums.
* For counts of size at least 64 it tests the three cases of the proof on 56 examples. The test finds 16 near-total single contributions, 28 requiring a second center and 12 with a large count at a dyadic level. Upper bounds use the denominator in place of its totient.
* At 82 times for the three sparse lists it verifies 4,516 distinct-center hits in their respective base configurations, 1,568 branch choices and 649,936 ordered triples in (9). The sample takes $`L=24,\ N=2L^2`$, uses $`G=3,5,7`$ and shifts the closest period index by two to avoid the short rational centers.

These checks test the identities and constructions on examples. They do not establish the asymptotic estimates.
