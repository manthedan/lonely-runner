# Exact checks

[Statements](README.md) · [Python script](check.py)

Run with Python 3.11 or newer and assertions enabled.

~~~sh
python3 -IB product-residuals/check.py
~~~

* The [coloring reduction](reduction.md#1-randomly-selected-lists) checks 4,464 choices of the product and two labels, of which 1,075 meet both coprimality conditions.
* [Paths](paths.md) checks 84,375 two-step examples with rational endpoints. In the second double step the forward reduction is nontrivial in 20,700, the reverse in 10,785, and both in 2,100. The checks include primitivity after each reduction, the exact equation and the branch in backward recovery.
* The script checks the signed coefficient of [the transverse test](transverse.md#4-tests-on-the-digits) for 34,983 choices of label, numerator and branch at three squarefree moduli.
* [Projection](projection.md#3-recording-degrees-by-entropy) uses entropy on the law of a uniform record. The script checks (25)'s entropy inequality for 56 sets of positions and a count of the suffix choices. It checks 189 pairs of nested sets for the entropy equality in (24) with 39,690 individual branch projections. These tests take the bin coordinates as exact. They use integer products of counts to compare entropies without rounding.

The limiting estimates and existence of exponent intervals use the proofs.
