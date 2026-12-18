# From individual rational approximations to a common direction

[Main results and proof index](README.md)

Use the hypotheses and notation of [Theorem 1](README.md#1-results). For each speed let the near test mean that some reduced $`a/d`$ satisfies

```math
|v\psi-a/d|\le1/(NX),\qquad d\le Q. \tag{1}
```

This rational is unique when present by spacing. Assume at most $`bN`$ failures, allowing the full $`b`$ for now.

## 1. Preparation

By [polynomial normalization](../fixed-height/README.md), take a sublist still almost covering whose speeds after division by their gcd $`a_0`$ are at most $`N^{C_0}`$ for a fixed $`C_0`$. Use these divided speeds with angle $`a_0\psi`$, retaining the names $`V,\psi`$. The original phases are unchanged. In the second setting the progression hypothesis is inherited by multiplying progressions back, so use [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to ensure also that

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
  \quad\text{for every fixed }L>0.
```

Choose $`A\ge Q`$, $`Y\to\infty`$ satisfying

```math
\log A+\log\log N=o(\log Y),\qquad
(\log Y)^2=o(\log X), \tag{2}
```

so that only $`o(N)`$ speeds have an approximation $`|v\psi-a/d|\le N^{-9/10}`$ with reduced denominator $`A<d\le Y`$. Here are details. Let

```math
M_0=\log(3Q)+\log\log N.
```

By hypothesis $`M_0=o(\sqrt{\log X})`$. Choose integers $`J\to\infty`$ so slowly that $`J^{J+1}M_0=o(\sqrt{\log X})`$. Use

```math
\log A=J^i M_0,\qquad \log Y=J^{i+1}M_0
  \quad(1\le i\le J),
```

rounding both cutoffs down. These disjoint denominator windows have a common upper bound $`N^{o(1)}`$, so spacing ensures at most one such rational per speed over all windows. Choose a least populated window, satisfying (2), and discard its labels.

Record the approximations with $`d\le A`$ and error at most $`N^{-9/10}`$. Choose $`H`$ among $`\lfloor X^{1/2}Y^{4j}\rfloor`$ with $`j\ge1`$ and $`H\le X^{3/4}`$, taking one at which only $`o(N)`$ recorded speeds have

```math
1/(NHY)<|v\psi-a/d|\le Y/(NH).
```

There are arbitrarily many choices by (2), with disjoint windows. Discard these labels. All discards in these two steps together cost $`o(1)`$ in covered measure.

Let the core consist of all remaining recorded speeds with error at most $`1/(NHY)`$, writing their approximants as $`a_v/d_v`$. It contains every near label retained through normalization and pruning, since $`HY\le X`$ eventually. The remaining speeds form $`W_0`$, called far, and satisfy

```math
|v\psi-a/d|>Y/(NH)\quad(1\le d\le Y),\qquad
\beta_0=2|W_0|/N\le2b. \tag{3}
```

## 2. Conditional comparison at two times

Use independent uniform $`t`$ modulo one and integer $`0\le m<H`$. At $`T=t+m\psi`$ replace the core tests by

```math
\|vt+m a_v/d_v\|\le1/N.
```

The probability of any discrepancy is $`O(1/Y)`$ by translation of the intervals and summing over the speeds. This also holds after any fixed displacement of $`t`$.

Write $`F(t,m)`$ for the event that all the replaced tests miss. At each fixed $`t`$ it is the avoidance of a collection of congruence tests on $`m`$ of moduli at most $`A`$. Indeed a hit in any row specifies a subset of residues modulo $`d_v`$. The same holds for

```math
F_u=F(t,m)\cap F(t+u,m).
```

Let $`Z_u`$ indicate that some real interval for a speed of $`W_0`$ contains both $`T`$ and $`T+u`$, with one common lift of the center. We claim that uniformly for $`0\le u\le4/N`$,

```math
\Pr(F_u,\ Z_u=1)\le(\beta_0-S(u))\Pr(F_u)+o(1),\qquad
S(u)=\sum_{v\in W_0}\min(vu,2/N). \tag{4}
```

Such a common interval is detected at $`T+u/2`$ by the contracted phase radius $`(1-Nvu/2)_+/N`$, up to null sets. Round positive contractions upward to multiples $`c`$ of $`1/M`$ for a fixed large integer $`M`$, and within each bin enlarge to $`1/N'`$ with $`N'=\lfloor N/c\rfloor`$. Retain at every real center only the interval of the smallest speed in this bin. The resulting count $`C`$ detects the enlarged hits, has mean at most $`2/N'`$ per label and has bounded second moment by [the distinct-center bound](../short-relations/moments.md#1-two-nearby-times). Its winning masks are the ones required by [the far frequency estimate](../period-grid/far.md).

Apply that estimate with $`H^*=H`$ and $`N'`$ in place of $`N`$. Condition (3) remains true with the smaller lower bound $`Y/(N'H)`$, and $`N'\asymp_M N`$. We have $`Y\le H^{1/2}`$ and the cutoff $`B_{\mathrm{freq}}=\exp(\sqrt{(\log A)(\log Y)})`$ has $`\log A=o(\log B_{\mathrm{freq}})`$ and $`\log(2B_{\mathrm{freq}})=o(\log Y)`$ by (2). Thus [the weighted congruence estimate (3)](congruence.md#3-a-weighted-version) applies to $`F_u`$ and $`C(\,\cdot+u/2)`$, since $`(\log A)^2=o(\log H)`$. In particular

```math
\Pr(F_u,\ C(T+u/2)>0)\le\Pr(F_u)\int C+o(1).
```

Sum over the bins. The total of the means is at most $`\beta_0-S(u)+O(1/M+1/N)`$. The argument holds for every sequence of $`u`$ and bins, so letting $`M\to\infty`$ gives (4) uniformly.

We claim $`\Pr(F)\to0`$. If it stays bounded below on a subsequence, then $`\beta_0\ge1-o(1)`$ by (4) at zero, since $`F`$ implies a far hit up to probability $`o(1)`$ by almost coverage and the core replacement. Thus there are at most $`(1/2+o(1))N`$ core speeds. The actual time $`T`$ is uniform, so $`\Pr(F)`$ equals their ordinary missed measure up to $`o(1)`$.

In the general setting it follows that $`\Pr(F)\ge p_*-o(1)`$ for the absolute $`p_*`$ in [the uniform comparison lemma](../uniform-turnover/transfer.md#1-a-common-comparison). That lemma with $`E=F`$, time $`T`$, and translations of $`t`$ keeping $`m`$ fixed now gives a contradiction by (4).

In the second setting the pruned core gives $`\liminf\Pr(F)\ge1/2-\log(3/2)>.0945`$ by [the uncovered length estimate (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority). Use [the seventeen-time comparison](../return-primes/transfer.md#3-several-nearby-times) starting with the departure and arrival counts. Its required common interval estimate is (4), and its remaining inputs are the lower bound $`.0945`$, the pruned pair count, uniformity of $`T`$, translation of both miss events by shifting $`t`$ and $`\beta_0\le1.00046`$. The argument applies with $`F`$ depending on the integer shift as well since the translation keeps that shift fixed. It gives the same contradiction. This proves the claim.

## 3. The lift and the denominator

By [the congruence estimate (2)](congruence.md#1-the-estimate), the core tests still almost cover when $`m`$ is uniform on the full period $`L=\operatorname{lcm}(1,\ldots,A)`$. Take an independent uniform $`x\in[0,1)`$ and replace $`t`$ by $`t+x\psi`$. The tests become

```math
\left\|vt+(m+x)a_v/d_v\right\|\le1/N
```

at total probability cost $`O(1/(HY))`$. With $`y=(m+x)/L`$ uniform modulo one these are integral forms

```math
vt+(L a_v/d_v)y.
```

By [the common-start theorem on a torus](../torus-lines/README.md#the-direction-that-almost-covers), one direction alone still almost covers. Take those speeds, for which $`a_v/(d_v v)`$ is one common rational. The resulting forms have the same miss probability as their speeds on the circle, by uniformity of the first coordinate after conditioning on $`y`$ and translating $`t`$.

Undo the initial division of speeds, dividing the common rational by $`a_0`$. Denote the resulting original speeds by $`W`$ and the rational by $`r`$. We have

```math
p_N(W)\to0,\qquad
|v(\psi-r)|\le1/(NX^{1/2}),\qquad
\operatorname{den}(vr)\le A\quad (v\in W) \tag{5}
```

in the original coordinates. The denominator here is at most $`Q`$ for every near label in $`W`$, and $`vr`$ is its exact approximant in (1) by uniqueness. Also $`|W|\ge m_0`$ eventually, using the rank parameter $`m_0`$ of [the statement](README.md#1-results), so $`|\psi-r|\le1/(BNX^{1/2})`$ with $`B`$ the original $`m_0`$th smallest speed.

For the stronger denominator estimate, let $`R`$ be the lcm of the positive integers each having at most $`bN`$ nonmultiples in $`W`$. Then

```math
R\mid C G
```

for some fixed integer $`C`$. Indeed apply [the simultaneous restrictions](../uniform-turnover/simultaneous.md#1-combining-the-conditions) or [their version in the second setting](../near-half/simultaneous.md#2-all-divisors) to $`W`$. Thus $`R/\gcd(R,j!)`$ occurs on at least $`m_0`$ speeds of $`V`$ for some fixed $`j`$ and all large $`N`$, by contradiction along $`j\to\infty`$.
 The lcm of all divisors occurring on at least $`m_0`$ speeds of $`V`$ is a bounded integer multiple of $`G`$ by [the uniform ratio bound](../uniform-turnover/simultaneous.md#2-uniform-ratios) or [the second version](../near-half/simultaneous.md#3-bounded-ratios). This proves the divisibility after including the fixed $`j!`$ and taking a factorial to absorb bounded multipliers.

Write $`s=\operatorname{den}(r)`$. Every prime power $`p^i\mid s`$ with $`p^i\nmid R`$ has more than $`bN`$ nonmultiples in $`W`$. Sum $`\log p`$ once for each such failure. A given speed $`v`$ is charged at most $`\log\operatorname{den}(vr)`$ by the valuation formula for $`s/\gcd(s,v)`$. We obtain

```math
bN\log\operatorname{den}(Rr)
  \le\sum_{v\in W}\log\operatorname{den}(vr)\le N\log A.
```

Under the stronger hypothesis of at most $`(b-\epsilon)N`$ failures in (1), each prime power considered has more than $`\epsilon N`$ nonmultiples among the near labels of $`W`$. Summing on these labels alone gives

```math
\epsilon N\log\operatorname{den}(Rr)\le N\log Q.
```

Since $`\operatorname{den}(G r)\le C\operatorname{den}(Rr)`$, this proves the two claimed bounds.
