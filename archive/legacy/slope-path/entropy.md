# A conditional entropy bound with only one pair of lists

[Main results and proof index](README.md)

Use the notation of [the divisibility test](arithmetic.md). Write the positions as $`1,2,3`$ or as $`x,y,z`$, with $`z`$ the progression position.

## 1. Prime supports

Put in $`\mathcal P`$ every prime dividing at least $`N/S^{2500}`$ labels in any one role. Each label is polynomially bounded and has $`O(S^{2000})`$ prime divisors, so $`|\mathcal P|\le S^{5000}`$ eventually. Delete pairs of labels sharing a prime outside $`\mathcal P`$. By fixing one label and summing over its primes, this costs at most $`O(N^2 S^{-500})`$ weight. Thus every $`u_i`$ is supported on $`\mathcal P`$. In particular

```math
\nu_p(u_i)=(\min(s_j(p),s_k(p))-s_i(p))_+,\qquad
s_i(p)=\nu_p(x_i),\qquad p\in\mathcal P,
```

where $`x_i`$ is the label in position $`i`$ and $`j,k`$ are the other two positions.

At fixed labels in those other positions, call a slope $`a_j/a_k`$ light if its weight is at most $`S^{-10000}`$, writing $`a_i`$ for the original coefficient. Otherwise there are at most $`S^{10000}`$ possible slopes of this second kind. We can require the following with negligible cost.

* In every position the part of $`C_i`$ supported on $`\mathcal P`$ is at most $`\exp(S^{.1})`$.
* If the opposite slope is not light, $`u_i\le\exp(S^{.1})`$.

Indeed for the first claim use the opposite divisor bound. For the second use the fixed-slope divisor bound for $`|a_i|`$ and $`u_i\mid a_i`$, and sum over the possible slopes. In each case the sum of reciprocals of integers exceeding $`\exp(S^{.1})`$ supported on $`\mathcal P`$ is at most

```math
e^{-\sigma S^{.1}}\prod_{p\in\mathcal P}(1-p^{-1+\sigma})^{-1},
  \qquad \sigma=1/(6000\log S).
```

This decays faster than any inverse power of $`S`$, since the product is bounded by the product over the same number of smallest primes, with logarithm $`O(\log\log S)`$.

Keep one common set $`I`$ of positions with light opposite slopes. The remaining weight is at least $`N^2 B_0^{-4}`$.

## 2. Encoding the $`u_i`$

In a portion of the family of weight $`M_0\ge N^2 B_0^{-600}`$ take probability proportional to the weights, use natural entropy $`\mathcal H`$, and write

```math
U=\mathbb E\sum_{i\in I}\log u_i\le3S.
```

There is such a portion with

```math
\sum_{\{i,j\}}\mathcal H(u_1,u_2,u_3\mid x_i,x_j)
  \le (1-\eta/2)U+o(S),\quad \eta=10^{-6}. \tag{1}
```

We use the [entropy estimate for hidden factors](../rescaled-triples/entropy.md#3-pairs-with-few-slopes) with the following verifications. The essential distinction is that the unrestricted parts of $`C_i`$ need not be small. Only the parts on $`\mathcal P`$ enter this estimate.

* In §3 there, at each pair opposite a position outside $`I`$ specify the slope, the two $`\mathcal P`$ parts of $`C_i,C_j`$ at the pair, and the remaining $`u_k`$. Each costs $`o(S)`$. The part on $`\mathcal P`$ of $`|a_i/a_j|`$ determines $`u_i/u_j`$ after the known factors are removed, and $`u_i,u_j`$ are coprime. Thus this pair costs $`o(S)`$. If $`|I|=1`$, bound the remaining conditional entropy by specifying the single unrestricted $`u_i`$ with reference weights proportional to $`n^{-1+\eta}`$ on integers supported on $`\mathcal P`$. The logarithm of the normalizing sum is $`O_\eta(S^{5000\eta})=o(S)`$ by summing over the smallest $`S^{5000}`$ integers above one. This proves (1) on the whole family for $`|I|\le1`$.
* For $`|I|\ge2`$ use [the partition into blocks](../rescaled-triples/entropy.md#4-partitioning-the-labels-in-the-remaining-cases) on the indicated positions with $`B=B_0`$. The cut and deletion estimates use only pair caps and the retained mass. Use any surviving block of the specified size. In §5 there take $`A_i=a_i`$, the vector $`W_i`$ to be the scalar $`x_i`$, and $`H_0=S`$. The logarithm of each nonzero two-row determinant is at most $`2S+\log2`$. The equal-slope probability at a pair opposite an indicated position is at most $`B_0^{600}S^{-10000}`$. We need primes only through $`e^S`$ since each $`u_i\le H`$. Thus the total equal-slope error in the valuation estimate is at most $`B_0^{600}S^{-10000}S^{5000}S=o(1)`$. This gives its (5), namely $`\sum_p K_p\log p\ll B_0^{2000}S`$, for the same median quantities.
* In [§6 there](../rescaled-triples/entropy.md#6-encoding-the-hidden-factors), the projection bounds are unchanged. The total $`F`$ of the positive indicator probabilities is at most $`S^{.05}+20U/\log S=O(S/\log S)`$. Thus $`F\log B_0=o(S)`$ and $`F\log(C B_0^{2000}S/F)=o(S)`$, using the convention of zero cost at zero. The first terms in its (6) cost at most $`(1-\eta)U+O_\eta(S^{5000\eta})`$, and the positive exponents cost at most $`3\eta U/100+O_\eta(F)`$. This proves (1).

## 3. Counting the remaining coefficients

At any fixed pair the coefficients determine the remaining label since all are nonzero. The weight bound $`1/h`$ gives

```math
\mathcal H(a_1,a_2,a_3\mid x_i,x_j)
  \ge\log M_0+\mathbb E\log h-2\log N
  \ge\mathbb E\log h-O(\log B_0).
```

For the upper bound specify all $`u_i`$, the signs and $`C_z`$. The signs and $`C_z`$ cost $`o(S)`$ by [the first bound](arithmetic.md#2-weighted-triples). At the pair $`x,y`$ the remaining choices cost $`o(S)`$ by [the two lists](arithmetic.md#3-recovering-the-two-ordinary-coefficients).

At $`x,z`$ specify $`C_x`$ at a cost at most $`\mathbb E\log C_x+O(\log S)`$, using the reference weights $`1/n`$ through $`e^S`$. Then $`C_y`$ divides

```math
a x+c z=-b y,
```

a known nonzero integer of polynomial size. Hence there are $`H^{o(1)}`$ choices by admissibility. At $`y,z`$ interchange the two ordinary roles. Summing the three bounds and using (1) gives

```math
3\mathbb E\log h
  \le (1-\eta/2)U +\mathbb E(\log C_x+\log C_y)+o(S).
```

The left side minus the two $`C`$ costs is at least $`U`$ since $`h\ge u_i C_i`$ in each position. It is also at least $`\mathbb E\log h\ge S/2`$. These facts contradict the inequality, as desired.
