# Keeping each progression class on one step

[Statement](README.md) · [Cross products](products.md) · [Cubic estimates](moments.md)

Use the polynomially bounded normalization from [the reduction](README.md#2-reduction-and-conclusion), with (1)–(2) at some fixed $`\delta>0`$. All sublists keep their assignments. Exponents $`o(1)`$ on a family of quantities are uniform over the indicated family.

## 1. Cleaning the indices

After discarding $`o(N)`$ labels one may assume, for $`v=a_i u`$,

```math
u=N^{1+o(1)},\qquad \max_j\gcd(u,a_j)\le N^{o(1)}.
\tag{4}
```

Indeed, at each fixed $`\epsilon>0`$ fewer than $`N^{1-\epsilon+o(1)}`$ indices per grid are below $`N^{1-\epsilon}`$. An index with a larger gcd than $`N^\epsilon`$ is divisible by a divisor above $`N^\epsilon`$ of some $`a_j`$. The divisor bound and polynomial height give the same upper bound per grid. Sum over the subpower number of grids and use a diagonal choice of $`\epsilon`$ tending to zero slowly. The estimates also apply to a separate list of distinct labels in one grid up to the same inner height. For ordered pairs $`a_i u,a_j u'`$ one has $`\gcd(u,u')\le N^{o(1)}`$ outside $`o(N^2)`$ pairs by summing $`(N^{1+o(1)}/d)^2`$ over $`d>N^\epsilon`$. Consequently for different steps,

```math
\frac{\max(a_i u,a_j u')}{\gcd(a_i u,a_j u')}
  \ge N^{1+\delta-o(1)}
\tag{5}
```

off those exceptions. In fact the gcd is bounded by $`\gcd(a_i,a_j)\gcd(a_i,u')\gcd(a_j,u)\gcd(u,u')`$.

There is also little change when electing the least speed at a rational center separately in each group of any one sublist. A label $`v=a_i u`$ losing to $`a_j u'<v`$ with $`j\ne i`$ has $`a_i\ge N^{-o(1)}a_j`$. Thus $`a_i/\gcd(a_i,a_j)\ge N^{\delta-o(1)}`$, and $`v/\gcd(v,a_j)\ge N^{1+\delta-o(1)}`$. At a shared center $`n/v`$ we must have

```math
v/\gcd(v,n)\mid a_j u',
  \qquad v/\gcd(v,a_j)\le \gcd(v,n)\,u'.
```

Hence $`\gcd(v,n)\ge N^{\delta-o(1)}`$. This costs $`o(1)`$ of the numerators at each label by the polynomial divisor bound. With any bounded scaled error windows the expected number of changed hits is $`o(1)`$ overall. Group elections are useful because the entire record of winning hits and errors within group $`i`$ is measurable in $`a_i t\bmod1`$, by dividing its labels by $`a_i`$.

## 2. Localization of a progression

Consider any integer progression of fixed rank and volume $`O(N)`$,

```math
P=\{c+\textstyle\sum_{r=1}^d b_r j_r:0\le j_r<L_r\}.
```

At most one group can have $`N^{1-o(1)}`$ different labels in $`P`$ along a sequence. To see this, suppose two groups $`i,j`$ do. Pass to limits of $`\log L_r/\log N`$. Call a direction long if this limit is positive. For each label choose one representation. For a long direction $`r`$, in each of the two groups there is a fiber containing $`L_r N^{-o(1)}`$ selected indices, by the volume bound. Among them two differ by at most $`N^{o(1)}`$ and two differ by at least $`L_r N^{-o(1)}`$. Thus for some positive integer $`q_{ir}=N^{o(1)}`$,

```math
a_i\mid q_{ir} b_r,\qquad |b_r|L_r\le a_i N^{1+o(1)}.
```

The same holds for $`j`$. Put $`A=\operatorname{lcm}(a_i,a_j)`$. With a common positive $`q=N^{o(1)}`$ we have $`A\mid q b_r`$ in every long direction. Freeze all other directions, at cost $`N^{o(1)}`$ choices. Each slice lies on a translate of $`(A/q)\mathbb Z`$ in an interval of length at most $`\min(a_i,a_j)N^{1+o(1)}`$. By (1) it has at most $`1+N^{1-\delta+o(1)}`$ distinct values. This contradicts the assumed sizes.

In particular, if a fixed-rank progression of volume $`O(N)`$ captures a positive fraction in units of $`N`$, one of the groups supplies all but $`o(N)`$ of that intersection. Otherwise the largest two contributors would both have $`N^{1-o(1)}`$ labels on a subsequence, since there are only subpower many groups.

## 3. Presentations

Take a [minimal almost-covering prefix](../mixed-subcover/setup.md#1-lists-and-presentations) after the deletions in Section 1. Order groups by decreasing size and pass to limiting proportions at all fixed positions. Within each group of positive limiting proportion use the [progression decomposition](../progressions/README.md#1-separating-the-speeds) on the indices, with the original $`N`$. Rescale the resulting presentations by $`a_i`$. In particular all labels of any fixed enlarged box in them are multiples of $`a_i`$ with quotients bounded in absolute value by $`N^{1+o(1)}`$. Use the same slab bound on each positive-density layer and the same group of retained offsets as in [the full presentation argument](../mixed-subcover/setup.md#1-lists-and-presentations), before rescaling. All finite mergers within one group can be done before rescaling as well.

Use diagonal initial segments of the countably many fixed positive-proportion parts, tending to infinity sufficiently slowly that their total size divided by $`N`$ tends to the sum of their limiting proportions. Let $`W`$ be the remainder, including the groups outside the diagonal construction. Then

```math
E_+(W)=\#\{v_1+v_2=v_3+v_4:v_i\in W\}=o(N^3).
```

Indeed in each fixed group its remainder is sparse in this sense, by the decomposition there and invariance of energy under multiplication by the step. If the union failed, a bounded-rank progression of volume $`O(N)`$ would contain $`\gg N`$ of its labels by [the same decomposition criterion](../progressions/README.md#1-separating-the-speeds). By Section 2 one group would contribute $`\gg N`$, hence a fixed group on a further subsequence. Its own remainder would have energy $`\gg N^3`$ by Cauchy–Schwarz on sums in the capturing progression, a contradiction.

Comparable classes cannot straddle two groups. The [merger of comparable presentations](../progressions/bases.md#1-presentations) would put a positive proportion from both into bounded layers over a common index box of volume $`O(N)`$. Including the boundedly many offsets as extra bounded directions produces a single progression of the required size, contrary to Section 2.

Use $`G`$ now for the one-dimensional classes and $`P`$ for the higher-dimensional classes, as in the mixed covering proof. Proceed with [its deletion of small reduced pairs](../mixed-subcover/setup.md#1-lists-and-presentations) on $`W\cup P`$, with fresh elections after deletion. This uses just progression sparsity and the absence of bounded relations in the higher-dimensional presentations. Thus for every fixed $`J`$,

```math
\#\{(v,w)\in(W\cup P)^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2).
\tag{6}
```

All the group properties persist. We do not need a positive lower bound on the size of $`G`$. The argument for this point is in [the prime average](../free-colors/README.md#4-prime-averaging).
