# The cubic excess is exactly quadratic in radius

Use [the assumptions and notation](README.md). Take the limiting count laws on any common subsequence, at each fixed radius in a given countable collection. Include the panel probabilities on subsets. Write $`X_R`$ for the limiting count, $`\mu R`$ its mean and $`\Theta_R`$ the number of ordered limiting triangles. Such simultaneous subsequences exist by tightness and diagonal extraction. The notation here refers to genuine limiting moments. We do not use convergence of finite third or fourth moments.

**Theorem 2.** There is $`\tau\ge0`$ such that at every tested radius

```math
\mathbb E(X_R)_3=(\mu R)^3+\mathbb E\Theta_R
  =(\mu R)^3+\tau R^2.
```

If $`\tau>0`$, then for constants $`c,\delta>0`$ and each $`R\ge1`$ tested,

```math
\Pr(X_R-\mu R\ge\delta R)\ge c/R,\qquad
\mathbb E[(X_R-\mu R)^2\mathbf1_{\{X_R-\mu R\ge\delta R\}}]\ge cR.
```

In particular even if the mean count in the original window is bounded away from two, a positive triangle contribution forces these large upward fluctuations in wider windows.

## 1. Common primes in matched families

From [the rank theorem](../divisibility-panels/rank.md#2-the-rank-and-its-moments), independent ordered triples contribute $`(\mu R)^3`$. Each pair has at most $`1/a-1`$ extensions to a triangle. Retain the displacement prime sets for the ordered pairs, passing to any further joint limit. By Theorem 1 and the [arithmetic dichotomy](../common-factors/limits.md), almost surely every triangle has the following property. At each of its pairs, all but $`O(U(P)^{9/10})`$ of the displacement primes through $`P`$ divide all three pair displacements in the limiting records. Here $`U(P)=\sum_{p\le P}1/p`$. Indeed each fixed triple of hit ranks in the list is an allowed sample. Intersect over all entries. The triangle threshold is almost surely a continuity test.

Two elementary consequences of the pair theorem will be used. The [arithmetic pair calculation](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral) relies for its arithmetic replacement only on the large-pair condition when both lists come from the given list. At distinct centers it allows arbitrary bounded tests of the two gcds and fixed residues of the two numerators, with the two numerators replaced by independent Haar integers and weight $`4R^2/N^2`$ per ordered pair. Use time on a common integer period divisible by all fixed integers under test. The quantities used here remain periodic with period one, including the reduced determinant. For each pair that determinant under the replacement has the divisibility law of a Haar integer, since its two coefficients are coprime.

In particular, for any finite prime family $`\mathcal P`$ of reciprocal sum $`H`$, write $`M_{\mathcal P}`$ for the number of those primes dividing a pair's determinant. In the limiting law

```math
\mathbb E\sum_{\text{elected pairs}}
(M_{\mathcal P}-H)^2\le 4R^2 H.
```

Indeed drop election for this upper bound and use the independent indicators in the replacement. Second, the mean number of ordered pairs with determinant divisible by $`p^2`$ is bounded by $`4R^2/p^2`$.

Use families $`\mathcal P`$ growing with $`H\to\infty`$ and $`H\gg U(\max\mathcal P)`$. If $`\Theta_R(p)`$ counts only triangles with common prime $`p`$, then

```math
H^{-1}\sum_{p\in\mathcal P}\Theta_R(p)
  \longrightarrow\Theta_R\quad\text{in }L^1.
\tag{7}
```

Indeed first use the prime count of the first pair of each ordered triangle. The displayed second moment, the limiting completion cap and Cauchy give an $`O_{a,R}(1/\sqrt H)`$ error in $`L^1`$. Then remove the noncommon primes. Their normalized count tends to zero almost surely by the arithmetic dichotomy and is dominated by the first-pair expression, a uniformly integrable sequence. The same conclusion holds with any fixed count cutoff inserted.

## 2. Trading one prime for another

Take fixed distinct primes $`p,q`$, and radii $`R,S>0`$ with $`qR/p\le S`$. We work first at finite $`N`$. Take all the ordered elected source triangles with $`p\mid k`$ and $`X_R\le A`$ for a fixed positive integer $`A`$, where here and in the construction the symbols refer to the finite counts. For each such triangle discard it if $`p^2\mid D_{ij}`$ on any pair, or if on any label $`v_l`$ the test $`r_{v_l}^{(p)}(q n_l)=0`$ holds. Here $`r_v`$ is the original win indicator and $`r_v^{(p)}`$ is that indicator with the prime $`p`$ removed from the argument of the gcd test. This removal will be important in the estimate of the loss.

Let $`e`$ be the minimum of the $`p`$-valuations on these labels. Send the source to

```math
t_1=(t+r/p^e)/p\bmod1,\qquad r\bmod p^{e+1}
```

uniformly among the lifts where all $`(n_l+r v_l/p^e)/p`$ are integers. There are exactly $`p^e`$ choices. Indeed the label at the minimum prescribes $`r\bmod p`$ and the pair determinants with that label ensure the remaining congruences. Correct the numerators by a common integer translation when reducing time. The determinants have been divided by $`p`$. Every label above the minimum now has numerator a unit at $`p`$, since divisibility would have given $`p^2\mid D`$ on its pair with a minimum. A label at the minimum with $`e\ge1`$ has probability $`1/p`$ of its new numerator being divisible by $`p`$ by the next free digit of $`r`$. With $`e=0`$ no such test is needed. At other primes dividing a label the numerator gcd has not changed.

From $`t_1`$ multiply by $`q`$ and shear, using

```math
t'=q t_1+j/q^f\bmod1,\qquad j\bmod q^f
```

uniformly, with $`f`$ the minimum $`q`$-valuation, as in the [prime transport](../divisibility-panels/transport.md#1-source-mass). At this step the numerator of each label $`v`$ changes from $`m`$ to $`qm+jv/q^f`$ up to full periods.
Its gcd can increase from that of $`qm`$ at $`q`$ only through cancellation at a prescribed digit, of probability at most $`1/q`$. The successful images are therefore elected with probability at least $`1-3/p-3/q`$, since the new gcd is prime to $`p`$ on these branches, we required $`r_v^{(p)}(qn)=1`$, and all masks are decreasing in divisibility. They have common prime $`q`$, the same panel probabilities and errors scaled by $`q/p`$, so are target triangles.

The density charge per ordered target triangle is at most $`p/q`$. Indeed at the first step each branch contributes density $`p/p^e`$ and for fixed image and ordered labels at most $`p^e`$ inverse choices are possible. At the second step the inverse branches carry density $`q^{-f-1}`$ and only a fraction $`1/q`$ of them qualify at a label attaining the minimum. This gives the claimed bound.

For later passage to the limit, the mass landing on $`X_S>B`$ costs $`o(1)`$ as $`B\to\infty`$ in upper limit for each fixed $`p,q,A`$. To see this charge to a pair containing a label attaining each of the two minima. If the same label attains both, add either other member of the triple. The target pair now specifies $`e,f`$. The same inverse branch bounds apply, since the pair includes a $`q`$-minimum, and at each reconstructed source time only $`O(A)`$ ordered triples containing the given pair can have contributed. Up to an absolute constant the mass is bounded by

```math
(p/q) A\,\mathbb E[X_S^2\mathbf1_{\{X_S>B\}}],
```

negligible by [uniform integrability](../cluster-pairs/README.md). This avoids using convergence of finite third moments.

## 3. The election cost and the limit

Write

```math
\Delta_{v,q}=\mathbb E_{n\bmod v}[r_v(n)-r_v(qn)]\ge0,
  \qquad \delta_q=\lim_N\frac1N\sum_v\Delta_{v,q},
```

passing to a further subsequence. The [prime averaging inequality](../divisibility-panels/transport.md#1-source-mass) gives $`\sum_{q\in\mathcal Q}\delta_q/q\le\sqrt{\sum_{q\in\mathcal Q}1/q}`$ on each finite family.

In upper limit the count discarded at the source costs $`O_{A,R}(p^{-2}+\delta_q/p)`$. The squareful case follows from §1 by the source cutoff. For a hit lost through $`r_v^{(p)}(q n)=0`$ charge it together with one other member, with the condition $`p\mid D`$ on their pair, dropping all tests except this divisibility, the two hit windows and

```math
r_v^{(p)}(n)-r_v^{(p)}(q n)=1.
```

Indeed election at the source implies $`r_v^{(p)}(n)=1`$. In the pair replacement from §1 the two numerators are independent Haar integers. Thus $`p\mid D`$ and the displayed test are independent since the latter ignores $`p`$. The latter's probability is at most $`\Delta_{v,q}/(1-1/p)`$ by conditioning the original loss on $`p\nmid n`$. This proves the claimed bound, using only $`O(A)`$ completions per pair, including the possible orders.

Pass to the limit at fixed $`p,q,A`$ with target count cutoff $`B`$, then send $`B`$ to infinity as justified in §2. Therefore

```math
(1-3/p-3/q)\mathbb E[\Theta_R(p)\mathbf1_{\{X_R\le A\}}]
  \le (p/q)\mathbb E\Theta_S(q)+O_{A,R}(p^{-2}+\delta_q/p).
\tag{8}
```

Fix $`0<l<S/R`$ and match disjoint lists of primes with $`l<q/p<S/R`$. We can require $`H=\sum_p1/p\to\infty`$ and both lists to satisfy the growth condition of (7). Indeed fix a ratio strictly in this range different from one, and use short relative intervals about $`D^j`$ and that ratio times $`D^j`$, for a fixed sufficiently large $`D`$. Use the smaller number of primes in the two intervals and match bijectively without repetition. By the prime number theorem each reciprocal sum in a matched block is comparable to $`1/j`$, with constants allowed to depend on the chosen intervals and $`D`$.

Sum (8), divide by $`H`$ and exhaust the blocks. The left side tends to $`\mathbb E[\Theta_R\mathbf1_{\{X_R\le A\}}]`$ by (7), since the terms involving $`1/p,1/q`$ are negligible by the same estimate or the fixed single-prime bound. On the right the error tends to zero by prime averaging, and the main term has upper limit at most $`l^{-2}\mathbb E\Theta_S`$ by (7), since $`p/q\le1/l`$ and $`\sum_q1/q\le H/l`$. Send $`A\to\infty`$ and $`l\to S/R`$. This yields

```math
\frac{\mathbb E\Theta_R}{R^2}\le
  \frac{\mathbb E\Theta_S}{S^2}.
```

Interchange the two radii. This proves the equality of the constants for every pair of tested radii, including radii below one.

## 4. Large upward fluctuations

Write $`m=\mu R`$, $`X=X_R`$, $`Y=X-m`$. In the limit

```math
\mathbb E Y^2=m,\qquad
\mathbb E Y^3=m+\tau R^2,\qquad
\mathbb E Y^4=O_a(R^3)\quad(R\ge1).
```

Indeed the first two follow by expanding in falling factorials. For the last, independent ordered quadruples contribute $`m^4`$. A dependent one with its first three independent has at most $`O_a(1)`$ choices for its last point by [the flat bound (8)](../divisibility-panels/rank.md#2-the-rank-and-its-moments). Those starting with a triangle number at most $`X\Theta_R\le(1/a-1)X^3`$. Since $`\mathbb E X^3=O_a(R^3)`$ and $`\mu\le2`$, we have $`\mathbb E X^4=m^4+O_a(R^3)`$ and the result follows by centering.

When $`\tau>0`$ take $`\delta=\tau/4`$. The signed contribution to $`\mathbb E Y^3`$ from $`Y<\delta R`$ is at most $`\delta R\mathbb E Y^2\le\tau R^2/2`$. Thus by Cauchy,

```math
\tau R^2/2\le
  \big(\mathbb E[Y^2\mathbf1_{\{Y\ge\delta R\}}]\big)^{1/2}
(\mathbb E Y^4)^{1/2}.
```

Another Cauchy application to the indicated second moment proves both asserted lower bounds.
