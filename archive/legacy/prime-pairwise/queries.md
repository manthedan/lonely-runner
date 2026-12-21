# What additional information from joint queries would require

[Results](README.md) · [Carrier marks](marks.md) · [Triples](triples.md)

## 1. A square summability criterion

Suppose in addition to [the intensity hypotheses](factor.md#1-hypotheses) that for every test of the extra mark $`A`$ there is a constant $`D_A`$ with

```math
\mathbb E\left|Z_A(f)-c_A\int f\right|^2
  \le D_A\|f\|_2^2. \tag{10}
```

Take a carrier $`C`$ as in [the marks theorem](marks.md#1-carrier-hypothesis). Let $`\mathcal T`$ be the ordered distinct $`k`$-tuples in $`C`$, $`k\ge2`$, or any equivariantly specified subfamily determined by $`\mathcal B`$. At each $`t\in\mathcal T`$ let $`V_t`$ be a bounded real observation on the full sample, centered given $`\mathcal B`$ and transforming equivariantly with the tuple. We allow $`V_t`$ to depend on its ordered roles. We use a common bound on these observations.

**Criterion.** Almost surely, simultaneously on all tuples satisfying

```math
\sum_{s\in\mathcal T}
|\mathbb E[V_t V_s\mid\mathcal B]|^2<\infty, \tag{11}
```

one has

```math
\mathbb E[V_t Z_A\mid\mathcal B]=0 \tag{12}
```

as a measure for every $`A`$ in the determining family. In particular, a joint mark event that changes the intensity, with its indicator centered to give $`V_t`$, must have infinite sum in (11). No maximality of $`\mathcal B`$ is needed for the criterion.

This holds simultaneously for a countable collection of such tests and subfamilies. The tuples used in the sum only have to include the given tuple, subject to the specified measurability and symmetry. No bound on local $`k`$-th moments is needed.


## 2. An operator exclusion for pointed observations

Restrict $`\mathcal T`$ to its tuples satisfying (11), calling the result $`\mathcal S`$. The measure on $`(B,t)`$ given by the law of the factor variable $`B`$ with counting measure on $`\mathcal S`$ is sigma finite. For instance use tuples in a compact box and bound the number of carrier points there. Its image in the first two positions is absolutely continuous in the sense of null sets relative to product Haar measure by the pair hypothesis on $`C`$.

In coordinates

```math
y=t_1,\qquad w=(\theta_y B,t-y),
```

where $`\theta_y`$ translates by $`-y`$, this measure is $`dy\,dW(w)`$ for a sigma finite $`W`$. Indeed the measure is translation invariant in $`y`$ alone. One can first bound all the displacements in a compact box and bound the number of points in that box around $`y`$. The mass for $`y`$ in a fixed compact set is then bounded by a constant times the expected carrier count there. These restrictions only use $`w`$. Exhaust to obtain the product by Haar uniqueness. The dilation action $`D_q`$ on $`w`$ preserves $`W`$. There is a map $`d(w)=t_2-t_1`$ with $`d(D_qw)=q d(w)`$ and the image of $`W`$ by $`d`$ is absolutely continuous in the same null-set sense relative to Haar measure.

It follows that **every bounded operator** from $`L^2(G)`$ to the space $`\mathcal H=L^2(dy\,dW)`$ commuting with these actions is zero. This is the argument for [two regular coordinates](../prime-locality/products.md#2-no-intertwining-into-two-or-more-regular-coordinates). For precision, the operator has a Fourier multiplier $`M(\xi)\in L^2(W)`$ with

```math
M(q\xi)(w)=M(\xi)(D_q w).
```

If its norm is nonzero on a real half-space then it is constant positive there by rational invariance. Under the probability with density $`|M(\xi)|^2/\|M(\xi)\|_2^2`$ relative to $`W`$, the law of the coordinatewise product $`\xi d(w)`$ does not depend on $`\xi`$ in that half-space, up to null sets. Indeed it is an invariant probability kernel. But $`d(w)`$ has absolutely continuous law for each of these $`\xi`$. Thus if $`\xi`$ is uniform in a unit interval in that half-line times $`\widehat{\mathbb Z}`$, for $`z=\xi d(w)`$ we have

```math
\sum_{p:\, z_p\in p\mathbb Z_p}1/p<\infty
```

almost surely by the product Haar null set argument of [(11) there](../prime-locality/products.md#2-no-intertwining-into-two-or-more-regular-coordinates). Such a $`z`$ independent of $`\xi`$ would make $`z/\xi`$ nonintegral at infinitely many primes almost surely, a contradiction.


## 3. A closed graph

On $`\mathcal H`$, viewed in $`(B,t)`$ coordinates, use the operator

```math
J u=\sum_{t\in\mathcal S}u(B,t)V_t
```

into square integrable functions on the sample. Use the dense linear domain of bounded functions supported on tuples in some compact set with a fixed bound on the number of carrier points in that set, or finite sums of such functions. The graph is equivariant. The operator is closable, as follows.

Suppose $`u_j\to0`$ and $`Ju_j\to g`$ in the respective spaces. For an element $`v`$ of the domain restricted also to tuples with a fixed upper bound on (11), we have

```math
\langle Ju_j,Jv\rangle
  =\left\langle u_j,\left(
  \sum_{s\in\mathcal S} v(B,s)\mathbb E[V_tV_s\mid\mathcal B]
\right)_{t\in\mathcal S}\right\rangle.
```

The vector on the right is in $`\mathcal H`$ since only boundedly many rows with bounded square sums enter, with bounded coefficients. Hence $`g`$ is orthogonal to all such $`Jv`$. Increasing the upper bound and using dominated convergence on each original domain test shows $`g`$ is orthogonal to the entire range. Thus $`g=0`$ and the graph closure is still a graph.

Project $`(0,Z_A(f)-c_A\int f)`$ orthogonally onto this closed graph. The first coordinate of the projection is a bounded operator on $`f\in L^2(G)`$ into $`\mathcal H`$ by (10), commuting with translations and positive rational dilations. Hence it vanishes by §2. Since we have a graph, the second coordinate of the projection vanishes too. Thus $`Z_A(f)-c_A\int f`$ is orthogonal to all $`Ju`$. Taking bounded domain tests and using the centering of $`V_t`$ gives (12), first on countably many determining boxes of $`f`$, then as a measure.

## 4. Two queries and fourth moments

Suppose now that the marks are pairwise independent given the factor. Take $`\mathcal T`$ to be the ordered distinct pairs in $`C`$. For two fixed tests of individual marks write $`h_1,h_2`$ for the centered indicators as in [the triple argument](triples.md#2-a-weighted-incidence-measure), and set

```math
V_{(x,y)}=h_1(x)h_2(y).
```

These variables are centered conditionally. For fixed $`t=(x,y)`$, the terms of (11) with $`s`$ meeting $`\{x,y\}`$ have bounded sum. For instance, for $`s=(x,v)`$ use Bessel on the orthogonal family $`h_2(v)`$ with the test $`V_t h_1(x)`$, giving a bound one. The four choices of shared role suffice.

By the single mark theorem, a change in the conditional intensity after querying the two marks therefore requires, for some tests in the countable determining algebras,

```math
\sum_{\substack{u,v\in C\\x,y,u,v\ \mathrm{distinct}}}
|\mathbb E[h_1(x)h_2(y)h_1(u)h_2(v)\mid\mathcal B]|^2
  =\infty. \tag{13}
```

Indeed if all sums are finite then (12) and the two single mark identities give the unchanged intensity against each rectangle of mark tests. The assertion follows by uniqueness. In particular, conditional independence of every four marks would suffice to allow both queries with no intensity change.

This applies on the full extension to the candidates of [the recurring point theorem](recurrent.md#2-the-extended-setting), at **every fixed positive atom threshold**. To check (10), the second factorial measure of $`Z_A`$ is bounded by the product measure for $`X`$. Its density depends only on displacement and is dilation invariant, hence is a constant $`b_A`$ by the invariant function lemma and symmetry. The diagonal has coefficient $`\mathbb E c_A`$. For normalized indicators of broad boxes of growing real length, (2) holds also in mean square by real ergodic averaging of unit counts with finite second moment. Thus $`b_A=\mathbb E c_A^2`$. Expanding (10) using the conditional expectation (1) gives equality with $`D_A=\mathbb E c_A`$.

In this application (13) tests all pairs on the chosen full carrier. Restricting that sum to one ordinary cell would require a separate argument. The earlier [necessary covering inequality](coverage.md) uses just one query and needs no hypothesis on fourth moments.
