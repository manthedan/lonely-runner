# Removing concentration on numerator divisors

[Main results and proof index](README.md)

Use the linear setting and test $`\mathcal C`$ of [the reduction](README.md#2-a-bound-for-one-linear-factor). Write $`a_v`$ for the numerator of $`v/\gamma`$ in lowest terms, so $`a_v=C_v`$ in [the common numerator estimate](common.md). Assume $`a_v\le N^{D_0}`$ with $`D_0`$ fixed.

## 1. A varying prime power

For any $`p^a\to\infty`$ and any $`U\subseteq\{v:p^a\mid a_v\}`$ we have

```math
\mathcal C(U,T)=o(1) \tag{1}
```

uniformly for arbitrary sublists $`T`$.

First prove this with $`T=U`$ and any fixed compact lattice test minus its mean. Apply [the prime argument](../cusp-pairs/lift.md) at a narrowing prime $`q`$, separate from the chosen divisor $`p^a`$. On each fixed witness window use [the clipped estimate (4)](common.md#2-clipping-after-a-fresh-election) directly on this single power, with the whole group of multiples as an upper bound. For fixed $`q`$ and count cap $`K`$, its second term tends to zero with $`N`$, since $`\|B\|\to0`$ and $`p^a\to\infty`$. Its first term is $`O_{R,d}(q^{-3})`$ independently of $`K`$. Remove the cap by [uniform integrability](../cluster-pairs/README.md#1-the-theorems) at fixed $`q`$. This handles the bounded witness just as in [the rectangle estimate](README.md#2-a-bound-for-one-linear-factor), so the self term tends to zero.

Consequently the conditional factorial second moment for the common interval on $`U`$ is constant given the limiting linear lattice. Its conditional variance is constant as well by the conditional first moment. Apply [positivity for a finite family of counts](../cusp-extra/scales.md#1-positivity-for-a-finite-family-of-counts) to the two counts on $`U,T`$ in any joint limit. The diagonal primitive density of $`U`$ vanishes by [the primitive incidence calculation](../cusp-extra/scales.md#3-selecting-a-band), so the dual density does too. Positivity and inversion give vanishing of the mixed density. Thus the conditional covariance is constant. Any shared labels in the product contribute only a first moment since two different labels cannot both win a common center. The first moments of the lists and their intersection are all constant conditionally. This proves (1). If uniformity failed one could use a contradicting choice of the power and lists along a subsequence and take the same joint limits.

## 2. A prescribed integer

For any fixed $`D,\epsilon>0`$ conclusion (1) holds uniformly for every

```math
1\le m\le N^D,\qquad
U\subseteq\{v:\gcd(m,a_v)\ge N^\epsilon\}. \tag{2}
```

Here $`m`$ is integral. Indeed let $`L=(\log N)^{1/2}`$ and put

```math
h_v=\sum_{\substack{p^a\mid(m,a_v)\\p^a>L}}
  \frac{\log p}{\log N}.
```

The omitted powers have total weight at most $`L\log L/\log N=o(1)`$, so $`h_v\ge\epsilon/2`$ on $`U`$. Then

```math
1_U(v)=
  \sum_{\substack{p^a\mid m\\p^a>L}}
  \frac{\log p}{\log N}\int_0^{2/\epsilon}
1_{\{v\in U,\ p^a\mid a_v,\ t h_v\le1\}}\,dt.
```

The weights outside the integrals sum to at most $`D`$. Applying (1) to every integrand proves the assertion by linearity.

Given any sequence of sublists $`V'`$ with $`|\mathcal C(V',V')|`$ bounded below, retain a sequence $`V''\subseteq V'`$ with

```math
\mathcal C(V'',V'')=\mathcal C(V',V')+o(1)
```

such that for every fixed $`D,\epsilon>0`$

```math
\sup_{1\le m\le N^D}
|\{v\in V'':\gcd(m,a_v)\ge N^\epsilon\}|=o(N). \tag{3}
```

In fact for fixed positive integer $`k`$, remove groups (2) of size at least $`N/k`$ with $`D=k`$, $`\epsilon=1/k`$ until none remain. There are at most $`k`$ removals and each changes the self term by $`o(1)`$ uniformly by (1) and §2, taking the other list in turn to be the current list and the remainder. Let $`k`$ increase sufficiently slowly. This proves (3).
