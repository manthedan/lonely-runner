# Sampling tight rational grids in thin irrational strips

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Setup

Let $`A_N`$ be a set of at most $`N`$ distinct positive rational numbers. Write $`k/d`$ in lowest terms, $`d>0`$. For $`C\ge1`$ put

```math
A_N(C)=\{k/d\in A_N:d\le C,\ C^{-1}\le k/(dN)\le C\}.
```

Assume

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus A_N(C)|}N=0,\qquad
\Pr_\Theta(\exists y\in A_N:\|y\Theta\|\le1/N)\longrightarrow1, \tag{1}
```

where time is uniform modulo a common multiple of all denominators. Here $`\|\cdot\|`$ denotes distance to the integers. The lower cutoff is redundant, by first fixing a denominator bound and counting numerators near zero.

Thus we allow the tight rational classes in [the grid alternative](../grid-remainder/README.md#1-the-grid-alternative). If the original speeds in such an almost-covering class are $`g_N A_N`$ with $`g_N`$ integral, take $`\Theta=g_N\theta`$ for uniform $`\theta`$ modulo one.

Fix a badly approximable $`\lambda>0`$, meaning that

```math
\|n\lambda\|\ge c/|n|\quad(0\ne n\in\mathbb Z)
```

for a constant $`c>0`$. Fix compact intervals $`I\subset(0,\infty)`$ and $`B\subset\mathbb R`$ of positive length. Let $`W_N\to\infty`$ be positive integers with $`W_N=o(N)`$, with no restriction on how slowly they grow.

## 2. Local sampling

Choose uniformly a pair $`j,v`$ from

```math
j/N\in I,\qquad v=\lfloor\lambda j\rfloor+w,\quad
0\le w<W_N,\qquad \gcd(j,v)=1. \tag{2}
```

Let $`D_N`$ be a common multiple of the denominators. Choose $`a`$ uniformly modulo $`jD_N`$ subject to $`va\equiv1\bmod j`$. Independently take $`t`$ uniform in $`B`$. Set

```math
\Theta=\frac aj+\frac{t}{j^2}. \tag{3}
```

**Theorem.** Under (1) these sample times satisfy

```math
\lim_{C\to\infty}\limsup_N
\Pr\left(\|y\Theta\|>1/N\ \text{for all }y\in A_N(C)\right)=0. \tag{4}
```

**Single partner.** If $`\lambda`$ is transcendental, both conclusions hold also with $`W_N=1`$. This [deterministic version](beatty.md) takes just $`v=\lfloor\lambda j\rfloor`$ at each $`j`$.

This tests a small set of times. The support of (3) has relative length $`O_{I,B}(W_N/N)`$ in a period by summing the lengths of all intervals. When $`A_N`$ consists of integers one may take $`D_N=1`$. Then each pair tests just the time interval at the corresponding modular inverse. For rational labels the uniform choice among lifts matters.

If in addition

```math
\sup_N N^{-2}\sum_{y\in A_N}y<\infty, \tag{5}
```

one can replace the event in (4) by **existence** of any $`t\in B`$ giving such a miss. In particular this stronger assertion needs no denominator restriction beyond tightness when all labels are $`O(N)`$.

## 3. The geometric test

Put $`b=(va-1)/j`$, $`s=j/N`$ and $`\lambda_N=v/j`$. For each $`c=(m,n)\in\mathbb Z^2`$ write

```math
k=mj+nv,\qquad L=ma+nb,\qquad l=m+\lambda_N n.
```

Then $`k/N=ls`$ and $`N(k\Theta-L)=(lt+n)/s`$. Consequently success in (4) means that some column and some $`d\le C`$ satisfy

```math
k/d\in A_N,\quad \gcd(k,d)=1,\quad d\mid L,\qquad
C^{-1}\le ls/d\le C,\quad |lt+n|\le sd. \tag{6}
```

Indeed the pairs $`(k,L)`$ run through all integer pairs by $`va-jb=1`$. A hit at $`k/d`$ is equivalent to $`|k\Theta-L|\le d/N`$ with $`L`$ divisible by $`d`$. The last two bounds in (6) allow only boundedly many columns for fixed $`C`$.

We prove (6) in any joint limit with $`\lambda_N`$ replaced by $`\lambda`$ and no fixed cutoffs. As in [shifted patterns on one grid](../shifted-diagonal/README.md), each rational line keeps its own horizontal law, and a conditional zero on an individual line transfers to the true pattern. For rational labels the singular frame at horizontal slope zero can have whole columns on the horizontal boundary. The irrational slope avoids these columns, and its Diophantine lower bound gives the necessary summable estimate even for positions arbitrarily close to zero.

1. [Transport](transport.md) treats the actual samples (2) and the inverse residue lifts.
2. [Tail estimates](tail.md) control unbounded denominators and physical positions on both sides of the comparison.
3. [Comparison](comparison.md) proves the theorem, including (5).
4. [Single partners](beatty.md) and [uniform bounds](uniform.md) prove the deterministic version using linear phases.

## 4. Checks

Run `python3 -IB check_strip.py` with Python 3.10 or later. The [finite checks](check_strip.py) cover 1,750 prime-power cells, 140,800 strip and selector tests, 4,548 inverse-lift sets and 55,713 real-time identities. The strip arithmetic uses $`\sqrt2`$ to test the finite identities exactly. The independence step in the deterministic theorem is proved separately by transcendence.
