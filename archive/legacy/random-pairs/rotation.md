# Weights on short rotation intervals

[Main results and proof index](README.md)

Assume $`\sum p_n/n<\infty`$ and the [hypotheses of the theorem](README.md#1-results). Write $`M=M_X=\sum_{n\le X}p_n`$, $`R=\lfloor\sqrt M\rfloor`$. For almost every $`t`$, for every fixed $`C>0`$, and uniformly in intervals $`I`$ on the circle of length $`|I|\le C/M`$, we claim

```math
\begin{aligned}
  \sum_{R<n\le X} p_n\mathbf1_I(nt)&=M|I|+o(1),\\
  \sum_{1\le n\le X} p_n\mathbf1_I(nt)&\le 1+M|I|+o(1).
\end{aligned} \tag{1}
```

All estimates allow arbitrary endpoint conventions.

## 1. Counting up to a cutoff

Set

```math
b(V)=p_{\lfloor V^{1/4}\rfloor}+\log^{-2}(2V),
  \qquad D(V)=1/b(V).
```

Then $`b`$ is nonincreasing and $`\sum_{q\ge1} b(q)/q<\infty`$. Grouping $`n^4\le q<(n+1)^4`$ bounds the first part by a constant times $`\sum p_n/n`$. By Borel–Cantelli almost every irrational $`t`$ satisfies

```math
q\|qt\|/b(q)\longrightarrow\infty,
```

where $`\|\cdot\|`$ means distance to the nearest integer. Indeed the events where the ratio is bounded by any fixed integer have summable measures. Fix such $`t`$.

Given $`0<\epsilon<1`$ and large integer $`V`$, take a reduced approximation $`a/q`$ with $`q\le L=\lfloor\epsilon V\rfloor`$ and $`|qt-a|\le1/L`$ by pigeonholing $`0,t,\ldots,Lt`$ and reducing the fraction. Then $`q\to\infty`$ and

```math
\frac{V b(V)}q\le
  \frac{V}L\frac{b(q)}{q\|qt\|}=o_\epsilon(1).
```

In each block of $`q`$ consecutive indices the points lie within $`1/L\le1/q`$ of a translated $`q`$-grid in some order, by comparing increments with $`a/q`$. Thus the count in $`I`$ differs from $`q|I|`$ by $`O(1)`$. In any $`U\le V`$ consecutive indices the error from $`U|I|`$ is therefore at most

```math
O(V/q+1+q|I|)
  \le e_\epsilon(V)D(V)+C_0\epsilon V |I|, \tag{2}
```

using a full block to bound the remainder. Here $`C_0`$ is absolute and $`e_\epsilon(V)\to0`$ for fixed $`\epsilon,t`$. We can make the estimate hold for all positive $`V`$ by increasing finitely many values of $`e_\epsilon`$.

## 2. Summing over cutoffs

Put $`c_V=p_V-p_{V+1}`$ for $`V<X`$ and $`c_X=p_X`$. Then $`c_V\ge0`$, $`\sum_{V\ge n}c_V=p_n`$ for $`1\le n\le X`$, and $`\sum Vc_V=M`$. For $`R<V\le M^2`$,

```math
D(V)\le 1/p_R,\qquad
\sum_{R<V\le M^2} c_V D(V)\le1.
```

For $`M^2<V\le X`$ we have

```math
\sum_{V>M^2} c_V D(V)
  \le M\sup_{V>M^2}\frac{\log^2(2V)}V=o(1).
```

Use (2) on $`R<n\le V`$ weighted by $`c_V`$ for $`V>R`$. Thus the error from $`|I|\sum_{R<n\le X} p_n`$ is at most $`o_\epsilon(1)+C_0 C\epsilon`$. The contribution of $`n\le R`$ to the expected main term is at most $`R|I|=o(1)`$. Letting $`\epsilon`$ decrease proves the first part of (1).

For the second estimate the same Borel–Cantelli bound gives $`\|dt\|\ge c_t/(d\log^2(2d))`$ for all $`d\ge1`$, decreasing $`c_t>0`$ to cover finitely many exceptions. The points $`nt`$ for $`n\le R`$ therefore have mutual distances at least $`c_t/(R\log^2(2R))`$. This exceeds $`C/M`$ for large $`M`$, so the early points add at most one to the weighted count.
