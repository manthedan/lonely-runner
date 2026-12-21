# The best weighted sum-free fraction in a finite abelian group

**AI-assisted preprint for independent review, 16 December 2026.** This is a written proof. The examples can be checked by [a small exact search](check.py). The proof uses no computer search and has not been formalized.

Give each nonzero element of a finite abelian group a nonnegative weight. How much of the total weight can always be captured by a sum-free set? We give a formula for every such group. It depends only on the order of the group and the ranks of its primary components. The same answer applies to sequences of nonzero elements with repetitions.

A set is **sum-free** if it has no $`x,y,x+y`$ in it, allowing $`x=y`$. In particular a sum-free set omits zero. For $`|G|=n>1`$ let

```math
\sigma(G)=\min_{\substack{w\ge0,\ w(0)=0\\ \sum_{x\in G}w(x)=1}}
\ \max_{\substack{A\subseteq G\\A\ \text{sum-free}}}
\sum_{x\in A}w(x).
```

For a prime $`p\mid n`$ define $`r_p`$ by $`|G[p]|=p^{r_p}`$, where $`G[p]`$ is the subgroup killed by $`p`$. Write $`P_i`$ for the prime divisors of $`n`$ congruent to $`i`$ modulo three.

## 1. The answer

**Theorem.** If $`P_1\ne\varnothing`$, then

```math
\boxed{\displaystyle
  \sigma(G)=\min_{p\in P_1}
  \frac{(p-1)p^{r_p-1}}{3(p^{r_p}-1)}.} \tag{1}
```

If $`P_1=\varnothing`$, put

```math
\kappa=\frac1n\prod_{p\in P_2}
  \frac{p+p^{r_p}}{p+1}.
```

Then

```math
\boxed{\displaystyle \sigma(G)=\frac1{3(1-\kappa)}.} \tag{2}
```

In both cases a set of the promised weight can be chosen as the inverse image of the half-open middle third $`[1/3,2/3)`$ under a character $`G\to\mathbb R/\mathbb Z`$. To prove optimality we allow **all** sum-free sets. The extremal weights below are rational, so multiplying by a common denominator gives a sequence attaining the same bound. The guarantee for sequences follows by using the multiplicity of each element as its weight.

For example $`\sigma(C_{25})=5/14`$ and $`\sigma(C_5^2)=5/12`$, where $`C_b=\mathbb Z/b\mathbb Z`$. We have $`\sigma(C_7)=1/3`$ and $`\sigma(C_7^2)=7/24`$. On cyclic groups the answer is always at least one third, with equality precisely when there is a prime divisor congruent to one modulo three.

### Background and proof guide

[Alon and Kleitman, *Sum-free subsets*, pp. 23–24](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Sum-free%20subsets.pdf#page=12) study sequences of nonzero group elements, including bounds obtained by choosing random multipliers on cyclic groups. They discuss optimizing the law of the multiplier by a linear program. We use an explicit distribution at each prime and a matching weighting of the elements. We use the known maximum for ordinary unweighted sum-free sets in elementary abelian groups of exponent $`1\bmod 3`$.

In particular every finite group in the theorem has $`\sigma(G)>2/7`$, with the constant approached by $`C_7^r`$ as $`r\to\infty`$. The lower-bound argument below gives an independent proof of the Alon–Kleitman guarantee, including for repetitions. For discussion of the sampling step in the earlier argument see [Cao and Liu](https://arxiv.org/abs/1606.07823). Here the only random choice needed for the guarantee is a character, with a law fixed before evaluating any of the elements.

The lower bounds in both cases and the upper bound in (1) are proved on this page. The upper bound in (2) requires an inequality for the densities on the subgroups $`dG`$ for squarefree $`d`$. This is proved in four parts.

1. [Interval structure](dense.md) describes each subgroup where the density exceeds one third, using Kneser's and Kemperman's theorems.
2. [Going up one subgroup](one-step.md) bounds the deficit in a parent group when the density in $`pG`$ is high.
3. [Several high-density subgroups](collision.md) controls the combined excess when more than one prime uses the same deficit.
4. [Combining the prime divisors](assignment.md) assigns all positive terms to negative terms, using the largest prime in the relevant interval order.

## 2. The random character

Put $`\mathbb T=\mathbb R/\mathbb Z`$, $`I=[1/3,2/3)\subset\mathbb T`$. This interval is sum-free, so every inverse image under a homomorphism is sum-free. Let $`\chi`$ be the nonprincipal Dirichlet character modulo three, with value zero on multiples of three. The number of points of $`I`$ among the $`m`$ points killed by $`m`$ is $`(m-\chi(m))/3`$. By Möbius inversion, among the points of exact order $`m`$ the fraction in $`I`$ is

```math
\frac{1-g(m)}{3},\qquad
g(m)=\frac{\sum_{d\mid m}\mu(m/d)\chi(d)}{\varphi(m)}.
```

Here $`\mu`$ is the Möbius function. The function $`g`$ is multiplicative, $`g(1)=1`$, and $`g(p^j)=0`$ for $`p\in P_1`$ and $`j\ge1`$.

Write $`G`$ as the product of its primary components $`G_p`$. Choose a character $`\theta=\sum_p\theta_p`$ with independent components as follows.

* At three choose a uniform character.
* For $`p\in P_2`$ take a uniform character $`\psi`$ and set $`\theta_p=\psi`$ with probability $`p/(p+1)`$ and $`\theta_p=p\psi`$ otherwise.
* For $`p\in P_1`$ take a uniform character conditional on being nontrivial on $`G[p]`$.

For any fixed $`x=(x_p)`$ the law of $`\theta(x)`$ is invariant under multiplication by units modulo $`n`$. These units act transitively on the points of any fixed order dividing $`n`$. The orders of the components are independent powers of different primes, so

```math
\Pr(\theta(x)\in I)=
  \frac{1-\prod_p\mathbb E\,g(\operatorname{ord}\theta_p(x_p))}{3}.
\tag{3}
```

If $`x_p=0`$ the local expectation is one. Otherwise let $`x_p`$ have order $`p^b`$. A uniform character takes it uniformly to the subgroup of order $`p^b`$ in $`\mathbb T`$, as is seen by writing $`G_p`$ as a product of cyclic groups. Thus the expectation for a uniform character is $`\chi(p^b)/p^b`$. At three this vanishes. For $`p\in P_2`$ the two choices applied to $`x_p`$ and $`px_p`$ give

```math
\frac p{p+1}\frac{(-1)^b}{p^b}
  +\frac1{p+1}\frac{(-1)^{b-1}}{p^{b-1}}=0.
```

For $`p\in P_1`$ the expectation is the probability that the selected character kills $`x_p`$. A uniform character is trivial on $`G[p]`$ with probability $`p^{-r_p}`$, and under this condition it is a uniform character of the quotient, where the image of $`x_p`$ has order $`p^{b-1}`$. Consequently this local factor is

```math
\frac{p^{-b}-p^{-r_p}p^{1-b}}{1-p^{-r_p}}
  =p^{1-b}\frac{p^{r_p-1}-1}{p^{r_p}-1}. \tag{4}
```

When $`P_1\ne\varnothing`$ the product in (3) for nonzero $`x`$ is at most the largest of (4) at $`b=1`$. Thus every nonzero element is captured with at least the probability in (1). Averaging proves the lower bound.

For sharpness use equal weights on $`G[p]\setminus\{0\}`$ for a minimizing prime. The largest sum-free subset of $`G[p]`$ has size $`(p-1)p^{r_p-1}/3`$ by the elementary abelian case of the ordinary sum-free theorem, due to Rhemtulla and Street. See [Green and Ruzsa, Theorem 1.5 and the discussion following it](https://arxiv.org/pdf/math/0307142#page=2). This proves (1).

## 3. When no prime divisor is one modulo three

For every nonzero $`x`$ the probability in (3) is exactly $`1/3`$. The probability of drawing the zero character is $`\kappa`$ since at each $`p\in P_2`$ the kernel of multiplication by $`p`$ on the character group has size $`p^{r_p}`$. Conditioning on a nonzero character proves the lower bound in (2).

Use the corresponding distribution $`\nu`$ on $`G`$ itself. At three choose a uniform point, and at each $`p\in P_2`$ take a uniform point or $`p`$ times a uniform point in the same proportions as before. Equivalently, select a subset $`R\subseteq P_2`$ by independent inclusion probabilities $`1/(p+1)`$ and sample uniformly in $`d_R G`$ for $`d_R=\prod_{p\in R}p`$. Indeed multiplication by $`p`$ is an automorphism on every other primary component. In particular $`\nu(0)=\kappa`$.

For every sum-free $`A`$,

```math
3\nu(A)-1=
  \left(\prod_{p\in P_2}\frac p{p+1}\right)
\sum_{R\subseteq P_2}\frac{1}{d_R}
  \left(3\frac{|A\cap d_R G|}{|d_R G|}-1\right)\le0
```

by [Proposition 5](assignment.md). As $`0\notin A`$, the weighting $`\nu`$ conditioned on nonzero gives $`A`$ mass at most $`1/(3(1-\kappa))`$. This proves (2).

## 4. Arbitrary abelian groups

For any nontrivial abelian group $`G`$, take the infimum over finite nonzero weightings supported away from zero. The result extends as follows. Write $`P_i`$ for the primes $`p\equiv i\bmod3`$ with $`G[p]\ne0`$, and interpret the reciprocal of an infinite cardinal as zero.

* If $`P_1\ne\varnothing`$, the answer is the infimum over $`p\in P_1`$ of $`(p-1)/(3p(1-1/|G[p]|))`$.
* Otherwise, if $`G`$ has an element of infinite order, the answer is $`1/3`$.
* Otherwise $`G`$ is torsion. Write $`G_p`$ for the subgroup of elements of $`p`$-power order. Use (2) with

```math
\kappa=\frac1{|G_3|}
\prod_{p\in P_2}\frac{p/|G_p|+1/|pG_p|}{p+1}.
```

Indeed, for a torsion group take the infimum over finite subgroups. In the first case one may take arbitrarily large finite subspaces of $`G[p]`$ if its rank is infinite. In the last case the displayed factors decrease to the stated values over finite subgroups. Any finitely many of them can be approximated simultaneously, and the product denotes the infimum over finite subproducts.

For a group with an element of infinite order, a finite support generates a group $`\mathbb Z^d\oplus F`$ with $`F`$ finite. Reduce the free coordinates modulo a power of three large enough to keep each supported point nonzero. Pulling back a sum-free set proves the lower bound since the reduction introduces no primes in $`P_1`$. For upper bounds use finite elementary abelian subgroups as above or a copy of $`\mathbb Z`$, where [Eberhard, Green and Manners, Theorem 1.1](https://arxiv.org/pdf/1301.4579#page=2) give finite sets of positive integers for which the largest sum-free fraction tends to one third.

## 5. Finite checks

Run `python3 -IB check.py` with Python 3.9 or later. The checker uses integer weights and rational arithmetic. It evaluates the distribution of characters on every element, then searches for a sum-free set beating the proposed upper bound on the extremal weights. It also checks attainment. The default run tests all 46 nontrivial abelian group types through order 30 and five additional groups, with 524,787 search nodes in total.
