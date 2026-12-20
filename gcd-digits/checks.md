# Finite checks

[Main results and proof index](README.md)

Run from this directory using Python 3.10 or newer.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses integer and rational arithmetic. The replay checks these finite identities.

* On a product of four binary coordinates, take six sets of selectors and all nested masks at activation probabilities $`1/2,1/4`$ with their exact probabilities. The selectors can depend on the entire point. Compare direct coupling with the nested conditional expectation and three-color lower bound in [(9)](coupling.md#1-a-nested-family-of-averages), including the full diagonal contribution. Compare the output densities after dropping the second selector against the upper bound in §2 at $`7\,776`$ points. Check orthogonality of different coordinates and geometric decay of the shared-coordinate square sums.
* Test $`117\,248`$ instances of the prime shift, including equality of the second extension level and the cut. Check rank divisibility and the denominator test for possible coincidences in [Coupling §3](coupling.md#3-retaining-four-distinct-centers).
* Verify $`18\,535`$ cases of the [inherited agreement](coincidences.md#3-inherited-agreements) and $`73\,143`$ matching colors, including reductions at a positive common level.

The checks do not certify the uniform estimates or asymptotic choices.
