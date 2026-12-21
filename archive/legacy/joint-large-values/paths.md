# From many returns to a single large label sum

[Theorem and notation](README.md#1-theorem) · [Assignment bound](assignments.md#2-assignments)

## 1. Separated samples and occupancy

Continue on the subsequence with $`L`$ growing by a fixed power, under the assumptions leading to [Lemma 2](transfer.md#1-target-times). Use two types of samples at resolutions $`1/X`$ with counts $`\asymp_*K`$.

* **First type.** $`X=Y L,\ K=h L^2`$. Partition the circle into cells of length comparable to $`1/X`$. Take samples from the target set $`S`$ in Lemma 2, one per selected cell. Require $`|S|`$ within each selected cell to be $`\gtrsim1/X`$, using this phrase for the measure of the intersection. The selected samples are mutually separated by $`\gg1/X`$.
* **Second type.** $`X=Y,\ K=h`$. Take mutually $`\gg1/X`$ separated samples $`s`$ with $`|F(s)|\gtrsim1`$, where $`F`$ is as in [Assignments §1](assignments.md#1-a-large-fraction-of-a-grid).

First-type samples exist. Indeed (7) in [Assignments](assignments.md#3-choosing-the-label-weights) holds everywhere on $`S`$ without any label deletion, by Lemma 2. The squared integral of that trigonometric sum is $`\lesssim L/N`$ by Parseval and divisors, and for its derivative the same bound holds with the extra factor $`\lesssim X^2`$. Thus the sum of its squared suprema over cells is $`\lesssim K`$. On each cell use the mean of the square plus the squared cell length times the mean of the squared derivative, up to a constant, by the fundamental theorem of calculus and Cauchy–Schwarz.

Consequently $`\lesssim K`$ cells meet $`S`$. Since $`|S|\gtrsim K/X`$, we can use $`\asymp_* K`$ cells meeting the stated lower bound and thin by a constant factor for separation.

In either sample family, no selection of $`\gtrsim K`$ samples permits the representations (5) of [Assignments](assignments.md#2-assignments) within a single band as there using $`\lesssim K/(QU)`$ denominators. Otherwise extend the assignment to the portion of $`S`$ in the corresponding cells in the first case. In the second case extend to disjoint intervals of length $`\gtrsim1/Y`$ retaining $`|F|\gtrsim1`$ by its derivative bound $`O(Y)`$. These extensions change offsets by at most a constant. This would contradict Lemma 3.

We may thus thin by a vanishing fraction so that, for some fixed $`\delta_0,\delta_1>0`$, our remaining samples obey

```math
\sum_{q\asymp Q} n_q(U)^2
  \ll K Q U H^{-\delta_0}
  \qquad (1\le Q,U,\quad QU\le K H^{\delta_1}), \tag{11}
```

where $`n_q(U)`$ counts samples admitting a reduced fraction at denominator $`q`$ within $`U/X`$ of the sample.

This is [the common denominator count](../assigned-angles/aggregate.md#3-a-count-of-common-denominators). For clarity about its hypotheses, the preceding exclusion is exactly the input for the greedy thinning there. The scales are polynomial in $`H`$ with $`K/X`$ saving a fixed power. Also

```math
K^3/X^2\le h L^4/N^2\le H^{-2\epsilon}
```

in both cases. The proof there uses the occupancy argument only through this last inequality and the assignment exclusion, so gives (11) also at the second type. The constants absorb dyadic rounding after a reduction of $`\delta_0,\delta_1`$.

## 2. Repeated multiplier choices

Use a sample family satisfying (11) and any subfamily of $`\gtrsim K`$ of its samples. In the first type set $`P'=L`$. In the second allow any $`P'\lesssim h`$. Suppose each sample in the subfamily admits $`\gtrsim\ell`$ distinct positive integers $`d\asymp_*P'`$ such that $`d s`$ belongs to a given collection of

```math
\lesssim K\ell^2/(P')^2 \tag{12}
```

bins on the circle. Use a partition into bins of equal length $`\asymp_*P'/X`$.

**Lemma 4.** We have $`\ell\lesssim1`$.

Suppose instead $`\ell`$ grows by a positive power. Apply the [frequent divisor construction and path rules](../square-root-grid/paths.md#5-a-repeated-small-graph) with label scale $`P'`$ in place of $`P`$ there. We give details on the resulting sizes and on using larger steps. The label bound $`P'\lesssim H`$ suffices for the pruning and copy construction in that section. Indeed the number of threshold jumps by a power $`H^\theta`$ per label is at most $`(1+o(1))/\theta`$, where $`\theta\downarrow0`$ sufficiently slowly is the threshold parameter there. All incidence bounds before choosing a path length use only (12), the stated sample spacing and bin widths. We may take the divisor cutoff there to dominate all fixed polynomial ranges used below.

The construction gives scales $`R,B,S_0`$ corresponding to the row divisor, bin divisor and remaining label size, respectively denoted by $`R,F,S`$ there. They satisfy

```math
R\lesssim P'/\ell,\qquad B\lesssim\sqrt\ell,\qquad
S_0=P'/(R B)\gtrsim\sqrt\ell.
```

For any fixed integer $`k\ge1`$ put $`D=R S_0^k`$. We claim a contradiction if each of

```math
\frac K{D^2 B^k},\qquad
  \frac{K D}{R^2 X B^k},\qquad
  \frac{D^2}{R X} \tag{13}
```

saves a fixed power.

In fact [the repeated path count](../square-root-grid/paths.md#6-repetition-and-recovery) gives $`\gtrsim K D^2 B^k`$ distinct records consisting of two endpoint copies and three integer coefficients with

```math
a,b\asymp_* D/R,\qquad
|a R_s s-b R_{s'}s'-c|\lesssim D/X,\qquad
(a,b,c)\lesssim1.
```

Here $`R_s,R_{s'}\asymp_* R`$ are integers fixed per copy and there are subpower many copies of each original sample. Indeed for $`k`$ double steps, that proof gives $`\gtrsim K (P')^{2k}`$ paths and multiplicity $`\lesssim R^{2(k-1)}B^k`$ at any one record. The restrictions on label size or on how $`k`$ was chosen there are not used in this count. The [recovery from the record](../square-root-grid/paths.md#3-path-rules) uses $`D/X=o(1)`$, true by the third comparison since $`D\gtrsim R`$ and $`S_0`$ grows by a positive power. All repeated-step exclusions cost a vanishing fraction of choices as there by the fixed $`k`$ and the subpower divisor bound.

Use [the endpoint argument](../square-root-grid/paths.md#2-the-endpoint-bound) on these records. For fixed endpoints take the lattice points in the symmetric coefficient window given by upper bounds only, including signs and dropping the gcd restriction. Ranks at most one and three cost in total, respectively,

```math
\lesssim K^2,\qquad
  \lesssim K^2 D^3/(R^2 X),
```

negligible by the first two comparisons in (13). In rank two, fix a dyadic band of the number $`g`$ of lattice points accounting for $`\gtrsim K D^2 B^k`$ records. There must be $`\gtrsim K R P_0 B^k`$ endpoint pairs in this band, where

```math
P_0=D^2/(R g),\qquad R P_0\lesssim K/B^k.
```

The upper bound uses the total number of pairs. The third comparison in (13) ensures rank two after projecting to the first two coefficients, since proportional integer pairs would have proportional last entries by cross multiplication. Thus the triangulation there gives

```math
1\le \Delta\lesssim P_0/R,\qquad
\|\Delta R_s s\|,\|\Delta R_{s'} s'\|\lesssim P_0/X.
```

For detail, let $`b_e`$ count original samples with $`\|e s\|\lesssim P_0/X`$. Then

```math
\sum_{e\lesssim P_0} b_e^2
  \lesssim K P_0 H^{-\delta_0}.
```

For $`e\asymp E`$ reduce the approximation to a denominator $`q\mid e`$, allowing offset $`U\asymp_*\max(1,P_0/E)`$. Use Cauchy over divisors and apply (11) at $`Q\lesssim E`$. The contribution for each dyadic $`Q`$ is $`\lesssim (E/Q)K Q U H^{-\delta_0}`$ as required since $`Q U\lesssim K`$.

Consequently the number of endpoint pairs is bounded by

```math
\lesssim \sum_{\Delta\lesssim P_0/R}
  \left(\sum_{r\asymp_* R} b_{\Delta r}\right)^2
  \lesssim R K P_0 H^{-\delta_0}
```

by Cauchy over $`r`$ and divisors at $`e=\Delta r`$. This contradicts the required count, proving the claim.

## 3. Choosing the path length

Fix $`0<\theta<\epsilon/10`$. In the second type, choose the first $`k\ge1`$ with $`D\ge\sqrt h H^\theta`$, using a subsequence to keep $`k`$ fixed. This is possible since $`S_0`$ has positive exponent. Then $`D\lesssim\sqrt h H^\theta P'`$ even if $`k=1`$. The first ratio in (13) is at most $`H^{-2\theta}`$. The second is at most $`D/N`$, and the third is $`\lesssim H^{2\theta} (P')^2/N`$. Both save powers since $`P'\lesssim h\le H`$.

In the first type suppose $`S_0^2/h`$ has positive exponent. Use $`k=2`$. The three ratios in (13) are

```math
\frac h{S_0^2},\qquad \frac{L^3}{N R^3 B^4},\qquad
  \frac{L^3}{N h R^3 B^4},
```

all saving powers by (1) of [the theorem](README.md#1-theorem).

Otherwise $`S_0\lesssim\sqrt h`$. Choose the first $`k`$ with $`D\ge\sqrt h L H^\theta`$, so $`k\ge2`$ and $`D\lesssim\sqrt h L S_0 H^\theta`$. The first comparison is immediate. The other two ratios are at most

```math
\lesssim H^\theta\frac{\sqrt h S_0^3}{N},\qquad
  \lesssim H^{2\theta}\frac{L S_0^2}{N}
```

using $`L=R B S_0`$ and $`k\ge2`$ for the first bound in this display. Both save powers since $`h,L\le H`$ and $`S_0\lesssim\sqrt h`$. This completes Lemma 4.

## 4. From the first to the second type

Take first-type samples thinned as in §1. Apply (7) of [Assignments](assignments.md#3-choosing-the-label-weights) without any label deletion. Fix a sign and one dyadic multiplier range $`|m|\asymp L_0`$ giving modulus $`\gtrsim1`$ on $`\gtrsim K`$ samples. We can use $`m>0`$ by conjugation. The sum of squared suprema of that band over sample cells is $`\lesssim X L_0/N`$, by the same Parseval and derivative estimates as in §1. Thus $`L_0\asymp_* L`$.

By dyadic splitting, for a common $`\ell\ge1`$ there are $`\gtrsim K`$ samples $`s`$ having $`\gtrsim\ell`$ of these multipliers with $`|F(m s)|\gtrsim1/\ell`$. Indeed the contribution with $`|F(m s)|\le H^{-2}`$ is negligible, and there are logarithmically many remaining bands of values. On a partition into bins of length comparable to $`1/Y`$, the sum of the squared suprema of $`F`$ itself is $`\ll h`$ by the same calculation. Thus only $`\lesssim h\ell^2`$ bins qualify. This is (12) with $`P'=L`$, proving $`\ell\lesssim1`$. Select one multiplier per retained sample so

```math
m\asymp_* L,\qquad |F(m s)|\gtrsim1.
```

Each occupied bin now receives at most $`\lesssim L^2`$ samples. For each $`m`$ and branch of $`s\mapsto m s`$ the inverse image has length $`\lesssim1/X`$, and there are $`\lesssim L^2`$ such choices. Since only $`\lesssim h`$ bins qualify, $`\gtrsim h`$ bins receive $`\gtrsim L^2`$ samples each. Take one point $`u`$ per such bin with $`|F(u)|\gtrsim1`$ and thin for separation and for (11) at the second type. For each such $`u`$ we have

```math
m s=u+j+O(1/Y),\qquad j\in\mathbb Z,
```

for $`\gtrsim L^2`$ choices of $`s`$. Use real representatives for $`s,u`$ in $`[0,1)`$ and retain just one $`s`$ per $`(m,j\bmod m)`$, losing only subpowers by the same inverse image count.

Fix each of these samples and a representation $`s=p r t-k`$ with $`p,r,t`$ from [Lemma 2](transfer.md#1-target-times) and $`k\in\mathbb Z`$. For each of its $`\gtrsim N/L`$ coprime hits $`(v,n')`$ at $`t`$, define

```math
n=m p r n'-(j+m k)v.
```

Then $`|n-u v|\lesssim1`$ since $`m p r/M\lesssim1`$ and $`v\le Y`$. We have

```math
m\mid(n+j v),\qquad
p\nmid v,\qquad p^{1+\nu_p(m)}\mid(n+(j+m k)v), \tag{14}
```

where $`\nu_p`$ denotes the $`p`$-adic valuation. The extra prime power in (14) will ensure an additional congruence even when $`p\mid m`$.
