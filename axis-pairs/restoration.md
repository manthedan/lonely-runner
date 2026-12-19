# Cubic restoration with shared long axes

[Main results and proof index](README.md)

Several shifted lists can share the long axis of their respective planes. Only triples with at least two shifted positions need the raw bound in a plane. We charge the discarded hits using just triples of that kind.

## 1. One plane

Use the hypotheses of [the main theorem](README.md#1-statement) for $`W`$ and $`U`$. Take $`|W|+|U|\le N`$ and elect the smallest label internally in $`W\cup U`$ at every center, with common radius $`1/N`$. Write $`X,Z`$ for the winning hit counts from $`W,U`$ and take limits

```math
x=\lim\mathbb E X,\qquad a=\lim\mathbb E Z,\qquad
w=\lim2|W|/N=x+r,\qquad b=\lim2|U|/N=a+s.
```

For a fixed integer $`k\ge8`$ let $`T_k(X,Z)`$ count the ordered triples of distinct winners using at least two labels in $`W`$, each with score $`\min(1,k/(X+Z-2))`$ when $`X+Z\ge3`$. Thus it is

```math
(X)_2(X-2+3Z)\min(1,k/(X+Z-2))
```

in this range and zero otherwise. Put

```math
F(u,h)=(u+h)^3-u^3-6(u-1)_+ h.
```

**Theorem.** One has

```math
\limsup \mathbb E T_k(X,Z)
  \le x^3+3x^2a+F(x+a,r)+s\big(3w^2-6(x-1)_+\big). \tag{5}
```

The means $`x,a`$ use the two roles together. In [§4](#4-several-planes-and-axes) we combine the losses across several planes and axes.

## 2. A discarded hit against the presence of an axis hit

Let $`Y`$ count discarded hits in $`W`$ for which the winning label of that center belongs to $`W`$. Similarly let $`V`$ count discarded hits in $`U`$ at centers won by $`U`$. The masks on $`Y,V`$ depend only on the numerator gcd, since all labels admitted at a center are determined by its reduced denominator. A discarded hit always has a winning hit at its center.

We prove

```math
\mathbb EY=r+o(1),\qquad \mathbb EV=s+o(1),\qquad
\mathbb E[Y(Z-1)_+]\le r a^2/2+o(1). \tag{6}
```

**Separation.** Write the plane as in §1 of the main result, with $`G=gB`$. For some fixed $`\lambda>0`$ one of the following holds on the entire shifted list for each sufficiently large $`N`$,

```math
G/(G,v)\ge N^\lambda\quad(v\in W),
  \qquad\text{or}\qquad
v/G\ge N^{1+\lambda}\quad(v\in W). \tag{7}
```

Indeed when $`B\ge N^{\epsilon/4}`$ write $`v=g(A j+B l)/d`$ with $`d,|j|\le N^{o(1)}`$, $`j\ne0`$. Since $`(A,B)=1`$ the relative denominator is at least $`B/|j|`$. If $`B<N^{\epsilon/4}`$ then $`A\ge N^{1+\epsilon-o(1)}`$ and $`|B l|\le N^{1+\epsilon/4+o(1)}`$. Positivity gives the second alternative. Take $`\lambda=\epsilon/8`$.

The expected number of shifted hits sharing their center with **any** axis hit is power-small. For a fixed shifted $`v`$ and axis $`u`$, put $`p=v/(v,u)`$, $`q=u/(v,u)`$. In the first case of (7) one has $`q\ge N^{\lambda-o(1)}`$, since $`d_v\mid qd_u`$ with $`d_l=G/(G,l)`$ and $`d_u\le N^{o(1)}`$. If $`p\ge N^{\lambda/3}`$ the shifted numerator is a multiple of a divisor of $`v`$ at least this large. This costs $`N^{-1-\lambda/3+o(1)}`$ for the union at $`v`$ by its divisor bound. Otherwise $`u/v=q/p\ge N^{\lambda/2}`$, so the shifted error must have magnitude at most $`N^{-\lambda/2}`$. In the second case of (7) one has $`p\ge N^{\lambda-o(1)}`$ directly. Similarly an axis hit lost to a smaller shifted label in the first case must have a numerator divisible by $`q\ge N^{\lambda-o(1)}`$ dividing the axis label. In the second case such a smaller label cannot occur. This proves the first two assertions of (6).

**A first moment for bounded tests.** Put $`T=\log N`$, $`z=T^{1-1/\sqrt{\log T}}`$ and

```math
M_0=\prod_{p\le z}p^{\lceil2\log T/\log p\rceil}=N^{o(1)}.
```

For every $`u\in U`$ relax its numerator mask by using $`\gcd(m,u,M_0)`$ in place of $`\gcd(m,u)`$. This enlarges the winning mask by monotonicity. The fraction changed is uniformly $`o(1)`$ by [the prime harmonic cutoff](../poisson-rows/close.md#1-a-linear-scale-observation). Indeed this fraction is at most $`z/T^2+\sum_{p\mid u,\ p>z}1/p=o(1)`$ by polynomial height.

Group the axis labels by $`d_u`$. Use either of the following events $`E`$ under the relaxed masks.

1. Some hit in one group $`d`$.
2. Some two hits at distinct centers, one in group $`d`$ and one in group $`e\ne d`$.

Put $`e=1`$ for the first event. Then uniformly for some $`c>0`$,

```math
\mathbb E[Y\,1_E]=\mathbb E Y\,\Pr(E)+O(N^{-c}).
\tag{8}
```

We include details because $`Y`$ need not have bounded multiplicity at a center. Trim $`Y`$ by requiring the numerator gcd with the label to be at most $`N^\delta`$, where $`\delta=\lambda/100`$. The discarded expectation is $`N^{-\delta+o(1)}`$ by divisor counting. The new count $`Y'`$ has total weight at most $`N^\delta`$ per center, since for a fixed reduced center of denominator $`l`$ the contributing labels $`v`$ are of the form $`v=l\gcd(m,v)`$. Also $`\mathbb E(Y')^2\ll 1+N^\delta`$ by the distinct-center bound and this multiplicity bound.

In the first case of (7) the event $`E`$ is invariant under translation by $`1/Q`$ for

```math
Q=G/(G,d e M_0).
```

For each tested axis label $`u`$ the shift changes the numerator by the integer $`u/Q`$, divisible by $`\gcd(u,M_0)`$, as follows prime by prime from $`d_u\mid de`$. Centers shift together. Every shifted label still has $`Q/(Q,v)\ge N^{\lambda-o(1)}`$. Hence the projection parameter $`\omega`$ of [Projection cuts](../projection-cuts/README.md#1-the-projection-theorem) is $`\le N^{-\lambda+o(1)}`$ by summing over the distinct orders dividing the polynomial integer $`Q`$. Apply that theorem with exponent loss $`1/4`$ to $`Y'/N^\delta`$ and undo the normalization. This proves (8).

In the other case of (7) use the [boundary argument for the outside first moment](../poisson-rows/close.md#5-an-outside-first-moment) at scale $`h=1/(G N^{2+\lambda/2})`$. The events have $`O(G N^{2+o(1)})`$ boundary points, since their truth is determined by the active intervals with their individual centers. Averaging $`Y'`$ over $`[-h,h]`$ therefore changes the pairing by $`O(N^{\delta/2-\lambda/4+o(1)})`$ by Cauchy–Schwarz. Every contributing interval has radius at most $`h N^{-\lambda/2}`$. Bound its average from either side by the interval of radius $`h(1\pm N^{-\lambda/2})`$ at the same center, weighted by the original length divided by $`2h`$. In each bounding system the total weight per center is $`O(N^{\delta-\lambda/2})`$ and the mass parameter is bounded. Equal reduced denominators carry equal weights. Thus the [variance bound for reduced centers](../projection-cuts/scales.md) at exponent $`1/2`$ gives a fixed power saving for the variance. The two means differ from $`\mathbb E Y'`$ by $`O(N^{-\lambda/2})`$, proving (8).

**The two-term lower bound.** Write $`B_d,B_{de}`$ for the two events of (8), with $`d<e`$ for the second. Let $`B_d^0`$ denote the first event with original masks. One has

```math
1_{\{Z\ge1\}}\ \ge\ \sum_d 1_{B_d^0}-\sum_{d<e}1_{B_{de}}.
```

Indeed the original winners in different groups hit at distinct centers. We use the second event with this restriction even after relaxing the masks.

We have $`\sum_d\mathbb E[Y(1_{B_d}-1_{B_d^0})]=o(1)`$. For distinct centers bound by the pair product with the extra axis hits caused by the relaxation. By [Close §1](../poisson-rows/close.md#1-a-linear-scale-observation) and the [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) this has expectation $`o(1)`$, since the extra axis mean is $`o(1)`$. These bounds allow the entire discarded mask in $`Y`$. For the same center use the power-small expected number of shifted hits established above, times at most the number of groups, which is $`N^{o(1)}`$.

Now $`\sum_d\Pr(B_d)\ge a-o(1)`$. Indeed for the original masks the excess count within each group has expectation $`O((|U_d|/N)^2)`$ by the distinct-center bound, where $`U_d`$ is that group's list. These errors sum to $`o(1)`$ since $`\max_d|U_d|=o(N)`$ by the axis hypothesis. Also

```math
\sum_{d<e}\Pr(B_{de})\le a^2/2+o(1)
```

by the same marked pair formula on ordered pairs of relaxed hits at distinct centers. Apply (8) to all these $`N^{o(1)}`$ events. We obtain $`\mathbb E[Y1_{\{Z\ge1\}}]\ge r(a-a^2/2)-o(1)`$. Since $`Y`$ and $`Z`$ use different centers by definition, $`\mathbb E[YZ]=r a+o(1)`$ by the marked pair formula. Subtract the two bounds to finish (6).

## 3. Two restoration scores

First suppose each label wins at a fixed positive fraction of its numerators. Keep the triples in $`T_k`$ and add the following two scores. Use every ordering, with hits required at three different centers.

* A discarded hit from $`Y`$, together with two winners of which at least one belongs to $`W`$, receives score $`\min(1,2/(X+Z-2))`$.
* A discarded hit from $`V`$, together with two winners in $`W`$, receives score $`\min(1,2/X)`$ if $`Z\le B_0 X`$, zero otherwise. Here $`B_0\ge1`$ is any fixed constant.

The total expectation of the three scores is at most $`w^3+3w^2b+o(1)`$. Here are the details for the [restoration proof in rational planes](../rational-planes/centered.md#4-restoring-hits). The new scores use only $`W,W,W`$ and the three placements of $`W,W,U`$, since each has at least two shifted labels. For the original-to-torus comparison put the shifted labels first. Each score is at most one and the three rules are mutually exclusive on every ordered triple. The [discarded numerator cut](../long-paths/reduction.md#1-a-score-with-small-pair-loads) still costs $`o(1)`$ since the pair load at a discarded and a fixed winning hit is bounded. After the cut the load at two winners is $`O_{k,B_0}(K_*)`$ with $`K_*=\lceil\exp((\log\log N)^3)\rceil`$. In fact on its support the second new score is bounded by $`1+B_0`$ times the first rule's weight $`\min(1,2/(X+Z-2))`$. The upper bound on nonzero levels uses just these loads and the unscaled bound one. For the zero-level argument divide the scores by a fixed constant first. They are then dominated by the ordinary restoration scores, with the [vector recovery consequence](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores) applying since all three determinants on the retained pairs are nonzero and the determinant with an anchor supplies its local rational values. The determinants and height cuts use at least one shifted label per pair. A fixed equation has $`o(N^2)`$ solutions by sparsity, so the zero-level contribution tends to zero also after undoing the constant division.

On $`Y>0`$ one has $`X\ge1`$. The first new rule contributes

```math
3Y(X-1)(X-2+2Z)\min(1,2/(X+Z-2))
\ \ge\ 6Y\big(X-2+\min(Z,1)\big), \tag{9}
```

with value zero on the left for $`X+Z<3`$. Indeed exactly one winning center in $`W`$ is unavailable per discarded hit. If $`Z=0`$ this is the ordinary two-winner lower bound. For $`Z\ge1`$ and $`X\ge2`$ the product of the last two factors on the left is at least two. Now $`\mathbb E[Y(X-1)]=r x+o(1)`$ by the marked pair formula, since subtracting the winner of that center leaves exactly the distinct-center terms. The formula applies within $`W`$ by its pair cuts. Using (6) and nonnegativity, the lower limit of (9) is at least

```math
6r(x+a-1)_+-3r a^2.
```

On $`V>0`$ its own winning center belongs to $`U`$. The second new rule contributes $`6V(X-1)_+`$ when $`Z\le B_0 X`$. Restricting to this event loses at most $`6VZ/B_0`$, of expectation $`O(1/B_0)`$ by the distinct-center bound plus the single winning hit at the discarded center. Also $`\mathbb E[VX]=s x+o(1)`$ by the marked pair formula. Hence the lower limit from this second rule is at least $`6s(x-1)_+-O(1/B_0)`$.

Taking $`B_0\to\infty`$ after the upper limit in N gives

```math
\limsup\mathbb E T_k(X,Z)
  \le w^3+3w^2b-6r(x+a-1)_+ +3r a^2 -6s(x-1)_+.
```

Expansion gives (5).

To remove the lower bound on the winning fractions, discard labels winning on a fraction less than $`\delta>0`$ and elect again internally. The new winning fractions are at least $`\delta`$. The two counts can change only on the event of a deleted winning hit, of probability at most $`2\delta`$. Each component mean changes by at most $`4\delta`$ since every newly won interval is contained in a deleted winner's interval at the same center. The original $`(X+Z)^2`$ is uniformly integrable. Indeed the winning counts alone in either list dominate its contributions and have uniformly integrable squares, by [the shifted cubic estimate](../rational-planes/README.md#2-centered-estimate) and [the axis estimate](../poisson-rows/mixed.md#1-a-product-estimate) respectively. For this implication use the capped factorial on each list with arbitrarily large fixed cap, whose upper limiting expectation is bounded independently of that cap. Thus the cost for the original $`T_k`$ on the exceptional event tends to zero as $`\delta\downarrow0`$. After passing to limits at fixed $`\delta`$, apply (5) to the trimmed lists. The right side is nondecreasing in $`w,b`$ at fixed $`x,a`$ when $`w\ge x,b\ge a`$, since $`F`$ is nondecreasing in each nonnegative argument and $`3w^2-6(x-1)_+\ge0`$. The new raw means are at most the original ones. Letting $`\delta\downarrow0`$ proves (5) without a retention assumption.

## 4. Several planes and axes

Partition a list of at most $`N`$ labels into a fixed finite number of groups and optional further parts. Count winners in the full list at radius $`1/N`$, with total count $`D`$ and limiting winner and raw means $`m,w_{\mathrm{all}}`$. Each group consists of one list $`U_j`$ on an axis, and shifted lists $`W_i`$ indexed by a finite set $`I_j`$, with disjoint index sets across groups. Each pair $`W_i,U_j`$ for $`i\in I_j`$ satisfies §1 in its own plane. Use $`a_j,s_j`$ for the winner and discarded means on $`U_j`$, and $`x_i,r_i,w_i=x_i+r_i`$ for the winner, discarded and raw means on $`W_i`$, taking limits. Suppose that for every such pair the winner means on these two lists change by $`o(1)`$ upon internal election in their union.

Give each ordered triple of distinct winners score $`\min(1,k/(D-2))`$ at $`D\ge3`$, with fixed $`k\ge8`$. Assume the following bounds on the upper limiting expectations.

* On every ordered product of parts other than the exceptions below use the product of the three corresponding winner means.
* The exceptional products are $`W_i^3`$ and all placements of $`W_i,W_i,U_j`$ for $`i\in I_j`$. They require no further bound.
* One may also allow each optional further part to cost at most $`x^3+F(x,r)`$ on its own cube, with $`x,r`$ its winner and discarded means.

Then

```math
\limsup\mathbb E[(D)_2\min((D-2)_+,k)]
  \le m^3+F(m,w_{\mathrm{all}}-m)
  =w_{\mathrm{all}}^3-6(m-1)_+(w_{\mathrm{all}}-m). \tag{10}
```

Indeed the sum at the exceptional products for $`i`$ is bounded by the score from (5) with the election internal to $`W_i\cup U_j`$. All global winners in the two lists are still winners, and the total number of occupied centers in the internal list is at most $`D`$. The score per ordered triple can only increase. By the condition on winner means, its upper cost in excess of the product of the global means is therefore at most

```math
F(x_i+a_j,r_i)+s_j\big(3w_i^2-6(x_i-1)_+\big).
```

The same proof applies if negligible labels or products are omitted before the estimate and their total cost and change of means tend to zero.

Write $`R_0=\sum_i r_i`$ including the discarded means of all optional parts in this sum, and $`S_0=\sum_j s_j`$. All $`F`$ terms including those of the optional parts sum to at most $`F(m,R_0)`$ by monotonicity in the first argument and superadditivity in the second. In fact the coefficients in the expansion in the second variable are nonnegative and nondecreasing in the first. Next,

```math
\sum_i (x_i^2-2(x_i-1)_+)\le m^2-2(m-1)_+. \tag{11}
```

To see this, split each $`x_i>1`$ into $`1`$ and $`x_i-1`$ and leave the others unchanged. The new numbers lie in $`[0,1]`$ since $`m\le2`$, and the left side is the sum of their squares. At total mass at most $`m`$, concentrate them as much as possible inside $`[0,1]`$ to get the right side.

The remaining coefficients are nonnegative, so for every $`j`$ we have

```math
\begin{aligned}
  \sum_{i\in I_j}\big(3 w_i^2-6(x_i-1)_+\big)
  &\le 3m^2-6(m-1)_++6m R_0+3R_0^2\\
  &=\partial_2 F(m,R_0).
\end{aligned}
```

As $`F`$ is convex in the second variable, the total excess is at most $`F(m,R_0)+S_0\partial_2 F(m,R_0)\le F(m,R_0+S_0)`$. Adding the base cost $`m^3`$ proves (10). This last calculation allows arbitrarily many fixed groups before taking a limit in their number, since it uses no group-dependent constants.
