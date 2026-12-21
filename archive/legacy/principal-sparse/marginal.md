# The position and residue of a marked point

[Main results and proof index](README.md)

Use [the system of Theorem C](flow.md#2-the-conditional-statement), in particular (4) for the selected labels. This chapter controls the distribution seen by a single selected point when the moving lattice information and the active columns have been forgotten.

## 1. Primitive incidences

For a raw hit write its rational extended column uniquely as a positive rational $`c`$ times a primitive integral column $`(j,n,k)`$. Thus the original selected indices are $`(c j,c k)`$ and $`c n`$ must be integral. Primitivity is in all coordinates together. The denominator of $`c`$ divides the common denominator of the original selected indices. It suffices to work with fixed $`c`$ and fixed $`k`$. The point position and row speed of the primitive column are

```math
w=(A j,z),\qquad z=N(v_0 t+n),\qquad v_0=a A j+b^T k.
```

At this layer put the mark $`\chi_N(j)=1`$ if $`(c j,c k)`$ is selected and zero otherwise. This mark does not use $`n`$. On the marked columns $`c v_0`$ is a selected speed, so $`v_0`$ is a positive integer comparable to $`B`$ at fixed $`c`$. Also $`v_0`$ is distinct across the marked $`j`$ in this layer. Its pair heights are exactly those of the selected speeds. The condition $`c n\in\mathbb Z`$ is an old congruence condition at sufficiently high fixed level. The original hit condition is $`|c z|\le1`$.

Work with the measure obtained by summing one unit per primitive point on this layer, weighted by $`\chi_N(j)`$, and integrating over $`t`$. We call this the marked incidence measure. We may retain the position $`w`$, the residue $`\eta=(j,n)\bmod m`$ at any fixed level $`m`$, the observations and the indicators $`f_N(qt)`$ of [the preceding chapter](flow.md#3-the-static-coordinates). The unmarked measure drops $`\chi_N`$. On compact position windows these measures are bounded. Indeed, [Incidence §1](../progressions/incidence.md#1-conditional-counts) gives uniform integrability of the full counts of nonzero points in these windows, including nonprimitive points. Thus we can take further limits of the marked measures, which are dominated by the unmarked Haar incidence measures. We use continuity sets in position and local frame coordinates. The unmarked position marginal is a constant times Lebesgue measure, by [Incidence §2](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). Exhaustion handles the origin in the homogeneous layer.

The reduction to fixed $`c,k`$ causes no loss. On compact sets of lattice frames and bounded position ranges for the original points, only finitely many denominators and multiples can occur. This follows by bounding the corresponding columns in a lattice frame and using the fixed common denominator, which is preserved by integral basis changes. The layer indices are bounded as well. Outside such an exhaustion, use uniform integrability of the original raw counts, as in [Incidence §5](../progressions/incidence.md#5-identification-of-the-density).

## 2. The marginal identity

Let $`\pi`$ be the limiting marginal of the marked incidence measure on $`(w,\eta)`$. The joint marginal on

```math
(w,\eta),\qquad (\mathcal D,f)
```

is the product of $`\pi`$ and the ordinary law of $`(\mathcal D,f)`$. Here $`\mathcal D`$ denotes the static observations, which can include the linear lattice giving this very point.

It suffices to prove the assertion with $`w`$ in a bounded product window, one residue $`\eta`$, and a bounded continuous compactly supported function of a fixed static level, with or without the multiplier $`f_N(t)`$. Write $`G_N(t)`$ for this last test including the multiplier if present. We can also use the constant one. First impose primitivity using only a fixed finite set of primes. If $`k\ne0`$ its prime divisors suffice. For $`k=0`$ the total incidence lost to primes $`p>P`$ is $`O(\sum_{p>P}p^{-2})`$ in upper limit. We recall the argument. In the bounded horizontal window at most $`O(N/p)`$ nonzero columns $`j`$ are divisible by $`p`$. To see this, count nonzero lattice points in a ball of radius $`C/p`$. If present, an integral multiple of a shortest vector has length between $`3C/p`$ and $`4C/p`$. Translating the small ball by its first $`p`$ multiples gives disjoint copies in a fixed ball containing $`O(N)`$ lattice points by the shrinking mesh. For a divisible $`j`$, the speed $`v_0`$ is divisible by $`p`$ and requiring $`p\mid n`$ costs a further factor $`1/p`$ after integration over the bounded height window. The index $`j=0`$ with $`k=0`$ is never marked.

Thus all numerator restrictions are at fixed moduli for the rest of the proof. Take a fixed period $`d_0`$ divisible by these moduli and the relevant static level, so integration over $`[0,T_N)`$ reduces to this period for large $`N`$. Set $`t=d_0\theta`$. In $`\theta`$ the points come from speeds $`d_0 v_0`$, with centers $`-n/(d_0 v_0)`$ and deterministic residue restrictions on $`n`$. These speeds still satisfy (4). Horizontal restrictions and the congruences on $`j`$ just specify a sublist.

## 3. Capping and spreading

Let $`X'`$ denote this marked count on a fixed vertical interval $`I\subset[-K,K]`$. At every center first cap the number of possible labels to at most $`M`$, by keeping the first $`M`$ in increasing speed order before applying the restrictions on $`n`$. This choice depends only on the label and the reduced denominator of the center. The loss in mean tends to zero as $`M\to\infty`$ in upper limit. Indeed if any contribution is lost, all possible labels at that center have errors proportional to their speeds. The first $`M`$ have errors no larger in magnitude than that of a lost label. Thus the full count, without numerator restrictions, in the enlarged vertical window $`[-K,K]`$ is at least $`M`$. Its uniform integrability was noted in §1. Denote the capped count by $`X'_M`$.

For fixed $`Q>K`$ keep the same capped centers and congruence restrictions, use vertical interval $`[-Q,Q]`$, and give the count weight $`|I|/(2Q)`$. Call the resulting sum $`Y`$. It has the same integral as $`X'_M`$ and

```math
\int_{\mathbb T}\left|Y-\int_{\mathbb T}Y\right|^2
  \ll_K M/Q+o_{M,Q}(1). \tag{11}
```

Indeed at one center the weighted sum is bounded by $`M|I|/(2Q)`$, so all products at the same center cost $`O_K(M/Q)`$ in total. At distinct centers the sum of products is $`(\int Y)^2+o_{M,Q}(1)`$ by [the marked pair calculation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) and its [fixed-congruence extension](../scale-mass/README.md#appendix-fixed-congruences-and-rational-changes-of-time). The hypotheses hold because the cap uses just the numerator gcd with $`d_0 v_0`$ and the other tests use fixed congruences dividing that speed. For clarity, the test at signed center difference $`x`$ is the weighted overlap length of the two centered intervals. Its sup norm and total variation are $`O_{K,Q}(1/(N\max(d_0v_0,d_0v'_0)))`$ and its support has width $`O_Q(1/(N\min(d_0v_0,d_0v'_0)))`$. Use both directions in the cited formula, whose main term is the product of the weighted lengths times the selected numerator counts.

## 4. Slowly changing tests

In the original time $`t`$, the intervals for $`X'_M`$ and $`Y`$ at any one center lie within distance $`O_{K,Q,c,C}(1/(NB))`$ of each other. Over this distance the static factor of $`G_N`$ changes by $`o(1)`$ uniformly as $`N\to\infty`$. In fact the change of its matrices is left translation by group elements tending uniformly to the identity, by (10) and the vanishing limits of the static coefficients. This gives uniform convergence for a continuous compactly supported test, also off the support by using a slightly larger compact set.

The $`f_N`$ factor is unchanged except possibly near its boundary, a region of measure $`o(1)`$ at the indicated distance. Integrating against $`Y`$ over that region costs $`o(1)`$ by (11) at fixed $`M,Q`$. More explicitly, one can couple the equal masses of the two intervals separately at each capped center, assigning to any $`Y`$-time the uniform measure on its original interval. All discrepancies from $`f_N`$ then occur in this boundary neighborhood at the $`Y`$-time. We obtain

```math
\mathbb E X'_M G_N=\mathbb E Y G_N+o_{M,Q}(1).
```

Here $`X'_M,Y`$ in the expectation are evaluated at $`\theta=t/d_0`$. By (11) the right side differs from $`\mathbb E X'_M\mathbb E G_N`$ by $`O_{G,K}(\sqrt{M/Q})+o_{M,Q}(1)`$. Take $`N\to\infty`$, then $`Q\to\infty`$ with $`M`$ fixed, then $`M\to\infty`$, and finally remove the finite truncation on primitivity. This proves the product marginal in §2 by approximation.

The cap was applied only for this calculation. In all subsequent prime identities the original mark $`\chi_N(j)`$ is independent of the vertical integer.
