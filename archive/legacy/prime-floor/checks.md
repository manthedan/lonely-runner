# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later, with assertions enabled.

```sh
python3 -IB check_example.py
python3 -IB check_measure.py
python3 -IB check_projection.py
python3 -IB check_scales.py
```

[The first script](check_example.py) checks the [progression example](example.md) with three groups of four primes and four choices of the number of base indices. It verifies distinctness, coprimality, the relations and uniqueness given any one pair and its opposite coefficient.

[The second script](check_measure.py) calculates the exact measure of times in [the simultaneous lift](arcs.md#2-lifting-the-first-pair) for 16 choices of the speeds, last coefficient and radius. It uses positive displacements and symmetry. Every joint occurrence is counted from a solution for the first two numerators, allowing the full range of lifts at their gcd. The third numerator follows from (6), and the intersection length is computed by rational arithmetic. The lower bound counts the explicit witnesses of §2 with a floor in their number. The upper bound uses the overlap length and divisibility from (7).

[The third script](check_projection.py) checks [the elimination](projection.md) with $`c_i=-d S_i`$, allowing nontrivial common factors with both $`x`$ and $`U`$. It checks (12), the bound on the content, survival of the specified factors and of the auxiliary prime, including repeated primes, and the weighted Cauchy–Schwarz bound on the number of pairs with the same residue.

[The fourth script](check_scales.py) checks denominator recovery under a large common dilation and the radius formula for additional representatives of a single center in [the unrestricted case](unrestricted.md).

These checks test finite identities and inequalities and do not establish the asymptotic statements.
