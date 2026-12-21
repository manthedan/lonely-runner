# Counting exponent intervals and passing to a limit

[Main results and proof index](README.md)

Use the [triple hypotheses](README.md#1-a-finite-bound) and bounds of [Moving prime ranges](primes.md).

## 1. The count at one pair

Put $`\gamma=\exp(-h)`$, $`\eta=\exp(-h^{9/10})`$, $`r_0=\exp(-h+h^{9/10})`$ and put $`W=2T H(v_1,v_2)/N`$ at each pair. We may discard a single set of times of probability $`O(h^{-1/8})`$ such that, on every remaining triple of interest, the following hold.

* The part of $`|D_{12}|`$ on primes $`\le R^\gamma`$ is at most $`R^{r_0}`$. Its part on primes $`\le R^\eta`$ is strictly less than $`R^\delta`$.
* The part of $`|D_{12}|`$ on primes above $`R^\gamma`$ is squarefree. At most $`4h`$ of its prime factors belong to $`J=(R^\gamma,R^C]`$. Of the primes in $`J`$ at most $`5h^{3/4}`$ divide $`c`$.
* When $`W>R^{(C+1)/\eta}`$, there is a prime above $`W^\eta`$ dividing $`|D_{12}|`$.

Indeed the first line follows from [the small-prime estimate (2)](primes.md#1-the-two-prime-ranges) at both cutoffs and Markov, with a cost $`O(\gamma/r_0+\eta/\delta)`$. For the second use the bound $`\sum_{p>R^\gamma}p^{-2}`$ for powers and [the exponential estimate](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair) at a small fixed argument for the count. The reciprocal sum on $`J`$ is at most $`h+O_C(1)`$. The assertion on $`c`$ is [the prime bound (1)](primes.md). For the third line, fix a pair of labels in this range. Among integers $`D\le W`$, those with $`D\le\sqrt W`$ have proportion $`O(W^{-1/2})`$, and the expected logarithm to base $`W`$ of the part on primes up to $`W^\eta`$ is $`O(\eta)`$ by the same estimate with scale $`W`$. Thus the exceptional integers number $`O(W\eta)`$, costing $`O(\eta/N^2)`$ at this pair by [the individual displacement estimate](primes.md#1-the-two-prime-ranges). Sum over all pairs. Taking the union over the three possible choices of the distinguished pair changes only the constant.

Fix $`v_1,v_2`$. For an interval $`I`$ of length $`\gamma`$ we count integers $`D=|D_{12}|\le W`$ allowing a factorization as above with $`\log_R f\in I`$. We may assume $`W\ge R^{2\delta}`$. Select primes $`p\mid f`$ and $`q\mid g`$ both above $`R^\eta`$. They exist by the first line and are distinct by the second. We may require additionally

```math
\log q\ge\frac{\eta^2}{C+1}\log W.
```

Indeed for $`W\le R^{(C+1)/\eta}`$ this follows already. Otherwise take the prime of the third line as $`q`$. Since $`f\le R^C`$, it must divide $`g`$.

Write $`D=pqL`$ and let $`a_0`$ be the part of $`f/p`$ on primes in $`J`$. On fixing $`L`$, the number of possible $`a_0\mid L`$ is at most

```math
\sum_{0\le j\le5h^{3/4}}\binom{\lfloor4h\rfloor}j
  \le\exp(O(h^{3/4}\log h)),
```

using the two bounds on the prime counts in $`J`$. Indeed when $`f=c`$ we choose at most $`5h^{3/4}`$ of these primes of $`L`$. When $`f=d`$ choose the complement, the primes in $`J`$ dividing $`c/q`$. Ignore any $`L`$ with an inadmissible large-prime part.

We must have $`\log_R p\in I-\log_R a_0+[-r_0,0]`$. The reciprocal sum of primes $`R^\eta<p\le W`$ in this exponent interval is

```math
O\left(\frac{\gamma+r_0+1/\log R}{\eta}\right)
  \ll r_0/\eta.
```

This follows by subdividing into dyadic intervals and using the elementary prime upper bound, since $`\eta\log R\to\infty`$ and $`1/\log R\le\gamma`$. For fixed $`p,L`$ there are at most $`O_C(W/(pL\eta^2\log W))`$ possible $`q`$, by the same prime upper bound. Therefore the count of $`D`$ is

```math
\ll \frac{W}{\eta^2\log W}
\sum_{L\le W}\frac1L
\exp(O(h^{3/4}\log h))\,\frac{r_0}{\eta}
  \ll W\exp(-h+O(h^{9/10})).
```

The [individual displacement estimate](primes.md#1-the-two-prime-ranges) at the pair, including the two possible signs, proves (2) of Theorem 1.

## 2. Finite scores

Use the [score assumptions](README.md#2-scores-and-conditional-limits) and $`h\to\infty`$ with $`h\le U`$. Replace $`h`$ in Theorem 1 by $`s=\min(h,U-3\log U)`$, so $`s/h\to1`$. On the exceptional set the total expected score is $`o(1)`$ by uniform integrability. Elsewhere on any given pair and a given interval of length $`e^{-h}`$ the score contributes

```math
O(N^{-2}\exp(-h+o(h))) \tag{1}
```

by the cap. Summation proves the first statement of Corollary 2.

For the entropy assertion, work with normalized scores of total one and use bins numbered by $`\lfloor e^h u\rfloor`$ at exponent $`u`$. There are $`O(e^h)`$ bins since $`u\in[\delta,C]`$. On conditioning on the complement of the exceptional set, the joint atom bound for pair and bin is still (1), since the remaining normalization is bounded below. The joint entropy is therefore at least $`2\log N+h-o(h)`$. The entropy of the pair is at most $`2\log N+O(1)`$, so subtraction gives at least $`h-o(h)`$ for the conditional entropy of the bin. The entropy conditional only on the pair is at least the average after further conditioning on whether the time is exceptional. Since the latter event has probability $`o(1)`$ under normalized scores, this proves Corollary 2.

## 3. Conditional limits

Let $`\mu_N`$ be the joint law of the mark and one exponent under normalized scores. Suppose $`\mu_N\to\mu`$ weakly. On the mark space take also $`\lambda_N`$, giving mass $`N^{-2}`$ to each ordered pair's mark, with repetitions added. These measures have bounded total masses. Use $`h_j=j^{16}`$ for positive integers $`j`$. For each sufficiently large $`J`$ discard the union of $`E_{h_j}`$ for

```math
j\ge J,\qquad h_j\le U-3\log U.
```

Its time probability is $`O(1/J)`$ by Theorem 1. The discarded mass under the scores tends uniformly to zero as $`J\to\infty`$, by uniform integrability and the lower bound on the normalization.

Take a common subsequence with weak limits $`\lambda_N\to\lambda`$ and $`\mu_N^J\to\mu^J`$ for the remaining subprobabilities at each fixed $`J`$. Then $`\mu^J`$ increases to $`\mu`$. The mark marginal $`\beta`$ of $`\mu`$ is dominated by a constant times $`\lambda`$, using the score cap and the pair bound $`O(N^{-2})`$. For every fixed $`j\ge J`$, any open interval $`I`$ of length $`<e^{-h_j}`$ and any nonnegative continuous function $`f`$ of the mark, Theorem 1 yields

```math
\int f(z)1_I(u)\,d\mu^J(z,u)
  \le A_1\exp(-h_j+A_1 h_j^{9/10})\int f\,d\lambda. \tag{2}
```

Indeed the finite inequality holds eventually since the exceptional set at this $`j`$ was discarded. Use lower semicontinuity for the left side. The constant $`A_1`$ can be fixed independently of $`j,J`$.

Disintegrate $`\mu^J`$ over $`\beta`$ using subprobabilities $`\sigma_z^J`$, bounded by the conditional laws $`\sigma_z`$ of $`\mu`$. Almost surely these subprobabilities increase to $`\sigma_z`$. On restricting (2) to the set where $`d\beta/d\lambda>0`$ we may use $`\beta`$ on the right at a density cost $`1/(d\beta/d\lambda)`$. Thus for $`\beta`$-almost every $`z`$, all $`J`$ and $`j\ge J`$ simultaneously,

```math
\sigma_z^J(I)\le C_z\exp(-h_j+A_1 h_j^{9/10})
  \qquad(|I|<e^{-h_j}). \tag{3}
```

One can use just rational endpoints in (2) and enlarge the intervals within the allowed length. The density comparison uses the measure inequality on the mark space implied by all nonnegative continuous functions.

For completeness fix such a mark, write $`\sigma,\sigma^J`$ for the corresponding measures and partition the line into half-open intervals $`Q`$ of length $`r_j=e^{-h_j}/4`$. Write $`Q^*`$ for $`Q`$ with its two neighbors attached. For every $`\epsilon>0`$, the $`\sigma^J`$-measure of the union of bins with $`\sigma(Q^*)>e^{\epsilon h_j}\sigma^J(Q)`$ is at most $`3e^{-\epsilon h_j}`$, by summing and bounded overlap. Thus for $`\sigma^J`$-almost every $`u`$, eventually

```math
\sigma([u-r_j,u+r_j])
  \le C_z\exp(-(1-\epsilon)h_j+A_1 h_j^{9/10})
```

by (3) and Borel–Cantelli. This applies $`\sigma`$-almost everywhere since $`\sigma^J`$ increases to $`\sigma`$. In the other direction the $`\sigma`$-measure of bins with $`\sigma(Q)<e^{-(1+\epsilon)h_j}`$ is $`O(e^{-\epsilon h_j})`$ by bounded support. These bins are contained in the interval of radius $`r_j`$ around any of their points. Apply Borel–Cantelli again. Using $`h_{j+1}/h_j\to1`$, monotonicity interpolates between the radii. Send $`\epsilon`$ down to zero through a sequence to get (3) of Corollary 3.

Finally for each $`s<1`$ the intervals centered at almost every $`u`$ and of sufficiently small radius $`r`$ have mass $`\le r^s`$. On restricting to the sets where a common upper cutoff in $`r`$ works, any set of Hausdorff dimension below $`s`$ has zero mass by the definition using covers. Exhaust the cutoffs and then let $`s\uparrow1`$. This proves the last claim.
