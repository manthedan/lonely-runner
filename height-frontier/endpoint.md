# From individual hits to explicit constants

[Main results and proof index](README.md)

Use the hypotheses of [the triple-height theorem](../triple-heights/README.md). First apply [the polynomial height reduction](../fixed-height/README.md), which retains an almost covering sublist after division by a common gcd. Use the ordered scores of [the raw surplus construction](../triple-heights/central.md). We first bound the upper tail of these scores, then give a normalization with explicit absolute constants.

## 1. Which displacements are possible?

For each triple write $`G=\gcd(x,y,z)`$, choose a shortest relation $`ax+by+cz=0`$ consistently under permutations, and let $`h`$ be its sup norm. Write $`D=\max(x,y,z)/G`$ and $`H(x,y)=\max(x,y)/\gcd(x,y)`$. Take fixed $`0<\epsilon\le 2^{-13}`$. Throughout the tail

```math
D>N^{\beta_*-\epsilon},\qquad \beta_*=\frac{11366405}{4097082},
```

the remaining hits are central, meaning their numerators $`m_x,m_y,m_z`$ satisfy $`a m_x+b m_y+c m_z=0`$. They are at three different centers. Arrange mixed triples with the discarded label first as in the construction. We work before random coloring.

Use the [individual displacement reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds). In particular at the first two positions put

```math
u=\gcd(x,y)/G,\qquad R=H(x,y)/N,\qquad
n=\frac{|x m_y-y m_x|}{\gcd(x,y)}=|k| f,\qquad f=|c|/u,
```

where $`u\mid c`$, $`k`$ is a nonzero integer and $`1\le n\le2R`$. Delete individual hits with displacement below the corresponding $`R N^{-\xi}`$ at any of the three pairs, with $`\xi\to0`$ slowly enough to absorb the third pair loss. This costs $`o(N^2)`$ in normalized weight, equivalently $`o(1)`$ in expected score for any fixed normalization constant. The remaining weights meet the hypotheses of [the weighted bound](../height-cap/README.md#2-a-weighted-bound-and-proof-map). In particular the three coefficient magnitudes have exponent $`\alpha=[h]`$ and all three pair heights have exponent $`\mu=[D]`$ on any large family with limiting exponents. Hence

```math
[f]=\alpha,\qquad [|k|]=\mu-1-\alpha.
```

On every such family in this tail, the weighted bound and [the last segment of the frontier](frontier.md) give

```math
\beta_*-\epsilon\le\mu\le\beta_*,\qquad
0\le1-\alpha\le1.063(\beta_*-\mu).
```

By the prime estimates of [§1 there](frontier.md#1-varying-the-number-of-rows), $`|c|=p s_c`$ with $`p`$ prime. If all three cofactor exponents are positive then

```math
[s_c]\le (2\alpha+1-\mu)/2,\qquad [p]\ge(\mu-1)/2.
```

Otherwise $`[s_c]\le1-\alpha`$ and $`[p]\ge2\alpha-1`$. Thus $`[p]>0.887`$, $`[s_c]<0.113`$ and $`p`$ survives in $`f`$ since $`[u]=0`$. Also

```math
0.774<\beta_*-\epsilon-2\le\mu-1-\alpha
  \le\beta_*-2+0.063\epsilon<0.775.
```

All numerical inequalities used as cutoffs have strict margins. Consequently after a further deletion of $`o(N^2)`$ weight, every remaining displacement meets the [divisor lemma](divisors.md) with

```math
I=[1-1.065\epsilon,\,1+0.005\epsilon].
```

Indeed a fixed positive fraction violating any test would give a large family on a subsequence after dyadic restriction, contradicting the limiting inequalities. We can also assume $`2R\le N^2`$ by the upper bound on $`\mu`$.

## 2. The two ways of charging a pair

At fixed first and second labels the normalized weight of any set of central hits is bounded by the number of eligible $`n`$ divided by $`2R`$. Applying the divisor lemma with $`X=2R`$ and summing gives

```math
\sum_{D>N^{\beta_*-\epsilon}} w\le(T(\epsilon)+o(1))N^2. \tag{1}
```

This holds for the original raw weights, and also with the normalization in §3.

For explicit constants, return to the expected scores before multiplying by $`N^2/C_0`$. At fixed first two labels the pointwise score over third labels after reordering is at most eight. In fact if the first hit is retained only all-retained scores occur, with total at most eight. If discarded, the three possible original placements each contribute at most two. A positive score always requires the given pair to hit at different centers.

For a fixed pair, the probability mass of these two raw hits at absolute displacement $`n\ge1`$ is a nonincreasing function of $`n`$. This follows from the centered interval overlap on the signed displacement lattice, counting both signs and the common number of lifts. The sum over positive displacements is at most $`4/N^2`$ by [the nonzero-displacement calculation](../short-relations/moments.md#1-two-nearby-times). The divisor lemma bounds the eligible count in **every prefix** up to $`2R`$ by $`T(\epsilon)+o(1)`$ times the prefix length, with uniform error. Partial summation therefore bounds the probability of an eligible pair hit by $`4(T(\epsilon)+o(1))/N^2`$. Summing over the ordered pairs, the total expected score lost to the upper tail is at most

```math
\boxed{\displaystyle 32 T(\epsilon)+o(1).} \tag{2}
```

All these upper bounds apply to individual hit contributions decreased by arbitrary factors in $`[0,1]`$.

## 3. Keeping track of the absolute score

We make two modifications to [the raw proof](../triple-heights/central.md) to keep its constants explicit.

**Turnovers.** Let $`X`$ count retained hits, $`Y`$ discarded hits, $`M=\mathbb E X`$ and $`W=\mathbb E(X+Y)=2|V|/N`$. As in [the two-displacement calculation](../short-relations/moments.md#4-two-displacements), retain the least speed at each rational center. The score for three retained labels at different centers is $`\min(1,8/(X-2))`$ and for one discarded and two retained it is $`\min(1,2/(X-2))`$. Positive scores require $`X\ge3`$. Use the same two integer inequalities (6) and (7) there with turnover parameters

```math
s=\frac{21}{100},\qquad r=\frac{83}{200}.
```

These are available since $`M\ge1-o(1)`$. For $`T_8(X)=X(X-1)\min((X-2)_+,8)`$ the two expectations give

```math
\begin{aligned}
  \mathbb E T_8(X)
  &\ge \frac{22}3 M^2-\frac{68}3 M+\frac{68}3
    +(4-M)s-\frac{11}2s^2+(4+M)r-\frac{41}6r^2-o(1)\\
  &=6M^2-18M+20+\frac43\left(M-\frac{2677}{1600}\right)^2
    +\frac{9461}{640000}-o(1).
\end{aligned}
```

The mixed term contributes at least $`6(M-1)(W-M)-o(1)`$ as in the same calculation. Since

```math
6M^2-18M+20+6(M-1)(W-M)-W^3
  =(2-W)(W^2+2W+10-6M)\ge0,
```

the initial score is at least $`W^3+9461/640000-o(1)`$.

**A residual on nonzero levels.** Follow [the raw proof, §§2–3](../triple-heights/central.md) through the mixed truncation, the three disjoint baseline removals and the exceptional pair deletion. These use precisely the same pointwise scores. The baseline charged is $`8/N^3`$ per ordered triple removed in the three steps, plus $`o(1)`$ in aggregate. On each remaining ordered triple, before reordering, separate the zero level $`a m_x+b m_y+c m_z=0`$ and the other levels.

The expected score on the zero level is at most $`8/(N^2h)`$. Indeed the cross product with $`(x,y,z)/G`$ gives $`k(a,b,c)`$, $`1\le |k|\le2D/(Nh)`$, allowing at most $`4D/(Nh)`$ choices. Each has probability at most $`2/(ND)`$ by the lift count in [the short relation estimate](../short-relations/README.md#2-the-contribution-of-a-triple).

For the other levels the [slice estimate](../triple-heights/central.md#1-a-slice-estimate) gives the explicit upper bound

```math
\frac8{N^3}+\frac{12h}{N^2D}
\ \le\ \frac8{N^3}+\frac{24}{N^2h}. \tag{3}
```

To see the constants, on a line of fixed nonzero integer level the slice kernel in that proof is nonnegative, unimodal and bounded by two. Its sum on a unit mesh after rescaling is at most the integral plus two. This follows by integrating over superlevel intervals, each of which contains at most its length plus one mesh points. There are at most $`6h/N`$ nonzero integer levels since their absolute values are at most $`3h/N`$. The sum of the integrals divided by $`ND`$ is at most $`8/N^3`$ as in the slice proof. The mesh errors contribute at most $`(6h/N)\cdot2/(ND)`$. Finally $`h^2\le2D`$ by [the elementary kernel basis argument](../triple-heights/README.md#2-proof). The estimate is valid even when $`h/N`$ grows.

Charge up to $`8/N^3`$ of expected score on nonzero levels of each remaining ordered triple, retaining just the excess there by proportional scaling. Retain its entire zero level. Each ordered triple has now been charged at most one baseline, costing at most $`W^3`$ overall apart from the $`o(1)`$ errors. By (3) and the zero-level bound the remaining expected score on a triple is at most $`32/(hN^2)`$. Set

```math
L_0=2^{20},\qquad C_0=96.
```

Discard triples with $`h>L_0 N`$ at cost at most $`32/L_0`$ in total. For $`D>N^2\log N`$, discard the remaining nonzero levels as well. Their total cost is $`o(1)`$ by the middle term in (3) with $`h\le L_0 N`$. For $`h\le N/4`$ every hit is already on the zero level.

**Normalization.** Move the discarded label first on each mixed score. At any fixed output triple there are at most three possible original ordered triples, including the output order itself for both the all-retained and the first-discarded cases. Permuting the labels preserves $`h`$. Thus $`N^2/C_0`$ times the resulting expected score is at most $`1/h`$. Each pair including the first position has load at most $`32/C_0\le1`$ by §2. For a single displacement the probability at the pair is at most $`4/(R N^2)`$ by [the lift bound](../triple-heights/central.md#3-subtracting-the-baseline-once), so the normalized cost is at most $`32/(C_0 R)\le1/(2R)`$. The other pair has the same bounds with a subpower factor by the mixed truncation, increasing that factor by an absolute constant if necessary.

All remaining preliminary deletions in the raw proof apply, including $`h\ge N^{\kappa/2-o(1)}`$ by the [squared ratio estimate](../energy-exponent/ratios.md#4-consequences-for-an-almost-cover-of-low-energy). In particular shortest relations have no zero coefficient since each pair height is at least $`N^{1+\kappa-o(1)}`$. We have now verified the assumptions used in §§1–2 also for this variant.

## 4. Simultaneous conclusions

After (2) the expected score left is at least

```math
\frac{9461}{640000}-\frac{32}{2^{20}}-32T(\epsilon)-o(1).
```

The [finite divisor estimate](divisors.md#3-a-walk-estimate-and-finite-formulas) with $`(\epsilon,K)=(2^{-74},71)`$ gives $`32T(\epsilon)<0.01450`$. With $`(2^{-80},77)`$ it gives $`32T(\epsilon)<0.00927`$. Apply the independent three-coloring from [the raw proof](../triple-heights/central.md) to preserve at least $`1/27`$ of the weight. Then apply [the simultaneous exponent restrictions](../triple-heights/divisors.md), using any absolute lower bound below the new guaranteed weight divided by $`N^2`$ as the starting constant there. They retain at least half of it. The modular and divisor arguments use the raw properties just established. Thus any positive $`\delta`$ strictly below

```math
\frac{9461/640000-32/2^{20}-32T(\epsilon)}{96\cdot27\cdot2}
```

is available. The two choices in Theorem 2 follow.

On every closed height range above $`5/2`$, one may also enforce [the frontier](frontier.md) up to a uniform $`o(1)`$ exponent loss at negligible cost, by taking fixed margins to zero slowly in the central displacement reduction. In particular, on $`D>N^{5/2+\nu}`$ for fixed $`\nu>0`$, the second minimum satisfies

```math
\log_N h_2\le\log_N D-\log_N h+o(1)
  \le 66/37+o(1).
```

Here $`h_2\le2D/h`$ by the same basis argument, and the maximum of $`\mu-F(\mu)`$ on the table occurs at $`\mu=96/37`$. These extra deletions can be absorbed by the strict slack in $`\delta`$. Projecting to the first pair and restoring the original common scale as in [the triple-height theorem](../triple-heights/README.md#2-proof) completes the application.
