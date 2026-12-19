# Rational planes and projection indices

[Statement and proof index](README.md)

Use the [support and direction](support.md#2-one-direction-in-a-finitely-generated-group) for a color in a marked component. In the rational vector space $`\Gamma\otimes\mathbb Q`$ let $`U`$ be the smallest rational subspace whose real span contains $`u`$. It exists and is finite-dimensional. Inside the rational span of any sufficiently large $`H_\delta`$ one takes all rational linear equations vanishing on $`u`$. This gives the same subspace in any larger rational coordinate system. The real extension of a rational subspace $`V`$ will be written $`V_{\mathbb R}`$.

## 1. When a plane carries positive density

We show that the color has positive upper real density in some affine rational plane if and only if $`\dim_{\mathbb Q} U\le2`$, up to null sets. This includes planes chosen from the sample. It is enough to use the countably many rational direction spaces $`V`$ of dimension at most two spanned by differences from $`\Gamma`$, since one can take the span of the points actually in the plane. These rational spaces are considered in the physical group $`\mathbb R\times\mathbb A_f`$ using its rational vector space structure. The embedding of $`\Gamma`$ extends injectively over $`\mathbb Q`$. When discussing $`u`$ and $`V_{\mathbb R}`$ we take **abstract** extension of scalars to $`\mathbb R`$.

Fix such a $`V`$. For a sample in the component, partition the points of this color into cosets of $`V`$. Each coset has an asymptotic count per unit time almost surely, in both time directions, by applying the [marked class argument](../prime-atoms/classes.md#1-weights-of-the-classes) with the coset partition in this component. In detail the measure sums over the nonempty cosets and then integrates over the component. The number in the unit interval of the indicated coset is square integrable on this sigma-finite space. Its time averages converge in mean square and almost everywhere. Apply the pointwise theorem to the function integrated over a unit time, then compare consecutive integer endpoints. The boundary count errors divided by the window length tend to zero almost surely by the original finite second moment in this component and Borel–Cantelli. They also tend to zero in mean square on the marked space by domination by the summed count before partition.

Writing $`N_j(T)`$ for the counts of the cosets in $`[0,T]`$, it follows that $`\mathbb E_\xi\sum_j N_j(T)^2/T^2`$ has limit the expected sum of the squared rates. If a coset has positive rate with positive probability, the limit is positive. Taking $`\delta`$ small enough, the pair estimate of [§1 on the limiting frequencies](support.md#1-a-limiting-distribution-preserved-by-projection) implies that $`V\cap H_\delta`$ is unbounded in real coordinate. Indeed bounded displacements contribute only $`O(T)`$ expected pairs by local finiteness of the displacement measure. Thus $`u\in V_{\mathbb R}`$, giving $`U\subset V`$.

Conversely, if $`U`$ has dimension at most two take $`V=U`$. For sufficiently small $`\delta`$, $`H_\delta`$ lies in a union of finitely many cosets of $`U`$. Indeed project its finitely generated group modulo the rational subspace $`U`$. The image is a lattice in its real span and the image of $`H_\delta`$ is bounded since $`P(H_\delta)`$ is bounded. For any one of those cosets of **displacements**, the number of ordered point pairs with that displacement coset is at most $`\sum_j N_j(T)^2`$ by Cauchy–Schwarz, since translation permutes the cosets, including empty ones. For small $`\delta`$ the high-frequency pairs have expected count bounded below by a fixed positive multiple of $`T^2`$, so the expected sum of squared rates is positive. Existence of a positive-rate coset then holds almost surely by ergodicity. This proves the equivalence.


## 2. The shape and the subgroup

Fix $`\delta>0`$ on the set of components with $`\nu([0,\delta])<1/2`$. This condition is preserved in [each projection](support.md#1-a-limiting-distribution-preserved-by-projection). Write

```math
H=H_\delta,\qquad D=\langle H\rangle,\qquad V=D\otimes\mathbb Q,
  \qquad B=\overline{\operatorname{conv}}\,P(H)\subset\ker L\cap V_{\mathbb R}.
```

Thus $`D`$ is a lattice in $`V_{\mathbb R}`$ of some rank $`n\ge1`$. The body $`B`$ is compact, symmetric and has interior in the indicated kernel, since $`H`$ is symmetric and spans $`V`$. The finite mark map is written $`\lambda:V\to\mathbb A_f`$.

The image $`\lambda(D)`$ is dense in $`K`$. Otherwise it is contained in $`pK`$ for some prime $`p`$, by the cyclic structure of the finite quotients. But the expected count in $`[0,T]`$ of same-residue ordered pairs in this component, divided by $`c^2T^2`$, tends to $`1/p`$. Use mean-square ergodicity on each of the $`p`$ residue counts of the color, with the known first intensities. This contradicts the limiting lower bound strictly above $`1/2`$ for pairs with displacement in $`H`$.

Under zero projection modulo $`d`$ the new support is $`H'=d^{-1}(H\cap\lambda^{-1}(dK))`$. Its rational rank cannot increase. Since it has the same distribution in the projection-invariant restriction by $`\nu`$, the rank stays equal almost surely. We identify its rational span with $`V`$ and compare all the quantities on this one space. The direction determined by $`H'`$ is exactly $`u`$, since $`h'/L(h')=h/L(h)`$ when $`h'=h/d`$. In particular $`U`$ is preserved. The new body $`B'`$ is contained in $`B/d`$, and the subgroup $`dD'`$ has index at least $`d`$ in $`D`$ by density of the image. The ratio

```math
\frac{\operatorname{vol}_{n-1}(B)}
{\operatorname{covol}_n(\{(L(v),P(v)):v\in D\})}
```

uses Lebesgue measure on the real axis and any one volume form on the kernel in both numerator and denominator. It is intrinsic, finite and positive, also with the usual volume one in dimension zero. Its numerator decreases by a factor of at least $`d^{n-1}`$, and the new denominator is $`[D:dD']d^{-n}`$ times the old one. Thus the ratio cannot increase. Stationarity gives equality, proving

```math
dB'=B,\qquad
dD'=D\cap\lambda^{-1}(dK). \tag{1}
```

The data used here are measurable in the component. For instance, generators and bases can be taken from countable lists, testing containment by countably many relations. Real directions use the limits in [the support argument](support.md#2-one-direction-in-a-finitely-generated-group), and volumes of bodies are obtained from increasing finite convex hulls. One need not have an invariant rule for choosing a basis.


## 3. Restriction to the direction space

Let $`D_U=D\cap U`$. It spans $`U`$ since $`U`$ is rational inside $`V`$. The image of $`D_U`$ in $`K`$ has finite index after closure. Otherwise this closure has Haar measure zero, by the Haar measures of its open subgroup approximations. Since $`H`$ is in finitely many $`U`$-cosets by the bounded projection argument in §1, it is in finitely many $`D_U`$-cosets. Its finite digits would thus lie in arbitrarily small unions of congruence classes in Haar measure. As for the single-prime count above, the limiting pair proportions for any fixed finite congruence test on the difference equal Haar probabilities. This is impossible for $`H`$.

Write the closure as $`I K`$, $`I\in\mathbb N`$. By (1), restricting to $`U`$ and taking the image under $`\lambda`$,

```math
I'=\frac{I}{\gcd(I,d)}.
```

Here intersecting a dense subgroup with the open group $`dK`$ gives a dense subgroup of the intersection. The law of the finite index is unchanged, so $`I'=I`$ almost surely, for every $`d`$. Therefore $`I=1`$ and

```math
[D_U:dD'_U]=d. \tag{2}
```

The dimension of $`U`$ cannot be one. In that case a generator of $`D_U`$ has finite part a unit at every prime. Two different members of $`H`$ in one $`D_U`$-coset cannot both occur as displacements from a common root in a typical sample. Their difference, a nonzero integer multiple of the generator, would have only finitely many prime agreements. By [the product pair law](../prime-atoms/collapse.md#1-finding-a-short-hidden-vector), almost surely every observed difference has infinitely many such agreements. Since $`H`$ uses only finitely many cosets, the number of high-frequency pairs in $`[0,T]`$ would have expectation $`O(T)`$.

In particular, for a planar color the dimension is exactly two. In an ordered basis of $`D_U`$, let $`\rho_\infty`$ be the linear form on $`U_{\mathbb R}`$ vanishing on $`u`$ such that the matrix with rows $`L,\rho_\infty`$ has determinant one. Put

```math
b_0=\max_{v\in B\cap U_{\mathbb R}}|\rho_\infty(v)|>0.
```

Only the sign of $`\rho_\infty`$ depends on the basis orientation. By (2) any basis of $`D'_U`$ has determinant of absolute value $`1/d`$ in the old basis, so $`\rho_\infty'`$ on the common space is $`\pm d\rho_\infty`$. Hence $`b_0`$ is preserved by (1).
