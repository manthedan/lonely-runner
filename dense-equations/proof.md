# Accounting for the bounded equations

[Main results and proof index](README.md)

Suppose $`V\subset[1,N^{C_*}]`$ for a fixed $`C_*`$, with $`|V|\le N`$, $`p_N(V)\to0`$ and

```math
\#\{(x,y)\in V^2:H(x,y)\le N^{\beta-\eta_N}\}=o(N^2)
  \quad\text{for some }\eta_N\downarrow0. \tag{1}
```

Use the notation of the [theorem](README.md). We prove that, along a subsequence, a fixed primitive equation $`ax+by+cz=0`$ with $`abc\ne0`$ has $`\gg N^2`$ solutions on which all three heights exceed $`N^{\beta-\eta_N}`$.

## 1. Retention and the raw surplus

At each rational center $`n/v`$ modulo one keep the interval supplied by the least speed with that center. It contains all the others there. Write $`\alpha_v`$ for the fraction of its $`v`$ centers at which $`v`$ is kept. Restrict $`V`$ to the list $`U`$ of speeds with $`\alpha_v\ge d`$ for a small **fixed** $`d>0`$. Then $`p_N(U)\le2d+o(1)`$, since the total measure of the removed winning intervals is at most $`2d`$. Recompute retention on $`U`$. Each of its fractions is still at least $`d`$.

Use the [capped score](../long-paths/reduction.md#1-a-score-with-small-pair-loads) for ordered triples at three different centers, with $`X`$ the number of retained hits at a given time. For three retained hits the score is $`\min(1,8/(X-2))`$, for one discarded and two retained hits it is $`\min(1,2/(X-2))`$, and otherwise it is zero. Let $`W=2|U|/N`$. The sum of the integrated scores is at least

```math
W^3+1/80-O(d)-o(1). \tag{2}
```

Indeed (1) implies the required sparsity of pairs of height $`O(N)`$ on this list. The [two shifts](../short-relations/moments.md#applying-the-shifts) are available since the retained mean is at least $`1-2d-o(1)`$. The errors in the integer inequalities at a zero count are bounded absolutely, and each event that one count vanishes has probability at most $`4d+o(1)`$. All pair estimates and the [calculation restoring discarded hits](../short-relations/moments.md#raw-triples) still apply. This is the [sublist observation](../mixed-triples/README.md#2-choosing-a-sublist-in-an-almost-cover-argument). Fix $`d`$ sufficiently small to leave at least $`1/100-o(1)`$ surplus in (2).

## 2. The scores left after removing large coefficients

Apply [§§1–4 of the long-path reduction](../long-paths/reduction.md#1-a-score-with-small-pair-loads) to $`U`$, starting from (2). Only the initial lower bound there uses almost coverage. For clarity we record the bookkeeping and the properties needed below.

* Truncate discarded hits at numerator gcd $`K=\lceil\exp((\log\log N)^3)\rceil`$, and remove triples with a specified pair of low height, choosing a pair containing the discarded label when there is one. These losses are $`o(1)`$ by (1) and polynomial speed height. In this step there is a constant pointwise bound at the chosen pair.
* Remove the products of bands with one fast label and the triples with a large relative pair gcd as in [central extraction](../long-paths/reduction.md#2-the-central-score). For surviving triples write $`G=\gcd(x,y,z)`$ and $`u_z=\gcd(x,y)/G`$ with cyclic analogues. We have $`u_i=N^{o(1)}`$ and **all three** pair heights are $`\ge N^{\beta-o(1)}`$ by (5) there.
* Choose one shortest relation in the sup norm per ordered triple. Remove triples with $`h=\max(|a|,|b|,|c|)>LN`$ and hits off the central level $`a n_x+b n_y+c n_z=0`$ for the other triples, where $`n_v`$ is the nearest integer to $`vt`$. The charges in these last two bullets combined are at most $`W^3+1/320+o(1)`$, using the same fixed $`L`$ as in the cited argument. In particular $`1/100-1/320>0`$. The remaining equations are primitive and all three coefficients are nonzero.
* Apply the [lower displacement truncation](../long-paths/reduction.md#3-weights-and-displacements), losing $`o(1)`$. Put $`w=N^2\int S(t)\,dt`$ per triple, with $`S`$ the surviving score divided by a sufficiently large fixed constant. We have

```math
\sum w\gg N^2,\qquad w\le 1/h,\qquad
\sum_{z:m\mid(c/u_z)}w(x,y,z)\ll K/m\quad(m\ge1), \tag{3}
```

and both analogous divisor bounds. Finally the [positive-power estimate](../long-paths/reduction.md#4-removing-fixed-positive-powers-of-n) removes weight $`o(N^2)`$ for $`h\ge N^\lambda`$ for each fixed $`\lambda>0`$. Taking $`\lambda\downarrow0`$ sufficiently slowly, retain only $`h=N^{o(1)}`$. These steps use no bound on additive energy.

Split $`S`$ by the four possible retention patterns before using the remaining estimates. For one discarded hit, permute the positions so that $`x`$ is discarded. The pointwise completion bounds at $`x,y`$ and $`x,z`$ are absolute, hence the corresponding weights have bounded pair sums by the different-center probability bound $`4/N^2`$. Also at $`y,z`$ the sum over different centers of $`x`$ of the **maximum** score at each such center is bounded by an absolute constant. Indeed there are at most $`X-2`$ centers and the original score for each is at most $`2/(X-2)`$. For three retained hits all three pairs have absolute pointwise completion bounds. Every restriction only decreases these upper bounds.

## 3. The remaining sizes

For any sequence $`b_N\to\infty`$ the weight left in §2 with $`h>b_N`$ is $`o(N^2)`$.

Indeed, fix one pattern. Where

```math
(\log N)^{1/2000}\le\log h=o(\log N),
```

apply [Paths with unequal pair gcds](../freeze/README.md#1-the-setting) with $`\epsilon=1/2000`$ and $`\nu=1/2`$. Here (3) gives the opposite divisor condition on **normalized** coefficients, and we have just checked the two absolute pair bounds. We apply the result to this full range and absorb fixed factors by rescaling.

For $`\log h\le(\log N)^{1/2000}`$, keep only $`h>b_N`$. For three retained hits apply [Small relations at three distinct centers](../rescaled-triples/README.md#1-statement). For one discarded hit apply [Three different centers with one discarded hit](../mixed-triples/README.md#1-result) with the list $`U`$ and its recomputed fractions. This is where we use the fixed lower bound $`d`$. The scores obey the central equation and the pointwise bounds by §2. These estimates give $`o(N^2)`$ in each case, as claimed.

Thus for some fixed $`B`$ there is weight $`\gg N^2`$ with $`h\le B`$ on a subsequence. Otherwise all fixed cutoffs would give $`o(N^2)`$ and a sufficiently slowly increasing cutoff would give the same, contradicting the preceding assertion and (3). One primitive equation carries $`\gg N^2`$ weight along a further subsequence. It has at least that many solutions since $`w\le1`$. For this equation a fixed pair determines its completion, so (1) removes only $`o(N^2)`$ solutions in the union over all three pairs. This proves the assertion.

If $`E(A)=o(N^3)`$ for $`A\subset V`$, even the **total** weight from §2 on triples meeting $`A`$ is $`o(N^2)`$. For every fixed cutoff use the [mixed energy estimate](README.md#3-additive-consequences) and the finite number of equations. Let the cutoff grow sufficiently slowly, then apply the bound above on the rest. This assertion concerns the surviving central weights after the stated deletions.
