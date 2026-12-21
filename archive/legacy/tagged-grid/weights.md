# Averaging over divisors of one displacement

[Blocks](blocks.md) · [Harmonic comparison](comparison.md)

## 1. Several scales of primes

Consider the family (10) of [Blocks §4](blocks.md#4-separating-the-limiting-scale). Use the positions there, with 1 as the position opposite the pair 2,3. Choose $`k`$, the prime exponent intervals and $`u_*`$ from [Marked Harmonics, Theorem 1](../marked-harmonics/README.md#1-the-formula) at $`\kappa/2`$. We can shrink the intervals and take $`u_*\le1/1000`$. In each interval choose a closed nondegenerate subinterval $`[a_i,b_i]`$ in its interior. Here $`1\le i\le k`$ indexes the prime factors. Now fix a large integer $`J`$ and choose $`\omega_j>0`$, $`1\le j\le J`$, so that

```math
\omega_j \sum_i b_i<u_*,
  \qquad [\omega_j a_i,\omega_j b_i]\quad(1\le i\le k,\ 1\le j\le J)
```

give pairwise disjoint intervals in $`(0,\infty)`$, for instance by a sufficiently rapid geometric decrease. Define

```math
\mathcal D_j=\left\{\prod_{i=1}^k p_i:
p_i\text{ prime},\quad
N^{\omega_j a_i}\le p_i\le N^{\omega_j b_i}\right\},
  \qquad\mathcal D=\bigcup_{j=1}^J\mathcal D_j.
```

Write $`\xi=\min_{i,j}\omega_j a_i>0`$. Use cutoff (9) in Blocks with

```math
0<\nu<\min(\epsilon/20,\xi/2).
```

All these choices are fixed before taking $`N`$ to infinity.

Set

```math
\Lambda=\sum_{d\in\mathcal D}\frac1d,\qquad
Z(\ell)=\sum_{d\in\mathcal D}1_{d\mid\ell}\qquad(\ell\ne0).
```

By the classical Mertens estimate for reciprocal primes,

```math
\sum_{N^{\omega_j a_i}\le p\le N^{\omega_j b_i}}\frac1p
  =\log(b_i/a_i)+o(1),
```

so $`\Lambda=J\prod_i\log(b_i/a_i)+o(1)`$ for fixed $`J`$. For any $`T=N^{3/8+o(1)}`$ and the constant $`C_R`$ in Blocks §2,

```math
\frac1T\sum_{0<|\ell|\le C_R T}(Z(\ell)-\Lambda)^2
  \ll_R J+o(1). \tag{11}
```

The implicit constant is independent of $`J`$ and may depend on the fixed intervals $`[a_i,b_i]`$. Indeed, averaging over this interval without zero, divisibility by $`d`$ or by both $`d,e`$ has mean $`1/d`$ or $`1/\operatorname{lcm}(d,e)`$, respectively, up to $`O_R(1/T)`$. Since $`|\mathcal D|\le N^{u_*}`$, all the rounding errors combined are $`o(1)`$. For different $`j`$ the main covariances vanish. Within a single $`j`$ the sum of $`1/\operatorname{lcm}(d,e)`$ is bounded by the product over $`i`$ of $`S_i+S_i^2`$, where $`S_i`$ is the corresponding reciprocal prime sum. This proves (11).

## 2. A nonnegative weight at hits

Insert $`Z(\ell_1)/\Lambda`$ in the score after (8) and (9). The expected absolute change on the whole family is

```math
O_R(J^{-1/2})+o(1). \tag{12}
```

For each pair $`(v_2,v_3)`$ involved, take $`T=H(v_2,v_3)/N=N^{3/8+o(1)}`$ by (10). The total over completions at each $`\ell_1`$ costs $`O_R(1/(T N^2))`$ by the original cap and the displacement probability. Now use (11) and Cauchy–Schwarz and sum over $`O(N^2)`$ pairs. All $`o(1)`$ terms here may depend on $`J`$. In particular, no rate in (10) is needed.

Delete from $`Z(\ell_1)`$ the terms with $`(d,v_2v_3)>1`$. This costs $`o(1)`$ in expected score. At each pair, for a given $`d`$ use the bound $`O_R(1/(dN^2))`$ before dividing by $`\Lambda`$, with no additive error since $`\ell_1\ne0`$. Each prime dividing $`v_2 v_3`$ in one of the selected intervals occurs in products of reciprocal sum $`O(1/p)`$ by the preceding prime sums. There are $`O_{C_0,\xi}(1)`$ such primes, all at least $`N^\xi`$.

On the retained scores, $`d\mid\ell_1`$ is equivalent to $`d\mid m_1`$ since $`D_1/G\lesssim1`$. If $`p\mid(d,m_2)`$ for a surviving term, then $`p\nmid v_3`$ and $`m\cdot v=0`$ imply $`p\mid m_3`$, contradicting (9) as $`p\ge N^\xi`$. This gives the weight

```math
\frac1\Lambda
\sum_{\substack{d\in\mathcal D,\ d\mid m_1\\ (d,m_2v_2v_3)=1}}1. \tag{13}
```

It is nonnegative. We may now discard the common-divisor cutoff (9) and the remaining score restrictions other than the block, (8), and the hits with the modified marks. This gives an upper bound by the corresponding weighted product of marked hits. Continue with [the comparison](comparison.md).
