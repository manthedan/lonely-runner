# Three rational directions at an arbitrary return scale

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a set $`V`$ of distinct positive integers write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\text{ for all }v\in V\big)
```

with uniform time and distance to the nearest integer. Call a sequence of lists almost covering if $`p_N(V)\to0`$. We study what happens when many speeds return close to the starting point at one time $`\theta`$. Both $`\theta`$ and the rational approximants below may vary with $`N`$.

## 1. Three directions

Suppose $`|V|\le N`$ and $`p_N(V)\to0`$. There is no height restriction. Take any $`X\to\infty`$, with no lower bound on its rate of growth. Call a speed near if $`\|v\theta\|\le1/(NX)`$.

**Theorem.** Suppose three rationals $`r_1,r_2,r_3`$ are given and all but at most $`(1/4+o(1))N`$ speeds satisfy

```math
vr_i=\operatorname{round}(v\theta),\qquad
|v(\theta-r_i)|\le1/(NX) \quad\text{for some }i.
```

There exist an almost-covering sublist $`W\subseteq V`$ and an index $`i`$, possibly depending on $`N`$, such that

```math
vr_i=\operatorname{round}(v\theta)
  \quad\text{for every near }v\in W.
```

This includes near rows originally outside the three groups. The speeds outside the hypothesis are unrestricted apart from the list bounds.

At polynomial height the [two-direction theorem](../period-two/two.md) allows $`(1/2-\epsilon)N`$ unrestricted speeds for two rationals. Our proof for three uses a mixed moment argument and requires fewer unrestricted speeds. The result also holds in the following weighted form for three groups of positive density.

For a list $`S`$ denote by $`M(S)`$ the sum of lengths of the intervals at its rational centers $`n/v`$, keeping the longest interval at each actual center. Thus $`M(S)`$ is monotone under inclusion, and $`M(S)\le 2|S|/N`$.

**Weighted theorem.** With the same assumptions on $`V,\theta,X`$, take distinct rationals $`r_i`$ and disjoint groups $`U_i\subseteq V`$, each of size $`\gg N`$. Suppose

```math
|v(\theta-r_i)|\le1/(NX),\qquad
\operatorname{den}(vr_i)\le N^{o(1)}
  \quad(v\in U_i).
```

Here $`\operatorname{den}`$ is the positive reduced denominator and the bound is uniform. Either of the following suffices for the same conclusion.

* $`M(V\setminus\bigcup_i U_i)\le 1/2-\epsilon`$ for a fixed $`\epsilon>0`$.
* $`M(V\setminus\bigcup_i U_i)\le 1/2+o(1)`$, and at least two of the $`U_i`$ have subsets $`U'_i`$ of size $`\gg N`$ with

```math
\sum_{v\in U'_i} \log\operatorname{den}(vr_i)=o(N\log X).
```

By [fixed height, Theorem 1](../fixed-height/README.md), any almost cover admits an almost-covering sublist which, on dividing by its common divisor $`g`$, has height at most $`N^C`$ for an absolute $`C`$. Keep $`N`$ unchanged, restrict all groups to this sublist and replace $`\theta,r_i`$ by $`g\theta,g r_i`$. This preserves every tested product, and the sublist conclusion pulls back. The transformation preserves $`M`$ on each surviving set, since the retained count before division is the pullback of that after division by $`t\mapsto gt`$. Thus the outside mass and outside cardinality cannot increase.

The ordinary theorem follows from the weighted one and this normalization. Indeed if repeated directions are merged, or some original group is $`o(N)`$, the two-direction theorem applies on that subsequence, allowing its two rationals to agree. Otherwise use the second option with exact integral values, for which the sum of logarithms vanishes. These subsequence arguments suffice by minimizing the missed probability over all admissible choices of the sublist and the index at each $`N`$.

## 2. Preparing the lists

We prove the weighted theorem, first normalizing as above. Take subsequences so the sizes of the surviving groups and any indicated subsets have limits after division by $`N`$. Drop each group reduced to $`o(N)`$ rows from the list at a coverage cost of $`o(1)`$. Use only the remaining indices for the preparation that follows. If any group or indicated subset has fallen to $`o(N)`$ rows then the normalized list has at most $`(1-\delta)N`$ rows for some fixed $`\delta>0`$, since the original group or subset had size $`\gg N`$. We will need the logarithmic hypothesis only if there is no such loss.

Set $`s_i=\operatorname{den}(r_i)`$, $`B_i=\max U_i`$ and

```math
D_i(v)=\max(\operatorname{den}(vr_i),v/B_i).
```

Each $`s_i`$ is polynomially bounded because $`s_i\mid v\operatorname{den}(vr_i)`$ on $`U_i`$. Distinct directions give

```math
\operatorname{lcm}(s_i,s_j)\ge\tfrac12 NX\min(B_i,B_j)
\tag{1}
```

by bounding $`|r_i-r_j|`$ from above and below.

As in [Two directions §1](../period-two/two.md#1-preparation), put $`R=N^\eta`$ and $`Q=N^{\eta^2}`$ with $`\eta\downarrow0`$ sufficiently slowly. Choose so that $`Q`$ dominates all given denominator bounds on the groups, $`\log N`$ and divisor counts throughout each fixed polynomial range, and so that deleting $`o(N)`$ speeds suffices to give

```math
D_i(v)\le Q\quad\text{or}\quad D_i(v)>R
```

simultaneously on the remaining list. Indeed use arbitrarily many disjoint bands with successive candidate exponents related by squaring. The largest exponent tends slowly to zero while the smallest can still satisfy the stated requirements by the divisor bound and the original $`N^{o(1)}`$ hypothesis. Average the total number of occurrences in a band over those choices. This deletion costs $`o(1)`$ in coverage.

On the remaining list take $`W_i=\{v:D_i(v)\le Q\}`$, with $`V_0`$ all other speeds. Keep the original values of $`B_i`$. A speed satisfying $`D_i(v),D_j(v)\le R`$ would give

```math
\operatorname{lcm}(s_i,s_j)\le v D_i(v) D_j(v)
  \le R^3 \min(B_i,B_j),
```

contrary to (1). Thus $`W_i`$ are disjoint, the full $`U_i`$ survive inside them and $`D_i(v)>R`$ off $`W_i`$. If $`v\in W_i`$ is near, then

```math
|vr_i-\operatorname{round}(v\theta)|\le (Q+1)/(NX)<1/Q.
```

By the denominator bound this forces equality with the nearest integer. It remains to show $`\min_i p_N(W_i)\to0`$.

## 3. Applying the mixed moments

Supply empty lists $`W_i`$ for any missing indices. For the mixed moment estimates only, give each empty list $`B_i=1`$ and a dummy rational with distinct prime denominator between $`N^{C+3}`$ and $`2N^{C+3}`$. Such primes exist for large $`N`$ and give the required lcm bounds and $`D_i(v)>R`$ for every surviving row. Empty lists have missed probability one.

Write $`C_i`$ for the count retaining the longest interval at each actual center in $`W_i`$ and $`Z`$ for that in $`V_0`$. The [mixed moment estimates](triple.md) give all the hypotheses of the [surplus lemma](scalar.md#1-hypotheses-and-notation), using limits

```math
\gamma_i=\lim 2|W_i|/N,\qquad
\mu_i=\lim M(W_i),\qquad
\beta=\lim M(V_0)
```

along subsequences. For an empty list replace the zero $`\gamma_i`$ by a small positive number, say $`\delta/4`$, using the slack from the lost rows. Indeed the four lists together almost cover, $`\sum\gamma_i+\beta\le2`$, and $`M(V_0)\le M(V\setminus\bigcup_i U_i)`$. If all three missed probabilities stayed bounded below, the lemma would require its [exception (2)](scalar.md#1-hypotheses-and-notation). Thus

```math
\beta=\tfrac12,\qquad \gamma_i=\mu_i=\tfrac12,\qquad
\int (C_i-1)_+(C_j-1)_+=o(1)\quad(i\ne j).
```

This requires $`\sum_i\gamma_i+\beta=2`$, ruling out any of the losses of positive density noted in Section 2. Only the second alternative of the weighted theorem remains, with both indicated subsets still of size $`\gg N`$.

Take the two indicated subsets $`U'_i,U'_j`$, and on each take the analogous retained count $`C'_i,C'_j`$. On $`U'_i`$ the loss of total mass due to retention tends to zero, since this loss is monotone under inclusion and tends to zero on $`W_i`$. The [packing gap](../torus-lines/packing.md#1-statement) applied at any fixed positive total length less than both one and $`\liminf 2|U'_i|/N`$ gives

```math
\int(C'_i-1)_+\gg1.
```

Indeed the raw excess is monotone under enlargement and the loss in passing to the retained excess is at most the mass discarded. By the second moment bound and Cauchy the event $`G_i=\{C'_i\ge2\}`$ has measure bounded below. The same holds at $`j`$.

Use the [logarithmic moment and tail estimates](../period-two/spectral.md#1-a-logarithmic-moment) on the indicators of these events. For $`Y=X^{1/6}`$ the squared Fourier mass outside

```math
\operatorname{den}(n r_i)\le Y,\qquad |n|\le N B_i Y
```

is $`o(1)`$, since the logarithmic sum on $`U'_i`$ is $`o(N\log X)`$. Likewise at $`j`$. The two frequency ranges intersect only at zero. Indeed for a nonzero common frequency we would have

```math
\operatorname{lcm}(s_i,s_j)\le |n|Y^2\le N\min(B_i,B_j)Y^3,
```

contrary to (1). By Parseval and Cauchy,

```math
|G_i\cap G_j|=|G_i||G_j|+o(1)\gg1.
```

The retained counts increase pointwise with the list because each center contributes the longest available interval. This positive intersection contradicts the vanishing pair excess above, proving the theorem.

## 4. Proof map and checks

* [Mixed moments](triple.md) uses a divisibility estimate to bound the mass at shared centers before expanding both retention masks. Frequency separation then permits tests with two bounded count functions and one count, or a bounded count function and two counts.
* [The surplus lemma](scalar.md) uses asymmetric clipping and two Cauchy inequalities to bound the portion of a joint miss that the fourth list can cover. The scalar restrictions exclude every case except equal masses, which Section 3 handles by packing and frequency separation.
* [Finite checks](check_bounds.py) verify the endpoint comparisons and test the center and probability inequalities on small examples. The proofs are independent of the checks.

Run from this directory with Python 3.10 or later.

```sh
python3 -IB check_bounds.py
```
