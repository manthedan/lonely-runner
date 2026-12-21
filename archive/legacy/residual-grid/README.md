# An indispensable sparse grid in a failure of concentration

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

If almost coverage does not concentrate on one nearly linear grid, then a grid of length below $`N^{2.702}`$ must do substantial work even after removing the labels with additive structure and those with many neighbors of small reduced height. In a minimal example, **any positive proportion of a certain sparse set on that grid must fill almost all the gaps left by its complement**, and those gaps have measure bounded below.

## 1. Statements

Take at most $`N`$ distinct positive integer speeds $`V`$ of arbitrary height. Use uniform time modulo one. Write

```math
\begin{aligned}
  p_N(U)&=\Pr_t(\|vt\|>1/N\text{ for all }v\in U),&
  g[L]&=\{gj:j\in\mathbb Z,\ 1\le j\le L\},\\
  H(v,w)&=\max(v,w)/\gcd(v,w),&
  d_\xi(v)&=\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\},\\
  D_\xi(V)&=\{v\in V:d_\xi(v)\ge N^{1-\xi}\},&
  a_V(v)&=\#\{(u,w,z)\in V^3:u+w=z+v\}.
\end{aligned}
```

Steps are positive integers. The additive energy is $`E(V)=\sum_{v\in V}a_V(v)`$. A list $`U`$ is sparse when $`E(U)=o(N^3)`$. Elect the smallest speed at each rational center in the **original** list $`V`$. Let $`\omega_v`$ be the fraction of numerators modulo $`v`$ whose centers $`n/v`$ are won by $`v`$.

An almost cover has $`p_N(V)\to0`$. Single-grid concentration means that for every $`H_N\to\infty`$,

```math
\min_{g\ge1} p_N(V\cap g[N H_N])\to0. \tag{1}
```

Fix absolute exponents $`2.70<b'<b_1<B<2.702`$ with $`b'`$ as in [the weighted threshold calculation](../return-pairs/threshold.md).

**Theorem 1.** Suppose (1) fails for an almost cover. On a subsequence there are constants $`c,\xi>0`$, a bounded nonzero number of disjoint sets $`R_1,\ldots,R_k\subset V`$ and positive integer steps $`g_i`$ such that, writing $`R=\bigcup_i R_i`$,

```math
\begin{gathered}
R_i\subset g_i[N^B],\qquad |R_i|\ge cN,\qquad
R\cap D_\xi(V)=\varnothing,\qquad
\max_{v\in R}a_V(v)=o(N^2),\\
p_N(V\setminus R)\ge c,\qquad
p_N((V\setminus R)\cup R_i)\longrightarrow0\quad(1\le i\le k).
\end{gathered}\tag{2}
```

In particular $`R`$ is sparse. At least one $`R_i`$ has at least $`cN`$ labels with $`\omega_v\ge c`$, decreasing $`c`$ if necessary. Each of these grids alone fills almost all of the **same** positive-measure set of gaps. No assertion that each one is needed in the original list is made when $`k>1`$.

One may instead take an almost-covering sublist $`U\subseteq V`$, still failing (1), and a **single** such $`R_1\subseteq U`$ satisfying the first line of (2) with the tests still made in $`V`$ and with $`\omega_v\ge c`$ for **every** $`v\in R_1`$. For every fixed $`\delta>0`$ there is $`\gamma(\delta)>0`$ such that, for all sufficiently large indices,

```math
p_N(U\setminus S)\ge\gamma(\delta)
  \qquad(S\subseteq R_1,\ |S|\ge\delta N).
\tag{3}
```

We can take $`U`$ on a grid of fixed polynomial length. In fact (3) then holds for every $`S\subseteq U`$ of the indicated size. On the times missed by $`U\setminus S`$, the winning intervals with labels in $`S`$ in the election of $`U`$ cover all but $`o(1)`$ measure, uniformly in $`S`$.

**Theorem 2.** Fix $`\kappa>0`$. There are $`\xi,c,C>0`$ such that for all sufficiently large $`N`$ with $`p_N(V)<c`$, either

* some $`g[CN]`$ contains more than $`.51N`$ labels, or
* some $`g[N^B]`$ contains at least $`cN`$ labels $`v`$ outside $`D_\xi(V)`$ with $`a_V(v)<\kappa N^2`$ and $`\omega_v\ge c`$.

One may additionally require the labels in the second alternative to avoid any given bounded number of generalized arithmetic progressions of bounded rank and volume $`O(N)`$, and any bounded number of popular difference sets as in [the intermediate pair test](../medium-pairs/README.md#2-uniform-criteria), with constants depending on the fixed bounds. If the second alternative is excluded along an almost cover, the [majority-grid transfer](../many-grids/README.md#5-the-same-grid-for-every-sublist) gives (1) simultaneously for every almost-covering sublist.

The new content compared with [the positive proportion theorem](../grid-exponent/README.md) is that the grid must draw its labels from this restricted remainder and can be made to cover actual gaps. [The intermediate pair obstruction](../medium-pairs/README.md#1-the-obstruction) also follows, since among the pairs in one $`R_i`$ all but $`o(N^2)`$ have height greater than $`N^{1+\xi}`$, and all have height at most $`N^B`$. We do not rule out such a sublist.

## 2. A limit lemma

Start with an almost cover of fixed polynomial height and make the [minimal-prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). This retains the original parameter $`N`$. Write $`W`$ for the pruned sparse list. Suppose after any further deletions of $`o(N)`$ labels needed from it, there is a partition $`W=A\sqcup R_*`$ such that

* $`A`$ lies on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ with arbitrary steps,
* $`\sup_g|R_*\cap g[N^B]|=o(N)`$.

**Lemma.** Under these assumptions (1) holds along the reduction.

Indeed deletions of $`o(N)`$ cost $`o(1)`$ in covered probability and preserve the minimal-prefix property. Use the [criterion with shortened intervals](../raw-common/README.md#1-criterion). Our [mixed calculation](mixed.md) proves its mixed input and our [sparse calculation](sparse.md) proves its raw third moment input, including [a local estimate for varying widths](widths.md). In these proofs $`R`$ denotes $`R_*`$. No hypothesis on the distribution of the structural labels among the longer grids is required.

We recall two facts about changing lists.

1. From any almost-covering sublist of $`V`$ one can keep an almost-covering sublist in $`G[N^{C_0}]`$, with $`C_0`$ absolute, by [the polynomial reduction](../fixed-height/README.md). Division by $`G`$ preserves misses, reduced heights and energies. Grids scale back to grids of the same length.
2. For $`\xi_N\to0`$, the survivors from $`D_{\xi_N}(V)`$ after that division lie in $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ by [sampling and dividing anchors](../many-grids/README.md#4-neighbors-and-uniform-thresholds). The neighbors may have been deleted. We use sparsity in original units as well, since for any sparse $`W`$ in those units, by Hölder in the Fourier integral,

```math
\sum_{v\in W} a_V(v)\le E(W)^{1/4}E(V)^{3/4}=o(N^3).
```

**Proof of Theorem 2.** Otherwise take counterexamples with $`\xi=c=1/j`$, $`C=j`$ and $`N`$ growing to infinity. Delete all speeds with original winning fraction below $`1/j`$, at cost at most $`2/j`$ in covered probability. Make the polynomial and presentation reductions. Delete from the sparse list the labels with $`a_V(v)\ge\kappa N^2`$, numbering $`o(N)`$ by the last display. Intersections with the optional additional sets likewise have size $`o(N)`$ by [the sum and difference estimates](../medium-pairs/README.md#3-the-limit-argument). Use the surviving labels from $`D_{1/j}(V)`$ as $`A`$. Every grid of length $`N^B`$ has fewer than $`N/j`$ remaining labels by failure of the second alternative. The lemma with $`H_N=j`$ gives an almost cover with at most $`.51N`$ labels, contradicting [the common-start bound](../uniform-turnover/transfer.md#1-a-common-comparison).

## 3. Finding gaps in the original list

Restrict to a sequence witnessing failure of (1), so for some prescribed $`H_N\to\infty`$ the minima are bounded below by a positive constant. The same is true on every sublist. Pass to weak limits of the empirical measures of $`a_V(v)/N^2`$ and $`\omega_v`$ on $`[0,1]`$ with mass $`1/N`$ per label. There exist $`\kappa_N\downarrow0`$ such that

```math
P_N=\{v\in V:a_V(v)\ge\kappa_N N^2\}
  \quad\text{satisfies}\quad |W\cap P_N|=o(N)
```

for **every** sparse $`W\subseteq V`$, even on further subsequences. Indeed take positive continuity thresholds decreasing to zero slowly so the proportion below threshold tends to the atom at zero. At each fixed continuity threshold $`u>0`$ the intersection with the labels at or above $`u`$ is negligible by §2. The remaining upper limiting proportion is at most the limiting mass of $`(0,u]`$, tending to zero.

For each fixed positive integer $`j`$ take the eligible labels

```math
V\setminus(P_N\cup D_{1/j}(V)).
```

While any grid of length $`N^B`$ contains at least $`N/j`$ current eligible labels, extract all such labels on one such grid. There are at most $`j`$ disjoint extractions. For some fixed $`j`$ on a further subsequence, the complement of the extracted union has miss probability bounded below. Otherwise choose growing $`j`$ on a diagonal on which the complements almost cover. Make the polynomial and presentation reductions on those complements. The sparse list in original units meets $`P_N`$ in $`o(N)`$ labels. Delete those, take the survivors from $`D_{1/j}(V)`$ as $`A`$, and the rest satisfy the second hypothesis of the lemma by termination of the extraction. The lemma contradicts the chosen failure of (1).

Fix such a $`j`$. Pass to a fixed number of extractions with convergent miss probabilities for the complements of all their subunions. Keep an inclusion-minimal subfamily whose deletion has positive limiting miss. This family is nonempty since $`V`$ almost covers. It gives exactly (2) with $`\xi=1/j`$. All but $`o(1)`$ of the gap measure there must be covered by original winners in the removed union since no other labels hit there. Thus $`(2/N)\sum_{v\in R}\omega_v`$ has positive lower limit. By the bounded number of sets, some $`R_i`$ has the stated positive proportion with winning fractions bounded below.

For the assertion about a single set in a minimal almost cover, start again with $`V`$. Choose $`\epsilon_N\downarrow0`$ as for $`\kappa_N`$, so the proportion with $`\omega_v<\epsilon_N`$ tends to the atom at zero. Delete these labels **first**, at cost at most $`2\epsilon_N`$ in covered probability. From the remaining list select a polynomial-grid almost cover by §2. Among further subsequences and almost-covering sublists of these lists minimize the limiting size divided by $`N`$, obtaining $`U`$. This minimum is attained by diagonal selection, using successively larger indices at which the miss and the error in the target proportion are both small. Failure of (3) even for subsets of $`U`$ would contradict minimality on a further subsequence. For any $`S`$ all times missed by $`U\setminus S`$ except those missed by $`U`$ have a winner from $`S`$ in $`U`$.

For some fixed $`j`$ on a further subsequence, one grid of length $`N^B`$ contains at least $`N/j`$ labels of

```math
\{v\in U\setminus(P_N\cup D_{1/j}(V)):\omega_v\ge1/j\}.
```

Otherwise choose a diagonal with $`j\to\infty`$ violating this assertion. The proportion of labels in $`U`$ with $`\omega_v<1/j`$ is $`o(1)`$, since we already removed the atom at zero in the empirical limit. This time the **cardinality** estimate allows deletion regardless of which other labels have been removed. Make the presentation reduction after division, remove its sparse intersection with $`P_N`$ and use the same choice of $`A`$ as before. The lemma again gives a contradiction. The labels on the witnessing grid provide the required $`R_1`$.

## 4. Checks

Run [check.py](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The finite tests cover the height comparison, the cyclic equation exclusion, the change of grids under division and the extraction of minimal families of gaps. The limiting estimates and reductions are proved above and in the linked chapters.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
