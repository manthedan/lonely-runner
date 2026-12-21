# Finite checks

[Theorems](README.md) · [Python script](check.py)

With assertions enabled, run

~~~sh
python3 -IB check.py
~~~

An optional first argument gives the location of [the profile coefficients](../positive-grid/common.txt) if they are outside the usual directory. Only the Python standard library is needed.

* For 5,094 determinant parameters, partition the time interval at all exact hit boundaries and compare integrated indicator products with the vertical mesh (9). This includes 1,086 positive contributions with nonzero determinant and 18 such contributions with multiplicity greater than one.
* On 64,125 lift examples compare the multiset of vertical residues with the mesh prediction. In 12,372 examples both CRT moduli in the intermediate range are nontrivial, 2,781 also with nontrivial multiplicity.
* Check the product-zero congruence of the trace argument on 104,259 inputs, and the row reindexing for the twisted eigenvalue (23) on 2,573 rows.
* For 3,531 character coefficient examples verify the primitive progression expansion from (19) to (22). This is checked on integer vectors indexed by units modulo the conductor, before applying the primitive character. There are 249 examples with at least two primes to remove.
* Test the divisor factorization in 7,140 product cases, the linear equation at product one in 266 cases and the nonzero determinant on 336,298 pairs of distinct rational products.
* Check 12,395 product lifts into a progression of difference $`g`$, 10,533 frequency spacings and 8,056 nonempty grid intersections in (31).
* Check the signs of the three constants in all ten coefficient rows and the minimum of $`\beta`$.

These calculations test identities used by the arguments. They do not establish the asymptotic estimates or recheck the underlying profile certificates.
