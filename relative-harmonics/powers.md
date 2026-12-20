# Passing to a fixed power

[Main results and proof index](README.md)

We finish the [integer estimate](README.md#1-weights). Decrease $`\delta`$ as necessary to have $`0<\delta<1/10`$.

## 1. Covers of the original labels

Form [the core and its covers](../strong-bands/sets.md#1-a-cover-in-each-role) using (7), (8) and the large prepared family. The construction uses the pair bound, the number $`O(H^3)`$ of coefficients and the additive argument on sets of integers, all independent of absolute height. Each core label has incident weight $`\ge NH^{-o(1)}`$. In each role there are at most $`H^{C_0}`$ sets $`A`$ in the cover, with $`C_0`$ a fixed constant and

```math
|A|\ge N H^{-C_0},\qquad |A-A|\le N H^{C_0}. \tag{12}
```

The restriction to covered labels is large. We retain [propagation through the core](../strong-bands/sets.md#2-propagation-through-the-core). Its only use of the fixed slope exponent is the gain $`H^{\rho/2}`$ each round, requiring just the fixed $`\rho>0`$ of (7).

The [strong arc bound](../strong-bands/arcs.md#2-counting-angles) holds for every such $`A`$. Namely for any fixed $`0<\beta<\delta/3`$ and $`X=\lfloor N^\beta\rfloor`$, the measure of angles $`t`$ with $`N^{1-o(1)}`$ images of labels in $`A`$ in one arc of length $`1/X`$ is at most $`N^{-1-\delta}X^{-4/5}`$ for all large $`N`$, with any prescribed subpower loss in the number of images. Count labels throughout, even for coincident images.

Here is the one change needed in that proof. After propagating and applying (9) with $`Y=X^{1/50}`$, the [correction argument](../strong-bands/arcs.md#1-correcting-three-arc-centers) considers integral assignments $`g_v`$ satisfying $`ag_x+bg_y+cg_z=0`$. At a fixed starting pair with $`Y^{1-o(1)}`$ distinct $`|c|`$, we have

```math
c\mid b\,\frac{(x,y)}{(x,y,z)}\,\Delta,\qquad
\Delta=\frac{xg_y-yg_x}{(x,y)}. \tag{13}
```

Indeed eliminate $`a`$ after dividing the labels by their triple gcd. Whenever $`|\Delta|\le N^{O(1)}`$, (10), $`(b,c)\le N^{o(1)}`$ and the divisor bound force $`\Delta=0`$. This holds first for a polynomially bounded assignment, by the pair height upper bound, so the coefficient rows span dimension three as there.

The integer right sides in that correction can have arbitrary size. The common denominator $`T_0`$ and the errors in (10) there are controlled by the coefficient rows and the original errors, by solving for the **differences** of the corrected and original arc centers. Hence the second assignment $`g_v`$ satisfies

```math
T_0\le Y^3 N^{o(1)},\qquad g_v=T_0 t v+O(T_0 Y^3 X^{-1}N^{o(1)}).
```

The common linear term cancels in (13), giving the required polynomial bound on $`\Delta`$ again. Thus the fraction in (12) there exists, and the measure calculation is unchanged since it uses only the lower bound for the pair height. This proves the arc bound. In particular no progression of length $`N^{1+o(1)}`$ at nonzero integer step can capture $`N^{1-o(1)}`$ elements of any $`A`$ along any subsequence.

## 2. The three sets at the Fourier step

Use [the variable power setup](../harmonic-projections/setup.md#2-a-variable-power) at fixed $`0<\beta<\delta/3`$. Within each set $`A`$ of the covers, delete from consideration the classes of $`B_v`$ with fewer than $`N/J`$ elements, for a suitable $`J=N^{o(1)}`$. In fact if the total number of classes over the covers is $`M=N^{o(1)}`$ and the covered part has weight $`w_*`$, take $`J=10MN^2/w_*`$. Each label costs at most $`N`$ by the pair cap, so a large restriction remains. Keep the original core and covers for propagation. Apply (9) with $`Y=X`$ on this large restriction, retaining one equation for each guaranteed $`|c|`$ at every start. In each of the three positions choose both a cover set $`A_i`$ and an entry $`B_i`$ of the menu of [Preparation §1](preparation.md#1-a-reference-and-a-menu), retaining at least $`N^2 X^{1-o(1)}`$ equations altogether. Put

```math
D=\frac{v_0}{\operatorname{lcm}(B_1,B_2,B_3)},\qquad
A'_i=\{v/D:v\in A_i,\ B_v=B_i\}.
```

Each $`B_i\mid v_0`$ so $`D`$ is integral. All $`A'_i`$ are sets of positive integers bounded by $`N^{8C}`$ by (3), and dividing by $`D`$ preserves all the retained equations and coefficient restrictions.

The sets $`A'_i`$ have size $`N^{1-o(1)}`$ by the preliminary deletions. Their difference sets have size $`\le NH^{C_0}`$ by (12). The strong arc bound holds unchanged on $`A'_i`$ since the preimage of each exceptional angle set under $`t\mapsto Dt`$ has the same measure and lies in the corresponding exception for $`A_i`$. The progression exclusion also persists, by lifting progressions with step multiplied by $`D`$.

Apply [the multiplier construction](../strong-bands/multipliers.md) to the three divided sets. In its positive majorant argument choose the convolution order $`k\to\infty`$ slowly enough for $`k\log(HJ)=o(\log N)`$. Then $`|A'_i-kA'_i|\le N^{1+o(1)}`$ by the usual sumset bound with $`|A'_i-A'_i|/|A'_i|\le JH^{C_0}`$. All other hypotheses there now hold, including polynomial support in the two-list inverse. We obtain (5)–(6) of [the setup](../harmonic-projections/setup.md#2-a-variable-power).

Both the [uniform multiplier lower bound](../harmonic-projections/multipliers.md) and the [integer dilation estimate](../harmonic-projections/dilations.md) apply on these divided sets. They use $`|A'_i|=N^{1-o(1)}`$, $`|A'_i-A'_i|\le N^{1+o(1)}`$, the progression exclusion, the retained equations and polynomial support. In the diagonal argument for the first bound one can make $`J=X^{o(1)}`$ as well as $`H=X^{o(1)}`$ and the divisor counts $`X^{o(1)}`$, since these choices are made at each fixed $`\beta`$. The progression exclusion holds on the diagonal by §1 at one fixed power and lifting the progressions. Hence we can fix [all parameters there](../harmonic-projections/setup.md#3-fixing-the-parameters) and one of the three divided sets $`A'`$ with Fourier multiplier exponent bounded below as required.

## 3. Applying the sharper arc tests

The [arc lemma (13)](../harmonic-projections/arcs.md#1-statement) holds on every original $`A`$ with the parameters just fixed. Indeed the [box calculation](../harmonic-projections/boxes.md) applies to arbitrary integer differences. Its rational generators may be arbitrarily large. The [determinant argument](../harmonic-projections/determinant.md) uses propagation from the **whole** $`A`$ in the original core and the second amplification (9) on the resulting large restriction. Its matrix (22) involves only the digits and coefficients, all of polynomial size. Replacement of the $`b`$ columns by the indicated combinations using $`y,z`$ is an exact determinant identity over the rationals, and the lower bound (23) uses only $`x/(x,y)\ge N^{1+\delta-o(1)}`$ from the starting pair and the ratio bound of Preparation §3. The same exponent contradiction proves the lemma. In particular all the size thresholds in that propagation are used before refining the original sets.

For any subset $`U`$ tested on $`A'`$, the subset $`D\cdot U`$ has the very same size in the original $`A`$. Multiplication of the angle by $`D`$ gives equality of the two exceptional measures. The sharper arc tests therefore hold on $`A'`$ itself. Apply [the final entropy calculation](../harmonic-projections/entropy.md) there using §2. The resulting contradiction finishes the integer estimate.
