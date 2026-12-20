# Finite checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses integer ticks and exact fractions.

* It compares the lifting argument with direct sums of interval intersections on a period for 2,103 normals and choices of radii. There are 2,037 cases with unequal radii. It checks 3,962 lifts including 1,859 with a multiplier above one. In 1,994 cases the total overlap for that lift exceeds one period, testing the summation with multiplicity.
* It compares the two original radii with the radius at the gcd at 194,856 phases. There are 27,050 common centers, and at 630 phases multiple common centers contribute.
* For 14 systems with 80,370 signed records the class test counts 12,150 ordered pairs with equal products and constructs 33,940 distinct synthetic records. The code checks the two factors used in Cauchy for the marginal estimate. It also runs 280 list transfers with 235 nonzero errors, testing the exact bounds before the estimate on the sum of squares.

These computations check finite identities and do not establish the limiting bounds.
