# Changing primes at a prescribed pair

[Result](README.md) · [Larger windows](choices.md)

## 1. Pair measure

Use the conditioning on the index, dimension and thresholds in [the preceding chapter](choices.md#1-lists-fixed-throughout-the-process). Let $`c_0`$ be the rate of the whole process, unconditioned. For any event $`E`$ fixed by translations and positive rational dilations, the ordered distinct pair intensity of the whole process restricted to the event is

```math
\Pr(E)c_0^2\,dg\,dh,\qquad
g\in G,\quad h\in G, \tag{7}
```

where $`g`$ is the first position and $`h`$ the displacement, and $`dg,dh`$ are Haar on $`G=\mathbb R\times\mathbb A_f`$. Indeed by the original product law its density is bounded, depends only on $`h`$ and is unchanged by rational dilations. The [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) makes it constant on each real half, with the same constant by symmetry. That proof applies with the full set of primes and $`m=1`$, since it only uses primes in the specified progressions and rescaling an arbitrary finite denominator. To identify the constant take ordinary counts on $`[0,T]\times K`$. Dividing by $`T`$ gives convergence in mean square to $`c_0`$ by product pairs, so the restricted factorial second moments divided by $`T^2`$ converge to $`\Pr(E)c_0^2`$.

In particular (7) holds under our conditioning and given all the lists $`J_A`$. Write $`\nu`$ for the law with counting measure over the ordered distinct pairs in the ordinary cell, taken per unit time of roots. Thus the first time belongs to $`[0,1)`$. Keep the real ergodic component $`\omega`$ of the configuration, the first finite coordinate $`j\in K`$, and $`h=(s,a)\in\mathbb R\times K`$. Optionally one can restrict to selected pairs by any measurable equivariant rule, possibly retaining the two extra marks. Use only rules fixed under translations and positive rational dilations. Formula (7) is then an upper bound. The measure of each window $`|s|\le R`$ is finite, and on each such window the $`\omega`$ marginal is absolutely continuous with respect to the component law. The latter follows just by counting the pairs in samples of the given components.

Take an integer $`J\to\infty`$. Draw $`i`$ between $`\lceil\log J\rceil`$ and $`J`$ with weights $`1/i`$. Write $`P=2^i`$ and use uniform distinct primes $`p,q`$ in $`[P,2P)`$. The number $`m_i`$ of primes there is $`\gg P/i`$. Choose $`b\bmod q`$ uniformly, with representative between $`0`$ and $`q-1`$. All these draws start independently of the pair data. Work on $`|s|\le R`$ and weight the joint measure by

```math
p1_{\{a\in pK\}}. \tag{8}
```

This is a bounded-mass family of measures for each fixed $`R`$. With $`j_0`$ the representative of $`j\bmod p`$ in $`[0,p)`$ change the whole process by

```math
(t,z)\ \longmapsto\
\big(qt/p,(q/p)(z-j_0)+b\big). \tag{9}
```

Both points stay in the ordinary cell. Use primes on symbols for target data. Real components are pushed forward under this transformation with $`j_0`$ fixed. The source and target displacement windows satisfy $`|s|\le R,\ |s'|\le 2R`$.

Both marginals of the weighted data have the following control. A sequence of events on the source data of $`\nu`$-mass tending to zero in the indicated window has weighted mass tending to zero. The same holds on the target, using its own stated window. For the source this follows since the averaged weight (8) tends to one in $`L^2(K,da)`$. Indeed the marginal probabilities $`w_p`$ satisfy $`w_p\ll1/(p\log J)`$, giving variance $`\sum_p w_p^2(p-1)=O(1/\log J)`$ by independence. For the target fix $`p,q`$. For each $`j_0,b`$ the condition on the source finite coordinates is carried to the requirement that the two target marks be $`b\bmod q`$. The new real root interval has length $`q/p`$. By stationarity, summing over $`j_0`$ and averaging over $`b`$ gives the weight $`p1_{\{a'\in qK\}}`$ in the rescaled gap window. This is at most twice the corresponding weight at $`q`$.

These marginal statements concern tests of the pair data alone, without access to the sampled primes. They apply also to any finite list of prescribed measurable rows, including rows depending on the displacement or on the component. For fixed $`p,q`$ we also have the following useful control on events determined by $`J_A`$. By (7) their mass after the weighting (8) is at most $`2R c_0^2`$ times their probability under the conditioned component law.

## 2. The intermediate component

Use [Lemma 2](choices.md#2-large-primes-appearing-together) for the set $`I`$ of all primes in all the sampled blocks, choosing $`M\to\infty`$ sufficiently slowly and requiring $`M\le\log J`$. Thus its good event for the **whole set** holds at the source off a set of vanishing weighted mass. The excluded primes in (3) have vanishing probability for the draw of $`q`$ even after the weighting, since the fraction in each block is uniformly small and the exclusion uses only the lists. Outside another set of vanishing weighted mass we have

```math
p\notin J_{A_0},\qquad
\text{no prime }l\le 4P\text{ has both }p,q\in J_l. \tag{10}
```

In fact the numbers of possible ordered prime pairs failing the two conditions are bounded by $`r|A_0|m_i`$ and $`4r^2 P`$. Divide by $`m_i(m_i-1)`$ and use (7) for the lists.

Call the component in $`D_qX`$ the intermediate one. Use the superscript $`+`$ from Lemma 2 for it. The target in (9) comes from this intermediate process by projection mod $`p`$, since it amounts to subtracting $`qj_0-pb`$ from the finite coordinate before division by $`p`$. Throughout, different choices of integer representatives allow a further finite translation in $`K`$. These translations have no effect on the lattice or its bodies. It follows by (4), (10) and the definition of the lists that, in the common rational space,

```math
\begin{aligned}
  &K_\infty^+=qK_\infty=pK_\infty',\\
  &K_\ell^+=qK_\ell\quad(\ell\ne l),
    \qquad K_l^+=pK'_l.
\end{aligned} \tag{11}
```

Here the prime $`l`$ supplied by Lemma 2 belongs to $`(M,2q]`$ and $`q\in J_l`$. At that place the intermediate marginal of $`Y_l`$ is just the image of the target marginal by multiplication by $`p`$ up to translation, since $`p\notin J_l`$.

For each fixed $`B\ge1`$ we also have, in the sense of a loss tending to zero in weighted measure,

```math
a_B^+\ge a_B-o(1). \tag{12}
```

Indeed in Lemma 1's weight $`w`$ ignore all finite conditions above $`M`$. The resulting double average in the intermediate component is exactly the like average in the source by the low equality in (4) and the real scaling in (11). It is thus at least $`a_B`$. The last assertion of Lemma 2 restores all the omitted conditions except that at $`l`$ at cost $`o(1)`$. At $`l`$ use the preceding comparison with the target. In that ordinary target law the whole tail above $`M`$ concentrates with probability tending to one in a single translate of the product of the $`K_\ell'`$ there. This is the same absolute continuity argument as in Lemma 2, transferred by the target marginal control of §1. Consequently the $`l`$ condition costs $`o(1)`$ as well, even for this choice of $`l`$.

## 3. Separation

**Lemma 3.** For fixed $`B\ge1`$ the weighted mass on which there exist

```math
b_1\in\Gamma^*\setminus\{0\},\quad
b_2\in(\Gamma')^*,\qquad
\|b_1\|_*,\ \|b_2\|_*'\le B,\qquad b_1=(q/p)b_2
```

tends to zero.

Indeed on (11)

```math
b_1/q=b_2/p\in(\Gamma^+)^*.
```

Use the first expression for integrality at every finite place except $`l`$, and the second there. This row has intermediate norm at most $`B`$ by the real scaling, and nonzero real pairing with $`u`$ of magnitude at most $`B/P`$. We may require $`a_B^+\ge a`$ at arbitrarily small limiting cost by taking $`a>0`$ small. This uses (12), $`a_B>0`$ and the source marginal control.

At each component of the source mark the primes $`q\in[2^i,2^{i+1})`$ for which the corresponding intermediate component has $`a_B^+\ge a`$ and a row of the indicated norm and pairing size. These properties use only the real component of the source, since every $`D_q`$ pushes it to a real component. Under the ordinary law the expected fraction of marked primes is $`O_B(2^{-i}/a)`$ by invariance under $`D_q`$ and [Lemma 1](short.md#2-a-count-in-a-time-interval). These bounds are summable over $`i`$ for fixed $`a,B`$. Thus almost surely the fractions tend to zero over the whole sequence of blocks.

By absolute continuity the same is true for $`\nu`$ in the source window. The supremum of these fractions over $`i\ge\lceil\log J\rceil`$ therefore tends to zero in the weighted measure as well, by §1. Conditional on the source data, $`i`$ and $`p`$, the prime $`q`$ is still uniform among the other primes of its block under the weighting. The weighted mass of choosing a marked prime tends to zero. This proves Lemma 3.
