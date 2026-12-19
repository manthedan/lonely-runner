# Keeping the original intervals under simultaneous cuts

[Main results and proof index](README.md)

## 1. Prime sets with vanishing reciprocal sum

Suppose $`\sum_{p\in P_N}1/p=o(1)`$ and $`M\{v:p^{m_p}\nmid v\}\le1+o(1)`$ uniformly. We prove

```math
d\{v\in V:G_P\mid v\}=o(1),\qquad G_P=\prod_{p\in P_N}p^{m_p}. \tag{6}
```

Use the [divisor separation test](comparison.md#2-two-useful-geometries). For any subset $`A\subseteq P_N`$ put $`Q=\prod_{p\in A}p^{m_p}`$ and split a current sublist into its multiples $`S`$ of $`Q`$ and its remaining labels $`R`$. Every denominator in (5) has a prime factor in $`A`$, giving a bound $`\sum_{p\in A}1/p=o(1)`$. On the multiples, ignore the numerator valuations at primes in $`A`$ by setting them to zero in the mask. This changes the covered set by measure at most $`2\sum_{p\in A}1/p=o(1)`$ and gives invariance under translation by $`1/Q`$. Thus if the current list almost covers and $`M(R)\le1+o(1)`$, the original intervals on $`S`$ still almost cover.

Only a bounded number of applications are needed. As long as one condition has more than $`1/2`$ mass of failures on the current list, impose that condition alone. Every application costs more than $`1/2`$ and the initial mass is at most two. Next, if the total mass of labels failing at least one remaining condition exceeds $`1/2`$, take a shortest prefix of conditions whose combined failures have mass greater than $`1/2`$. Its failure mass is at most one. Impose the entire prefix and repeat. All these applications together still cost more than $`1/2`$ each. Finally impose all remaining conditions at once. One can pad the bounded sequence of operations with empty conditions. This proves (6).

## 2. A minimal retained sublist

We say that a sublist $`U`$ is minimal for retained almost coverage if $`d(U)\to0`$ and on every subsequence

```math
W\subseteq U,\quad d(W)\to0
  \quad\Longrightarrow\quad |U\setminus W|=o(N). \tag{7}
```

Here $`d`$ still uses the original masks.

Every subsequence of an almost cover has a further subsequence with such a sublist. Indeed let

```math
\rho=\lim_{\delta\downarrow0}\liminf_N
\min\{|W|/N: W\subseteq V,\ d(W)\le\delta\}.
```

For each fixed $`\delta>0`$ the minimum exists for all large $`N`$. Choose $`U`$ attaining density $`\rho`$ in the limit and $`d(U)\to0`$ by a diagonal choice of $`\delta\downarrow0`$. The definition of $`\rho`$ gives (7) on every further subsequence.

## 3. The simultaneous theorem

It suffices to prove the assertion of [Theorem 2](README.md) after passing from an arbitrary subsequence to one with $`U`$ as in §2. Each input failure mass on $`U`$ is bounded by the corresponding one on $`V`$.

First,

```math
\lim_{C\to\infty}\limsup_N \frac1N
\#\{v\in U:v>CB\}=0. \tag{8}
```

Indeed otherwise take a positive fraction with $`v/B>C_N\to\infty`$ on a further subsequence. Choose $`j\to\infty`$ with $`j^j\le C_N`$ and discard a least populated strip $`j^k<v/B\le j^{k+1}`$, $`0\le k<j`$. It costs $`o(N)`$ labels. The upper part has mass at most $`1+o(1)`$ and is separated by a factor at least $`j`$ from the lower part. The [real comparison](comparison.md#2-two-useful-geometries) removes that upper part while preserving retained almost coverage, contradicting (7).

For each fixed prime $`p`$ the same conclusion holds with $`p^{m_p-\nu_p(v)}`$ in place of $`v/B`$, setting $`m_p=0`$ when $`p\notin P_N`$. Use the same strips and the [one-prime gap](bands.md#1-one-prime-gap). In particular the product of $`\max(1,p^{m_p-\nu_p(v)})`$ over any fixed finite set of primes also has a vanishing tail of normalized counts on $`U`$.

By (2), only a vanishing fraction of labels in $`U`$ fail any condition at sufficiently large primes, in the following order of limits,

```math
\lim_{K\to\infty}\limsup_N \frac1N
\#\{v\in U:\exists p\in P_N,\ p>K,\ \nu_p(v)<m_p\}=0.
```

Otherwise take a further subsequence with $`K_N\to\infty`$ and a positive fraction failing. The reciprocal sum for $`p\in P_N`$, $`p>K_N`$ tends to zero by (2), so (6) applied to $`U`$ contradicts (7).

Consequently $`G_P/\gcd(G_P,v)`$ has a vanishing tail on $`U`$, by first taking $`K`$ large and then using the finite product statement. Together with (8), this proves (3) since the deletion of $`o(N)`$ labels costs $`o(1)`$ in missed measure. If the full reciprocal sum tends to zero, use (6) and (7) directly on $`U`$ to obtain exact divisibility except on $`o(N)`$ labels. This completes the proof.
