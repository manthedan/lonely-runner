# Preserving winning length under competition

[Main results and proof index](README.md)

## 1. Statement

Let $`V`$ consist of at most $`N`$ distinct positive integers. For $`A\subseteq V`$ elect at each center $`z`$ modulo one the least $`v\in A`$ with $`vz`$ integral. Its length is $`\ell_z(A)=2/(Nv)`$, taken to be zero if there is no such speed. Put $`M(A)=\sum_z\ell_z(A)`$ and let $`M_V(A)`$ denote the total length won by members of $`A`$ in the election on $`V`$. For $`S\subseteq V`$ and real $`b\ge1`$ use the [shared credit rule](../weighted-returns/README.md#1-which-centers-count)

```math
C_b(V,S)=\sum_{z:\ b\ell_z(S)<\ell_z(V)}\ell_z(V).
```

Define

```math
\begin{aligned}
  S^{\downarrow b}&=\{v\in V:jv\in S\text{ for some integer }1\le j\le b\},\\
  \psi_b(x)&=\frac{x^2}2\,2^{-6b/x}\quad(x>0),\qquad \psi_b(0)=0.
\end{aligned}
```

**Theorem.** If $`A\subseteq V\setminus S^{\downarrow b}`$, then

```math
C_b(V,S)\ge\psi_b(M(A)). \tag{1}
```

In particular, setting $`b=1`$ and $`S=V\setminus A`$ gives

```math
\psi_1(M(A))\le M_V(A)\le M(A).
```

Thus $`M_V(A)=o(1)`$ is equivalent to $`M(A)=o(1)`$. For arbitrary fixed $`b`$ a charge of $`o(1)`$ implies $`M(V\setminus S^{\downarrow b})=o(1)`$. There is no bound on the speeds and no covering assumption.

## 2. Splitting the competitors

Use a product probability law on finitely many totally ordered sets. Nonnegative decreasing functions are positively correlated. For one variable this follows by taking an independent copy and multiplying the two differences. Conditional expectation in one coordinate preserves monotonicity in the others, giving the general case by induction.

Let $`f\in[0,1]`$ be decreasing, with $`t=\mathbb E f>0`$. Let $`D_1,\ldots,D_k`$ be increasing events with $`\Pr(D_i)\le1/2`$. Write $`J(x)=\{i:x\in D_i\}`$ and $`h(x)=|J(x)|`$. We claim

```math
\mathbb E[f\,1_{h=0}]
\ \ge\ t^2\,2^{-3m},\qquad m=\mathbb E[fh]/t. \tag{2}
```

For each subset $`I`$ of the indices write $`p(I)=\mathbb E[f\,1_{J\cap I=\varnothing}]`$. The positive correlation and $`f^2\le f`$ give

```math
\mathbb E[f\,1_{h=0}]\ge p(I)p(I^c).
```

Choose $`I`$ by independent fair bits. Using independent points $`x,y`$, the mean of the right side is

```math
\mathbb E_{x,y}\left[f(x)2^{-h(x)}f(y)2^{-h(y)}
  1_{\{J(x)\cap J(y)=\varnothing\}}\right].
```

Indeed the two requirements on $`I`$ are inconsistent if the two index sets meet. Otherwise they fix exactly $`h(x)+h(y)`$ bits.

For fixed $`x`$, the $`y`$ factor $`f(y)2^{-h(y)}`$ and all the indicators $`1_{D_i^c}(y)`$ for $`i\in J(x)`$ are decreasing. Applying positive correlation repeatedly bounds this last display below by

```math
\mathbb E[f\,4^{-h}]\ \mathbb E[f\,2^{-h}].
```

Jensen's inequality in the probability law with density $`f/t`$ proves (2).

## 3. From one center to the list

For $`v\in A`$ take uniform $`n\bmod v`$. The prime valuations of $`n`$ capped at the corresponding exponents in $`v`$ are independent. Let $`f_v`$ indicate that $`v`$ wins $`n/v`$ in $`A`$. It is decreasing in these valuations. A smaller competitor $`w`$ has the same center precisely when $`v/\gcd(v,w)`$ divides $`n`$.

Now count **all** $`w\in S`$ with $`w\le bv`$ and $`wn/v`$ integral. These are the events for (2), with their count denoted by $`h_v`$. Each event is increasing. Its modulus $`v/\gcd(v,w)`$ is at least two by $`v\notin S^{\downarrow b}`$. Write $`t_v=\mathbb E f_v`$ and $`m_v=\mathbb E[f_v h_v]/t_v`$, omitting rows of zero $`t_v`$. Then

```math
\frac2N\sum_{v\in A} t_v=M(A),\qquad
  \frac2N\sum_{v\in A} t_v m_v\le \frac{2b|S|}N\le 2b. \tag{3}
```

Indeed each competitor counted at a winning center of $`A`$ contributes weight $`2/(Nv)\le b\,2/(Nw)`$. A fixed competitor and one of its centers can be used only once.

When $`f_v=1`$ and $`h_v=0`$ the actual winner in $`V`$ is at most $`v`$ and no member of $`S`$ there is at most $`bv`$. Thus this center contributes at least $`2/(Nv)`$ to the charge. Using (2) at each speed, followed by Cauchy–Schwarz with $`|A|\le N`$, gives

```math
C_b(V,S)\ge\frac2N\sum_{v\in A}t_v^2\,2^{-3m_v}
\ \ge\ \frac12\left(\frac2N\sum_{v\in A}t_v\,2^{-3m_v/2}\right)^2.
```

Apply Jensen's inequality with weights proportional to $`t_v`$ and use (3) to obtain (1). The case $`M(A)=0`$ is immediate.
