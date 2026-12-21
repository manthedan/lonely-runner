# A two-factor estimate

[Main results and proof index](README.md)

Use the following parameters, as in [the graph formulation](README.md#1-a-multiplier-graph). The notation $`\lesssim`$ permits uniform losses $`N^{o(1)}`$. We have

```math
X=N h P,\qquad Y=Nh,\qquad K=hP^2,\qquad
0<[h]<\infty,\qquad 0<[P]<1/2.
```

There are $`\asymp_* K`$ rows $`x`$ in a set $`\mathcal T\subset\mathbb T`$ of spacing $`\gtrsim1/X`$, satisfying the [assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio) at a fixed positive exponent. At each row we use $`\asymp_*\ell`$ distinct positive integer labels $`p\asymp_*P`$, where $`1\le\ell\lesssim P`$. Each $`p x`$ belongs to one of a fixed set of $`\lesssim K\ell^2/P^2`$ bins from an equal partition of width $`\asymp_*1/Y`$.

## 1. Using a divisor first

Suppose each of $`\gtrsim K\ell`$ edges has a specified decomposition

```math
p=d b,\qquad d\asymp_*D,\quad b\asymp_* B,\qquad
1\le D\lesssim\sqrt P,\qquad B=P/D.
```

We claim that on a restriction to $`\gtrsim K\ell`$ of these edges the divisor $`d`$ is a function of the row $`x`$. We use the idea of [putting one factor first](../double-angles/factors.md#3-excluding-a-small-factor), observing that the second projection itself suffices to bound the intermediate count.

Group the $`d x`$ modulo one into intermediate cells of width comparable to $`D/X`$. At each such cell $`z`$ record all distinct continuations $`b`$ arising there. If $`z`$ also denotes its midpoint, each such $`b`$ takes it within $`\lesssim1/Y`$ of a terminal bin because $`BD/X=1/Y`$. Choose a dyadic range $`[L,2L)`$ for the number of continuations, retaining $`\gtrsim K\ell`$ original edges. Write $`J`$ for the number of intermediate cells in this range. On $`\gtrsim K`$ rows we use $`\gtrsim\ell`$ retained edges per row. This gives $`\gtrsim\ell/L`$ distinct first labels $`d`$ at each of these rows, so $`\ell/L\lesssim D`$.

Use [the projection estimate (3)](../dense-completion/completion.md#1-a-centered-estimate) with $`J`$ points at resolution $`X/D`$, multiplier scale $`B`$ and the terminal bins as targets. We obtain

```math
J L \lesssim J \frac{K\ell^2}{P^2}\frac{B^2 D}{X}
  +B\sqrt{J K\ell^2/P^2}.
```

The ratio of the first term to $`J L`$ is

```math
\frac{K\ell^2}{D X L}
  \lesssim\frac{K\ell}X\lesssim P^2/N
```

and saves a fixed power. Thus

```math
J\lesssim K(\ell/L)^2/D^2. \tag{1}
```

If $`\ell/L`$ grows by a fixed power along some subsequence, use the first labels as a graph in [the completion theorem](../dense-completion/README.md#1-a-graph-lemma) with

```math
N'=DX/K,\qquad h'=K/D^2,\qquad P'=D,\qquad
X'=N'h'P'=X,\qquad K'=h'(P')^2=K.
```

Here $`N'`$ grows by a fixed power since $`X/K=N/P`$, and $`h'\gtrsim hP`$ has positive limiting exponent after passing to a subsequence. The condition $`(P')^3/N'=D^2 K/X\lesssim P^2/N`$ even saves a fixed power. The new terminal bins are the $`J`$ intermediate cells in (1), and the assignment condition is unchanged on passing to a subset and adjusting the exponent for the new base. Hence the completion theorem contradicts the growth of $`\ell/L`$.

We conclude $`\ell/L\lesssim1`$. In fact the total number of used pairs $`(x,d)`$ in this band is $`\lesssim K`$. Apply the projection estimate at the original rows with multiplier $`D`$ and targets the $`J`$ intermediate cells. The count is at most

```math
\lesssim K J D^2/X + D\sqrt{KJ}\lesssim K
```

by (1). On the $`\gtrsim K`$ rows using $`\gtrsim\ell`$ retained edges, all but at most half use only a subpower number of distinct $`d`$, by taking a sufficiently large subpower cutoff. A most frequent $`d`$ per such row proves the claim.

## 2. A prime remains

Use $`m\ge4`$ with $`[h]\le(m-2)/3`$ and $`\alpha_m`$ from [the branch bound](../branch-paths/README.md#1-results). Assume $`[\ell]>0`$. Suppose on $`\gtrsim K\ell`$ edges the largest prime factor $`p_*`$ of $`p`$ satisfies

```math
p_*\le N^{\alpha_m+o(1)}.
```

Choose a splitting with $`d\le\sqrt p`$ and either $`b=p_*`$ or $`b\le p^{2/3}`$. Indeed if $`p_*>\sqrt p`$, take $`b=p_*`$. Otherwise, a prime factor between $`p^{1/3}`$ and $`\sqrt p`$ may serve as $`d`$. In the remaining case multiply prime factors, with repetitions, up to the first product at least $`p^{1/3}`$. It is at most $`p^{2/3}`$. Use the smaller of this product and its complementary factor as $`d`$.

Choose a common dyadic range for $`d`$ retaining $`\gtrsim K\ell`$ edges, then apply §1. On a restriction of that size $`d=d_x`$ depends only on $`x`$ and $`\gtrsim K`$ rows still have $`\gtrsim\ell`$ retained labels each. Compress by this divisor as in [the shortest graph argument](../dense-completion/entropy.md#2-products-at-most-rows). This produces a graph with

```math
(N,h,P,\ell)\longmapsto(N,h,B,\ell).
```

To spell out the count, group the $`d_x x`$ into cells of width comparable to $`D/X`$. Each has $`\lesssim D^2`$ preimages by counting $`d_x`$ and integer branches. Use their midpoints as new rows and at each take the $`\gtrsim\ell`$ distinct labels $`b=p/d_x`$ of one preimage, allowing $`\lesssim1`$ neighboring bins. If $`J'`$ cells occur, apply [the same projection bound](../dense-completion/completion.md#1-a-centered-estimate) with $`L=\ell`$ in place of the previous lower bound on continuations. Since $`J'\lesssim K`$ and $`J'BD/X\lesssim K/Y`$ saves a power, Cauchy and the separate square estimate (2) there give

```math
(J'\ell)^2\lesssim J'B^2 K\ell^2/P^2,\qquad
J'\lesssim K/D^2.
```

We may therefore retain $`\gtrsim K/D^2`$ new rows of multiplicity $`\gtrsim D^2`$. They satisfy the assignment bound at $`(X/D,K/D^2)`$ by [compression of assignments](../dense-completion/assignments.md#2-compression).

Now

```math
0<[\ell]\le [B]\le\max(\alpha_m,2[P]/3)=\alpha_m.
```

This contradicts [the graph lemma beyond one third](../branch-paths/README.md#2-graph-form). It proves the claimed power saving by passing to a subsequence with the upper endpoint tending to $`\alpha_m`$ if no fixed margin suffices.

## 3. The cofactor at each row

Keep the abundant edges satisfying $`p_*>N^{\alpha_m+\eta}`$ for some sufficiently small fixed $`\eta>0`$ as in §2. We may take $`b=p_*`$ and $`d=p/p_*`$, since $`[P]<1/2`$. On a restriction of size $`\gtrsim K\ell`$ with $`p_*\asymp_* B`$, §1 and the compression in §2 now give a graph at scale $`B`$ with prime labels and the same degree up to subpowers.

There is also a statement before any compression. For every fixed $`\epsilon>0`$, on each row one can list at most $`N^\epsilon`$ values of $`d`$ so that all but a power-saving proportion of the edges have $`d`$ in the list of their row. Indeed take the most frequent values. If the omitted edges have count $`\gtrsim K\ell`$ on some subsequence then after dyadic selection §1 gives a single cofactor per row retaining $`\gtrsim K\ell`$ of the omitted edges. But every omitted cofactor occurs $`\lesssim\ell N^{-\epsilon}`$ times at its row, a contradiction.
