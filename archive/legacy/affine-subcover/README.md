# A nearly linear subcover from translated progressions

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a sufficient condition for a Lonely Runner almost cover of reduced height $`N^{4/3+o(1)}`$ to have an almost-covering sublist of normalized height at most $`NT_N`$ for every prescribed $`T_N\to\infty`$. In the [earlier grid criterion](../tight-subcover/README.md), the nonsparse labels are approximated by bounded families of grids of multiples. Here the same conclusion holds allowing arbitrary translates of these grids, including many layers at a common step and different steps without any joint relation test.

## 1. The result

For a nonempty finite set $`V`$ of distinct positive integer speeds define

```math
M(V)=\max V/\gcd(V),\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V).
```

Use uniform time on the circle, distance to the nearest integer and the same $`N`$ on sublists. Call $`V=V_N`$ an almost cover if $`p_N(V)\to0`$. The additive energy $`E_+(W)`$ counts ordered solutions to $`a+b=c+d`$ in $`W^4`$.

**Theorem 1.** Suppose $`|V|\le N`$, $`M(V)\le N^{4/3+o(1)}`$ and $`V`$ is an almost cover. Let $`V=W\sqcup S`$ where

```math
E_+(W)=o(N^3)
\tag{1}
```

and for every $`\epsilon>0`$ there is a fixed $`C`$ such that all but at most $`\epsilon N`$ of the labels of $`S`$ lie in at most $`C`$ arithmetic progressions of length $`\le CN`$ for all sufficiently large $`N`$. The progressions can vary with $`N`$.
For every $`T_N\to\infty`$ there are nonempty sublists $`V'\subseteq S`$ for all sufficiently large $`N`$ with

```math
p_N(V')\to0,\qquad M(V')\le NT_N.
\tag{2}
```

In fact the same conclusion holds with the more general hypotheses of §2 in place of the approximation by arithmetic progressions. The proportions of $`W,S`$ are unrestricted.

For instance the translated progression hypothesis together with (1) can be replaced by the following test. For every $`\epsilon>0`$, one can remove the labels in a bounded number of arithmetic progressions of length $`O(N)`$ leaving a remainder of additive energy $`\le\epsilon N^3`$. Here all bounds may depend on $`\epsilon`$, and (2) then uses a sublist of $`V`$. Use the [successive unions argument](../tight-subcover/README.md#1-the-result) with the translated progressions, working on a further subsequence of every subsequence. To pass back, minimize $`p_N`$ at each $`N`$ under the height constraint in (2), using value one if the family is empty.

The result reduces the height of a sublist under the stated hypotheses. It does not settle the case of arbitrary higher-rank progressions or the Lonely Runner conjecture.

## 2. More general structural lists

Divide by the common gcd of $`V`$. In these normalized coordinates assume that $`S`$ is a [tight family](../affine-reduction/costs.md#1-tight-families-and-winning-centers) satisfying [the colored presentation conditions](../colored-factors/README.md#1-presentations). Require also that every fixed bounded window in the presentations has maximum absolute speed at most $`N^{4/3+o(1)}`$. These conditions suffice in place of approximation by arithmetic progressions on every further subsequence where they are available.

In detail, there are finitely or countably many factors. Each has a fixed horizontal dimension $`d\ge1`$, shrinking reduced basis $`B`$ of determinant $`1/N`$, real row $`a`$ with $`aB`$ integral and integral offsets $`h`$. Assign each speed in $`S`$ to a representation

```math
v=(aBj+h^\top k)/s
```

in one factor, with integral $`j,k`$, $`s\ge1`$ integral. The labels using the first $`C`$ factors and offsets with $`|Bj|+|k|\le C`$, $`s\le C`$, omit a relative size tending to zero as $`N\to\infty`$ then $`C\to\infty`$. All fixed finite subsystems obey the cited colored conditions, including noncomparability in pairs on all further subsequences. In particular no nonzero relation $`aBj+h^\top k=0`$ occurs in any such fixed range for large $`N`$. This is the only individual relation test in dimension one, even with multiple offsets. A label assigned to dimension one with $`k=0`$ is called linear.

For a proof it suffices to have the hypotheses on a further subsequence of each subsequence, and to omit $`o(N)`$ labels in forming the families. The latter costs $`o(1)`$ in avoidance by a union bound. The subsequence assertion uses the minimum in §1.

## 3. Conditioning on all the selections

Continue with the normalized lists of §2. The common division preserved the energy hypothesis and the avoidance probabilities by invariance under time dilation. On $`W`$ perform the [small pair deletion](../tight-subcover/README.md#2-proof), which preserves almost coverage and (1), ensuring

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
```

for each fixed $`J>0`$. Keep a minimal almost-covering prefix as in that argument. The tight family assumptions still hold by retaining the assignments.

Use uniform time modulo $`N!`$ throughout the observation arguments. Elect the least speed within $`W`$ at each rational center $`n/v`$. Use the single winning counts $`X_I,X_J`$ at arbitrary label intervals $`I_v,J_v`$ of scaled error $`N(vt-n)`$ in any fixed compact interval. Write $`Y`$ for the ordered count of distinct-center pairs with these two tests. These counts are uniformly integrable in the limit by [the relative grid estimates](../relative-grid/README.md#3-application-to-almost-covers). Write $`\mu_I,\mu_J`$ for the limiting single means after extraction. For all large $`N`$ the pair count is exactly

```math
Y=X_I X_J-X_{I\cap J}.
```

Indeed two winners cannot have the same center unless they are the same label with the same numerator. The identity persists in any joint weak limit of the counts.

Fix finitely many factors and offsets. Observe the ordinary frames, their fixed congruence levels and arbitrary colors of the horizontal indices at all columns in local charts, as in [the colored observation theorem](../colored-factors/README.md#2-joint-observations). Allow the countably many polynomial nilmanifold observations there in a limiting law. Write $`\mathcal Z`$ for the ordinary and polynomial observations, $`\mathcal O`$ for the additional colors and $`\mathcal D`$ for the three single counts in the formula for $`Y`$.

By the [ordinary and coefficient pair identities](../relative-grid/README.md#3-application-to-almost-covers) we have

```math
\mathbb E[X_I\mid\mathcal Z]=\mu_I,\qquad
\mathbb E[Y\mid\mathcal Z]=\mu_I\mu_J.
```

Here every enlarged fixed window meets the height requirement. All allowed polynomial observations can be included by [joint reduction of each finite system](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) and conditioning on increasing systems.

Each fixed rational window meets $`W`$ in $`o(N)`$ labels. In fact for fixed denominator $`s`$ and layer $`k`$ the sums of two such labels form a set of size $`O(N)`$ by the shrinking horizontal mesh. Any intersection of size $`\gg N`$ therefore contradicts (1) by Cauchy. Apply [Dilation events Theorem 1](../dilation-events/README.md#1-observations) to these counts. The elected hits satisfy the required retention condition, since multiplying a losing numerator by an integer preserves a smaller competitor. For every bounded $`F`$ measurable in $`(\mathcal Z,\mathcal O)`$ this gives

```math
\mathbb E[F\mid\mathcal Z,\mathcal D]
  =\mathbb E[F\mid\mathcal Z].
```

Both $`X_I`$ and $`Y`$ are integrable and measurable in $`\mathcal D`$. We conclude

```math
\mathbb E[X_I F]=\mu_I\mathbb E F,\qquad
\mathbb E[Y F]=\mu_I\mu_J\mathbb E F.
\tag{3}
```

This deduction uses first and second moments for ordinary and polynomial observations only. The colored identities at the present heights follow from the independence in the last display before (3).

For fixed $`C`$, the event of a hit by the assigned labels within the first $`C`$ windows is such a test in the limit. Indeed for a label with denominator $`s`$ its hit requires

```math
|N((aBj+h^\top k)t+n)|\le s,\qquad s\mid n,
```

using a horizontal color for the assignment at the given layer, and a fixed vertical congruence. These are bounded windows on each finite subsystem. Use compact chart exhaustion, where only finitely many columns can contribute, and null boundaries in the ordinary position law. Uniform integrability permits these bounded approximations in testing (3). Finally the omitted labels have total hit probability tending to zero in the successive limits by tightness. Thus (3) passes to the indicator of any hit by $`S`$.

## 4. Applying the two-time criterion

By (3) the single and pair hypotheses of [the two-time criterion](../tight-subcover/prices.md#1-a-criterion) hold. Its cubic hypothesis is [the corrected sparse cubic](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) for the internal election of $`W`$, first for the capped factorial moments and then by monotone convergence in the limiting law. The criterion implies that $`S`$ alone almost covers.

By [Affine reduction Theorem B](../affine-reduction/README.md#2-transverse-labels), in a single factor the linear labels alone almost cover, allowing the choice of factor to depend on $`N`$. Its linear labels have size $`>.51N`$, so the factor is among a bounded initial family by tightness. In a factor of step $`g=|aB|`$ the linear labels with assignments in the fixed $`C`$ range lie in

```math
\frac{g}{(g,C!)}[C\, C!\, N],
```

using the positive multiples notation. This follows since $`B=1/N`$ in dimension one. Choose integers $`C\to\infty`$ with $`C\,C!\le T_N`$. The omitted labels have relative size tending to zero, so (2) follows by a union bound and scaling back.

## 5. Translated progressions give the required family

We verify §2 from the assumptions of Theorem 1. The approximation property persists on normalizing by the gcd $`d`$ of $`V`$. Indeed on a progression $`h+gj`$ the restriction $`d\mid h+gj`$ either has no solutions or restricts $`j`$ to one residue class modulo $`d/(d,g)`$. After division the resulting progression has length at most the original length.

Take a choice for each tolerance $`1/j`$ and enumerate all resulting slots. Assign each label to its first slot. By subsequences take limiting sizes divided by $`N`$ for every fixed slot and for $`S`$. Their sum gives the full relative size of $`S`$ by the approximations. Thus one may use a sufficiently slowly growing finite prefix of slots of positive limiting size and omit $`o(N)`$ labels. Each fixed such slot has a presentation $`h+gj`$, $`1\le j\le C'N`$, with $`g>0`$ and

```math
g\le N^{1/3+o(1)},\qquad |h|\le N^{4/3+o(1)}.
```

Indeed two selected indices differ by $`\gg N`$ and the two speeds are at most $`N^{4/3+o(1)}`$.

After further extraction each pair of fixed steps has constant ratio or ratio height tending to infinity. Group the constant ratios, taking one representative $`g_i`$ for the horizontal basis of each class and $`B_i=1/N`$. In each class process the offsets one by one. If for a new offset $`h`$ and the preceding retained offsets $`h_*`$ we have on a further subsequence

```math
\ell h=g_i j+h_*^\top k,\qquad
j\in\mathbb Z,\quad k,\ell\text{ integral},\qquad
\ell\ne0,\quad |j|/N+|k|+|\ell|=O(1),
```

pass to it and use this representation after fixing $`k,\ell`$. Otherwise retain $`h`$ as a new independent offset. These choices ensure the absence of bounded relations on every fixed finite subsystem. This is the [common rational layer construction](../progressions/horizontal.md#1-classes-and-rational-layers), here including the zero layer.

Take the diagonal for all fixed slots and fixed tests, slowing the slot prefix again if needed. Every class has the required colored presentation by the dimension-one clause in [Colored factors §1](../colored-factors/README.md#1-presentations). The bounds on the step and offsets give the height bound for all fixed windows. Every fixed slot has an assignment with fixed bounds by clearing the constant step ratio and offset denominators. The tightness of the slot tail now gives exactly the tightness in §2. This completes the proof.

## 6. A consequence for lists without a short subcover

Suppose under the height and almost coverage assumptions of Theorem 1 that along a sequence some $`T_N\to\infty`$ and $`\epsilon>0`$ satisfy $`p_N(V')\ge\epsilon`$ for every nonempty sublist with $`M(V')\le NT_N`$. Then on a further subsequence there are sets $`A\subseteq V`$ with

```math
|A|\gg N,\qquad E_+(A)\gg N^3,\qquad
  \sup_{P}|A\cap P|=o_C(N)\quad\text{for every fixed }C,
```

where $`P`$ ranges over all ordinary arithmetic progressions of at most $`CN`$ terms. Each $`A`$ may be taken inside a single generalized arithmetic progression of bounded rank and volume $`O(N)`$.

Indeed maximize the limiting relative size on bounded unions of ordinary progressions of length $`O(N)`$ with the bounds allowed to vary. More precisely take converging maximal fractions at each integer bound on the number and length factor, keeping successive maximizing unions. Assign labels to their first slots and use a sufficiently slow diagonal as in §5. Their union intersected with $`V`$ is a list $`S`$ satisfying the approximation property in §1, with limiting size divided by $`N`$ equal to the supremum. No positive fraction of the remainder lies in an ordinary progression of length $`O(N)`$ on any subsequence, or adjoining it to a sufficiently large fixed union would improve the supremum.
By Theorem 1 the normalized energy of the remainder has positive lower limit. Apply the [energy criterion](../progressions/README.md#1-separating-the-speeds) to obtain a positive fraction $`A`$ inside a generalized arithmetic progression of bounded rank and volume $`O(N)`$. This $`A`$ has the required energy itself by Cauchy on its $`O(N)`$ possible sums.

## 7. Finite checks

Run [the arithmetic checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

They test the change of step on dividing by the common gcd, clearing denominators in a fixed family, and the identity recovering pairs from counts with a fixed election. The limiting arguments in the proof do not depend on these checks.
