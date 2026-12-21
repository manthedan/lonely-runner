# Intermediate pairs in a failure of single-grid concentration

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a criterion for an almost cover to concentrate on one grid. It separates the labels with many small reduced ratios, the labels belonging to additively structured pieces and a remainder. The first two classes can have arbitrary sizes. Only certain pairs through the remainder need to be tested.

## 1. The obstruction

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds of arbitrary height. Write

```math
\begin{aligned}
  p_N(U)&=\Pr_{t\bmod1}(\|vt\|>1/N\text{ for every }v\in U),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\qquad
    g[L]=\{gj:j\in\mathbb Z,\ 1\le j\le L\},\\
  D_\xi(V)&=\{v\in V:\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}\ge N^{1-\xi}\}.
\end{aligned}
```

Use uniform time, positive integer steps and the same $`N`$ on sublists. Elect the least speed at each center $`n/v`$ in the **original** list and let $`\omega_v`$ be the fraction of numerators modulo $`v`$ won by $`v`$. The additive energy $`E(W)`$ is the number of ordered solutions of $`w_1+w_2=w_3+w_4`$ in $`W`$. Call $`W`$ sparse if $`E(W)=o(N^3)`$.

An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. Single-grid concentration means that for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(V\cap g[N H_N])\to0. \tag{1}
```

**Theorem 1.** There is an absolute $`2.70<b<2.702`$ with the following property. If (1) fails on an almost cover, on a subsequence there are constants $`c,\xi>0`$ and sparse sublists $`W\subseteq V`$ with $`\omega_v\ge c`$ for all $`v\in W`$ such that

```math
\#\{(v,w)\in W^2:v\notin D_\xi(V),\
N^{1+\xi}<H(v,w)\le N^b\}\ge c N^2. \tag{2}
```

The same conclusion holds after deleting from $`W`$ its intersection with any fixed finite collection of progressions of bounded rank and volume $`O(N)`$, allowing the progressions to vary with $`N`$, with a possible decrease of $`c`$. In fact the deleted intersection is $`o(N)`$ by Cauchy–Schwarz on pair sums. The constants in (2) may depend on the sequence. Below we give a uniform test directly on the original list.

A positive fraction on one grid of length $`N^{2.702-\eta}`$ is already [known for every almost cover](../grid-exponent/README.md#1-results). The new conclusion in case of failure is about the distribution of pairs **outside** the large neighborhoods of small height and after additive structure is set aside. We do not exclude all such pairs.

## 2. Uniform criteria

For $`\kappa>0`$ put

```math
P_\kappa(V)=\{v\in V:\#\{(x,y,z)\in V^3:x+y=z+v\}\ge\kappa N^2\}.
```

**Theorem 2.** Fix $`\kappa>0`$. There are $`\xi,c,C>0`$ such that for all sufficiently large $`N`$, if $`p_N(V)<c`$ and

```math
\begin{gathered}
\#\{(v,w)\in U^2:v\notin D_\xi(V),\
N^{1+\xi}<H(v,w)\le N^b\}<cN^2,\\
U=\{v\in V\setminus P_\kappa(V):\omega_v\ge c\},
\end{gathered}\tag{3}
```

then $`|V\cap g[CN]|>.51N`$ for some $`g`$. On an almost cover satisfying the pair test eventually, (1) follows with one grid working simultaneously for every almost-covering sublist of $`V`$.

One may enlarge $`P_\kappa`$ by any bounded number of sets of the following kinds, allowing the constants to depend on the fixed bounds.

* Generalized arithmetic progressions of bounded rank and volume at most $`K N`$.
* Popular differences $`\{v:\#\{(x,y)\in X\times Y:x-y=v\}\ge\kappa N\}`$ for arbitrary integer sets of size at most $`K N`$.

Alternatively in the pair test one may use the intersection of $`V`$ with a union of at most $`N^\xi`$ grids of length $`N^{1+\xi}`$ in place of $`D_\xi(V)`$ **if one counts all heights up to** $`N^b`$ on the remaining pairs. The same holds for $`N^\xi`$ neighborhoods $`H(v,a)\le N^{1+\xi}`$ of arbitrary positive integer anchors.

## 3. The limit argument

Choose $`b'`$ as in [the pair threshold calculation](../return-pairs/threshold.md) and fix $`b'<b<2.702`$. The main input will be the following implication at polynomial height.

**Lemma.** Perform the [list and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights) on an almost cover of polynomial height. Denote its pruned sparse list by $`W`$. Suppose after any further deletions of $`o(N)`$ labels from $`W`$ needed for the hypothesis, we have a partition $`W=A\sqcup R`$ with

```math
\begin{aligned}
  & A\ \text{on }N^{o(1)}\text{ grids of length }N^{1+o(1)},\\
  & \#\{(v,w)\in R\times W:H(v,w)\le N^b\}=o(N^2).
\end{aligned}\tag{4}
```

Then along the reduction (1) holds. No test on the height of pairs between $`R`$ and the structural classes is required.

Indeed the two missing assertions in [the conditional setup](../mixed-subcover/setup.md#2-counts-and-conditioning) are its (5) and (6). Our [mixed calculation](mixed.md) supplies (5), and [the sparse calculation](cubic.md) supplies (6), using [a discarded-hit estimate](discarded.md). The [argument after the cubic estimates](../step-separation/conclusion.md) then gives (1). Passing to further subsequences for the comparison of all fixed observations is understood. Every deletion of $`o(N)`$ labels costs $`o(1)`$ in covered probability and the minimal-prefix property persists.

**Proof of Theorem 1.** Restrict to a sequence witnessing failure for some $`H_N\to\infty`$, with the minimum in (1) bounded below. First arrange that arbitrarily small original winning fractions occur on arbitrarily little of the retained list. To do so pass to a weak limit of $`N^{-1}\sum_{v\in V}\delta_{\omega_v}`$ on $`[0,1]`$. Delete $`\omega_v<\epsilon_N`$ for a sufficiently slowly decreasing sequence of positive continuity points tending to zero, so that the deleted mass tends to the atom at zero. Almost coverage persists since the lost winning intervals have total length at most $`2\epsilon_N`$.

By [the polynomial reduction](../fixed-height/README.md) keep a sublist still almost covering in $`G_0[N^{C_0}]`$ for an absolute $`C_0`$, and divide by $`G_0`$. This preserves the reduced ratios, the additive energies and the miss probabilities. A grid obtained on this list scales back by $`G_0`$. Perform the reduction in the lemma, and identify its sparse list $`W`$ with its original labels when testing (2).

For $`\xi=\xi_N\downarrow0`$, all the divided labels from $`D_\xi(V)`$ lie on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$. Indeed [sampling and division of anchors](../many-grids/README.md#4-neighbors-and-uniform-thresholds) need only that the labels surviving division are polynomially bounded. The anchors can be taken in the original list, including labels later deleted.

If for each sufficiently large fixed $`j`$ the lower limit of the left side of (2) on this $`W`$, divided by $`N^2`$ and with $`\xi=1/j`$, were zero, take a diagonal subsequence with this quantity tending to zero as $`j\to\infty`$. Choose $`N`$ so large that $`N^{-1/j}\to0`$ there. Pairs with $`v\notin D_{1/j}`$ at or below the lower height cutoff cost at most $`N^{2-1/j}+N`$. Thus (4) holds with $`A`$ the part of $`W`$ coming from $`D_{1/j}(V)`$, a contradiction. For a fixed $`j`$ with positive lower limit, drop the labels of sufficiently small original winning fraction, using the initial weak-limit cut. Each deleted label removes at most $`2N`$ ordered pairs. This proves (2).

**Proof of Theorem 2.** If no constants work, take $`\xi=c=1/j`$, $`C=j`$ and arbitrarily large counterexamples as $`j\to\infty`$, again with $`N^{-1/j}\to0`$. Delete all $`\omega_v<c`$ and perform the same reductions. For the resulting sparse $`W`$ in original units,

```math
\kappa N^2|W\cap P_\kappa(V)|\le E(W)^{1/4}E(V)^{3/4}=o(N^3)
```

by Hölder on the Fourier integral counting the quadruples. Similarly the number of triples $`v=x-y`$ in $`W\times X\times Y`$ is at most $`|Y|^{1/2}E(W)^{1/4}E(X)^{1/4}=o(N^2)`$. The progression case was noted after Theorem 1. Hence we can remove these intersections at cost $`o(N)`$ labels. The pair hypothesis and the same anchor argument give (4), also for the two alternative tests. The lemma with $`H_N=j`$ contradicts [the common-start bound](../uniform-turnover/transfer.md#1-a-common-comparison) on lists of size at most $`.51N`$. The simultaneous assertion follows by [the transfer from one grid](../many-grids/README.md#5-the-same-grid-for-every-sublist).

## 4. Finite checks

Run [check.py](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks concern the height comparisons, accounting for winning and discarded centers and the final polynomial inequalities. They do not replace the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
