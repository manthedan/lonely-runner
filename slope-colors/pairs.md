# Pairs at different centers

[Main results and proof index](README.md)

We complete [Theorem 1](README.md#1-statement). The issue is that the two positions may use different rules at a common center. We use [prime averaging for sparse pairs](../cusp-pairs/lift.md) and the [shift lemma for nilmanifold marks](../marked-pairs/shifts.md#2-statement).

## 1. Enclosing count and reduction

Let $`U=W_1\cup W_2`$ and let $`A_s`$ count the distinct centers in $`U`$ hitting with the enclosing error interval $`[-K/s,K/s]`$, always using the least speed in $`U`$. The ordered count at different centers for our two lists with intervals divided by $`s`$ satisfies

```math
Y_s\le(A_s)_2=A_s(A_s-1).
```

Indeed each ordered pair of centers has at most one choice of our two retained labels, and the two enclosing winners both hit. We have uniform integrability of $`A_s^2`$ at fixed $`s`$ by [the theorem for distinct returns](../cluster-pairs/README.md#1-the-theorems), using $`2N`$ and $`2K/s`$ there. In particular this applies to $`Y=Y_1`$ and to all its label restrictions.

In each list discard speeds of vanishing retained mass to ensure

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le C N\}=o_C(N^2)
  \qquad(C>0\text{ fixed}). \tag{1}
```

Keep all original retention tests on the remaining two lists, using the new union for $`A_s`$. Here are details for retention rules other than elections. Use [the deletion in Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) separately within each list. Its estimate on the deleted block bounds the mass for any retention with at most one speed per center. Indeed the block consists of speeds $`z r/s'`$ with $`s'`$ dividing $`z`$, $`s'\asymp D`$, $`r\ll N/D`$. At each fixed $`r`$ it counts distinct numerators over $`zr`$ divisible by one such $`s'`$ and uses the largest possible length. This dominates the mass under our rule as well. Thus the same iterative deletion works. For cross pairs use [the cross extension](../sparse-pairs/mixed.md#1-distinct-centers-and-uniform-integrability), which gives (1) between either remaining list and any list of bounded multiplicity and size $`O(N)`$. The changes in probability are negligible at every fixed radius by the first moment, so the changes in mixed integrals are negligible by the original uniform integrability.

The union has energy $`o(N^3)`$ by the Fourier $`L^4`$ triangle inequality. We will use

```math
\limsup_N|\mathbb E (A_s)_2\,G|
  \le (4K/s)^2\|G\|_1 \tag{2}
```

for every fixed $`s`$ and bounded continuous test $`G`$ of the **ordinary** observations, with limiting Haar norm. Apply the [ordinary theorem](../slope-local/README.md#1-statement) to $`U`$ with its internal election. The size bound $`2N`$ is harmless. Split $`U`$ into boundedly many lists of at most $`\lfloor N/2\rfloor`$ speeds. On each pair of lists take their union, keeping the election from $`U`$, and use the two interval tests supported on the respective parts. Sum, including pairs from the same part.

Write $`D_s`$ for $`Y_s`$ restricted to any fixed finite Boolean combination of rectangles on the two sets of labels, with sublists allowed to vary with $`N`$. For each fixed $`s`$,

```math
\mathbb E D_s=s^{-2}\mathbb E D_1+o(1),\qquad
\mathbb E Y=(\mathbb E X_1)(\mathbb E X_2)+o(1). \tag{3}
```

These follow from (1) and [the marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with separate gcd marks. The retention functions depend only on the gcd with the respective speed, as noted in [the calculation at a common center](centers.md#3-the-radial-form-of-the-covariance). The signed interval intersections give trapezoidal kernels with the required uniform bounds after normalization, as in [the window calculation](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral). The proof for size $`2N`$ just changes the fixed interval bounds by using $`2N`$ as parameter. Disjoint rectangle refinement gives the restricted statement.

## 2. Shifts and a common restriction

Take a finite system and level $`m`$ as in [the observation test reduction](centers.md#2-observation-tests). We prove vanishing of $`\mathbb E YF(t)`$ for all centered continuous bounded tests, by induction on the number of presentations plus the total number of offsets. Without presentations this is immediate. The induction statement allows all sublists, interval families and the coefficient groups and quotients used in that reduction. Work first with one of the ordinary centered tests or fixed central modes there, using compact localization, and normalize $`\|F\|_\infty\le1`$. Restrict to primes $`p\equiv1\bmod m`$. Let $`e(p)`$ be the least valuation at $`p`$ among all entries of the speed rows of the presentations, including the offsets, and put

```math
J_p=\{(v,w)\in W_1\times W_2:p^{e(p)+1}\mid v,w\}.
```

Then

```math
\lim_{p\to\infty}\limsup_N
  \sup_{\mathcal R}|\mathbb E Y(J_p\cap\mathcal R) F(t)|=0, \tag{4}
```

where $`\mathcal R`$ ranges over Boolean combinations of at most a fixed number of rectangles, and parentheses on $`Y`$ indicate restriction on the pair of labels.

This follows by [the common divisor argument for marks](../marked-pairs/pairs.md#1-common-prime-divisors). We detail the inputs. In a retention function replace the $`p`$ part of the numerator gcd by one. This only increases the function, with a change possible only if the numerator is divisible by $`p`$. On $`J_p`$ an affected pair with distinct centers thus contributes at most $`O_K(1/(pN^2))`$ in expectation per pair of labels. For example divide the first speed and numerator by $`p`$ and use the [elementary distinct-center estimate](../short-relations/moments.md#1-two-nearby-times) with respective phase radii $`K/(pN),K/N`$. The relaxed pairs are invariant under the shifts

```math
t\longmapsto t+\frac{m u}{p^{e(p)+1}},\qquad 0\le u<p,
```

since both numerators change by multiples of the prime-to-$`p`$ parts of their speeds. Replace $`F`$ by its average under these shifts, with total error $`O_K(1/p)`$.

For fixed $`p`$ first extract in $`N`$ so the normalized rows used in [the shift lemma](../marked-pairs/shifts.md#2-statement) are fixed modulo $`p`$. These rows are the speed rows divided by $`p^{e(p)}`$ with a zero vertical entry inserted. Along further subsequences of the primes the shift average approaches the projection to a fixed smaller system in $`L^2`$ of the finer Haar laws, as proved there. At least one row is nonzero modulo $`p`$ and hence some presentation or offset is removed. Projection includes the restriction of coefficient polynomials. All retained offsets are fixed integral combinations in a fixed layer basis, so the hypotheses persist. The replacement in the mixed integral is valid by truncating $`Y`$ at a fixed constant, using the finer-level convergence for each fixed prime, and then using uniform integrability. The projection of $`F`$ is centered and continuous for the localized tests. By induction it has zero limiting integral on each rectangle in the restriction, after bounded disjoint refinement for each fixed prime. This proves (4).

Fix $`0<\delta<1`$. Take limits along a subsequence of all normalized sizes of finite Boolean combinations of the $`J_p`$. Delete the remaining part of a $`J_p`$ whenever its limiting size divided by $`N^2`$ exceeds $`\delta`$, using only primes above a sufficiently large fixed threshold. There are at most $`1/\delta`$ such deletions. By (4) the threshold can be chosen so the total cost in the tested integral is at most $`\delta`$ in upper limit. Write $`\mathcal R`$ for the remaining pairs. We have

```math
\lim_N|\mathcal R\cap J_p|/N^2\le\delta
```

at every fixed prime in use. From now on $`D_s`$ uses $`\mathcal R`$.

## 3. Simultaneous lift

Take a finite block $`\mathcal P`$ of the indicated primes above the threshold. Use brackets for averaging over that block with weights $`1/(pH)`$, $`H=\sum_{p\in\mathcal P}1/p`$. Take $`N\to\infty`$ first, then let the minimum prime and $`H`$ both tend to infinity. We have

```math
\mathbb E D_1 F(t)
  = \left\langle p^2\mathbb E D_p F(pt)\right\rangle
  +O_K(\delta)+o(1). \tag{5}
```

We check [the prime lift](../cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) with the two retention functions. Time here can be taken modulo $`m`$. The actual coefficient in physical coordinates is independent of time and the frame changes under translation by $`m`$ are integral shears trivial modulo $`m`$.

For a target pair at time $`t'`$ with labels $`v,w`$ and numerators $`n,l`$ let

```math
g=\gcd(v,w),\qquad d=|v l-w n|/g>0,\qquad b=\nu_p(g).
```

Insert the normalized weight $`H^{-1}\sum_{p:b\le e(p)}1_{p\mid d}`$. This costs $`O_K(\delta)+o(1)`$ against bounded tests. Indeed the omitted weights $`1/p`$ cost $`O_K(\delta)`$ by the elementary pair bound on $`\mathcal R\cap J_p`$. For the centered sum use [the displacement estimate and Chinese remainder calculation](../cusp-pairs/lift.md#2-a-narrow-count-tail), allowing the fixed subset of primes depending on the label pair. For clarity, $`d\le 2K R`$ for $`R=\max(v,w)/(Ng)`$, and each positive displacement has mass $`O_K(1/(N^2 R))`$. The centered sum has mean square $`O(H)`$ over this range as $`R\to\infty`$ for the fixed block. Use (1), then Cauchy–Schwarz.

At a contributing prime take the preimages

```math
t=\frac{t'+mu/p^b+mj}{p},\qquad
0\le u<p^b,\quad 0\le j<p.
```

Average in $`u`$ and sum over $`j`$. The multiplicity for which both shifted numerators are divisible by $`p`$ is exactly $`1_{p\mid d}`$, as in the cited calculation. On these preimages the source errors are divided by $`p`$, the centers are still distinct and $`F(pt)=F(t')`$, since $`b\le e(p)`$ ensures the further translation changes each frame by a shear trivial modulo $`m`$.

If $`b=0`$, target retention implies source retention by monotonicity. For $`b>0`$ first relax both functions at $`p`$ as in §2. Away from $`p`$ the gcd tests agree across the lift. At the source, extra terms require one numerator divisible by $`p`$ and cost $`O_K(p^{-3})`$ in total expectation by the same elementary pair bound with phase radii $`K/(p^2N),K/(pN)`$. For fixed $`u`$ the sum over $`j`$ and integration in $`t'`$ restore a factor $`p`$ by the Jacobian. The average over $`u`$ is taken separately for each label pair. Thus the weighted target integral for a nonnegative test is at most the source expression in (5) up to the stated errors, extending the source to all of $`\mathcal R`$. The agreement of masses in (3) at each fixed block gives the other inequality by testing the complement. This proves (5) by linearity.

## 4. Centered errors and prime means

For $`A_s`$ use the [narrow count tail](../cusp-pairs/lift.md#2-a-narrow-count-tail),

```math
\lim_{B\to\infty}\limsup
  \left\langle p^2\mathbb E (A_p)_2 1_{\{A_p>B\}}\right\rangle=0. \tag{6}
```

Here the limits follow the order in §3. This concerns the internal election of the union alone, with (1). It uses no observations. As in §1 we may use $`2N`$ as parameter with radius multiplier $`2K`$.

Use $`T_pF`$, $`G_p`$ and $`Z_p`$ as in [the common center proof](centers.md#2-observation-tests). On $`Q\le p<2Q`$ cap by $`A_p\le B`$ before summing $`pD_p Z_p`$. The cap is a terminal interval in the block. All contributing pairs occur in the enclosing set of centers at the first prime satisfying the cap, since these sets decrease. Each center has fixed retained labels when present in the two lists, so the interval requirements cut out an interval of primes per ordered pair. By summation by parts the absolute sum is bounded by a constant times

```math
Q\min(B^2,(A_Q)_2)\max_{Q\le R<2Q}
  \left|\sum_{Q\le p\le R} Z_p\right|.
```

The $`6/5`$ norm of the minimum is $`O_{B,K}(Q^{-5/3})`$ by the elementary pair estimate. The maximum has sixth norm $`O_F(\sqrt Q)`$ in upper limit by the fixed-block lift law, conditional independence and the martingale maximal inequality. Thus the expected cost is $`O_{B,K,F}(Q^{-1/6})`$, summable over dyadic blocks for fixed $`B`$. Removing the cap by (6) shows that $`F(pt)`$ in (5) may be replaced by $`(T_pF)(t)`$.

Now (2) and the [ordinary majorant](centers.md#2-observation-tests) for the prime means give

```math
\limsup_N |\mathbb E D_p (T_pF)(t)|
  \le \limsup_N\mathbb E (A_p)_2 G_p
  \le (4K/p)^2\|G_p\|_1=o_{p\to\infty}(p^{-2}).
```

Consequently the tested integral of $`Y`$ has upper limiting absolute value $`O_K(\delta)`$. Sending $`\delta`$ to zero and using (3) proves the desired identities on the dense tests. Uniform integrability gives the result for all bounded continuous tests as in the common center proof, and increasing the finite observations completes the argument.
