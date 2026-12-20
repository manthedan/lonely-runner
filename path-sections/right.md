# The right vertices

[Main results and proof index](README.md)

Use the graph of [Theorem 2](README.md#2-the-high-degree-case).

## 1. The degree range

We first show

```math
t\le (6\beta-1)/8,\qquad z:=\beta-2t\ge .08. \tag{6}
```

Suppose the first inequality fails. Use the given selected pairs at rows as in [Active Lifts, Normalization §3](../active-lifts/normalize.md#3-the-comparison-for-four-edges). Recall why the comparison there applies. The prime labels, row spacing, degrees, fixed-label bounds and exclusion (3) are already given, with $`t>0`$ here. The estimates in [Prime Paths, Bins](../prime-paths/bins.md) on projecting to coarse intervals use these counts and $`P/Y`$ saving a power. They give either

```math
\delta=\theta=\rho_0,\quad 0\le\rho_0\le t,
  \qquad\text{or}\qquad
\delta=0,\quad \rho_0=\beta-2t,\quad 0\le\theta\le\rho_0.
```

In the latter case $`\rho_0<(1-2\beta)/4\le1/8`$. Thus $`t,\rho_0<1/3`$ and the cited four-edge proof applies, using its actual two margins (4) before any further lower bounds. With $`w\le\rho_0`$ the respective margins in the first case are at least $`1-4t`$ and $`4-k-2t`$, both positive. In the second they are at least

```math
1-6\beta+8t>0,\qquad
4-k-5\beta+8t>3-k+\beta>0.
```

Here the last sign follows from $`k+\beta\le3.34`$ and $`\beta\ge1/4`$. Strict positivity of both contradicts the pair exclusion as in that proof. This gives the first inequality in (6), and then $`z\ge(1-2\beta)/4\ge .08`$.

## 2. Cells with many labels

Use the [paired systems](../active-lifts/systems.md#1-the-vertices). In system $`(r,p)`$ each right vertex has a fixed representative $`v`$ whose multiples $`pv,rv`$ are within $`\lesssim1/Y`$ on the circle of its two bin centers. For each cell $`C`$ of an equal partition of width comparable to $`1/X`$ and center $`v_C`$, put

```math
D_C=\#\{p:\ p v_C\text{ is within } B/Y
\text{ of an original chosen bin center}\},
```

ranging over primes in the common label range. The slack $`B=P^{o(1)}`$ can be taken as large as needed to include the system equations and a prescribed subpower neighborhood of each cell. We have nonnegative errors $`E_C`$ with

```math
D_C\lesssim P^z+E_C,\qquad
\sum_C E_C^2\lesssim RP^2. \tag{7}
```

Indeed take on the circle a sum $`f`$ of nonnegative smooth bumps on the bins at scale $`1/Y`$ enlarged by sufficient subpower factors. Use translates and dilates of one fixed smooth bump, of value at least one throughout the required neighborhoods. Thus $`\int f,\int f^2\lesssim R/Y`$ by bin spacing. The sum $`H(v)=\sum_p f(pv)`$ has mean $`\lesssim RP/Y\lesssim P^z`$, and

```math
\int |H-\textstyle\int H|^2\lesssim PR/Y.
```

For this last bound argue as in [Threshold Cubics, Lift §1](../threshold-cubics/lift.md#1-two-bounds-by-orthogonality). Smoothness permits cutting the Fourier series at a fixed sufficiently large power of $`P`$ with arbitrarily small power errors. Every nonzero frequency in the sum then has only subpower many possible divisors $`p`$, giving the estimate by Cauchy and Parseval. As $`H\ge D_C`$ throughout $`C`$, (7) follows by averaging over cells.

## 3. Keeping the ordinary sizes

For any fixed $`\epsilon>0`$ discard right vertices in cells with $`D_C>P^{z+\epsilon}`$. These vertices together, counting systems, number $`\lesssim RP^2`$. Indeed each cell supplies $`\lesssim D_C^2`$ vertices by the local bound in Systems and the choices of two labels. Use (7) on the discarded cells.

We claim that the discarded vertices cannot supply $`\gtrsim RP^3`$ edges of the selected paired systems. We use here the [high-degree argument of Path Repetitions](../path-repetitions/alternative.md#1-parameters), whose hypotheses hold since $`k+c\beta\le3+.34c`$ for $`c\ge1`$. Recall its comparisons, also for any restriction retaining $`\gtrsim RP^3`$ selected edges.

After regularization we have left count $`\asymp_* P^l`$ per system and degrees $`\asymp_*P^j,\asymp_*P^\rho`$ on the two sides. Put $`J=j+\rho`$. The left count satisfies $`l\le k`$ and the left degree has $`j\ge1-2t`$ by (A1). As in [§§2 and 4 there](../path-repetitions/alternative.md#2-excluding-a-single-plane-per-pair), the four-step path exponent satisfies

```math
G=2J-l\le u:=3+\beta-k. \tag{8}
```

Indeed a single plane per endpoint pair cannot carry a subpower fraction of the paths, and in rank three triangulation bounds the count by $`\lesssim P^6/T`$. This uses the given pair exclusion or assignment bound on the same sequence.

If there were $`\gtrsim RP^3`$ edges in the discarded part, the improved aggregate bound on its right count gives $`\rho\ge1`$. Then

```math
G-u\ge 1-\beta-4t=2z-(3\beta-1)>0
```

by (6), impossible. Thus for each fixed $`\epsilon`$ we can keep the full exponent of edges with $`D_C\le P^{z+\epsilon}`$. By diagonal selection with $`\epsilon\downarrow0`$ sufficiently slowly we retain $`\gtrsim RP^3`$ edges with

```math
D_C\lesssim P^z \tag{9}
```

at every remaining right vertex. The initial supply is given by [Active Lifts, Dense §1](../active-lifts/dense.md#1-paired-edges-at-full-count) as used in Path Repetitions. We regularize the retained edges again. This still gives (8), and $`\rho\ge1-\beta+2t`$ by (A1), so

```math
u\ge G\ge4-2\beta-k,\qquad \beta\ge1/3.
```

The slack in (7) needed below can be fixed before this selection. For a path the right representative on its first leg is within $`\lesssim1/X`$ of the first path label times the lifted endpoint, by (7) of Systems. Fixing the original endpoint $`x`$, the system prime $`p`$ and the integer digit $`d\bmod p`$ of the lift fixes the lifted endpoint to within $`\lesssim1/T`$ of $`(x+d)/p`$. Thus any two paths with the same projected path and the same $`p,d`$ there have their first right representatives within $`\lesssim1/X`$ of one another, with losses from the original data only. Use enough slack that **all** their auxiliary primes $`r`$ are counted at the cell of any one of these representatives. By (9) they have at most $`\lesssim P^z`$ choices of $`r`$.
