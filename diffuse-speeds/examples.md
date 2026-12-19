# Examples and limitations

[Main results and proof index](README.md)

## 1. Chains

Suppose (1) holds and $`S`$ is a chain of replacements with bounds $`C,D`$ as in [Theorem A](README.md#2-replacements). For labels $`s\in[B,2B]`$ choose the least multiplier $`g`$ present, if any. Then $`g`$ divides every label in this band, and $`B\le CNg`$ from the label attaining the minimum. All the labels of the band lie in $`g[2CN]`$. This proves (3), regardless of the multiplicity bound $`D`$.

For (5) use all primes. From a given block $`[P,2P)`$ remove those $`s`$ for which $`b_s`$ has more than $`P^{1/3}`$ distinct prime factors in the block. The number removed is at most

```math
P^{-1/3} D\sum_{P\le p<2P}\lfloor CN/p\rfloor
  \le CD N P^{-1/3}.
```

In a remaining array as in (4), choose an index $`k`$ with least $`g_{s_k}`$. For every $`i\ne k`$,

```math
\nu_{p_i}(s_k)>\nu_{p_i}(s_i)\ge\nu_{p_i}(g_{s_k}).
```

Thus $`p_i\mid b_{s_k}`$, so the array has size at most $`1+P^{1/3}`$.

For a partition into at most $`k`$ such chains add the estimates, since any array restricts to an array in each part. For the approximation in Theorem A first fix a tolerance $`\epsilon`$, and remove also the at most $`\epsilon N`$ unassigned labels. For (3) take the upper limit in $`N`$ and then $`\epsilon\downarrow0`$. For (5), $`k_\epsilon(1+P^{1/3})\le P^{1/2}`$ for all sufficiently large $`P`$ at fixed $`\epsilon`$. Take the upper limit in $`N`$, then in $`j`$, then let $`\epsilon\downarrow0`$. This gives (5) with $`\eta=1/2`$ by the divergence of the sum of reciprocals of the primes. Theorem B proves Theorem A.

This proof allows any subfamily of the labels to be missing. The bound on the multiplicity of $`b_s`$ was used only to control the number of labels removed at a prime block.

## 2. A chain with unlimited multiplicity

For a list nearly exhausted by one chain there is a different strong conclusion. Let $`\kappa`$ be the absolute constant of [the simultaneous restriction theorem](../uniform-turnover/README.md#1-simultaneous-restrictions). Suppose $`V`$ almost covers and all but at most $`\kappa N`$ labels belong to one chain with $`b_s\le CN`$ and arbitrary multiplicity. For any $`W_N\to\infty`$, there is a $`g`$ such that

```math
p_N(V\cap g[CN W_N])\longrightarrow0.
```

Here $`g`$ can depend on $`N,W_N`$.

Indeed the chain is nonempty for large $`N`$ by the union bound. Take a median multiplier $`g_*`$ within it. The number of labels failing divisibility by $`g_*`$ and the number exceeding $`CNg_*`$ are separately at most $`(1/2+\kappa)N`$. Apply that theorem to the single divisor $`g_*`$, cutoff $`CNg_*`$ and $`R_N=\sqrt{W_N}`$. Choose integers $`L_N\le\sqrt{W_N}`$ eventually divisible by every fixed integer, for example factorials tending to infinity sufficiently slowly. The resulting almost cover has labels divisible by $`g=g_*/\gcd(g_*,L_N)`$ and at most $`CNg_*\sqrt{W_N}\le CNgW_N`$, proving the claim.

In this case (1) itself is impossible. Indeed the chain is diffuse under (1), and by [(11)](void.md#2-the-void-probability) it would miss a proportion at least $`e^{-2}-o(1)`$. The exceptional labels cover at most $`2\kappa<e^{-2}`$.

## 3. Additive energy and small changes to an almost cover

Use ordered additive energy

```math
E_+(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

Take any $`f_N\to\infty`$. Starting with any sequence $`|V|\le N`$ one may change $`o(N)`$ labels to obtain

```math
|V'|\le N,\qquad E_+(V')\ge N^3/f_N,\qquad
|p_N(V')-p_N(V)|=o(1).
```

Property (1) is also preserved in both directions. In fact insist that $`[m]`$ be included, with $`m=\lceil2N f_N^{-1/3}\rceil=o(N)`$. Add missing labels and, if needed, delete at most $`m`$ labels outside $`[m]`$ to respect the budget. The energy of $`[m]`$ is $`(2m^3+m)/3`$ by summing the squares of the triangular sum counts. The bound on the change in miss probability follows by the union bound, with denominator still $`N`$. The count in any single grid changes by $`o(N)`$ uniformly.

Consequently an inverse theorem assuming just this energy lower bound on an almost cover would imply the unrestricted inverse theorem. The construction preserves the common start. It does not supply an almost cover satisfying (1).

There is a distinction for an energy bound required on every list after at most $`\delta N`$ deletions, with $`\delta>0`$ fixed. Such a bound on $`V'`$ transfers to $`V`$ after at most $`\delta N/2`$ deletions. Indeed delete all added labels and any further labels deleted from $`V`$. The remaining part of $`V'`$ is contained in the corresponding part of $`V`$, and the energy is monotone. Thus adding $`o(N)`$ special labels cannot by itself impose that stronger condition on an arbitrary list.

## 4. Large energy on every large sublist

The almost covering hypothesis is important even with the stronger energy condition. Let $`f_N,W_N\to\infty`$. Choose integers $`k=k_N\to\infty`$ so slowly that $`k^4\le f_N`$, $`4^k\le W_N`$ and $`k\le\log N`$. Put $`L=\lfloor N/k\rfloor`$ and take

```math
V=\bigcup_{i=1}^k 4^i\{(i-1)L+1,\ldots,iL\}.
```

These are nested replacements of distinct original indices. There are $`kL\sim N`$ speeds of height at most $`NW_N`$. Each speed band $`[B,2B]`$ meets at most one part, proving (3). Diffuseness implies (1) for every list. For any fixed $`\epsilon>0`$, at most $`\epsilon N`$ members of $`g[CN]`$ are at most $`\epsilon Ng`$, and the rest lie in boundedly many dyadic bands.

For every $`U\subseteq V`$ write $`a_i`$ for the size in part $`i`$. Each part has a sumset of size at most $`2L`$, so

```math
E_+(U)\ge\sum_i\frac{a_i^4}{2L}
  \ge\frac{|U|^4}{2L k^3}.
```

For every fixed $`c>0`$ and large $`N`$ this exceeds $`N^3/f_N`$ for all $`|U|\ge cN`$. On the other hand $`E_+(V)=o(N^3)`$ for any diffuse list of at most $`N`$ labels. In a solution choose a largest entry and an entry on the other side at least half as large. The latter has $`o(N)`$ choices once the largest is fixed. There are at most $`N`$ choices of one further entry, determining the last.

In particular this example meets every fixed rank generalized arithmetic progression of volume $`O(N)`$ in $`o(N)`$ labels, uniformly at each fixed rank and volume bound. Otherwise the intersection has a sumset of size $`O(N)`$ and thus energy $`\gg N^3`$ by Cauchy–Schwarz. By (11) its miss probability is at least $`e^{-2}-o(1)`$. These estimates concern a relaxed problem without almost coverage.

For the opposite extreme of a list approximable up to arbitrarily small fractions by fixed finite unions of bounded rank progressions of volume $`O(N)`$ each, [the progression theorem](../progressions/README.md) already rules out (1) for almost covers. Indeed that theorem gives, on a subsequence, a sublist of size $`\gg N`$ and energy $`o(N^3)`$. Choosing the approximation tolerance below half its density gives a positive fraction in a single fixed complexity progression, contradicting the sumset bound.
