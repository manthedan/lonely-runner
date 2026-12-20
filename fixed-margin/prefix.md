# Choosing a shortest counterexample

[Main result](README.md#2-graph-formulation)

## 1. The length of the labels

Suppose [Lemma 2](README.md#2-graph-formulation) fails. Fix an admissible occupancy saving $`c>0`$, a fixed upper bound $`X\le H^C`$ enlarging $`C`$ as needed, and a fixed positive lower bound for the limiting exponent of $`\ell`$. Along a sequence of counterexamples choose the least possible limiting exponent of $`P`$ to base $`H`$, with these bounds. It exists by diagonal selection. Indeed take one sufficiently late member of each of a sequence approaching the infimum, with the subpower losses bounded by powers tending to zero and $`H\to\infty`$. To avoid a constant in diagonalizing (2) we impose it with right side exactly $`K Q U H^{-c}`$, decreasing $`c`$ once at the outset. Further selections retain the same bound. We may pass to subsequences and use limiting exponents for all comparisons.

Give the row $`x`$ an edge labeled $`p`$ to bin $`y`$ if using this label on that row. Keep $`\asymp_*\ell`$ edges per row. Use real representatives in $`[0,1)`$ and the branch $`I`$ given by

```math
p x-y=I+O(H^{o(1)}/Y),\qquad I\in\mathbb Z.
```

Take **any** restriction retaining $`\gtrsim K\ell`$ edges. The [repeated multiplier count](../joint-large-values/paths.md#2-repeated-multiplier-choices) gives scales $`R,B\ge1`$ for row and bin divisors with $`S=P/(R B)`$ growing by a fixed power. For every fixed positive integer $`k`$, putting $`D=R S^k`$, the three ratios

```math
K/(D^2 B^k),\qquad K D/(R^2 X B^k),\qquad D^2/(R X)
\tag{3}
```

cannot all save fixed powers.

This uses only the graph data. Drop rows of degree below a sufficiently small subpower times $`\ell`$, then round down to a common degree. We retain $`\asymp_* K`$ rows and the graph assumptions, with the same $`\ell`$ up to subpowers. The cited count up to its (13) uses the spacing, (2), polynomial scales, label size and bin count, with $`P'=P`$. Its recovery condition $`D/X=o(1)`$ follows if the third ratio saves a power since $`D\ge R`$ up to subpowers.

If $`S\lesssim H^{.49}`$ take the first $`k`$ with $`D\ge\sqrt K H^{.001}`$. It is bounded, so may be fixed on a subsequence. Since $`R\le P\le\sqrt K`$ we have $`D\le\sqrt K S H^{.001}`$. The second and third ratios of (3) are bounded by

```math
\frac{\sqrt K S H^{.001}}{X/K},
  \qquad \frac{S^2 H^{.002}}{X/K}
```

respectively. These and the first ratio save powers, a contradiction.

If $`S`$ has exponent above $`.49`$ but $`S\lesssim\sqrt K/P\le H^{.65}`$, use $`k=3`$. The three ratios are at most, up to subpowers,

```math
\frac{K}{P^2 S^4},\qquad
  \frac{S^3}{X/K},\qquad
  \frac{S^3}{P(X/K)}.
```

In the last use $`R S^6\le P S^5`$ and $`P^2 S^2\lesssim K`$. All save fixed powers.

In the remaining case $`S P/\sqrt K`$ grows by a power. Take $`k=2`$ so that the first ratio saves a power and the third is $`P^2/K`$ times the second. Hence

```math
R^3 B^4\lesssim P^2 K/X.
```

In particular

```math
P\gtrsim H^{1-\sigma/2},\qquad RB\lesssim H^{\sigma/3}.
\tag{4}
```

The product $`R B`$ bounds up to subpowers the divisor of any common row or bin feature throughout the chosen restriction. Here a row feature means one divisor assigned per row dividing all its labels. A bin feature requires one divisor per bin dividing all its labels, together with agreement of their branches modulo that divisor. More precisely if either kind has all divisors at least $`G`$, then $`RB\gtrsim G`$. This follows from the largest-divisor rule as in [the common feature argument](../threshold-cubics/graph.md#2-no-large-common-feature).

## 2. An averaged projection bound

We need a bound at an intermediate scale. On the circle let $`\mathcal A`$ be $`\lesssim J`$ points spaced by $`\gtrsim1/T`$, with $`J,T`$ polynomially bounded. At each point use all positive integer multipliers $`a\asymp_* A`$ in a fixed common range. Count point-multiplier incidences by their output in bins of width $`\asymp_* A/T`$ from an equal partition. For the counts $`m_z`$,

```math
\sum_z m_z^2\lesssim J A^2(1+JA/T). \tag{5}
```

We assume $`A\ge1`$ with $`A/T`$ saving a fixed power.

Use a sum $`f`$ of nonnegative smooth bumps centered at $`\mathcal A`$ with widths $`\asymp_*1/T`$, at least one on intervals large enough for the following bound throughout each bin.

```math
m_z\le\sum_a \sum_{j\bmod a} f((u+j)/a)
  \quad(u\in z).
```

Indeed if a point maps into this bin under $`a`$, one inverse branch of $`u`$ is within the bin width divided by $`a`$ of the point. We have $`\int f,\int f^2\lesssim J/T`$ by spacing. With common scaled smooth bumps we can truncate the Fourier sums below at any sufficiently large fixed polynomial range with negligible error by rapid decay. By Parseval,

```math
\begin{aligned}
  \sum_z m_z^2
  &\lesssim \frac{T}{A}\sum_k
    \left|\sum_a a\,\widehat f(a k)\right|^2\\
  &\lesssim \frac{T}{A}
    \left(A^4 J^2/T^2+A^3 J/T\right).
\end{aligned}
```

The first term uses $`k=0`$. For the second use Cauchy over $`a`$ and then the divisor bound on $`ak\ne0`$. This proves (5).

For later use, if $`JA/T\lesssim1`$ and $`m_{az}`$ are the separate counts for each $`a`$, then

```math
\sum_{a,z} m_{az}^2\lesssim J A. \tag{6}
```

Indeed omit the sum over $`a`$ inside the absolute value, summing instead outside. This removes a factor $`A`$ from both terms in parentheses.

## 3. Putting a small divisor last

Suppose a restriction with $`\gtrsim K\ell`$ edges admits at each edge a divisor $`d\asymp D`$ of the label $`p`$, with $`D`$ growing by a fixed power and $`d\le P^{.005}`$. Choose one per edge. Write $`p=a d`$ and $`A=P/D`$. Apply the two-layer version of [Smooth Paths §2](../smooth-paths/README.md#2-choosing-one-factor-to-repeat), with intermediate bins of width comparable to $`A/X`$ containing $`a x`$.

To spell out the matching data, keep common dyadic ranges of $`a,d`$ by restriction at subpower cost. There are $`\gtrsim K\ell`$ initial paths with at most $`\lesssim\ell`$ paths per row, and each layer has the stated bounds on degrees at a fixed label and branch. The terminal layer consists of the original bins. Thus, using the cited vertex and edge multiplicity selection and pruning, we obtain successive forward and reverse degree scales $`L_i,U_i`$ ($`i=1,2`$), with

```math
L_1 L_2\gtrsim\ell,\qquad U_1 U_2\gtrsim P^2/\ell,
```

and all surviving degrees of the indicated orders up to subpowers. In particular $`\asymp_* K`$ rows survive.

The left side of (5) for the original rows at scale $`A`$ is at least $`\gtrsim K L_1 U_1`$, by counting the surviving first-layer edges by their endpoints. Since $`K A/X\lesssim1`$, we obtain

```math
L_1 U_1\lesssim A^2,\qquad
L_2 U_2\gtrsim D^2.
```

If $`L_2`$ grows by a positive power, take $`j=2`$ in Smooth Paths. The two displayed estimates there in (3) hold, using also the product bound over both layers. Apply [§§3–7](../smooth-paths/README.md#3-frequent-divisors-and-common-copies) to get a contradiction. The required small-step condition is only on the **last** label, with the role of $`M`$ there played by $`P`$. Indeed the frequency selection and normalizations take the first product $`a`$ arbitrary of its indicated size. In selecting the repetition length, $`P\le\sqrt K`$ and $`K^3/X^2\le H^{-1+2\sigma}`$ allow $`\epsilon=7/10`$ there. The adjusted repeated scale grows by a fixed power and is at most $`\lesssim D\le H^{.005}`$, within $`H^{\epsilon/100}`$ as required. The spacing and endpoint hypothesis (2) are the same. Thus no information on the prime factors of $`a`$ is needed.

If $`L_2\lesssim1`$, we have $`L_1\gtrsim\ell`$. The number of surviving intermediate bins is $`\lesssim K\ell^2/A^2`$, since every terminal bin has at most $`\lesssim D^2`$ incoming edges by label and branch counting and each remaining intermediate bin has a successor. At each surviving row, $`\gtrsim\ell`$ distinct multipliers $`a\asymp_* A`$ lead to these intermediate bins. This gives the original graph with label scale $`A`$ of strictly smaller limiting exponent. It still satisfies (1) by (4) and $`D\le P^{.005}`$. The row set only decreased, so (2) still holds. This contradicts minimality.

For each fixed $`0<\xi<.002`$, the edges for which the part of $`p`$ supported on primes $`\le P^{.002}`$ exceeds $`P^\xi`$ are therefore fewer than $`K\ell`$ by a fixed power. Otherwise multiply those prime factors successively up to the first product above $`P^\xi`$ and select a common dyadic range for these divisors. This was just excluded. Send $`\xi`$ to zero sufficiently slowly, discarding the indicated edges at negligible cost. In the remaining graph every label satisfies

```math
\prod_{\substack{l^{\,a}\parallel p\\ l\ {\mathrm{prime}},\
l\le P^{.002}}} l^a\lesssim1. \tag{7}
```

We retain $`\asymp_* K`$ rows of degrees $`\asymp_*\ell`$ by dropping rows with too few surviving edges.

## 4. The number of labels per row

We claim that in this graph

```math
1\lesssim P/\ell\le P^{10\sigma}. \tag{8}
```

First, no restriction retaining $`\gtrsim K\ell`$ edges can have a common feature in the sense of §1 with all divisors growing by a fixed power. Indeed every such divisor would exceed $`P^{.002}`$ by (7), contradicting (4). This also gives the sum estimate at the end of [Threshold Graph §2](../threshold-cubics/graph.md#2-no-large-common-feature), by choosing one maximizing feature at each vertex.

Suppose $`P/\ell>P^{10\sigma}`$ on a subsequence. Apply the [three-edge path argument in §§3–5](../threshold-cubics/graph.md#3-three-edges) of the same chapter. Use $`L=P,\ h=K/P^2,\ N=XP/K`$, so $`Y=N h`$ and $`X=Y P`$. We verify the changes in exponents. By (4)

```math
K\le P^{3+4\sigma},\qquad X/K\ge P^{2-2\sigma},
  \qquad h\le P^{1+4\sigma},\qquad P^3/N\le P^{2\sigma}
```

for large $`H`$. The degree and branch conditions for that argument hold by the present graph and feature estimates. The path multiplicity and rank-two projection steps use $`P/Y`$ and $`P^3/X`$ saving powers, both ensured here. The rank-one and rank-three ratios are bounded up to subpowers by

```math
h\ell/P^2\le P^{-6\sigma},\qquad
\ell P^2/N\le P^{-8\sigma}.
```

For the mixed estimate there, $`K'=h\ell^2`$, $`W\lesssim h P\ell`$, so

```math
\frac{\sqrt{K K'}\, W^2}{X Y}
  \lesssim \frac{h P^2\ell^3}{N^2}
  \le P^{-22\sigma}.
```

Also $`W\lesssim K`$ and $`W/Y`$ saves a fixed power. The replacement of the first row uses only the feature estimate, the spacing, (2), these comparisons and $`P/\ell`$ growing by a fixed power. Hence the same contradiction proves (8).
