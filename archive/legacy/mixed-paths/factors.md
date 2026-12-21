# A bound for every set of omitted blocks

[Main results and proof index](README.md)

We derive consequences of [the even paths](even.md). Suppose a large anchored family has

```math
[p_c]<\eta<\nu/2,
```

where $`p_c`$ denotes the largest prime factor of $`|c|`$. For $`\nu>1/2`$ the [two-cap theorem](../one-anchor/README.md#2-statements) already excludes this, so below take $`0<\nu\le1/2`$.

## 1. Which prime factors require each block?

By [the smooth-part corollary](../tagged-paths/factors.md#2-two-large-prime-estimates), the part of $`|b|`$ at primes up to $`N^{\nu-\eta}`$ has exponent zero. Indeed we can take $`\beta=\nu-\eta`$ there and $`[p_c]<\gamma<\eta`$, and the corresponding rough part of $`c`$ is one. Hence $`\alpha\ge\nu`$ and, up to a subpower factor, $`|b|`$ is a product of a fixed number $`m`$ of primes $`b_i`$, after further restriction. Write $`\beta_i=[b_i]\ge\nu-\eta`$. They are distinct since the opposite bound makes the largest square divisor of $`|b|`$ subpower on a further large restriction. The same square deletion applies to $`c`$, by summing the opposite bound for each $`n^2\mid c`$ with $`n>N^\epsilon`$ and decreasing $`\epsilon`$ slowly.

Partition $`|c|`$ into pairwise coprime blocks $`c_j`$ with

```math
0<\theta_j=[c_j]\le\eta,\qquad j\in I.
```

For example pack its maximal prime powers greedily, stopping each block before it would exceed $`N^\eta`$. Every such completed block has exponent bounded below by a positive constant, since the largest prime power has limiting exponent below $`\eta`$. Absorb any last block of exponent zero into a previous one. Use finitely many further restrictions to take common limiting exponents.

Use the maxima of [Lemma 1](even.md#1-two-families-of-specified-factors) for all $`A\subseteq I`$. We can take common patterns of divisibility of each $`G_A`$ by the $`b_i`$. Define $`J(A)`$ to be the set of indices $`i`$ for which $`b_i\nmid G_A`$. Then

```math
e_A=\sum_{i\in J(A)}\beta_i,\qquad
J(A\cup B)=J(A)\cup J(B).
\tag{4}
```

Indeed $`b_i\mid G_A`$ is equivalent to $`b_i`$ being specified by $`x,y,d_A`$ on the current or any further large restriction. One direction uses the subpower divisor bound. In the other, multiplying $`G_A`$ by a missing prime of positive exponent would increase its specified exponent, contrary to maximality. Divisor lists show $`J`$ is nondecreasing. If a prime is specified for both $`A`$ and $`B`$, it is specified at their union by [the intersection rule](../tagged-paths/factors.md#1-combining-many-small-factors), since $`(d_A,d_B)=d_{A\cup B}`$. This proves (4).

For every singleton $`j`$ write $`e_j=e_{\{j\}}`$ and similarly for other subscripts. We have

```math
e_j\ge\nu \tag{5}
```

by [the short omitted part bound](../prime-threshold/prediction.md#1-a-short-part-cannot-be-omitted), since $`0<\theta_j<\min(\nu,1/2)`$.

## 2. Comparing a small omission with a larger one

Take any nonempty $`B\subseteq I`$, and any $`j\in B`$. Choose $`A`$ with $`j\in A\subseteq B`$ and $`J(A)=J(B)`$ by starting at $`j`$ and adding one block per missing index of $`J(B)`$ as needed. Thus

```math
\rho_A\le\theta_j+\frac{\eta}{\nu-\eta}(e_B-e_j). \tag{6}
```

Here and below $`\rho_A=\sum_{i\in A}\theta_i`$. Denote $`h_A=e_A+\rho_A`$. Then at least one of the following holds.

```math
\begin{aligned}
  e_B+\rho_A&\ge1+\nu,\\
  \rho_B-\rho_A&\le S_j-\nu
    \le e_j+\theta_j-\nu.
\end{aligned}\tag{7}
```

Indeed $`h_A=e_B+\rho_A`$ lies outside $`(1,1+\nu)`$ by (1). If $`h_A\le1`$, choose the largest integer $`k\ge0`$ with $`kS_j+h_A\le1`$, possible since $`S_j\ge\nu`$. Then

```math
(k+1)S_j+h_A\ge1+\nu
```

by the chain consisting of repeated singleton omissions and a final $`A`$. Keep only $`k`$ copies of the singleton, and now enlarge the final omission from $`A`$ to $`B`$ one block at a time. Its $`e`$ stays constant by (4), and its $`\rho`$ increases in steps at most $`\eta<\nu`$. By (1) the resulting values stay at most one. Subtracting from the last display gives (7).

In particular, whenever $`\rho_B\ge e_B`$ the second case in (7) is impossible. Indeed (6) would give

```math
0\le\rho_B-e_B
  \le 2\eta-\nu-
  \left(1-\frac{\eta}{\nu-\eta}\right)(e_B-e_j)<0.
```

Thus every such $`B`$ requires

```math
e_B+\theta_j+\frac{\eta}{\nu-\eta}(e_B-e_j)\ge1+\nu
  \qquad(j\in B). \tag{8}
```

## 3. The largest prime factor

Apply (8) with $`B=I`$, which satisfies $`\rho_I=\alpha\ge e_I`$. For each singleton $`j`$ we obtain

```math
1+\nu\le \alpha+\eta+\frac{\eta}{\nu-\eta}(\alpha-\nu),
  \qquad
1+\nu\le \alpha+m\eta. \tag{9}
```

The first uses (5). For the second, in the construction of $`A`$ the initial block already contributes at least one index by (5), so $`|A|\le m`$. Use the first case of (7).

The first inequality in (9) reads

```math
\eta(1+\nu-\eta)\ge\nu(1+\nu-\alpha).
```

Letting $`\eta`$ decrease to $`[p_c]`$ proves [the main result](README.md#1-the-prime-bound). The second inequality proves the improvement when $`|b|`$ has at most a fixed number of prime factors apart from a subpower multiplier.
