# From the cubic estimate to two kinds of concentration

[Statements](README.md) · [Relations](relations.md) · [Fourier estimate](planes.md) · [Positive approximation](positive.md)

Assume the hypotheses of Theorem 2 of the main article and write $`R(x,y)=\max(x,y)/\gcd(x,y)`$, $`D(x,y,z)=\max(x,y,z)/\gcd(x,y,z)`$. We may remove all $`o(N)`$ exceptions at cost $`o(1)`$ in the miss probability.

## 1. Sublists and pair pruning

Apply the [fixed-height theorem](../fixed-height/README.md) to keep a sublist still almost covering and divide by its gcd $`G`$. The labels are now at most $`N^C`$ for an absolute $`C`$. A group of step $`a`$ moves to step $`a/\gcd(G,a)`$, with each surviving index divided by $`G/\gcd(G,a)`$. Thus the two bounds on number and length of grids persist. Combine equal new steps and delete empty groups. Any grid for the normalized sublist scales back, and pair heights are unchanged.

Fix $`\xi_0>0`$ from [the short relation bound](relations.md#1-a-power-saving) at this $`C`$, decreasing it below $`1/100`$. We use $`0\le\rho\le 2/3+\xi_0/4`$. Assume along a subsequence that either claimed lower bound fails in the sense of an $`o(N^2)`$ pair count or $`o(N)`$ maximum grid occupancy, for a fixed $`\epsilon>0`$. Either failure precludes a positive proportion on any grid of length $`O(N)`$. By [the scale and mass theorem](../scale-mass/README.md) remove labels of negligible winning mass, preserving almost coverage, so that on the remaining $`V`$

```math
\#\{(v,w)\in V^2:R(v,w)\le JN\}=o_J(N^2)
  \qquad\text{for each fixed }J.
\tag{1}
```

Elect the least speed at each center in $`V`$ and let $`X_v`$ be the resulting indicator of a winning hit of $`v`$ at the original radius. Write $`X=\sum_v X_v`$, $`m_v=\mathbb E X_v`$ and $`m=\mathbb E X`$. We use

```math
\sum_{v\ne w}|\mathbb E X_vX_w-m_vm_w|=o(1).
\tag{2}
```

Indeed use the [marked pair formula (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with the overlap kernel, choosing the sign separately for each pair as in [the product argument](../step-separation/products.md#3-summing-the-inside-pairs). The masks are gcd-dependent and never select identical centers at different labels. This also gives $`\|X\|_2=O(1)`$.

For $`X\ge3`$ score each ordered triple of distinct active winning labels by $`\min(1,(13/2)/(X-2))`$, with no other positive score. Let $`\mu`$ be the measure on triples of labels given by the expected scores, and $`\pi`$ the product measure of the $`m_v`$. By [the one-displacement inequality (2)](../short-relations/moments.md),

```math
\mu(V^3)\ge m^3+8/17-o(1).
\tag{3}
```

The score through any ordered pair in specified positions is bounded by $`13/2`$ times its two hit indicators, so each pair projection has mass at most $`26/N^2`$ at any atom by the distinct-center estimate there. The total score is uniformly integrable by the [distinct-center bound](../distinct-tails/README.md), as it is at most $`(13/2)X^2`$.

## 2. Large triples on arbitrary rectangles

Fix $`0<\delta<\min(1/100,\epsilon/5)`$. Write $`\mu_>`$ for the restriction to triples of speeds of height $`D(v,w,z)>N^{2+2\delta}`$. For every rectangle $`A=A_1\times A_2\times A_3`$ of label sets,

```math
\mu_>(A)\le\pi(A)+o(1).
\tag{4}
```

The error is uniform by applying the following argument to any sequence of choices.

Triples with two labels from one grid cost $`o(1)`$ by the pair cap. Indeed even the largest group has $`o(N)`$ labels, since otherwise (1) or the assumed failure of a lower bound applies. More explicitly, for $`\rho>0`$ this follows by the length bound, and at $`\rho=0`$ a group with $`\gg N`$ labels already gives both conclusions at the stated powers.

For three different grid indices, the step height $`D(a,b,c)`$ is at least $`N^{1+\rho+\delta}`$ on the indicated speed triples for large $`N`$, since the gcd of the steps divides every corresponding speed and the lengths are at most $`N^{1-\rho+o(1)}`$. Take $`\mathcal F`$ consisting of **all** such ordered triples of distinct steps with $`D(a,b,c)\ge N^{1+\rho+\delta}`$. At least one step pair has height at least $`\sqrt{D(a,b,c)}`$, by writing the largest step divided by the common gcd as the lcm of its two reduced numerators. Thus the [short relation estimate](relations.md) gives

```math
\sum_{(a,b,c)\in\mathcal F} 1/s(a,b,c)
  \le N^{1+\rho-\xi_0/2}
\tag{5}
```

for large $`N`$. Indeed apply that estimate with cardinality exponent $`\rho+\xi_0/4`$, since $`(1+\rho+\delta)/2>\rho+1/10+\xi_0/4`$.

Choose $`0<\eta<\min(\delta,\xi_0)/100`$ and $`0<\lambda<\eta/1000`$. Use the [positive counts](positive.md#1-original-and-approximating-counts) $`Y_v`$ with smoothing parameter $`\eta`$ and divisor parameter $`\lambda`$. The times on which an omitted denominator is hit have probability $`o(1)`$, so we may drop the original scores there at cost $`o(1)`$. Elsewhere sum the full products of the $`Y_v`$ on $`\mathcal F`$ with labels in the indicated rectangle, then restore all times. This gives an upper bound with error $`o(1)`$ by positivity and domination.

For role $`i`$ and step $`a`$ let $`Y_{ia}`$ and $`X_{ia}`$ denote the corresponding sums over that group in $`A_i`$. In the Fourier expansion of the products the three zero frequencies give at most $`\pi(A)+o(1)`$ by (2) of [the approximation](positive.md) and boundedness of the total means. Single nonzero frequencies make no contribution. The terms with exactly two nonzero frequencies also total $`o(1)`$. Indeed for any two different roles $`i,j`$,

```math
\sum_{a\ne b}|\operatorname{Cov}(Y_{ia},Y_{jb})|=o(1).
```

This holds with $`X`$ in place of $`Y`$ by (2). For the difference involving second moments, apply Cauchy–Schwarz to the sum of the absolute errors in one role times the sum of counts in the other. These factors are $`o(1)`$ and $`O(1)`$ in $`L^2`$, respectively, by the same approximation. The products of means are even simpler. Now sum against the bounded total mean in the third role. This step does not require a lower bound on the height of every pair of steps.

It remains to bound the terms with three nonzero frequencies. Use [the Fourier calculation](planes.md#3-nonconstant-frequencies) with $`T=N^{2-\rho+\eta}`$. This time the divisor index $`l`$ in each group is at most $`N^{3\lambda}`$ by (3) of [the approximation](positive.md). For a fixed label there are only $`N^{o(1)}`$ terms from its choices of $`q,d,e`$. The bound $`N^{-1+o(1)}`$ for a nonzero coefficient of each group with fixed $`a,l`$ still holds by divisibility. The tails beyond $`T`$ are still negligible since $`N l U\le N^{2-\rho+3\lambda+o(1)}`$. Replacing the three steps by their modified versions divides $`D`$ by at most $`N^{3\lambda}`$ and $`s`$ by at most $`N^{9\lambda}`$, the latter by clearing denominators. By (5) here and the plane count (5) in that calculation the total absolute contribution is at most

```math
N^{-3+9\lambda+o(1)}
  \left(T N^{9\lambda}N^{1+\rho-\xi_0/2}
  +T^2 N^{3\lambda} N^{3\rho-1-\rho-\delta}\right)=o(1).
```

This proves (4). If there were only $`o(N^2)`$ pairs of speed height at most $`N^{2+\epsilon}`$, then the complementary low triples would have total score $`o(1)`$ by the pair cap, since every constituent pair has height at most the triple height. This contradicts (3) and proves the pair assertion.

## 3. Rectangles defined by divisibility

We verify the other estimate in the [reduction to a law on triples](../positive-grid/entropy.md#6-from-score-estimates-to-a-law-on-triples). Take $`D_N`$ from [the simultaneous projection bound](../projected-hits/cuts.md), with its example $`P=(\log N)\exp(-\sqrt{\log\log N})/(\log\log N)^3`$, and put $`M_N=D_N^2`$. Then $`(\log\log N)\log M_N=o(\log N)`$.

Let $`G\le N^{2C}`$ and $`G_0=G/\gcd(G,D_N)`$. Suppose every label in $`A_2,A_3`$ is divisible by $`G`$ and every label in $`A_1`$ fails divisibility by $`G/\gcd(G,M_N)=G_0/\gcd(G_0,D_N)`$. Write $`X_i`$ for the sum of the original winning indicators in $`A_i`$ and $`m_i=\mathbb E X_i`$. The simultaneous projection bound gives, for any fixed bound on $`|F|`$ and any test $`F`$ measurable in $`G_0t`$ modulo one,

```math
\mathbb E X_1 F=m_1\mathbb E F+o(1).
```

For the inside lists $`A_2,A_3`$ replace $`\gcd(n,v)`$ in each winning mask by $`\gcd(n,v/G_0)`$, keeping the same mask function. The two gcds agree unless for some prime $`p\mid G_0`$ we have $`\nu_p(n)>\nu_p(v/G_0)`$. For $`p\ge P`$ the sum of $`1/p`$ over these primes is $`o(1)`$ by the same projection argument. For $`p<P`$ dividing $`G_0`$, the integer $`v/G_0`$ is divisible by $`p^{\lfloor4\log\log N/\log p\rfloor}`$, so the exceptional fraction of numerators at this prime is at most $`(\log N)^{-4}`$. Thus the fraction of changed numerators is uniformly $`o(1)`$. Summing over the labels at hit probability $`2/N`$ each, the probability that any active record changes is $`o(1)`$.

Fix $`K`$ large. Take $`F`$ to count ordered pairs of hits in the two modified inside lists with **different labels and distinct centers**, truncated at $`K^2`$. This is measurable in $`G_0t`$ modulo one. Translation by $`1/G_0`$ adds $`v/G_0`$ to each numerator and translates both centers together. On $`X\le K`$ away from changed records, the score in $`A`$ is at most $`X_1F`$. Its expectation on the excluded times is bounded by $`o_N(1)+o_{K\to\infty}(1)`$ by uniform integrability. Also $`\mathbb E F\le m_2m_3+o_N(1)`$ by boundedness for fixed $`K`$, the probability of changes and (2) for the original distinct labels. Taking the limit in $`N`$ first and then sending $`K`$ to infinity gives

```math
\mu(A)\le\pi(A)+o(1).
```

This holds for all permutations of the roles. Apply the cited reduction with $`b=2+2\delta`$, using (3), (4), the pair cap and the last estimate. As $`2b-1=3+4\delta<3+\epsilon`$, the failure of the claimed positive fraction on one grid is impossible. This proves Theorem 2.
