# The final multiplier scale

[Main results and proof index](README.md)

Use [the scales and notation](bands.md#1-the-scales). At $`P=L D`$ and $`B\ge1`$ subpower put

```math
X_i(t)=\frac PN\#\{(v,n):v\in V_i,\ n\in\mathbb Z,\
|vt-n|\le B/P\},\qquad i=2,3.
```

Use real lifts of $`t`$. Denote the largest contribution at a single center $`n/v`$ by $`C_i`$ with the same normalization, and put $`T_i=X_i-C_i`$.

## 1. A high mixed integral

Suppose $`T_3/B\to\infty`$ uniformly on a measurable set $`S`$. We prove for some fixed $`\eta>0`$

```math
\int_S H_P X_2 T_3\ll N^{-\eta} P/N \tag{4}
```

in the case $`D\lesssim1`$. Thus $`P\asymp_*L`$. We may interchange positions 2 and 3 throughout.

The [raw tail theorem](../raw-center-tail/tail.md#1-statement) gives

```math
|S|\lesssim P/N,\qquad
\int_S T_i^3\lesssim P/N\quad(i=2,3). \tag{5}
```

Indeed a dyadic level $`T_i\asymp A`$ above a sufficiently large constant times $`B`$ has measure $`\lesssim P/(NA^3)`$, using arbitrarily small fixed losses in the cited theorem. All smaller levels use the measure of $`S`$.

It suffices to take one $`d\in\mathcal D`$ in (4), allowing the worst choice. Use the list $`dV_1`$ with scale $`d Y_1`$ and keep the notation $`V_1,Y_1`$ for the changed list and scale. The smooth band $`G_L(dt)`$ is now $`G_L(t)`$. Cross gcds are still subpower.

Write $`\mu_{i,q}=N^{-1}\#\{v\in V_i:q\mid v\}`$, $`h_i=Y_i/N`$. We have, with some fixed $`\delta>0`$,

```math
q\mu_{i,q}\le h_i,\quad \sum_q\mu_{i,q}\lesssim1,\qquad
q\mu_{i,q}>h_i N^{-\delta}\ \Longrightarrow\
P\mu_{i,q}\lesssim1. \tag{6}
```

Indeed for position one take the original denominator $`q/(q,d)`$ before the scaling by $`d`$. The fraction $`\mu_{1,q}`$ is unchanged and $`q/(q,d)\ge q/d`$, so the original pruning applies. In every position $`[P]\le\alpha`$.

Put

```math
Z_1=|G_L-R_L|,\qquad Z_2=C_2,\qquad R_1=|R_L|.
```

For each $`Z_i`$ use the assigned reduced center $`a/q`$ when nonzero, using a measurable tie rule. By rapid decay as in [Bands §3](bands.md#3-a-single-large-value) and directly for a raw count, we have

```math
Z_i\lesssim P\mu_{i,q},\qquad
\|t-a/q\|\lesssim1/(P Y_i)
```

except where $`Z_i<N^{-10}`$, which is negligible in the integral. Moreover $`R_1`$ is bounded up to a subpower by the normalized raw count for position one at radius $`B_1/P`$ for sufficiently large subpower $`B_1`$, plus $`N^{-10}`$. This follows from $`|R_L|\le |G_L|`$ and the same Poisson summation as in [the restricted trilinear test](../prime-multipliers/mixed.md#1-removing-one-center).

To prove (4) take the four products in $`(Z_1+R_1)(Z_2+T_2)T_3`$. The term with no $`Z_i`$ saves a power by Hölder, (1) and (5).

## 2. Intersections of center arcs

As in [the first-moment estimate at a center](../relative-heights/centers.md#3-first-moments), the sum of intersection lengths over *unequal* fractions of denominators $`q,q'`$ and radii $`A,A'`$ is $`O(qq'AA')`$. This follows by the constant fiber size of the difference map between the two cyclic groups and the intersection bound $`2\min(A,A')`$. It is valid for all numerators modulo the denominators, hence for restricted sets of them.

In using a center of $`Z_i`$ and any hit or assigned center from another list, equal fractions contribute negligibly. Indeed they have denominator $`\lesssim1`$ by the cross gcd condition. The total measure to discard is $`\lesssim 1/(P\max_j Y_j)`$ since one of the two upper scales has maximal exponent. All factors are $`\lesssim P`$ pointwise, and $`P^2/\max_j Y_j`$ saves a fixed power against $`P/N`$.

Thus the term with two $`Z_i`$ has cost, after these deletions, at most

```math
\lesssim P^3 \sum_{q,q'}
\mu_{1,q}\mu_{2,q'}\frac{qq'}{P^2 Y_1Y_2},
```

summing only over denominators of nonnegligible centers. For $`Z_1`$ these have $`q\le h_1 L N^\theta`$, giving $`\sum_q q\mu_{1,q}\lesssim h_1 P N^\theta`$ by (6).

For $`Z_2`$ we may omit denominators $`q'>h_2 P N^\theta`$. There $`Z_2\lesssim N^{-\theta}`$ and Cauchy with $`Z_1,T_3`$ suffices. Both have square integrals over $`S`$ of size $`\lesssim P/N`$, by $`Z_1\le2|G_L|`$ and Parseval, and by (5), respectively. For the remaining denominators $`\sum_{q'}q'\mu_{2,q'}\lesssim h_2 P N^\theta`$. Thus the displayed cost is $`\lesssim P^3 N^{2\theta}/N^2`$, sufficient since $`2\alpha+2\theta<1`$.

## 3. A single center

Suppose we have

```math
\int_S Z_i U_j T_3\gtrsim P/N,
  \qquad (i,j,U_j)=(1,2,T_2)\ \text{or}\ (2,1,R_1).
```

As above discard tiny centers, the negligible Poisson error if needed, and equal-center intersections. Keep a dyadic band $`q\asymp Q`$, $`\mu_{i,q}\asymp W`$ retaining the lower bound, on a set $`S_0\subseteq S`$. We have $`Z_i\lesssim P W`$, $`QW\lesssim h_i`$, and $`\lesssim 1/W`$ denominators by (6).

For either $`U=U_j`$ or $`U=T_3`$ the unequal-fraction bound gives

```math
\int_{S_0} U\lesssim \frac{Q}{W Y_i P}.
```

Indeed for each assigned denominator $`q`$ and label $`v`$ in the other list the overlap sum is $`\lesssim qv/(P^2Y_i v)`$. Sum over the denominators and at most $`N`$ labels with normalization $`P/N`$. If a Poisson error is present take the cutoff large enough to save a higher fixed power than all polynomial scales here.

By Cauchy with (1) or (5),

```math
\int_{S_0} U^2\lesssim
  \left(\frac{Q}{W Y_i N}\right)^{1/2},
```

with an extra fixed power saving for $`U=R_1`$. Another Cauchy gives

```math
\int_{S_0} Z_i U_j T_3\lesssim
P W \left(\frac{Q}{W Y_i N}\right)^{1/2}
  =\frac PN\left(\frac{QW}{h_i}\right)^{1/2},
```

again with a saving for $`U_j=R_1`$. Thus only $`i=1`$ remains and $`QW\asymp_* h_1`$. By (6) we have $`PW\lesssim1`$. Since $`Z_1\lesssim PW`$, Hölder with (5) forces $`PW\asymp_*1`$ and $`|S_0|\gtrsim P/N`$.

But $`S_0`$ is covered by center arcs of radius $`\lesssim1/(Y_1 P)`$ and denominator $`\lesssim h_1 P`$, with $`\lesssim P`$ distinct denominators. This contradicts [the assignment bound from many hits](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition), using position 3 with $`P_0=P/B`$ and transferring to $`(Y_1 P,h_1 P^2)`$. This proves (4).
