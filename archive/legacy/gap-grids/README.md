# Sparse speeds on three grids cannot fill the gaps of short grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a set $`V`$ of at most $`N`$ distinct positive integers write

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V),\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

Time is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. Use $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb N\}`$ with positive integer step $`g`$. An almost cover has $`p_N(V)\to0`$. A list is sparse if $`E(V)=o(N^3)`$. A list is tight in short grids if for every $`\delta>0`$ there is a constant $`C`$ such that eventually all but $`\delta N`$ of its speeds lie in at most $`C`$ grids of length $`CN`$.

## 1. Theorems

**Theorem 1.** There is an absolute $`\eta>0`$ with the following property. Suppose an almost cover is partitioned as

```math
V=G\sqcup W\sqcup R,
```

where $`G`$ is tight in short grids, $`W`$ is sparse and lies in three grids of length $`N^{4/3+\eta}`$, and $`|R|\le\eta N`$. Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N\big((G\cup R)\cap g[NH_N]\big)\to0.
```

In particular $`G`$ itself almost covers if $`R`$ is sparse or has size $`o(N)`$. All the steps can vary freely and the grids can overlap. This extends [the three-grid energy obstruction](../overlap-grids/README.md) by admitting a separate collection of short grids that need have no energy bound.

**Theorem 2.** For each $`\epsilon>0`$ there is a $`\rho>0`$ such that for **every** fixed positive integer $`C`$ there are $`\gamma>0`$ and $`N_0`$ with the following property. Use $`N\ge N_0`$ and the same partition. Assume

* $`G`$ lies in at most $`C`$ grids of length $`CN`$,
* $`W`$ lies in three grids of length $`N^{4/3+\rho}`$ and $`E(W)\le\gamma N^3`$,
* $`|R|\le\rho N`$ and $`p_N(V)\le\rho`$.

Then $`p_N(G)<\epsilon`$. The tolerance $`\rho`$ is independent of the number and lengths of the short grids at this scale.

To deduce Theorem 1 take $`\epsilon`$ smaller than the fixed threshold in [the many-grid criterion, Theorem 2](../many-grids/README.md#2-a-criterion-in-measure) and $`\eta<\rho/3`$. Move at most $`\eta N`$ speeds from $`G`$ to the exceptions to meet the finite grid condition. Sparsity gives the required $`\gamma`$ bound for this fixed $`C`$. Thus the original $`G`$ has more than $`.51N`$ speeds in one grid of length $`C_0N`$ with $`C_0`$ absolute. The same criterion gives the single-grid conclusion for $`V`$. In taking this conclusion one can slow $`H_N`$ arbitrarily. For any fixed $`A`$, every $`g[AN]`$ meets $`W`$ in $`o(N)`$ speeds uniformly, by Cauchy–Schwarz on the pair sums. Thus for some $`H'_N\to\infty`$ with $`H'_N\le H_N`$ the speeds of $`W`$ on any $`g[NH'_N]`$ can be dropped at cost $`o(1)`$. The same argument drops a sparse $`R`$.

## 2. Preparing the lists

We prove Theorem 2 by contradiction. With $`\epsilon`$ fixed take $`\rho=1/k`$ for increasing $`k`$. For each $`k`$ there is a fixed $`C_k`$ and a sequence of counterexamples with $`N\to\infty`$ and $`E(W)=o(N^3)`$, by taking $`\gamma\downarrow0`$. We use [two uniform estimates](laws.md#1-choosing-the-diagonal) along each of these sequences. Pass to the diagonal specified there. In particular $`W`$ remains sparse, its grid lengths are $`N^{4/3+o(1)}`$ and $`p_N(G)\ge\epsilon`$. Drop $`R`$ at cost $`o(1)`$. The remaining list almost covers.

Use [polynomial reduction](../fixed-height/README.md) and divide the resulting sublist by its gcd $`b`$. A multiple $`aj`$ of $`b`$ becomes a multiple of $`a/\gcd(a,b)`$ with index at most $`j`$. Thus the length bounds persist, as do sparsity and the lower bound on $`p_N(G)`$. Continue to use $`G,W,V`$ for the resulting lists, keeping the original $`N`$.

Pass to a minimal almost-covering prefix in increasing speed order by [the prefix argument](../coupled-mass/shift.md#1-choosing-a-prefix). This minimizes the limiting size divided by $`N`$ over subsequences and such prefixes. Apply [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to $`W`$ alone, deleting speeds whose total winning length within $`W`$ tends to zero. This gives

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).\tag{1}
```

Here sparsity excludes positive density on any fixed linear grid. Minimality in the following sense persists under this and all further deletions preserving almost coverage. No cutoff leaving a positive proportion of the survivors above it can give an almost-covering prefix, even on a subsequence. Indeed the corresponding old prefix would almost cover too.

Enlarge the three grids of $`W`$ as in [the nested construction](../overlap-grids/README.md#2-preparing-the-grids). Use only nonempty grids, with repetitions if needed. The case of empty $`W`$ contradicts the miss bound on $`G`$. With $`D_N`$ from [the projection corollary](../projected-hits/cuts.md), for a step $`a`$ and length $`L`$ use

```math
d_j=a/\gcd(a,D_N^{2j}),\qquad B_j=aL(\log N)^j,\qquad
C_j'=\{v\in W:d_j\mid v,\ v\le B_j\}.
```

Take $`0\le j\le J_N`$ with $`J_N\to\infty`$ so slowly that $`(D_N^2\log N)^{J_N}=N^{o(1)}`$. For each of the three choose $`j<J_N`$ with $`|C_{j+1}'\setminus C_j'|=o(N)`$. Delete the union of these differences. Call the chosen $`C_j'`$ restricted to the survivors an enlarged grid, with step $`d=d_j`$ and bound $`B=B_j`$. Then $`B/d\le N^{4/3+o(1)}`$. Every surviving speed of $`W`$ outside it satisfies

```math
d/\gcd(d,D_N^2)\nmid v\quad\text{or}\quad v>B\log N.
\tag{2}
```

## 3. The loss scale and the order

Take subsequences for all limiting parameters. Write $`F`$ for the event that $`G`$ misses at initial time, $`\pi=\lim\Pr(F)\ge\epsilon`$ and $`w=\lim 2|W|/N`$. The raw mean of an enlarged grid $`C`$ is $`w_C=\lim 2|C|/N`$.

First $`w_C<1`$. Otherwise both the nonmultiples of $`d`$ and speeds above $`B`$ in $`V`$ have raw means at most $`1+o(1)`$. Use [the simultaneous cut, Theorem 2](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) with slow subpower losses to obtain an almost-covering sublist on one grid of length $`N^{4/3+o(1)}`$. By [the single-grid theorem at this height](../mixed-subcover/README.md#1-the-theorem) the sublist almost covers already on some $`g[N H'_N]`$ with $`H'_N\to\infty`$ arbitrarily slowly. As above we may drop the sparse speeds. This contradicts $`\pi>0`$.

In fact $`w-w_C\ge1`$. Otherwise intersect $`F`$ with the miss of $`C`$. The remaining speeds of $`W`$ have winning count of mean strictly below one. Its expectation on this intersection factors by [the outside estimate (3)](projection.md#3-application-to-an-enlarged-grid). Thus the intersection has probability tending to zero by almost coverage. But on $`F`$ the conditional mean of the winning count in $`C`$ tends to at most $`w_C<1`$ by [the first conditional law](laws.md#1-choosing-the-diagonal), a contradiction.

Set $`p=w-1`$. Then $`w_C\le p`$ for all three, so $`w\le3p`$. Also the raw mean of $`G`$ is at most $`2-w+o(1)`$. We have proved

```math
1/2\le p\le\pi\le1.
```

Choose $`\tau`$ by $`\sum_{v\in W}\min(v\tau,2/N)=s=2/5`$. At least $`(.55-o(1))N`$ speeds are at most $`2/(N\tau)`$, since $`|W|\ge(.75-o(1))N`$ and at most $`.2N`$ of them are above this cutoff. By [the majority cutoff](../fixed-height/scales.md) and prefix minimality,

```math
\lim_{A\to\infty}\limsup_N N^{-1}\#\{v\in V:N\tau v>A\}=0.
\tag{3}
```

Indeed otherwise a slowly growing multiple of the cutoff on a subsequence would leave a positive proportion behind.

Order the enlarged grids by repeatedly maximizing the sum of $`(2/N-v\tau)_+`$ over unassigned members, assigning these members at that step. Write $`C_i`$ for the grids in this order and $`W_i`$ for the assigned families, $`i=0,1,2`$. Put

```math
H_i=\lim\sum_{v\in W_i}(2/N-v\tau)_+,\qquad
s_i=\lim\sum_{v\in W_i}\min(v\tau,2/N).
```

We have $`H_0\ge H_1\ge H_2\ge0`$, $`\sum H_i=p+3/5`$, $`\sum s_i=2/5`$ and $`H_i+s_i\le p`$. At step $`i<j`$ the available members of $`C_j`$ still include both $`W_i\cap C_j`$ and $`W_j`$. Hence

```math
\ell_{ij}=\lim\sum_{v\in W_i\cap C_j}(2/N-v\tau)_+\le H_i-H_j.
\tag{4}
```

## 4. Finishing the proof

[Conditional moments](laws.md) give the first two moments on the actual gaps of $`G`$, including paths with finitely many times tested. [Pair estimates](pairs.md) exploit the direction of the ordering. [The mesh argument](mesh.md) follows the last departure to the next gap of $`G`$ when necessary. [The final inequality](balance.md) contradicts the resulting estimates.

Run the [exact verification](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The [certificate](balance.md#3-verification) ends with 351 leaves including discarded simplices.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
