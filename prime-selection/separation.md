# A comparison using only the primes of the omitted labels

[Main results and proof index](README.md)

In [the selection proof](closure.md) the use of the total number of omitted labels can be sharpened. We also give a separate statement with no hypothesis on the miss or on a common modulus with many multiples.

For any list $`L`$ of speeds let $`X_L`$ be its count of occupied real centers. At exactly coincident centers only the widest interval contributes. Write

```math
M(L)=\mathbb E X_L\le 2|L|/N.
```

This mass is monotone in $`L`$, since at each center the occupied interval can only increase when adding speeds.

Use $`T`$ large, $`A=\log T`$, $`B=\log A`$, $`Y=\exp(A^2)`$, $`J=\lceil A^2\rceil`$ and $`k=\lceil T^{1/4}\rceil`$. Let $`U`$ and $`W`$ be disjoint lists with $`|U|+|W|\le N`$. Choose a positive integer $`Q`$ and write $`D_v=Q/\gcd(Q,v)`$. To each $`w\in W`$ assign a set $`S`$ of $`k`$ distinct primes below $`Y`$ dividing $`D_w`$. Suppose

```math
p^{\nu_p(D_u)}\le \exp(4JA^2)
```

for all $`u\in U`$ and all primes $`p`$ in the assigned sets. For each assigned set $`S`$ put

```math
U_S=\{u\in U:p\mid D_u\text{ for some }p\in S\}.
```

Assume $`M(U_S)\le\eta\le 4T^{-1/4}`$ for every assigned set.

**Comparison.** Under just these hypotheses,

```math
\mathbb E[1_{\text{miss of }U} X_W]
  \le \frac{M(W)}{1-\eta}\,p(U)
  + O\big(e^{-A^2/(1000B)}\big). \tag{1}
```

In particular

```math
p(U\cup W)\ge
  \left(1-\frac{M(W)}{1-\eta}\right)p(U)
  -O\big(e^{-A^2/(1000B)}\big). \tag{2}
```

The implied constants are absolute. There is no upper bound on the exponents of $`Q`$ or those of the defects in $`W`$.

To see this, use [the sum over groups, §2](closure.md#2-summing-low-degrees-over-the-groups). Keep the election in $`W`$ intact when taking the subcounts indexed by $`S`$. Use $`m_S`$ equal to the mean of that subcount, so that $`\sum_S m_S=M(W)\le2`$. Estimate (3) there is valid with the actual mean by [the weighted projection estimate](../wide-grids/projection.md), whose radius parameter is half the mean for this choice of intervals. The sum (4) follows unchanged up to an absolute constant. In particular the proof uses only $`p\mid D_w`$ on the assigned set for these subcounts.

In [§3](closure.md#3-cutting-the-number-of-shared-coordinates) all the local lists being counted consist of selected labels, now in $`U`$. At each step the new labels with more than $`\ell_{i+1}`$ shared primes form a sublist of $`U_S`$. Their own merged count thus has mean at most $`\eta`$. Retaining that factor in the recurrence gives

```math
P_{\ell_*}\le \frac{p(U)}{1-\eta}
  +O\big(e^{-A^2/(1000B)}\big).
```

The hypothesis on the prime powers used by $`U`$ suffices for the cylinder count in [§4](closure.md#4-a-one-sided-approximation). Pair the resulting majorants against the inherited subcounts as in [§5](closure.md#5-conclusion) to prove (1). Bounding the probability of at least one occupied center by its expected count on the miss of $`U`$ proves (2).
