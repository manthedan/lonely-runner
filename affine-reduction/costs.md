# Computing the transverse width

[Main results and proof index](README.md)

## 1. Tight families and winning centers

Let $`V=V_N`$ be a list of at most $`N`$ distinct positive integer speeds. Write $`V=S\sqcup W`$, and let $`S`$ be the disjoint union of finitely or countably many parts $`U_i`$. For each part take a presentation with horizontal basis $`B_i`$, row $`a_i`$ and offsets $`h_i`$. We use the [colored hypotheses](../colored-factors/README.md#1-presentations) on every fixed finite subsystem, including noncomparability on every subsequence. One can use countably many offsets by imposing the hypotheses on every fixed prefix, with the horizontal data unchanged.

For each label in $`U_i`$ assign one representation

```math
v=\frac{a_i B_i j+h_i^T k}{s},\quad
j\in\mathbb Z^{d_i},\quad k\text{ integral of finite support},
  \quad s\in\mathbb N.
```

For an integer $`C\ge1`$ use just the first $`C`$ offsets where available, with $`|B_i j|+|k|\le C,\ s\le C`$. Denote the set of all possible positive integers so represented by $`\mathcal R_i(C)`$. Use $`S_C`$ for labels assigned such representations with $`i\le C`$. We assume

```math
\lim_{C\to\infty}\limsup_N |S\setminus S_C|/N=0. \tag{1}
```

If one starts with tight membership in windows, assign the first available representation in order of increasing cutoff. A fixed representation in two different ways within one part must have the same rational index $`(j,k)/s`$ eventually, by clearing bounded denominators and using absence of bounded scaled relations.

Partition $`S=L\sqcup A`$ into the [linear and transverse labels](phases.md#2-how-many-rows-can-point-in-one-direction) according to these assignments. Write $`L_i=L\cap U_i`$, $`L^{(C)}=L\cap S_C`$ and $`A^{(C)}=A\cap S_C`$.

At each center $`n/v`$ on the unit circle elect the smallest speed of $`V`$ having that center. Let $`\omega_v`$ be the fraction of the $`v`$ centers won by $`v`$ and put

```math
M_V(E)=\frac2N\sum_{v\in E}\omega_v.
```

At radius $`\lambda/N`$ the expected number of winning hits from $`E`$ is $`\lambda M_V(E)`$. If a label hits, the winner at that center also hits. The following additional hypothesis will be used only for comparison with the full election and for the applications with a remainder,

```math
|W\cap\mathcal R_i(C)|=o_{i,C}(N)
  \quad\text{for every fixed }i,C. \tag{2}
```

## 2. Comparing elections by varying the radius

Use the independent torus model of [the fixed-window comparison](phases.md#1-a-fixed-window) for $`S_C`$, clearing denominators. Combine the tests of $`A^{(C)}`$ on each direction as in [the torus inequality](torus.md), and let $`R_C`$ be the sum of their combined widths at radius $`1/N`$. Then, for each fixed $`C`$ and all sufficiently large $`N`$,

```math
M_V(A^{(C)})\le R_C\le 2|A^{(C)}|/N. \tag{3}
```

Under (2) we have also

```math
\limsup_N (R_C-M_V(A))\le0. \tag{4}
```

In particular by (1) and (3)–(4) the difference $`R_C-M_V(A)`$ tends to zero in the successive limits $`N\to\infty`$, $`C\to\infty`$.

**Proof.** First take one transverse direction at fixed $`C`$. Its rows are positive integer multiples $`m`$ of a primitive form, with every $`m=o(N)`$ uniformly by [the multiplier bound](phases.md#2-how-many-rows-can-point-in-one-direction). The tests on its phase $`y`$ are $`\|m y\|\le\lambda/N`$.
 For $`0<\lambda\le1`$ two arcs at different centers of multipliers $`m,m'`$ are disjoint for large $`N`$. Their centers have distance at least $`1/(mm')`$ and the sum of their half-lengths is at most $`(m+m')/(Nmm')`$. At a common center only the smallest multiplier is needed. Thus the width of this direction is exactly $`\lambda`$ times its width at radius $`1/N`$.

Moreover this combined width is precisely the mass at that radius of the election within this direction alone, in the original integer list. Indeed, after dividing all multipliers by their common gcd, the original speeds are the resulting multipliers times a single positive integer, by Bézout. This integer times uniform time is uniform. Dividing the multipliers by their common gcd also leaves the width unchanged, by invariance of uniform measure under multiplication by the gcd. The disjoint-center argument applies equally to the divided multipliers. The full list can only remove winners from this internal election, proving (3).

Now assume (2). Let $`E`$ be the event that some label of $`A^{(C)}`$ hits at radius $`\lambda/N`$. Distinct directions are pairwise independent in the torus model, since any pair of nonproportional forms pushes Haar measure to Haar measure on two circles. The [comparison](phases.md#1-a-fixed-window) and the first two inclusion-exclusion terms therefore give

```math
\Pr(E)\ge\lambda R_C-\lambda^2 R_C^2/2-o(1). \tag{5}
```

Every hit counted here in the original system is covered by a winner from $`A`$, $`L`$ or $`W`$.

* The probability of a hit by any winner from $`A`$ is at most $`\lambda M_V(A)`$.
* The probability of $`E`$ and any hit from $`L`$ is at most $`4\lambda^2+o(1)`$. Indeed use $`L^{(D)}`$ first with $`D\ge C`$ fixed. In the independent model each transverse label has hit probability $`2\lambda/N`$ given all the linear phases. Apply the union bound over $`A^{(C)}`$ and then over $`L^{(D)}`$. By (1) the error from omitting the other linear labels tends to zero after $`D\to\infty`$.
* For $`W`$ use its count $`X_W`$ of hits won in the full list. By the [conditional first moment](../colored-factors/README.md#3-outside-counts) under (2),

```math
\Pr(E,\ X_W>0)\le \mathbb E[1_E X_W]
  =\Pr(E)\lambda M_V(W)+o(1)\le4\lambda^2+o(1).
```

Here $`E`$ is a fixed-window observation with index colors and bounded levels as in the comparison. One may take subsequences on which the means converge. The passage to expectations uses the uniform second moment of winner counts, as in [the averaged first moment](../averaged-shifts/application.md#1-average-first-and-second-moments).

Combining with (5), and using $`R_C\le2`$, gives $`\limsup_N(R_C-M_V(A))\le10\lambda`$. The comparison only needed each fixed $`\lambda>0`$. Letting it decrease to zero proves (4).

## 3. The miss probability

Use $`p_N(E)`$ for the miss probability at radius $`1/N`$ on a list $`E`$. We obtain

```math
p_N(S)\ge\Psi\big(p_N(L),M_V(A)\big)-o(1) \tag{6}
```

under (2), and the same inequality with $`2|A|/N`$ replacing $`M_V(A)`$ without (2).

In fact fix $`C`$ first, and use the miss of $`L^{(C)}`$ as the horizontal event in [the torus inequality](torus.md#3-small-transverse-widths). The maximal transverse width is $`o(1)`$ by the multiplier bound. Comparing both miss probabilities to the original system gives

```math
p_N(S_C)\ge\Psi(p_N(L^{(C)}),R_C)-o(1).
```

Since $`p_N(L^{(C)})\ge p_N(L)`$, use (4) and continuity and monotonicity of $`\Psi`$. Without (2) use $`R_C\le2|A|/N`$. On the left the error in replacing $`S_C`$ by $`S`$ is at most $`2|S\setminus S_C|/N`$. Let $`C\to\infty`$.
