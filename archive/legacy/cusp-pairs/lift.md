# Averaging sparse pairs over primes

[Main results and proof index](README.md)

## 1. Setting

Use [the sparse list and observations](README.md#1-statement). First reduce to

```math
\#\{(v,w)\in W^2:H(v,w)\le C N\}=o_C(N^2)
  \qquad(C>0\text{ fixed}), \tag{1}
```

where $`H=\max(v,w)/\gcd(v,w)`$. Indeed [the sparse deletion](../sparse-pairs/mixed.md#1-distinct-centers-and-uniform-integrability) costs $`o(1)`$ in probability for every fixed radius and preserves the old masks. [Uniform integrability of distinct returns](../cluster-pairs/README.md#1-the-theorems) makes this harmless even in second moments. Work with all weak limits needed below on further subsequences. Almost sure assertions in the limit concern Haar probability for the ordinary observations.

Write $`A_q`$ for the winning count with $`|qN(vt-n)|\le1`$ for $`q>0`$. A fixed bounded radius in place of $`1`$ is allowed throughout. Counts over arbitrary sublists always keep the original masks. For a pair of bounded error intervals $`I,J`$ let $`D_q`$ count ordered pairs of distinct winners with $`qN(vt-n_v)\in I`$, $`qN(wt-n_w)\in J`$. A restriction on ordered label pairs may be specified. Use $`D_q^\circ`$ for the unrestricted pair count. We can disallow equal speeds since for fixed $`q`$ and large $`N`$ they give no distinct pairs. In particular

```math
\mathbb E(A_q)_2\le 4/q^2,\qquad
\mathbb E A_q\le 2/q.
```

Use [the pair estimate at distinct centers](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). For a fixed finite Boolean combination of rectangles in the labels,

```math
\mathbb E D_q=q^{-2}\mathbb E D_1+o_q(1),
```

and for a rectangle the original expectation is the product of its two marginal means up to $`o(1)`$. The estimate covers varying intervals in a fixed compact range by the two signed trapezoids, or by mesh approximation as in [arbitrary intervals](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists).

Use prime blocks $`\mathcal P=[P,Q]\cap\{p:\ p\equiv1\bmod m'\}`$ where $`m'`$ is divisible by the prescribed old level $`m`$ and can impose additional fixed congruences. Put $`H_{\mathcal P}=\sum_{p\in\mathcal P}1/p`$, and average with probability $`1/(pH_{\mathcal P})`$, denoted by brackets. Take $`N\to\infty`$ first, and use blocks with both $`P`$ and $`H_{\mathcal P}`$ tending to infinity. The additional modulus can increase in a diagonal sequence, always fixed before taking $`P`$ sufficiently large.

## 2. A narrow count tail

The following consequence of uniform integrability will also apply under any further label restrictions.

```math
\lim_{B\to\infty}\limsup
  \left\langle p^2\mathbb E (A_p)_2
1_{\{A_p>B\}}\right\rangle=0. \tag{2}
```

Here and below the upper limit takes $`N`$ first and the blocks second. We spell out the argument because ordinary uniform integrability at fixed radii does not directly give (2).

At target time $`t'`$ with an ordered winning pair write

```math
g=\gcd(v,w),\qquad d=|v n_w-w n_v|/g>0,\qquad
b=\nu_p(g).
```

Insert the weight $`1_{\{p\mid d\}}`$ and sum over the primes dividing by $`H_{\mathcal P}`$. This gives back the original pair measure up to a vanishing error in total variation on target pairs, including arbitrary common bounded tests. In fact $`d\le 2R`$ for $`R=H(v,w)/N`$, and the probability at each displacement is at most $`4/(N^2R)`$ by [the displacement estimate](../long-paths/reduction.md#3-weights-and-displacements). The centered sum $`\sum_{p\in\mathcal P}(1_{\{p\mid d\}}-1/p)`$ has mean square at most $`H_{\mathcal P}+o_{\mathcal P}(1)`$ over this integer interval as $`R\to\infty`$, by the Chinese remainder theorem. Use Cauchy and (1).

The inverse lifts of a target pair to source time are

```math
t=\frac{t'+m u/p^b+m j}{p},\quad
0\le u<p^b,\quad 0\le j<p.
```

Use averaging in $`u`$ and summation in $`j`$. We need both numerators after the indicated shifts in the numerator of $`t`$ to be divisible by $`p`$. The total multiplicity is exactly $`1_{\{p\mid d\}}`$. For $`b=0`$ the two congruences determine a common $`j`$ if compatible. For $`b>0`$ they determine $`u`$ modulo $`p`$ if compatible and then allow all $`j`$. This is [the simultaneous lift calculation](../joint-moments/prime.md#3-simultaneous-prime-lifts), but no observations are used here. Use time modulo $`m`$ in this calculation, valid since $`p`$ is a unit at $`m`$.

Each lift has Jacobian $`1/p`$ from the target to the source, and the source errors are divided by $`p`$. When $`b=0`$, a target winner remains a winner on every lift. For $`b>0`$ first remove winner exclusions at both ends that test a divisor containing $`p`$. The other tests then agree because the shift is a multiple of the speed away from $`p`$ in each numerator, and division by $`p`$ is a unit there. The extra terms at the source require one numerator divisible by $`p`$, hence a hit for $`v/p`$ at tolerance $`1/(p^2N)`$ beside another at tolerance $`1/(pN)`$. Their centers are distinct. The [elementary pair bound](../short-relations/moments.md#1-two-nearby-times) makes the total source error $`O(p^{-3})`$, costing $`O(p^{-2})`$ with the Jacobian restored. It suffices to relax for an upper bound on the target contribution.

Put a cutoff $`T`$ on the **raw** number of target hits. This loses $`o_T(1)`$ in upper limit by Markov and uniform integrability of $`(A_1)_2`$, inserting the common cutoff before the prime average. For a fixed source $`t`$ and shift indexed by $`b,u`$, every source winner of valuation at least $`b`$ gives a raw hit at $`t'=pt-mu/p^b`$ modulo $`m`$. Thus both pair labels lie among the first $`T`$ source winners in order of decreasing valuation, with ties broken by label. This set of $`T`$ labels depends only on $`p,t`$. As in [sorting before the cutoff](../sparse-pairs/pairs.md#sorting-the-hits-before-dropping-the-cutoff), the contribution with $`A_p>B`$ is therefore at most

```math
\left\langle p^2 T^2 \Pr(A_p>B)\right\rangle
  \le 4T^2/(B(B-1)).
```

The contribution with $`A_p\le B`$ is bounded above by the average in (2) with the opposite cutoff. With no cutoff that average equals the target mass up to $`o(1)`$ by §1. Subtraction, then $`B\to\infty`$ and $`T\to\infty`$, proves (2).

## 3. A common restriction for one product of tests

Take a nonempty product $`F`$ of centered continuous tests on the factors in use. As in [the prime argument](../joint-moments/prime.md), take each test to be a linear compact test minus its mean, dropping the offsets, or a nonconstant Fourier mode in the offsets with continuous compact chart coefficient. Reduce the offsets in each such mode to a saturated basis for the span of the frequency rows. This is an integral change followed by omission of unused columns, and gives full column rank of the frequency matrix. The new presentation still has no bounded relations. Let

```math
e(p)=\min_i\nu_p(\gcd(a_i B_i,h_i^T)),
  \qquad J_p=\{(v,w):\nu_p(g)>e(p)\}.
```

Then the contribution to $`\mathbb E D_1^\circ F`$ from any restriction contained in $`J_p`$ tends uniformly to zero as $`N`$ and then $`p`$ tend to infinity. This is [the shift proof](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility). Its use of uniform integrability is now supplied by [distinct returns](../cluster-pairs/README.md). All other inputs there are the elementary pair bound, the joint Haar law at each fixed enlarged level and the shift calculation on a centered factor. None depends on the size of any speed.

For each small $`\delta>0`$ first take limits of normalized cardinalities of finite Boolean combinations of all the relevant $`J_p`$. Delete sets $`J_p`$ with $`p`$ above a large fixed cutoff and more than $`\delta N^2`$ remaining pairs in the limiting normalized sense. There are at most $`1/\delta`$ steps. Choose the cutoff so the total cost is at most $`\delta`$ on any fixed finite list of such tests with the same $`e(p)`$ and error intervals. One may first carry out analogous deletions for finitely many larger thresholds $`e_i(p)\ge e(p)`$. Their deleted sets are contained in $`J_p`$, so for any fixed upper bound on their total number the same assertion holds by enlarging the cutoff. Denote the remaining set by $`\mathcal R`$. In particular for every fixed large prime

```math
\lim_N|\mathcal R\cap J_p|/N^2\le\delta.
```

Use $`D_q`$ for $`\mathcal R`$. For any bounded observation test $`f`$ of norm at most one,

```math
\mathbb E D_1 f(Z_N(t))
  =\left\langle p^2\mathbb E D_p f(Z_N(pt))\right\rangle
  +O(\delta)+o(1). \tag{3}
```

Indeed use the inverse lifts of §2 on $`\mathcal R\setminus J_p`$. Every shifted target test agrees with the test at $`pt`$ because $`b\le e(p)`$, so all rows are divisible by $`p^b`$. The discrepancy estimate on the target side permits the subset of primes depending on the two labels, by exactly the same second moment calculation. The missing weights $`1/p`$ cost $`O(\delta)`$ after normalization, by the elementary pair bound. This gives one inequality for nonnegative tests. Complement the test using the agreement of the total masses for each fixed block by §1, since $`\mathcal R`$ is a finite Boolean combination of rectangles. This proves (3) by linearity. Constants may depend on fixed test norms and radius bounds.

## 4. The prime means

Replace $`F(Z_N(pt))`$ on the right of (3) by its prime average $`T_pF(Z_N(t))`$ over independent prime lines on the old lattices, as in [the conditional step](../joint-moments/prime.md#4-the-centered-prime-terms). The cost tends to zero. Here are details.

Write $`Z_{p,N}`$ for the difference of these two tests. Conditional on the old observations in the Haar law the differences are independent, centered and uniformly bounded. On a dyadic block $`q\le p<2q`$ the sixth moment norm of the maximum of their initial sums is $`O_F(\sqrt q)`$ in upper limit, by the same fixed-block Haar convergence, moment expansion and martingale maximal inequality as there.

Cap the common centered count of the containing radius at $`B`$. The discarded part is negligible in the order (2). For each contributing pair in a dyadic block its interval conditions are membership in an interval of primes, and the cap is a terminal interval. When the cap holds, all contributing pairs belong to the first centered set in the block of size at most $`B`$, since the sets decrease. Thus summation by parts gives an absolute bound on the unnormalized sum $`\sum_p pD_p Z_{p,N}`$ with the cap by a constant times

```math
q\min(B^2,(A_q)_2)
\max_{q\le R<2q}
  \left|\sum_{q\le p\le R} Z_{p,N}\right|,
```

using the containing radius throughout. The $`6/5`$ norm of the minimum is $`O_B(q^{-5/3})`$ by the elementary pair bound. The resulting $`O_{F,B}(q^{-1/6})`$ is summable on dyadic blocks. This proves the replacement.

For a fixed prime and a fixed cap pass to joint limits. By the [conditional first moment](../progressions/external.md) the centered count with radius $`K/p`$ has conditional mean at most $`2K/p`$ given the old observations. One can simply replace the phase radius in that proof by the indicated fixed constant times $`1/N`$, using the narrower-window argument of [prime means](../joint-moments/prime.md#5-the-prime-means). Thus for any continuous observation test $`G`$, also for events with Haar-null boundaries,

```math
\limsup_N \left|\mathbb E 1_{\{A_p\le B\}}D_p\,G(Z_N)\right|
  \le\min\big(C_K Bp^{-1}\|G\|_1,\ C_{K,B}p^{-3/2}\|G\|_2\big) \tag{4}
```

for bounded $`G`$, using Haar norms. Indeed the conditional density of the capped pairs is bounded by $`B`$ times the conditional first moment, and its total mass is $`O_K(p^{-2})`$. Again $`A_p`$ uses the containing radius. Consequently [the estimate away from bounded points](../joint-moments/escape.md) gives

```math
\lim_{R\to\infty}\limsup
  \left\langle p^2\mathbb E D_p 1_{E_{R,p}^c}
|T_pF(Z_N)|\right\rangle=0. \tag{5}
```

Here $`E_{R,p}`$ says that at least one of the factors has a nonzero extended point $`(x,z,k)`$ with $`|k|\le R`$ and $`|(x,pz)|\le R`$. First apply (4) with the cap and the positive part beyond the slack of the cited estimate, then send the slack to zero and remove the cap by (2). The bounds in (2), (4), (5) also hold with no restriction $`\mathcal R`$, using the corresponding pair counts. The constants after the $`N`$ limit are uniform in the choices of $`\mathcal R`$.
