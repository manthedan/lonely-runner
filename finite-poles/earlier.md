# Counting earlier agreements

[Statement](README.md) · [Pairing](pairing.md)

Use the notation of the [pairing construction](pairing.md), including the law $`\nu`$ and the full line. Take $`Q\to\infty`$, choose the late set $`\mathcal P`$ above $`Q^2`$ with $`\int A\,d\nu\ge c_*`$, and write $`L=L(Q)`$. The earlier primes $`\ell\le Q`$ with $`a\notin\ell H`$ are called eligible at $`O`$. The condition $`a\in\ell H`$ is unchanged on multiplying by any of the late primes.

## 1. Lower bound

The eligible primes have reciprocal sum at least $`L/2`$ on an event $`E`$ of probability tending to one, since the expected reciprocal sum lost is $`\sum_{\ell\le Q}1/\ell^2=O(1)`$. Thus
$`\int_E F\,d\nu=\int_E A\,d\nu\ge c_*/2`$ eventually, using $`A\le1`$.

At $`O`$ give all choices $`(i,p)`$ their weights $`A_{i,p}(pO)/p`$. Their finite coordinates $`b_i`$ in $`O`$ are integral at every earlier prime, since multiplication by $`p`$ puts them in $`H`$. For each eligible $`\ell`$ sort the choices by $`b_i\bmod\ell`$ at that prime. The sum of products of weights on ordered pairs of choices of the same color is at least $`F(O)^2/\ell`$ by Cauchy. Sum this estimate over the eligible primes and integrate on $`E`$. This gives at least

```math
(L/2)\int_E F^2\,d\nu\ge L c_*^2/8.
```

Pairs using the same late prime contribute at most
$`Q\sum_{p>Q^2}1/p^2=o(1)`$, since $`A_p\le1`$.

For the remaining pairs, multiplying by $`pq`$ preserves the earlier agreements and eligibility. Let $`B(O',i,j)`$ count the eligible earlier primes at $`O'`$ where $`i,j`$ agree. The preceding lower bound, dropping the restriction to $`E`$, gives

```math
\int\sum_{p\ne q}\sum_{i,j}
  \frac{A_{i,p}(pO) A_{j,q}(qO)}{pq}\,B(pqO,i,j)\,d\nu(O)
  \gg L. \tag{4}
```

## 2. Upper bound

Let $`B_*(O)`$ be the maximum of $`B(O,i,j)`$ over all distinct candidates, set to zero if there are fewer than two. By [the output bound](pairing.md#3-restoring-both-primes) (4) is at most
$`16\int B_*\,d\nu`$.

At a fixed realization, all four points are on the same line. By [the agreement count on a line](../ratio-root/lines.md#1-lines-defined-by-prime-agreement), the symmetric difference of the agreement sets of the base pair and $`i,j`$ has size $`o(L)`$ up to $`Q`$. This proves $`B_*/L\to0`$ almost surely, since the candidate set is finite and does not depend on the choice of $`\mathcal P`$ or $`Q`$.

We justify passage to expectations. Use the realization of $`\nu`$ in [§1 of the pairing argument](pairing.md#1-a-probability-law-at-a-pair) by pairs with real gap between one and two. Both bases and all candidates then lie in the fixed box
$`[-2M,1+2M]\times H`$.
For the original process write $`Z`$ for the count there and $`J`$ for the maximum number of agreements at primes through $`Q`$ at distinct pairs there, set to zero in the absence of a pair. We have

```math
\mathbb E Z^{5/2}<\infty,\qquad
\mathbb E J^{12}\ll_M L^{12} \qquad(Q\ge3).
```

The first estimate follows from the [distinct-time tail bound](../ratio-root/abstract-tail.md) at a fixed horizon, with exponent loss $`1/4`$, by dyadic summation. Here the process on the box has a single valuation level with unit tags, and all real times are distinct. For the second estimate bound the maximum of the powers by the sum over ordered distinct pairs. By the pair law this is estimated using the twelfth moment of the count of primes dividing a Haar difference in $`H`$. Grouping the terms of the expansion by repetitions gives a sum bounded by a constant times $`\sum_{j=1}^{12}L^j`$, using independence at distinct primes.

Consequently the $`1+1/10`$ moment of $`B_*/L`$ under $`\nu`$ is bounded by a fixed multiple of
$`\mathbb E[Z^2(J/L)^{11/10}]`$, uniformly bounded by Hölder. This gives $`\int B_*\,d\nu=o(L)`$, contradicting (4) and proving Theorem 1.
