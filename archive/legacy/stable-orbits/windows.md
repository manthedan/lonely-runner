# A lifted test at the narrower radii

[Main results and proof index](README.md)

Let $`B\to\infty`$ and use primes $`Q\in\mathcal P_B`$ in the notation of (2) of [Rate](rate.md). At width $`s=T/Q`$, use the center-pair measure $`\mathcal E_s`$ of [Common Factors, Projection](../common-factors/projection.md#1-windows-and-pair-integrals), and $`\nu_s`$ counting ordered individual pairs at distinct centers, with the same normalization $`s^{-2}dt`$. Denote their respective averages by

```math
\mathcal L=\frac1B\sum_{Q\in\mathcal P_B}\frac{\mathcal E_s}{Q},
  \qquad \nu=\frac1B\sum_{Q\in\mathcal P_B}\frac{\nu_s}{Q}.
```

Both have bounded mass. Take the set of primes

```math
\mathcal R=\{r: U\le r\le\exp(\exp(B/4))\},
  \qquad U\to\infty.
```

We use an event $`E(P)`$ at the narrow radius. There are three individual hits at distinct centers with labels $`z,w,x`$ and some prime $`r\in\mathcal R`$ satisfying

```math
r\ge P,\qquad \nu_r z>\nu_r w,\qquad
r\mid n_z,\qquad r\nmid D_{xz}.
```

Here and below $`\nu_r v`$ for a label means prime valuation. The pair counted by the measure is unrestricted.

**Lemma 2.** For every $`A>0`$ and $`P\ge16`$ we have

```math
\mathcal L(E(P))\ll_{A,C,T} (\log\log P)^{-A}. \tag{4}
```

Proof. Assume $`\log\log P\le B/4`$. At each $`Q`$ drop the irregularity event at $`Q`$ with $`\mathcal E_s`$-cost $`O(Q^{-1/100})`$ by [Common Factors, Windows (3)](../common-factors/windows.md#1-rare-level-patterns). Then at each center all labels have the same $`Q`$-level, and among at least three centers all but at most one are at the minimum level. Indeed a minimum and two strictly higher centers would violate regularity. Thus at least a third of the ordered center pairs use two minimum levels. For such pairs the projection cut $`e`$ in [Common Factors, Projection (5)](../common-factors/projection.md#3-exact-change-of-variables) retains all centers and all their hits. For the inverse mapping to width $`T`$, retain nonzero digit when $`e>0`$ and all digits otherwise. As in [Common Factors, Windows (6)](../common-factors/windows.md#2-averaging-over-the-later-primes) this costs a factor at most two and implies agreement at $`Q`$ for **any** individual representatives at these two centers.

Every witness for $`E(P)`$ gives a witness for $`F(P)`$ at width $`T`$, where $`F(P)`$ denotes the event of [Lemma 1](rate.md) with $`\delta=1/2`$. In fact the numerator divisibility in $`E(P)`$ says $`r\mid D_{zw}`$ by the strict inequality of levels. All three displacements are multiplied by $`Q`$, so this agreement and the nonagreement at the other pair persist. The new common displacement is at least $`Q\ge r^2`$. The test on the retained configuration is admissible in the projection identity since it only needs levels, centers and displacements.

Thus with $`J_Q`$ the agreement indicator at width $`T`$ using the same representatives across all primes,

```math
\frac1Q\mathcal E_s E(P)
  \ll Q^{-1-1/100}+\mathcal E_T[J_Q 1_{F(P)}].
```

Now $`\mathcal E_T(\sum_{Q\in\mathcal P_B}J_Q)^2\ll B^2`$ by [Common Factors, Comparison (2)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair). Also $`\mathcal E_T F(P)\ll_{A,C,T}(\log\log P)^{-2A}`$ by Lemma 1 and the tail bound $`\mathcal E_T\{X_T>A_*\}\ll_{C,T} A_*^{-3/4}`$ for the number $`X_T`$ of centers, from [Common Factors, Windows (1)](../common-factors/windows.md#1-rare-level-patterns). For instance use a cutoff $`X_T\le(\log\log P)^{4A}`$ and the exponent $`10A`$ in Lemma 1. Summing and applying Cauchy proves (4).

We will also use, for some absolute $`c>0`$ and every prime $`r\in\mathcal R`$,

```math
\mathcal L(\text{irregular at }r)\ll r^{-c}. \tag{5}
```

This is [Last Prime, Average (9)](../last-prime/average.md#2-irregularity) for the first average. Its proof works for arbitrary $`B\to\infty`$ in the stated range. Indeed at enlarged widths $`rs`$ the upper bound $`\log r\le e^{B/4}`$ still puts $`\log\log(Q/r)`$ between $`B/2`$ and $`2B`$, so the same grouping by dyadic denominators uses a bounded number of blocks.
