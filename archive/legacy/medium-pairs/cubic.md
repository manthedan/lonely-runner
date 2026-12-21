# The sparse cubic with a height condition on only some pairs

[Statement](README.md) · [Discarded hits](discarded.md)

Use (4) of the statement and (5) of [the discarded-hit calculation](discarded.md), with its partition adjusted once as in §1 there. Such a change is allowed at the list reduction, before taking any joint laws. Keep its notation, in particular $`W=A\sqcup R`$, the two winning counts $`X,Z`$ from $`R,A`$ and the limiting means $`x,a,w=x+r,u=a+s`$. Put $`M=X+Z`$, $`m=x+a`$. We prove in the limiting law that

```math
\mathbb E(M)_3\le (w+u)^3-6(m-1)_+(w+u-m),\qquad
(M)_j=M(M-1)\cdots(M-j+1). \tag{13}
```

## 1. At least two positions in the remainder

Give each ordered triple of distinct winners at $`M\ge3`$ the score $`\min(1,k/(M-2))`$ for fixed $`k\ge8`$. Write $`T_k`$ for the sum over such triples with at least two positions in $`R`$, taking zero for $`M<3`$. Define

```math
F(t,h)=(t+h)^3-t^3-6(t-1)_+ h.
```

We claim, for each fixed enclosing cutoff $`K`$,

```math
\limsup \mathbb E[1_{\{M\le K\}}T_k]
  \le x^3+3x^2a+F(m,r)+s(3w^2-6(x-1)_+). \tag{14}
```

First assume every label of $`W`$ wins at a fixed positive fraction of its numerators. Use [the two restoration scores](../axis-pairs/restoration.md#3-two-restoration-scores) with $`R,A`$ in the roles of the shifted and axis lists there. Explicitly, add to $`T_k`$ the scores on hits at three different centers, in every order, given by

* one discarded hit from $`Y`$ and two winners of which at least one is from $`R`$, with score $`\min(1,2/(M-2))`$,
* one discarded hit from $`V_0`$ and two winners from $`R`$, with score $`\min(1,2/X)`$ when $`Z\le B_0 X`$, zero otherwise.

Here $`B_0\ge1`$ is fixed. Both rules require $`M\ge3`$. The total expectation of these three scores **without** the cutoff $`K`$ is at most

```math
w^3+3w^2 u+o(1). \tag{15}
```

We prove (15) below. The rest of the argument for (14) is the algebra of the cited restoration proof, using [our (7)](discarded.md#1-separating-the-two-lists-at-shared-centers) in place of its (6). In detail, the first added count is at least $`6Y(X-2+\min(Z,1))`$, with negative values replaceable by zero. The second equals $`6V_0(X-1)_+`$ on the indicated event, and removing the event from this expression would increase its mean by $`O(1/B_0)`$ since $`\mathbb E[V_0 Z]=O(1)`$. By the marked distinct-center formula,

```math
\mathbb E[Y(X-1)]=rx+o(1),\qquad
\mathbb E[YZ]=ra+o(1),\qquad
\mathbb E[V_0 X]=sx+o(1).
```

Subtracting the two lower bounds from (15) and then letting $`B_0\to\infty`$ gives the upper bound

```math
w^3+3w^2 u-6r(m-1)_++3r a^2-6s(x-1)_+.
```

Expansion gives (14).

Remove the positive winning fraction assumption by deleting labels winning at fewer than a fraction $`\delta>0`$ of their numerators and electing afresh. The probability of a deleted winning hit is at most $`2\delta`$. New winners at those centers have shorter intervals, hence each component mean changes by at most $`4\delta`$. All hypotheses, including (6) of [the discarded-hit calculation](discarded.md), persist on restrictions. For fixed $`K`$ the original truncated count costs at most $`2K^3\delta`$ on the exceptional times. Otherwise it is bounded by the new untruncated count. At fixed new winner means the right side of (14) is nondecreasing in both raw means as long as they dominate the corresponding winner means. This follows by expanding $`F`$ in $`h`$, and using $`w^2\ge x^2\ge2(x-1)_+`$. Thus one may restore the original raw means in the upper bound. Pass first to limits at each $`\delta`$ and then let $`\delta\downarrow0`$. This proves (14) without requiring uniform integrability of the cubic.

## 2. Proof of the raw estimate (15)

Use only the four disjoint products $`R^3`$ and the three placements of $`R,R,A`$. On each ordered triple the three score rules are mutually exclusive at any time, and each is at most one. Their weights at fixed $`k,B_0`$ are at most a constant times the usual [three-winner and one-discarded weights](../one-high-step/centered.md#4-scores-with-one-discarded-hit), since in the last rule $`M\le(1+B_0)X`$. All estimates below apply to the actual weighted scores.

Perform the [discarded numerator cut](../long-paths/reduction.md#1-a-score-with-small-pair-loads) at $`K_*=\lceil\exp((\log\log N)^3)\rceil`$. Its cost is $`o(1)`$. The discarded label and any one winner have a constant pointwise completion cap in each such rule. The load through two retained hits after the cut is $`O_{k,B_0}(K_*)`$, since at most $`K_*`$ discarded labels occur at any other center. At winner triples alone the pointwise cap is fixed.

For a winner triple select a pair containing a position in $`R`$. For a score with one discarded hit select that hit and a winner in $`R`$. In both cases a selected pair has a fixed cap and belongs in one order to $`R\times W`$. By (4) and the distinct-center probability bound $`4/N^2`$ we may omit scores for which this pair has height at most $`N^b`$, losing $`o(1)`$. Every remaining triple has

```math
D_*=\max(v_1,v_2,v_3)/\gcd(v_1,v_2,v_3)>N^b.
```

This step uses no bound on the number of small-height pairs in $`A^2`$.

We give the details of the application of [the central reduction](../long-paths/reduction.md#2-the-central-score) so as to specify which height and load bounds are needed.

1. Charge first the dyadic products with one faster speed and then the triples with unequal pair gcds as in that reduction. Use the uncut families of labels within the four products for the two upper bounds, keeping the numerator cut and ignoring the omission based on the selected pair. The [fast-speed proof](../triple-heights/fast.md) works with its bands intersected with either list, and [the gcd proof](../triple-heights/gcd.md) allows these product restrictions. In both proofs replace the absolute constants in the cap by constants depending on $`k,B_0`$. The paired majorants still have single-pair integral at most $`4/N^2`$ since each score is at most one. Their bounds on sums over pairs change only by fixed factors, as the score is at most $`\min(1,C_{k,B_0}/M)`$ when positive. This gives the charge $`8/N^3`$ per ordered triple in the two disjoint classes, plus $`o(1)`$ in total. Send the exponent of the two cuts slowly to zero. On the remaining triples the two largest speeds agree up to subpowers, each pair gcd divided by the triple gcd is subpower, and all pair heights are $`D_* N^{-o(1)}`$.
2. With $`h`$ the height of a chosen shortest primitive relation, take a large fixed $`L`$. For $`h>LN`$ use [the single-triple Fourier estimate](../short-relations/README.md#2-the-contribution-of-a-triple) with arbitrarily small fixed excess in its constant by increasing $`L`$. For $`h\le LN`$ all coefficients are nonzero by the preceding height bounds. Charge the nonzero numerator levels by [the slice estimate](../triple-heights/central.md#1-a-slice-estimate). The error $`O_L(1/(ND_*))`$ sums to $`o(1)`$. Each ordered triple throughout has now been charged at most once at the rate $`8/N^3`$ up to these errors, so the total main charge is bounded by (15).
3. It remains to prove vanishing on the central levels, where the same relation holds on the numerators. For each pair discard displacements smaller than $`H/(N K_*^2)`$ in absolute value in the normalization of [the displacement calculation](../long-paths/reduction.md#3-weights-and-displacements). This costs $`O_{k,B_0}(1/K_*)`$. Multiply the integrated scores by a sufficiently small fixed constant times $`N^2`$ to obtain weights at most $`1/h`$. The absolute coefficients are $`hN^{o(1)}`$ uniformly. At a fixed pair with gcd equal to $`d_0`$ times the triple gcd, writing $`c_3`$ for the opposite coefficient, the sum of weights over completions with $`l\mid c_3/d_0`$ is $`O_{k,B_0}(K_*/l)`$. Indeed that divisor must divide the nonzero pair displacement. Summing over $`d_0=N^{o(1)}`$ possibilities gives the unnormalized divisor bound $`N^{o(1)}/l`$ as well, using $`\gcd(l,d_0)\le d_0`$. Thus [the weighted theorem](../ordered-slots/README.md#1-weighted-triples) and [the choice of exponent](../return-pairs/threshold.md) give weight $`o(N^2)`$ for $`h\ge N^\lambda`$ at every fixed $`\lambda>0`$. We are left with $`h=N^{o(1)}`$.
4. Split by the retention pattern only now. With one discarded label, both pairs containing it have constant load, as do all pairs for the all-winner pattern. The normalized divisor estimates in the previous step have the allowed logarithmic loss for [paths of short relations](../freeze/README.md#1-the-setting), since $`K_*=\exp(O((\log\log N)^3))`$. Each participating pair height exceeds $`N^{2.6}`$. This removes $`\log h\ge(\log N)^{1/3000}`$. For smaller growing coefficients use [the last part of the restoration argument](../one-high-step/centered.md#4-scores-with-one-discarded-hit), including its preceding all-winner calculation. The scores on these central levels, after division by a fixed constant, are dominated by the same restoration rules in the same full list. In particular the sum over possible completion centers of the maximum weight at each is bounded at a pair of winners. The fixed positive retention hypothesis is in force. The special divisor used earlier in that reference is only needed to reach this range. Finally each bounded equation has $`o(N^2)`$ solutions by $`E(W)=o(N^3)`$ and Cauchy–Schwarz.

Let the Fourier excess go to zero. This proves (15).

## 3. The products using at least two grid labels

Use the cutoff $`M\le K`$ on the remaining products. For $`A^3`$ the total is bounded by

```math
a^3+F(a,s)+o(1)
```

in upper limit. Indeed the count of occupied centers within $`A`$ alone is at most $`M`$ and all global winners from $`A`$ still win there. Its own election changes the mean by $`o(1)`$ by (6) of [the discarded-hit calculation](discarded.md). Apply [the sparse grid estimate](../grid-blocks/scores.md#4-the-two-consequences) at this cutoff to the list $`A`$ alone, with the large-pair input given by [the two-grid estimate](../two-grids/README.md#1-the-estimate).

For each ordering of $`A,A,R`$ the upper bound is $`a^2x+o(1)`$. To see this, keep the **full** election in $`W`$. Use the expected score and product of single means as measures on these role lists. Pair projections of the score are $`O_K(N^{-2})`$ per atom. The [first two rectangle estimates](../grid-blocks/scores.md#2-one-outside-position) hold by restriction. For the third, apply the same two-grid estimate assigning the two $`A`$ labels to their grids. The full winner masks are nonincreasing in the divisibility order, and total score is bounded by the cutoff. Use [localization](../grid-blocks/local.md#2-three-tests-on-rectangles) on the union of the lists. Every fixed block has $`o(N)`$ labels in $`R`$, since two labels in the block have height at most $`N^{1+o(1)}`$ and (4) applies within $`R`$. Its internal score therefore costs $`o(1)`$ by a pair projection. This gives the claimed bound.

## 4. Combining the excesses

By (14) and §3 the excess over $`m^3`$ of the truncated expected score in upper limit is at most

```math
F(m,r)+s(3w^2-6(x-1)_+)+F(a,s).
```

For $`f(t)=t^2-2(t-1)_+`$ we have $`f(x)+f(a)\le f(m)`$ when $`m=x+a\le2`$. Indeed split each term exceeding one into a unit and the remainder, then maximize the sum of squares with parts at most one. Hence

```math
\begin{aligned}
  s(3w^2-6(x-1)_+)+F(a,s)
  &=3s(f(x)+f(a)+2xr+r^2)+3a s^2+s^3\\
  &\le F(m,r+s)-F(m,r).
\end{aligned}
```

Thus for every fixed $`K,k`$ the expectation of $`1_{\{M\le K\}}(M)_2\min(k,(M-2)_+)`$ has upper limit at most $`m^3+F(m,r+s)`$. Take the limiting law and then increase first $`K`$ and then $`k`$ to obtain (13).
