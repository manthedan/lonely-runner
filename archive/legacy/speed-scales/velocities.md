# The largest speed scale in a nonzero discrepancy

[Main results and proof index](README.md)

Use the [pair problem](../valuation-profiles/README.md#3-a-necessary-divisibility-pattern) with no assumption on common prime factors. Take a **minimal** finite system witnessing failure as in [the operator proof](../valuation-profiles/profiles.md#1-a-compact-witness). Use the scale $`B_N`$ of [real shifts](real.md) and put

```math
R_N=\max(1,\|a_{*,N}\|,|h_{*,N}^T k|),
```

where the star denotes the primary presentation, $`a_{*,N}`$ is the real row on physical horizontal variables and $`k`$ the chosen layer. Thus $`R_N\ll_k B_N`$. A bounded change of layer basis may be used to take the required layer along the first coordinate when it is nonzero.

**Claim.** After passing to a subsequence one can keep a nonzero discrepancy on sublists supporting the two sparse channels, so that for some $`M_N\ge B_N`$ the following hold.

* Both sublists have all speeds at most $`C M_N`$ for a fixed constant $`C`$.
* If $`R_N=o(M_N)`$, both sublists have speeds at least $`M_N/C`$.
* Otherwise one may take $`M_N=B_N`$ with $`R_N\asymp M_N`$, and at least one sublist has all speeds at least $`M_N/C`$.

In particular, in decreasing order of scale, among the primary and two sparse channels the first two must be comparable, with at least one of them sparse. No additional observed coefficient may have a larger order of magnitude.

## 1. Taking a real shift limit

The case $`M_N/B_N\to\infty`$ is covered by [the first separation](real.md#3-the-limiting-label-space). Use its remaining alternative, in which both sparse channels are supported on $`v\le C B_N`$. Include the limit of $`v/B_N`$ as a coordinate on each channel of the label space. One can take separate positive-speed parts $`v\asymp B_N`$ and slow parts $`v=o(B_N)`$ in a nonzero rectangular test of the discrepancy. Indeed decompose each side according to whether the limit of this coordinate is positive or zero. On the positive part we can truncate away from zero by the bounded kernel. The zero part can be realized by a cutoff $`v\le \delta_N B_N`$, $`\delta_N\to0`$ sufficiently slowly. To see this first restrict using small fixed positive continuity points for the raw masses and then pass down the diagonal. The same centered-count and pair formulas apply to the resulting sequences of interval families. Throughout this argument elections use the original list.

Use the real changes

```math
t\mapsto t+u/(N B_N).
```

Pass to limits of the rows $`(a_N,h_N^T)/B_N`$ in every factor. Write $`\alpha_E`$ for the limit of the first part, extended by zero on the vertical coordinate, and $`\alpha_h`$ for the limit of the second part. Thus at least one factor has $`(\alpha_E,\alpha_h)\ne0`$. In fact the linear row norms grow to infinity since the horizontal frame columns tend to zero and carry nonzero integral speeds. The changes on ordinary observations are the joint flows of [the shear lemma](shears.md).

One can use all rational $`u`$ simultaneously. Retain all the marks at the prescribed layer on the countably many eligible primitive columns in local charts. The changes of time preserve the limiting law of the ordinary system with these marks, with the mark following the original column. Indeed on compact subcharts the changed ordinary observations converge by the physical formulas for the frames, while the mark uses the same original horizontal index on the transported column. Exhaustion with chart boundaries of measure zero proves the assertion for each fixed finite set of columns.

For either slow channel the centered count is unchanged in the limit by the interval-difference bound of [the separation argument](real.md#2-separated-tests). For a channel of speeds comparable to $`B_N`$, realize the centered counts as the isometric copy of the real-position and label space in [the translation representation](real.md#4-real-translations-on-the-fast-band), using $`x=N B_N(t-a)`$ at center $`a`$. Only the ordinary winner tests at clock one are needed. The changes act by translations in $`x`$, also when the ordinary data now vary. All these transformations are legitimate on a common limiting probability space. For instance retain a countable family of label tests, rational intervals in $`x`$ and their rational translates, and take a joint limit together with the slow counts and observations. Approximation extends the transformation identities and the conditional Gram law to the Hilbert spaces used below.

For a primitive column $`b`$ at the required layer let

```math
d_b=r_b-\mathbb E[r_b\mid Z]
```

on its chart, where $`r_b`$ is a fixed bounded test of the mark and $`Z`$ denotes the full ordinary observations. This definition is consistent across charts and equivariant under the transformations by uniqueness of conditional expectations. With centered counts $`X_1,X_2`$, the discrepancy on this column is detected by

```math
\mathbb E[d_b X_1\overline{X_2}\mid Z]. \tag{1}
```

Indeed the [marked first moment and unmarked Gram formula](../valuation-profiles/README.md#2-a-first-moment-with-a-mark) remove all single terms and the common-center term. Conversely if (1) vanishes for every choice then the pair assertion follows. One may work at primitive columns throughout by the content reduction of the cited operator proof, also when the initial discrepancy was chosen using all nonzero columns. Restriction to fixed content changes the scale $`R_N`$ by at most a fixed factor.

## 2. A slow primary and two slow channels

Suppose $`R_N=o(B_N)`$ and both channels are slow. The shear then fixes the primary linear and required offset data, the candidate columns at their prescribed layer and their marks. On this retained system use the finite sum of candidate weights from the compact witness, times an arbitrary bounded ordinary test of the full observations.

The pair discrepancy against such a test is unchanged on translating just its full ordinary factor by any rational time of the flow. Thus this factor may be projected to the invariant functions. In detail the closed convex hull of the translates in ordinary $`L^2`$ has a unique point of least norm, invariant under the rational flow and hence the real flow by strong continuity. The convex hull approximations have a common supremum bound, so converge also against the integrable discrepancy by truncation. The invariant point is the orthogonal projection since the difference from the initial factor is orthogonal to invariant functions.

By [the shear lemma](shears.md) at least one nonprimary factor or free offset is then removed, with all required primary data retained. The reduced ordinary system still satisfies the presentation and coefficient hypotheses, as in [the finite reduction](../pair-incidence/lifts.md#1-when-some-other-variable-is-needed-for-a-unit). The discrepancy against this projected test vanishes by minimality, a contradiction.

## 3. A slow primary with just one channel at the largest scale

Suppose $`R_N=o(B_N)`$ and only channel one is of order $`B_N`$. The primary column may be chosen measurably from the fixed required data on any compact primary chart. Then $`d_b`$ is invariant under the changes, extended by zero off the chart. The vector $`d_b X_2`$ is invariant and in $`L^2`$.

Let $`\mathcal H`$ denote the label Hilbert space of channel one. The map on simple tensors

```math
b_0\otimes f\ \longmapsto\ b_0(Z) X_f,
  \qquad f\in L^2(\mathbb R;\mathcal H),
```

where $`X_f`$ denotes a centered count, extends by the unmarked conditional Gram formula to an isometry from the Hilbert tensor product with $`L^2(Z)`$. It intertwines the real changes at rational times with the ordinary action times translations on $`\mathbb R`$. The latter tensor product has no invariant vector. For example its matrix entries on simple tensors tend to zero at positive integer times by Cauchy–Schwarz on the first factor and weak convergence of translates to zero on the second. Extend by density.

The image is a closed invariant subspace, so the projection of $`d_b X_2`$ onto it is zero. This proves (1) vanishes in this case as well, using real tests or complex conjugation as needed. The same argument applies with the channel roles exchanged.

## 4. A primary at the largest scale and two slow channels

Now suppose $`R_N\asymp B_N`$ and both channels are slow. On the primary chart the limiting speed in units of $`B_N`$ is

```math
u_*(x)=\alpha_E (x,0)+\alpha_h k.
```

It is a nonzero affine function, so almost surely no candidate has zero speed, by the ordinary intensity formula. For a nonreal test of (1) use real and imaginary parts. If (1) is nonzero with positive probability, truncate the invariant product $`X_1\overline{X_2}`$ at a sufficiently large fixed absolute bound to obtain a bounded invariant variable $`H`$ still giving a nonzero correlation. This works by integrability and the common bound on the mark. Thus with some positive probability in $`Z`$ there exists an eligible primitive column in a fixed bounded chart such that

```math
|\mathbb E[d_b H\mid Z]|>\varepsilon \tag{2}
```

for some fixed $`\varepsilon>0`$. Restrict to one sign of $`u_*`$ and to $`|u_*|\ge\varepsilon'`$ for a fixed $`\varepsilon'>0`$, keeping positive probability.

Test this event at positive integer times of the ordinary flow. Almost every ordinary point in the event returns infinitely often. Indeed points with no positive return have disjoint forward images and form a null set, and a point with only finitely many returns eventually enters that null set. On returning, the chosen column pulled back to the initial frame satisfies (2) by covariance of the conditional expectations and invariance of $`H`$. Infinitely many different columns must occur, since the real vertical coordinate of any one of them is translated by $`n u_*(x)`$ at time $`n`$, so lies in the bounded window only finitely often.

Conditionally on the original ordinary point the variables $`d_b`$ for those columns are pairwise orthogonal by [conditional independence at two columns](../pair-incidence/README.md#2-conditional-independence). Indeed distinct primitive columns on the same nonzero layer are linearly independent. On the zero layer primitivity and the chosen sign exclude opposite representatives, and the horizontal dimension is at least two. We can impose the orthogonality and the pullback identities simultaneously on a conull set, since the indexed family and the return times are countable. Conditional Bessel gives

```math
\sum_b |\mathbb E[d_b H\mid Z]|^2
  \le 4\|r\|_\infty^2\,\mathbb E[|H|^2\mid Z].
```

This contradicts the infinitely many terms in (2). Together with §§2–3 and the initial separation this proves the claim.
