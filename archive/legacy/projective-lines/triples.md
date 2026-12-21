# Rational triples and the absence of recurrence

[Statement and proof index](README.md)

## 1. Detecting a recurring point

Here take any process as in [the setting](README.md#1-setting), and take $`E=\mathbb R`$ or $`E=F`$. Call a finite set of points rationally aligned in $`E`$ if their $`E`$ positions are contained in

```math
a+\mathbb Q d,\qquad d\ne0.
```

For $`E=F`$ the same rational coefficients are required at all the primes.

**Lemma 2.** Almost surely a point is in a pair with recurring $`E`$ displacement if and only if it belongs to a rationally aligned triple in $`E`$. In that case it belongs to arbitrarily large finite sets rationally aligned in $`E`$.

The implication from a triple follows by [Marked Slopes, Theorem 1](../marked-slopes/README.md#1-model-and-conclusion) with the countably many fixed rational ratios. We prove the other implication.

Work with the positive-rate rational cosets of recurring points. For the real coordinate use [Prime Lags](../prime-lags/README.md#1-setting) in the cells with finite coordinate in $`(n!)^{-1}K`$, scaling back to $`K`$ first, and [the hidden coordinates](../prime-hidden/coordinates.md#1-the-space-and-its-volume). For finite displacements use [Prime Dual, Theorems 1 and 2](../prime-dual/README.md#2-results) and [the lattice for finite translations](../prime-dual/coordinates.md#1-a-lattice). We spell out the common input.

* The recurring points are exhausted by positive-rate cosets. A coset can be selected by counting all those above a positive rate cutoff, normalizing and then taking components for $`E`$ translations. One may restrict the other coordinate to a bounded window, using the original cell in the real case and a bounded time interval in the finite case.
* In such a component there is a stationary extension for these translations with the selected positions lifted to a subset of a single Haar translate of a lattice $`\mathcal D\subset E\times H`$ of covolume one. The space $`H`$ is locally compact and second countable. The projection of $`\mathcal D`$ to $`E`$ is injective. Translations move the first coordinate alone.

The use of the ordinary cell for a real recurrence is valid because that recurrence is witnessed in some bounded finite window. Passing to a larger cell preserves each positive displacement mass. The assertions for cell processes in the cited inputs use their own translation components. The projection of a component to a factor preserves ergodicity, so these masses are the same when computed in the projected component.


Fix $`k\ge3`$. If any exceptions to the conclusion for size $`k`$ occur with positive probability, some choice of cutoff, window and component above gives a stationary subset of the selected positions of positive rate consisting of such exceptions. Indeed the exceptions form an equivariant list, and the countable exhaustions and the selection by counting do not miss a positive-probability occurrence. Even absence of a configuration within the selected list alone suffices as the exception test.

There is a compact set $`D\subset H`$ such that the exceptional points whose lifts have second coordinate in $`D`$ still have positive rate $`\delta`$ per unit $`E`$ volume. In particular infinitely many elements of $`\mathcal D`$ have second coordinate in $`D-D`$. Otherwise the number of points there in any one translate with second coordinate in $`D`$ would be uniformly bounded by counting differences from just one of them. This contradicts the mean $`\delta|A|`$ on compact windows $`A\subset E`$ of arbitrarily large volume.

Fix a compact neighborhood $`B`$ of zero in $`H`$. Choose an integer $`n`$ with $`n\delta>(k-1)|D+B|`$. By compactness and taking differences of the preceding lattice vectors there is a nonzero $`(d,e)\in\mathcal D`$ with $`j e\in B`$ for $`|j|\le n`$. Indeed these finitely many conditions contain a neighborhood of zero in the hidden coordinate. We have $`d\ne0`$.

For each site $`w`$ of the translated lattice in $`A\times(D+B)`$, count how many of $`w+j(d,e)`$, $`0\le j<n`$, are the indicated exceptions in the hidden set $`D`$. No site gives more than $`k-1`$ successes by rational alignment. For fixed $`j`$ every such exception with first coordinate in $`A+jd`$ has a start in the specified box. Taking expectations and using the mean count of the translated lattice gives

```math
n\delta |A|\le(k-1)|A|\,|D+B|,
```

a contradiction for $`0<|A|<\infty`$. This proves Lemma 2.


## 2. The example in all coordinate systems

Fix any place $`v`$. For a point pair in [the construction](model.md) almost surely $`U(h_y)_v/U(h_x)_v\notin\mathbb Q`$, by product pair intensity and the continuous local distributions. This holds for every pair and place simultaneously. Hence every actual ratio (1) other than the endpoints is irrational at $`v`$, since

```math
\frac{R_v}{1-R_v}
  =\frac{\lambda}{1-\lambda}\frac{U(h_y)_v}{U(h_x)_v}.
```

Suppose now that in a coordinate system as in [Chart Rigidity](../chart-rigidity/README.md#1-comparing-two-systems) the ratio at $`v`$ of some ordered triple of distinct points is rational. This is a prediction from a countable list of constants. By [Corollary 2 there](../chart-rigidity/README.md#2-conditional-atoms) the third point lies on the original line. The original coordinate also admits a successful prediction, from the two marks by (1) using a countable list indexed by $`\lambda`$. Define a prediction arbitrarily away from the valid inputs, using for instance the value two. By Theorem 1 there applied to the two systems at $`v`$ the two predictions must agree, contradicting irrationality. All these assertions hold simultaneously in each countable family.

For a change of the finite coordinate, [locality and local volumes](../free-charts/locality.md#3-local-volumes) give exactly such a system at any one prime. For the real coordinate the hypotheses apply directly. The process after the corresponding coordinate change again has the required symmetries and pair law by [Free Charts, Theorem 1](../free-charts/README.md#2-conclusions). For random volume factors first condition as in [Point Charts, Removal](../point-charts/removal.md#1-a-constant-volume-factor). Lemma 2 now excludes all recurrence since a rationally aligned triple in the real or finite coordinate would give a rational ratio at infinity or at the prime two respectively. This proves item 3 of Theorem 1.
