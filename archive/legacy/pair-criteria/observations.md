# Examples of observations

[Results](README.md) · [Pair criterion](kernel.md) · [Cover tests](cover.md)

## 1. Mark rates and invariant data

Take the joint affine law, including any auxiliary data, on a standard probability space. Write $`\mathcal I`$ for the field invariant under all translations and positive rational dilations. Include membership in any countable family of equivariant selections as extra marks. Write $`\alpha_\omega`$ for the joint mark rate in this enlarged space, recovered by broad counts. By [the rate and pair calculation](../independent-inputs/location.md#2-the-atoms) it is $`\mathcal I`$-measurable and the first and factorial pair intensities given $`\mathcal I`$ are

```math
\mu_\omega=dg\,\alpha_\omega(dx),\qquad
\mu_\omega\otimes\mu_\omega.
```

In particular the variance about the actual rate times volume equals mean count for each mark and box test. The original mark rate is unchanged by conditioning, by mean square convergence of broad counts.

In these examples take all of $`\mathcal I`$ in the observation. To use Theorem 1 with $`\mu_\omega`$ it suffices to prove

```math
\mathbb E[X\mid B]=\mu_\omega \tag{9}
```

in this enlarged mark space. Indeed disintegrate given $`\mathcal I`$. Joint invariance for fixed positive rational dilations passes immediately to almost every component. For translations one may first pass on a countable dense set when working with continuous actions. More generally, using countably many determining tests, invariance and equivariance hold almost surely in the component for Haar almost every translation by Fubini, and hence for each fixed one by taking differences. Equation (9) also passes to almost every component. The root argument therefore applies there.

Here an invariant field, or any field stable under the affine action, can be represented by a point action on a standard Borel factor. To see this, choose countably many bounded generating tests $`f_j`$ modulo null sets, possible by separability. Record the countable tuple of functions of $`g\in G`$

```math
g\longmapsto f_j(D_q T_g\omega)
  \qquad (q\in\mathbb Q_{>0})
```

in $`L^1_{\mathrm{loc}}(G)`$. These spaces have their usual Polish topology. Translations act by shifting the argument, and a dilation $`D_d`$ replaces the coordinate $`q`$ by $`qd`$ and the argument by $`g/d`$. These are measurable group actions. The recorded functions are measurable on the field, as can be tested by integrating on a countable family of boxes. Conversely averages near zero recover each $`f_j`$ in mean. For instance, averaging on shrinking symmetric boxes forms an approximate identity in local mean on the argument variable for each bounded function. The expected absolute error at any fixed argument is the same by stationarity, giving the assertion at zero by bounded convergence and integration. This construction avoids any evaluation of a function class at an exceptional point.

## 2. Components and translates of residue observations

For the finite translation component, average a count on a product of a bounded time interval and a coset of a compact open subgroup over the translations by $`(n!)^{-1}K`$. Once this contains the subgroup, we obtain the count on the enlarged cell times the quotient of the original and enlarged volumes. The variance estimate of §1 gives convergence to the right side of (9) in mean square on this test. This proves (9) for finite translation components. For real translation components use a long real interval and the same estimate on the resulting averaged count, or the time average of a unit interval count followed by translation invariance. Thus the first assertion of Theorem 2 follows.

For the larger observation in Theorem 2(2) let $`P_L`$ denote averaging by the finite translations in a compact open subgroup $`L`$. Use a prime $`p\le P`$ sampled with weights proportional to $`1/p`$, and send $`P`$ to infinity. Each bounded test $`u`$ in the [residue observation](../residue-phases/joint.md#1-the-observation) satisfies

```math
\mathbb E_p\|P_{p^{-1}K}u-u\|_2^2\to0.
```

Indeed this holds on the full finite component field and on each of the [real generators](../residue-phases/siblings.md#1-the-estimates) on the extension, and passes to bounded products and limits. The additional finite chart observations are also in this same finite component field by [the reanchoring identity](../tree-charts/charts.md#1-the-new-translations).

Now take finitely many tests $`u_i(D_{q_i}T_{g_i}\omega)`$ from these fields and a positive integer $`M`$ with all $`q_iM`$ integral. The transformed tests satisfy the same approximation using $`P_{(M/p)K}`$. Indeed their errors equal the errors on the original tests for the subgroups $`(q_i M/p)K\subset p^{-1}K`$, which can only be smaller by orthogonal projection. The approximation passes to the product by telescoping the differences under translations, since the squared projection error equals half the mean squared change under uniform translation in the averaging subgroup.

For each fixed count test as above, averaging by $`(M/p)K`$ gives convergence to its value under $`\mu_\omega`$ in mean square. In fact once $`p\nmid M`$ the sum of the test subgroup and the averaging subgroup has volume at least $`p/M`$. The average is the corresponding enlarged count times the volume ratio, and the squared error is $`O(M/p)`$ by §1.

Use self-adjointness to pair each product with the count. The two convergence statements give (9) against all such products, hence on the generated field. Passing to subfields containing $`\mathcal I`$ is immediate. This proves Theorem 2.

## 3. More normalizations

One may combine real flows and the following actions by products, using countably many coordinates. We give $`\tau(t,z)`$ and the corresponding translation $`a_q`$. An action means any jointly measurable action of the indicated parameter group on the observation space.

* For $`\prod_p\mathbb Z_p^\times`$ take the unit parts of the coordinates $`z_p`$, and use the unit parts of $`q`$. All coordinates are nonzero almost everywhere.
* For a set of primes $`S`$ with $`\sum_{p\in S}1/p<\infty`$ use the valuations at $`S`$ of $`z`$ and $`q`$, respectively, in the direct sum of copies of $`\mathbb Z`$. Finiteness of the support holds by Borel–Cantelli on every compact exhaustion.
* For a real flow and real coefficients with $`\sum_p c_p^2/p<\infty`$ take

```math
\tau(t,z)=\sum_p c_p\left(\nu_p(z)-\frac1{p-1}\right),
  \qquad a_q=\sum_p c_p\nu_p(q).
```

On integral Haar coordinates the terms are independent centered with summable variances by the geometric law. The series converges almost surely by the square-integrable martingale theorem. On larger compact cells $`(n!)^{-1}K`$ only finitely many terms change under rescaling to integral coordinates.

These conditions concern the action on the observation. Strong continuity or extension of the corresponding operators alone would need an additional argument, since the translated kernels in the proof of Theorem 1 may be singular.
