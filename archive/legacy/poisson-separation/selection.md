# Removing speeds while keeping the original election

[Main results and proof index](README.md)

In [the finite extension](layers.md#3-a-finite-extension) let $`L`$ denote the entire complement of $`H`$. At each rational center choose the least present speed **in the whole list**. Denote by $`p_N^{\mathrm{old}}(L)`$ the miss probability using just the winning intervals at speeds of $`L`$. There is no new election on the retained labels in this definition.

## 1. No loss on the lower side

Under the hypotheses there,

```math
\begin{aligned}
  p_N^{\mathrm{old}}(L)&=p_N(L)+o(1),\\
  p_N(L\cup H)&=p_N^{\mathrm{old}}(L)\exp(-m_N(H))+o(1).
\end{aligned} \tag{19}
```

In fact even the **sum of lengths** of the intervals newly won inside $`L`$ after removing $`H`$ tends to zero. The mean $`m_N(H)`$ is still computed with the election internal to $`H`$.

Indeed first restrict the speeds in $`H`$ to $`[B/C,CB]`$ for a large fixed $`C`$. Intervals won originally by any omitted label have total length at most $`2/N`$ times the number omitted. This bounds the gain at centers formerly won by those labels since the replacement interval is shorter. Also omit all potential new winners in $`L\setminus S`$ outside this same range, paying again $`2/N`$ per label. No label in $`S`$ can newly win from a remaining label of $`H`$ for large $`N`$ since it is already slower.

For fixed $`C`$ at continuity cuts count original winning centers of $`H`$ in the range that are shared by a label of $`L\setminus S`$ in that range. The total length of their intervals is bounded by the expected number of common cluster times in the window

```math
|s|\le C,\qquad a\in\widehat{\mathbb Z}
```

on those two restricted lists. Indeed count the center when the original interval contains the random time, so $`|s|\le1/x\le C`$. The expected number tends to zero. By the joint convergence of the equal-time groupings in [the arithmetic argument](arithmetic.md#1-joint-limits) and its second moment bound it tends along each extracted subsequence to the corresponding limiting expectation. By [Theorem 3](layers.md#1-the-process-statement) the two limiting processes are independent, and neither charges a given time with positive probability. Thus there are no common times almost surely. Now let $`C`$ increase. This proves the length assertion and (19).

## 2. Extracting one divisor

Suppose the finite extension holds with the pair $`A,H`$ replaced by a single part $`R`$. That is, use $`R`$ in all the tightness and separation assumptions on $`A\cup H`$. Instead of their denominator hypotheses require only that for some integer $`1\le G\le N^{C_0}`$ with fixed $`C_0`$,

```math
\max_{v\in R}G/\gcd(G,v)\le N^{o(1)}.
```

After passage to a subsequence there is a common divisor $`G'\mid G`$ with $`G/G'=N^{o(1)}`$ such that (19) holds for

```math
A=\{v\in R:G'\mid v\},\quad H=R\setminus A,\quad
L=S\cup A\cup\bigcup_i L_i.
```

To see this let $`\gamma`$ be the supremum of the upper limits of the fractions

```math
N^{-1}\#\{v\in R:G/\gcd(G,v)\mid D_N\}
```

over $`D_N=N^{o(1)}`$. Choose a subsequence and $`D_N`$ there attaining $`\gamma`$ in the limit, by choosing the exponents successively below $`1/j`$ with fractions at least $`\gamma-1/j`$. Put $`G'=G/\gcd(G,D_N)`$. The selected part is exactly $`A`$. If (2) failed on $`H`$, multiply $`D_N`$ by the other subpower bound witnessing that failure, over a further subsequence. Extending by ones elsewhere gives a fraction with upper limit strictly above $`\gamma`$, impossible. This proves the claim.

In particular, if the full list almost covers, the surviving winning labels still almost cover. If additionally $`v/G\le N^{1+o(1)}`$ on $`R`$, the new common-divisor part lies on the grid $`G'[1,N^{1+o(1)}]`$. Thus in the absence of a positive fraction on any such grid the entire part $`R`$ can be discarded. This last conclusion holds before passing to a subsequence, by applying the argument to any putative subsequence of failure. A lower list selected by the separation assumptions may have arbitrary height.
