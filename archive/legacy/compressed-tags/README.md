# Compression of an angular sum at a prime

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We bound an angular sum at times for which multiplication by a prime gives a point in a prescribed small set. Compressing at that prime reduces the number of rows by its squared scale. For a small enough set of rows we count all lifts through a common denominator, preserving the exclusion of rational approximation.

## 1. Angular estimates

Take $`N\to\infty`$, polynomial scales and uniform subpower factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Fix $`\epsilon>0`$ and use

```math
N^\epsilon\le D\le P,\qquad P^2\le N^{1-\epsilon},\qquad
h\ge1,\qquad Y=Nh,\quad X=P Y,\quad K=h P^2.
```

Take at most $`N`$ distinct positive integers $`v\le Y`$ with coefficients $`|c_v|\le1`$. Put

```math
F(s)=N^{-1}\sum_v c_v e^{2\pi i v s}.
```

Take any set of primes $`\mathcal P\subset[D,2D]`$. For measurable $`E`$ in the unit circle suppose that for some fixed $`c>0`$ and every finite family of pairs $`(q,U)`$, $`q\ge1`$ integral, $`U\ge1`$ real,

```math
|E\cap\mathcal C_X|\lesssim N^{-c}\frac{K+\sum qU}{X},\qquad
\mathcal C_X=\bigcup_{(q,U)}\bigcup_{a\in\mathbb Z}\{t:\|t-a/q\|\le U/X\}.
\tag{1}
```

Here $`\|\cdot\|`$ is distance to the nearest integer. Let $`\mathcal Z`$ be any union of $`\lesssim K/D^2`$ arcs of length $`\lesssim D/X`$. In the sums below $`m`$ ranges over integers with $`|m|\asymp_*P`$ in a common range, and an empty maximum is zero.

**Theorem 1.** Suppose at least one of the following conditions holds, taking $`\alpha>10/27`$ sufficiently close to $`10/27`$ as in [Paired Lattices](../paired-lattices/README.md#1-result):

```math
\begin{array}{ll}
  {\mathrm{(a)}} & P^3\le ND N^{-\epsilon},\\
  {\mathrm{(b)}} & h\lesssim D^2,\qquad P\le(ND)^{3/8-\epsilon},\\
  {\mathrm{(c)}} & \max(h/D^2,P)\lesssim (ND)^\alpha.
\end{array} \tag{2}
```

Then for some fixed $`\xi>0`$ and all sufficiently large $`N`$,

```math
\int_E \max_{\substack{p\in\mathcal P\\pt\in\mathcal Z}}
\sum_{m:\ p\nmid m}|F(mt)|\,dt\le N^{-\xi}P/N. \tag{3}
```

There is no coprimality restriction on the labels $`v`$.

**Theorem 2.** Suppose $`P\le N^{3/8-\epsilon}`$. Require $`p\nmid v`$ for all $`p\in\mathcal P`$ and all labels. For any measurable coefficients of modulus at most one we have, for some fixed $`\xi>0`$ and all sufficiently large $`N`$,

```math
\int_E \max_{\substack{p\in\mathcal P\\pt\in\mathcal Z}}
  \left|\sum_{m:\ p\nmid m} b_{p,m}(pt)F(mt)\right|\,dt
  \le N^{-\xi}P/N. \tag{4}
```

Thus [Transverse Tags](../transverse-tags/README.md#1-main-result) holds for every prime scale from $`N^\epsilon`$ up to $`P`$ in this range. Its versions with [prime-dependent exclusions and a clipped sum](../transverse-tags/tagged.md#2-prime-dependent-label-exclusions) and with [all lifts of assigned tags](../transverse-tags/tagged.md#1-all-lifts-of-assigned-tags) hold too.

## 2. Proof

1. [The graph at the square scale](short.md) rules out a saturated multiplier graph on $`P^2`$ rows when $`P\le N^{3/8-\epsilon}`$ and the rows satisfy an assignment bound. We then transfer the result to fewer rows by [replication](short.md#4-replicating-all-branches).
2. [Compressed rows](rows.md) proves the absolute value estimate (3). It uses [Terminal Tags](../terminal-tags/README.md#1-a-graph-statement) and the earlier projection estimates at two resolutions. We use the graph bounds on the base of the prime lifts, before any subtraction of a mean over the digits.

To see Theorem 2, take limits of the exponents on any putative counterexample subsequence. Write $`a=\lim\log_N P`$, $`d=\lim\log_N D`$ and $`b=\lim\log_N h`$. If $`b\le2d`$, use (b) of Theorem 1. Otherwise if $`3a<1+d`$, use (a), decreasing the fixed exponent in (2) if needed. In the remaining case $`d\le3a-1`$ and

```math
2a+2d\le 8a-2<1,\qquad 2d<b.
```

Thus [Transverse Tags, Theorem 1](../transverse-tags/README.md#1-main-result) applies. Its two extensions cited above use the same proof since $`P D/N`$ saves a power, $`v\le Y`$ is polynomial, and $`D\ge N^\epsilon`$.

The estimates concern one angular sum on the indicated events and leave open the unrestricted single-grid and Lonely Runner problems. See [the finite checks](checks.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
