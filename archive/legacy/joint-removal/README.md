# Removing real and finite recurrence together

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In the stationary model with rational dilations, any cover can be replaced by a cover with neither recurring real differences nor recurring finite differences, even allowing changes of finite coordinates. We pay only for the points outside both lists in the original process. The change of law uses [the finite tests of Aligned Pairs](../aligned-pairs/README.md#1-finite-tests). It need not select a subcover of any one realization.

## 1. Coverings

Take $`G=\mathbb R\times\mathbb A_f`$ and $`K=\widehat{\mathbb Z}`$, with Haar measure $`dg`$ giving $`[0,1]\times K`$ volume one. Use an affine-invariant process, meaning invariant under all translations and simultaneous positive rational dilations. It has finite positive mark measure $`\alpha`$ on a standard Borel space $`S`$, first intensity $`dg\,\alpha(dx)`$ and ordered factorial pair intensity the square of this measure. The marks travel unchanged with the points.

Let $`Y_R`$ be the list of points with [recurring real gaps](../independent-inputs/README.md#3-application-to-two-recurrence-tests) and $`Y_*`$ the list with recurring finite differences [after any admissible change of labels](../tree-charts/README.md#1-charts). Use the ordered joint extension realizing this union. Put

```math
Y=Y_R\cup Y_*,\qquad Z=X\setminus Y,\qquad
\beta=\alpha_Z.
```

Here $`\beta`$ is the [mark rate](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) given all affine-invariant data. It can be random.

For a jointly Borel family $`D_x\subseteq G`$ let a point at $`g`$ with mark $`x`$ cover $`g+D_x`$. For a fixed positive integer $`k`$ assume almost surely at least $`k`$ points cover zero. Suppose

```math
m=\int |D_x|\,d\alpha(x)<\infty,\qquad
z=\int |D_x|\,d\beta(x).
```

In the interval case take $`D_x=[-\ell(x)/2,\ell(x)/2]\times K`$ with $`0<\ell(x)<\infty`$. Almost sure coverage of zero is equivalent to almost sure coverage of almost every real time by the intervals with labels in $`K`$. This family is locally finite almost surely by the integrability of $`1+\ell`$, so it also covers the whole real line.

## 2. Results

**Theorem 1.** For intervals at $`k=1`$ we have almost surely

```math
z>1.504. \tag{1}
```

More precisely for almost every $`\beta`$ there is an affine-invariant interval cover, again with product factorial pairs, of mean at most $`z`$, with $`Y_R=Y_*=\varnothing`$ almost surely. If the set of allowed lengths is a fixed compact subset of $`(0,\infty)`$, write $`m_*`$ for the infimum of means among such covers **without** imposing the two emptiness conditions. The infimum is attained and $`z\ge m_*`$. Every minimizing law has both lists empty.

This extends [removal of exact joint displacements](../prime-removal/README.md#1-result). The lists here include points with recurrence in just one coordinate. For instance at $`m=2`$, even their union has weight less than $`0.496`$. Existence of a cover at that mean remains open.

**Theorem 2.** For the general sets and any $`k`$, almost surely

```math
z>k+\tfrac14. \tag{2}
```

We give a replacement that also controls the rates of individual marks. This requires allowing more than one mark at the same position, for example when covering sets with the same center need not be nested.

**Theorem 3.** For almost every $`\beta`$ there is a probability mixture of laws with the following properties.

* In almost every law the process of positions is simple and affine-invariant. A position carries a single mark $`C`$ which is a nonempty finite multiset in $`S`$. With this mark the process has a finite positive rate measure $`\eta`$, product ordered factorial pairs and $`Y_R=Y_*=\varnothing`$ almost surely. The multiset supplies the original covering sets $`D_x`$ for its members with multiplicity, and almost surely zero is covered at least $`k`$ times in total.
* Write $`\gamma=\int\sum_{x\in C}\delta_x\,d\eta(C)`$. Taking expectations over the mixture, in the order of nonnegative measures,

```math
\mathbb E\gamma\le\beta,\qquad
\mathbb E(\gamma\otimes\gamma)\le\beta\otimes\beta. \tag{3}
```

* For intervals at most $`k`$ members are needed at each position. In particular for $`k=1`$ the output uses the original mark space.

The averages in (3) matter. We do not assume componentwise domination of the rates.

## 3. Proof

1. [Sampling and dilation](sampling.md) averages over finite sets of affine maps. This restores the symmetries while sending every fixed window into the region controlled by the finite tests.
2. [Limit laws](limits.md) passes coverage for measurable sets, treats coincidences and recovers the product pair law.
3. [Minimizing the rate](minimum.md) removes recurrence in the new processes while keeping both measure bounds.
4. [Covering estimates](bounds.md) proves (1) and (2).
5. [Finite checks](checks.md) test the averaging identities and the covering inequalities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
