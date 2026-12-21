# Keeping the power dilations and the same color

[Main results and proof index](README.md)

## 1. Input on a small ball

Work on the polynomial-height sequence of [the profile theorem](../schur/profile.md#1-profile-theorem), using its passage to a subsequence. Keep its notation $`P=P_N`$ for the shrinking basis of covolume $`1/N`$, $`\Phi=\Phi_N`$ for the integral linear form on indices, and $`S`$ for the structural sublist. The dimension $`d`$ is fixed. Color the speeds arbitrarily with $`q`$ colors, allowing the coloring to change with $`N`$. Write

```math
A_N(j)=\sum_{1\le|n|\le T}1_{\{n\Phi(j)\in S\}}.
```

There are constants $`T\ge1`$ integral and $`\alpha,\kappa>0`$ such that

```math
\liminf_N\frac1N\sum_{j\in\mathbb Z^d}
D_N(j)(A_N(j)-\kappa)\ge0 \tag{1}
```

for every test in §1 of that theorem, on every further subsequence. We can decrease $`\kappa`$ to assume $`\kappa\le1`$.

For any **finite** collection of positive integers $`l`$, we can replace $`A_N(j)`$ by $`A_N(lj)`$ in (1), with the same $`\kappa`$ and tests supported in a common smaller ball. Indeed in the original inequality use $`j'\in l\mathbb Z^d`$ and $`D_N(j'/l)`$, including the real cutoff. Fixed congruences pull back to fixed congruences on this sublattice. Polynomial coordinates of a nilmanifold mark are still polynomial after the substitution, and can be used on all integer indices with the congruence imposed separately. Take the smaller ball with radius less than $`\alpha/\max l`$.

## 2. A finite family of indicators

Use $`h,K,\eta`$ from [the simultaneous refinements](README.md#2-simultaneous-refinements), increasing $`K`$ to at least two. There are a nonempty finite set of types $`\mathcal T`$ and constants $`\alpha',\kappa'>0`$, with the following properties. Each type $`\tau`$ fixes a nonzero integer $`c_\tau`$ divisible by $`h`$, a positive integer $`e_\tau`$ and a color. Let $`f_{\tau,N}(j)`$ be the indicator that **all**

```math
b^{e_\tau}c_\tau\Phi(j),\qquad 1\le b\le K
```

are in $`S`$, have that color, and each wins at most an $`\eta`$ fraction of its centers among speeds of this color in $`S`$. Then for all tests as in (1) on the smaller ball of radius $`\alpha'`$ we have

```math
\liminf_N\frac1N\sum_j D_N(j)
  \left(\sum_{\tau\in\mathcal T} f_{\tau,N}(j)-\kappa'\right)\ge0.
\tag{2}
```

This holds on every further subsequence. In particular, the allowed coefficients of the nilmanifold tests may be chosen after the types and colorings.

For the proof let $`p_1,\ldots,p_g`$ be the primes through $`K`$. Write $`m(a)=\prod_{i=1}^g p_i^{a_i}`$ for vectors of nonnegative integers and $`b=m(\nu(b))`$ for $`1\le b\le K`$. Set $`\xi=\kappa/(8Tq)`$. Choose a fixed integer $`L`$ such that every subset of $`\{1,\ldots,L\}^g`$ of density at least $`\xi`$ contains

```math
a_0+e\nu(b),\qquad 1\le b\le K
```

for some $`a_0`$ and positive integer $`e`$. This is the [multidimensional Szemerédi theorem, Gowers, Theorem 10.3](https://arxiv.org/pdf/0710.3032#page=51). Since $`1,2`$ are among the bases, $`a_0`$ itself is in the box and $`e\le L`$.

Choose a finite set of primes $`\mathcal P`$ above $`K`$. Denote $`m_E=\prod_{p\in E}p`$ for $`E\subseteq\mathcal P`$. Take $`\mathcal P`$ large enough for the upper bound in [the antichain estimate](../antichain/README.md#1-a-weighted-antichain-estimate) to be at most $`\eta\xi`$. Use §1 on the finite list

```math
l=h\,m_E m(a)
```

for all $`E`$ and $`a\in\{1,\ldots,L\}^g`$. Choose $`\alpha'`$ accordingly.

At any $`j`$ consider the speeds

```math
n h\,m_E m(a)\,\Phi(j),
  \qquad 1\le |n|\le T. \tag{3}
```

Let $`Y(j)`$ be the number in $`S`$ summed over $`n`$ and **averaged** over $`E,a`$, counting indices of the family even when their values agree. Thus (1) holds with $`Y`$ in place of $`A_N`$. For fixed $`n,a`$ and a fixed color take the family of $`E`$ giving members of $`S`$ of this color. For a positive base in (3) the antichain estimate bounds by $`\xi`$ the proportion of all $`E`$ in this family winning more than an $`\eta`$ fraction within the color. Indeed even the test using only the smaller members from proper subsets gives this bound by Markov's inequality. For a nonpositive base the family is empty.

Discarding all these high winning fractions reduces $`Y`$ by at most $`2Tq\xi=\kappa/4`$. If $`Y(j)>\kappa/2`$, some choice of $`n,E`$ and color therefore succeeds on a proportion at least $`\xi`$ of the exponent box. Use the progression of exponents chosen above. It supplies a type with $`c_\tau=n h m_E m(a_0)`$ and $`e_\tau=e`$ and the given color. Allow all such possibilities in $`\mathcal T`$. Since $`Y\le2T`$,

```math
Y(j)\le \kappa/2+2T\sum_\tau f_{\tau,N}(j).
```

Multiplying by the nonnegative weight and summing proves (2) with $`\kappa'=\kappa/(4T)`$.
