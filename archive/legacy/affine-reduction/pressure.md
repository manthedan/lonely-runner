# Allowing further linear grids in the remainder

[Main results and proof index](README.md)

Use [the tight family setup](costs.md#1-tight-families-and-winning-centers) with $`V=S\sqcup W`$ almost covering and with $`W`$ sparse in the rational windows of $`S`$ as in (2) there. Pass to a subsequence with limits

```math
p_N(S)\to P>0,\qquad M_V(W)\to m.
```

**Proposition.** Either

```math
m\ge 1+P^2/2 \tag{1}
```

or, on a further subsequence, $`W`$ itself contains an almost-covering part tight in linear windows of a single step. In the latter case that part eventually has more than $`.5275N`$ labels. In particular (1) holds if $`\liminf |S|/N>.4725`$.

The [averaged lower bound](../averaged-shifts/pressure.md#1-statement) assumes that each grid with $`O(N)`$ terms contains $`o(N)`$ labels of $`W`$, uniformly in its step. Here we allow a remainder with positive densities on such grids.

## 1. Adding the linear presentations

From $`W`$ take, for each fixed $`j\ge1`$, a union of $`j`$ grids of the form $`g[jN]`$ capturing the largest possible number of labels. As usual $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$. Extract on all these choices so the maximum fractions relative to $`N`$ have limits $`r_j`$. We use [the grid extraction argument](../grid-span/decomposition.md#1-two-parts-of-the-list).

Include the one-dimensional horizontal steps of the original countably many parts in comparisons. By diagonal extraction every pair of steps has fixed ratio or reduced height tending to infinity. Here the reduced height of $`g/g'`$ is $`\max(g,g')/\gcd(g,g')`$. Countably many steps obtained at successive cutoffs are needed only one finite group at a time. If a selected grid has step of fixed ratio to an original step, then the captured number of labels in $`W`$ is $`o(N)`$ by its window sparsity. Indeed this grid lies in a fixed rational window of that original presentation. We can ignore every such grid at each fixed cutoff.

Among the other selected steps group those of fixed ratio. In each group use its first step as a representative and take this step with no offsets as a new presentation, in horizontal dimension one. The new and original presentations together meet the [colored hypotheses](../colored-factors/README.md#1-presentations) on every fixed finite subsystem. Indeed dimensions differing from one automatically give noncomparability, and in dimension one comparability is exactly bounded reduced height after extraction. Every selected grid in a new group is contained in a fixed rational window of its representative.

Take $`R\subseteq W`$ to consist of the labels in the union of the new groups' selected grids up to a cutoff tending sufficiently slowly to infinity. Assign labels to their first available grid. To spell out the choice, take limits $`s_j`$ of the fractions captured by the unions through the $`j`$-th family. We have $`r_j\le s_j\le r_{j(j+1)/2}`$, so both sequences tend to a common limit $`r_\infty`$. Choose the cutoff making $`|R|/N\to r_\infty`$. Thus $`S\sqcup R`$ is a tight family since each finite union in $`R`$ uses only finitely many fixed windows.

The remainder $`U=W\setminus R`$ satisfies

```math
\max_{g\ge1}|U\cap g[DN]|=o_D(N)
  \qquad\text{for every fixed }D>0. \tag{2}
```

Indeed appending any such grid to the finite union through $`j`$ captures at most $`(r_\infty+o(1))N`$ labels of $`W`$, by enlarging the number and length of grids to a common fixed bound. The gained fraction has upper limit at most $`r_\infty-s_j`$. Let $`j`$ grow. In particular $`U`$ is sparse in every new fixed window with step $`g`$, since its speeds $`g l/s`$ with $`|l|\le CN,\ s\le C`$ lie in the first $`C\,C!N`$ multiples of $`g/\gcd(g,C!)`$ for integer $`C`$. The original window conditions are inherited.

## 2. Controlling the cost in the original election

Take further limits $`p_N(R)\to1-r`$ and $`M_V(R)\to m_R`$. We claim $`m_R\ge r`$.

Take a fixed finite truncation $`R_0`$ of $`R`$. Clear bounded denominators. In the independent torus of [the phase comparison](phases.md#1-a-fixed-window) the tests in each new factor are on multiples $`l`$ of one circle coordinate, with $`1\le l\le C_0 N`$ for a fixed $`C_0`$. Let $`H_0`$ be the mass of winners in $`R_0`$ when electing separately within each such factor at radius $`1/N`$. Then

```math
1-p_N(R_0)\le H_0\le2.
```

The lower bound on $`H_0`$ is just the union bound after election. For $`0<\lambda<1/(2 C_0)`$ the combined width of each factor in the independent torus at radius $`\lambda/N`$ is exactly $`\lambda`$ times its contribution to $`H_0`$. Indeed distinct centers have disjoint arcs by the same spacing estimate as in [the transverse comparison](costs.md#2-comparing-elections-by-varying-the-radius), and the same common-gcd argument relates the two elections. We need this identity only for the smaller radii.

Let $`E`$ be a hit of $`R_0`$ at radius $`\lambda/N`$. By the first two inclusion-exclusion terms in the independent model,

```math
\Pr(E)\ge\lambda H_0-2\lambda^2-o(1).
```

A hit of $`R_0`$ implies a hit won in $`R`$, $`S`$ or $`U`$ under the full election. The first costs at most $`\lambda M_V(R)`$. A hit in $`S`$ together with $`E`$ costs at most $`4\lambda^2+o(1)`$, by independence of the different factors using a fixed truncation of $`S`$, then (1) of [the setup](costs.md#1-tight-families-and-winning-centers). A hit won in $`U`$ together with $`E`$ also costs at most $`4\lambda^2+o(1)`$ by the [conditional first moment](../colored-factors/README.md#3-outside-counts) as in the transverse comparison.

Therefore $`\limsup_N(1-p_N(R_0))\le m_R+10\lambda`$. Let $`\lambda`$ decrease to zero at the fixed truncation, and only then let the truncation increase. This proves $`m_R\ge r`$.

## 3. Passing the bound back

Take the limit $`p_N(S\sqcup R)\to P'`$. If $`P'>0`$, apply [the averaged lower bound](../averaged-shifts/pressure.md#1-statement) using (2). Its proof works unchanged with countably many offsets, since all approximations use fixed finite systems followed by tightness. The union bound gives $`P'\ge(P-r)_+`$. Thus

```math
m=m_R+\lim M_V(U)
  \ge r+1+(P-r)_+^2/2
  \ge 1+P^2/2,
```

using $`0\le P\le1`$.

If $`P'=0`$, the independence for fixed truncations and then tightness give $`P'=P(1-r)`$, hence $`R`$ almost covers. By [the tight family conclusion](applications.md#1-if-the-tight-family-almost-covers) one of its linear parts almost covers. This part is tight in the fixed rational windows of a single step, after further extraction to fix the index. It must eventually have more than $`.5275N`$ labels by the [5.5 percent measure bound](../../../gain55-preprint/README.md). In fact for a sublist of size $`2\le n\le .5275N`$ the radius $`1/N`$ is at most $`.5275/n`$, giving miss probability greater than $`10^{-14}`$. Smaller sublists are immediate. This completes the proof.
