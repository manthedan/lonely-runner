# Removing triples with large speed or gcd ratios

[Theorems](README.md) · [Use in the reduction](reduction.md#3-removing-all-rectangles-of-the-two-kinds)

## 1. The comparison

Use the measures and cutoffs of [Local comparisons §2](local.md#2-the-score-comparisons-we-need). We allow restriction of the scores by any extra condition, including $`L`$. Fix $`\epsilon>0`$. Partition each list by dyadic speed. In any fixed finite disjoint union $`R`$ of rectangles use the following two cuts in order.

1. The largest dyadic lower endpoint is at least $`N^\epsilon`$ times the second largest dyadic upper endpoint.
2. Among the remaining triples, some pair satisfies $`\gcd(x,y)/\gcd(x,y,z)\ge N^\epsilon`$.

Write $`E`$ for the removed triples. We claim

```math
\mu(E)\le\pi(E)+o(1). \tag{14}
```

Consequently on the retained triples the largest speed is at most $`4N^\epsilon`$ times the second largest, and all three gcd ratios are below $`N^\epsilon`$.

Use $`\rho_v`$ for the single mass with its actual election, even when $`\pi`$ uses raw mass. For any two roles let $`P(x,y)`$ be the probability of hits at distinct centers with the actual masks. We will also use relaxed masks below. The [marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) under (7) gives, in either case,

```math
\sum_{x,y}|P(x,y)-\rho_x\rho_y|=o(1). \tag{15}
```

Here $`\rho`$ uses the corresponding masks. To see the uniformity use each orientation of the overlap kernel as in [the summation of the inside pairs](../step-separation/products.md#3-summing-the-inside-pairs). The even overlap on positive displacements divided by the smaller enclosing length is uniformly bounded and nonincreasing, and vanishes beyond a fixed multiple of the larger enclosing length. The two integrals add to the product of the lengths, after the length factors of that estimate. Its tests can be set to zero separately on any pairs. This gives the absolute error assertion, including repeated labels at cost $`O(1/N)`$. In all cases $`P(x,y)\le4/N^2`$ directly by ignoring masks.

## 2. The fastest role

Split $`R`$ into dyadic products, retaining for this comparison only those taken in cut 1. On each, use the outside winning count $`Z`$ on the fastest sublist and the clipped inside pair count $`F`$ of [the localization](reduction.md#2-all-three-pairs-large). Uniformly

```math
\mathbb E ZF=\mathbb E Z\,\mathbb E F + O(N^{-\epsilon/10})
```

by [the fast test with its rate](../step-separation/products.md#2-treating-one-role-separately). Indeed the outside weights are constant at equal reduced denominators after including each interval length, their total per center before smoothing is at most one in indicator units, and the inside statistic has $`O(NB)`$ boundary points for maximum inside speed $`B`$. The proof there with smoothing radius $`1/(NB N^{\epsilon/2})`$ applies without grouping by steps. Summing the errors over the polylogarithmic number of products still costs $`o(1)`$. Drop the clipping in the products of expectations. The resulting sum is bounded by the sum of $`P(x,y)\rho_z`$ over the triples taken, with $`z`$ fastest. By (15) this is at most their $`\pi`$-mass plus $`o(1)`$, since the products are disjoint and the third mass is bounded in total for each inside pair.

## 3. A periodic clipping for the gcd test

Use the subpower integer $`D_N`$ of [the simultaneous projection](../projected-hits/cuts.md), with the example prime cutoff there. Relax all winner masks by using $`\gcd(n,v,D_N)`$ in place of $`\gcd(n,v)`$. At each speed the uniform numerator changes its gcd with probability $`o(1)`$ uniformly. Indeed all prime divisors of $`v`$ at or above the cutoff have reciprocal sum $`o(1)`$ by the polynomial bound, and at smaller primes the excluded powers exceed $`(\log N)^4`$. The sum of the single mean changes is $`o(1)`$. The probability that any hit at enclosing radius has its mask changed is also $`o(1)`$. Discard the scores at these times once, at cost $`o(1)`$ by the total cutoff.

Consider two inside roles and an outside role, denoting the labels by $`x,y`$ and $`z`$ respectively. For a fixed positive integer $`q`$ take all pairs with $`\gcd(x,y)=q`$. Use their relaxed masks, the original intervals and the distinct-center condition. Write $`B_{xy}(t)`$ for the indicator of these tests with one extra requirement. Set all the indicators for this $`q`$ to zero if more than $`K^2`$ pairs would qualify. At the times retained for scoring no contributing pair is removed, since the relaxed masks then agree with the actual masks at active hits. We have

```math
\sum_{(x,y)=q} B_{xy}(t)\le K^2,\qquad
\mathbb E B_{xy}\le P'(x,y), \tag{16}
```

using parentheses for gcd and the prime for relaxed masks. Each $`B_{xy}`$ is measurable in $`q_0 t`$ modulo one for $`q_0=q/\gcd(q,D_N)`$. Translation by $`1/q_0`$ adds $`v/q_0`$ to each inside numerator, divisible by $`\gcd(v,D_N)`$ by comparing prime powers. It preserves the errors and equality of centers.

Whenever $`(q,z)=b`$ with $`q/b\ge N^\epsilon`$, one has

```math
q_0/(q_0,z)\ge N^{\epsilon-o(1)}.
```

All these orders divide $`q_0`$, so the number of distinct orders is subpower by the divisor bound at polynomial size. For any such outside sublist let $`Z`$ be the actual winning count, with its prescribed intervals. By [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) at exponent loss $`1/4`$,

```math
\|\mathbb E[Z\mid q_0t\bmod1]-\mathbb E Z\|_2
  \le N^{-\epsilon/4+o(1)}. \tag{17}
```

Indeed the probability parameter there is at most the sum of the reciprocals of the distinct orders. In particular (17) applies uniformly after every further restriction on the outside labels.

## 4. Disjoint assignment

We include the assignment argument of [Different pair gcds §§3–4](../triple-heights/gcd.md#3-partition-and-truncated-divisibility-tests) to account for the masks. Put $`\xi=\min(1,\epsilon)/100`$. A divisor is frequent if it divides at least $`N^{1-\xi}`$ labels of the union. There are at most $`N^{\xi+o(1)}`$ frequent divisors by the polynomial divisor bound. The number of pairs with infrequent gcd is at most $`N^{2-\xi+o(1)}`$ by first fixing one label and a divisor of it. Discard scores on any such pair at cost $`o(1)`$ by the pair cap.

Assign each triple in cut 2 to the first qualifying pair in a fixed order of the three pairs. Work on the remaining dyadic products after cut 1. In each product fix the pair position, its frequent gcd $`q=(x,y)`$, and $`b=(q,z)`$ with $`q/b\ge N^\epsilon`$. All its earlier pairs, if any, have to satisfy tests of the form $`(x,z)<bN^\epsilon`$ or $`(y,z)<bN^\epsilon`$. Set

```math
f(s)=1_{\{s<bN^\epsilon\}},\qquad c_d=\sum_{e\mid d}\mu_{\mathrm{Mob}}(d/e) f(e)
```

with the Möbius function. Replace the first test, if present, by

```math
\left(\sum_{\substack{d\mid x,\ d\mid z\\
  d\ {\mathrm{frequent}}}}c_d\right)^2,
```

and likewise for the other. The product $`F_*`$ of these replacements is nonnegative and subpower bounded. It is exact on triples where all pair gcds are frequent, since all divisors of a frequent gcd are frequent. It expands into at most $`N^{4\xi+o(1)}`$ terms of the form $`A(x,y)1_{z\in Z'}`$ with $`|A|\le N^{o(1)}`$.

Majorize the assigned scores by $`F_* B_{xy}(t)`$ times the actual outside indicator at $`z`$, extending over any infrequent earlier pairs by positivity. Expand $`F_*`$. For each term the weighted sum of $`B_{xy}`$ has $`L^2`$ norm at most $`K^2 N^{o(1)}`$ by (16). Apply (17), replacing the outside count by its mean. The number of groups before expansion is at most $`N^{\xi+o(1)}`$, including $`b\mid q`$ and the dyadic choices. Thus the total absolute error is at most

```math
N^{5\xi-\epsilon/4+o(1)}=o(1).
```

Recombine the expansion before bounding individual expectations by (16). We have charged $`F_* P'(x,y)\rho_z`$ per triple within a group. Triples containing an infrequent pair cost $`o(1)`$ in this sum since there are at most $`N^{3-\xi+o(1)}`$ and each occurs in at most three groups. Elsewhere the assignment is exact. Use (15) once per pair position now, with $`P'`$ and the relaxed single masses, and the total $`o(1)`$ bound on the change of the single masses. This gives at most the $`\pi`$-mass of cut 2 plus $`o(1)`$, as claimed.
