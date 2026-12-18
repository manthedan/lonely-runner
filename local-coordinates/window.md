# A divisor estimate at large displacements

[Main results and proof index](README.md)

Suppose $`R\ge\exp(T^4)`$ and $`I\subset[\sqrt T/2,2T]`$ is any interval of length at most $`T^{1/5}`$. An integer $`d`$ uniform on $`[1,R]`$ satisfies

```math
\Pr(\log s\in I\text{ for some divisor }s\mid d)\ll T^{-1/1000}.
```

Write $`L=\inf I`$, so $`\sup I\le2L`$. The expected logarithm of the part of $`d`$ supported on primes up to $`\exp(U)`$ is $`O(U)`$ for $`U\ge2`$, by summing $`\log p/(p-1)`$. By Markov we may assume the part up to $`\exp(L^{1/2})`$ has logarithm at most $`L^{.53}`$ and the part up to $`\exp(L^{.98})`$ has logarithm less than $`L`$, losing $`O(L^{-.02})`$ in probability. We also exclude any squared prime above $`\exp(L^{1/2})`$ at negligible cost.

For the primes in $`\mathcal P=(\exp(L^{1/2}),\exp(2L)]`$, replace the divisibility indicators by independent Bernoulli variables of means $`1/p`$. The error in probability of any event depending only on these indicators is $`O(T^{-10})`$. Here are details. Write $`B=\lfloor T\rfloor`$ and $`M=\sum_{p\in\mathcal P}1/p=\tfrac12\log L+O(1)`$ by Mertens' estimate. In either model the probability of at least $`B`$ selected primes is at most $`M^B/B!`$ by a union bound.
For each exact selected set of size less than $`B`$, truncate inclusion-exclusion for the absent primes before degree $`B`$. The sum of the Bonferroni errors over such sets is at most $`e^M M^B/B!`$, by bounding the probability of each joint selection by the reciprocal product. The corresponding included terms differ by at most $`1/\lfloor R\rfloor`$ each, using the integer part count of multiples. There are at most $`(2+\exp(2L))^{2B+2}`$ terms in total, proving the replacement.

A witnessing divisor requires a subset of the selected primes with sum of logarithms in $`I+[-L^{.53},0]`$, including some $`p>\exp(L^{.98})`$. This is the only event to which we apply the replacement. In the independent model let $`J`$ be the number selected. The bound $`\mathbb E(1.16)^J\le\exp(.16M)`$ gives

```math
\Pr(J>.58\log L)\ll L^{.08-.58\log(1.16)}\ll L^{-.005}.
```

Charge the remaining event to such a prime $`p`$. For any proposed $`p`$ its selection costs $`1/p`$, independently of the selections on all the other primes. Realize these other selections by taking a fresh full sample and ignoring $`p`$. We may bound from above by allowing all subsets of this fresh sample and requiring its size to be at most $`.58\log L+1`$. There are at most $`2L^{.58\log2}`$ subsets. For each one, $`\log p`$ lies in a specified interval of length at most $`2L^{.53}`$ above $`L^{.98}`$. The sum of $`1/p`$ there is $`O(L^{-.45})`$ by partial summation from the elementary prime upper bound. Thus the remaining probability is $`O(L^{-.04})`$. This proves the estimate.
