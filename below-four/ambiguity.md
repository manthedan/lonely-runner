# Counting ambiguous cells

[Main results and proof index](README.md)

This is the ambiguity lemma for [the path extraction](paths.md). We use its notation and equation numbers. Suppose every selected cell is ambiguous, with $`0<c<1/2`$ and $`0<\epsilon<\xi/100`$. Put $`v=\lim\log_H(YM)`$ after passage to a subsequence, and $`\eta_0=1-2c>0`$.

We may retain at least $`K W H^{-o(1)}`$ total weight of ordered pairs as in (7), with a family $`\mathcal F`$ of pairs $`(q,U_0)`$ covering the rational assignments at both ends. Here $`q`$ is the reduced denominator and $`U_0\le U<2U_0`$ is a dyadic range of offsets as in (1). The family satisfies

```math
\sum_{(q,U_0)\in\mathcal F} qU_0
  \lesssim H^{(k+v-\eta_0)/2}. \tag{A}
```

The selection may involve repeating a path count on the same graph, respecting any previously prescribed starting denominators. For any family satisfying (A), at most $`H^{k-\eta_0+o(1)}`$ cells meet two distinct rational points with these denominators and offsets at most twice the respective band scales. This also applies to the union of two such families.

## 1. Spacing

Write

```math
v=\lim\log_H(YM),\qquad d_*=\lim\log_H D_*,
  \qquad \ell=\lim\log_H P.
```

The angle cells have lengths at most $`1/(10YM)`$. If two distinct reduced fractions $`a/q,a'/q'`$ satisfy (1) in one cell, their circular distance is at least $`1/(qq')`$ and at most

```math
\frac{D_*}{YM}\left(\frac1q+\frac1{q'}\right)
  +\frac1{10YM}.
```

In particular $`YM\ll D_*^2`$, so the exponents exist and are finite on a subsequence. More precisely, using the actual offsets $`U,U'`$ in place of their upper bounds,

```math
YM\le qU q'+q'U' q+q q'/10\ll qU D_*.
```

The same holds at the other end. This lower bound is for the product $`qU`$, so small denominators at large offsets are covered.

We have

```math
\begin{aligned}
  d_* &=3-\rho-3z+\epsilon\ell,\qquad
    v\ge (4-c+\xi/2)\ell+2-\rho-z,\\
  2d_*-v&\le c,\qquad v-d_*\ge3-c+2z,
\end{aligned}
```

since $`\ell\ge1`$. Every rational assignment from (8) satisfies $`v-d_*\le d`$ by the preceding product lower bound. By (5) this implies $`p-y-z-\rho\ge1-c`$. In particular

```math
p\ge1-c,\qquad k\ge2p+1-c.
```

There are at most $`H^{c+o(1)}`$ rational choices per ambiguous cell. Indeed on a dyadic denominator range $`q\asymp L`$ the spacing is $`\gg1/L^2`$ and the available interval has length $`O(D_* /(L YM))`$.

For fixed bands $`(q,U_0),(q',U_0')`$ the number of ordered pairs of distinct reduced fractions that could meet one cell with these offsets is at most

```math
O\left(qq'\max(U_0,U_0')/(YM)\right).
```

Indeed the differences are nonzero multiples of the reciprocal of the least common multiple, each occurring at most $`(q,q')`$ times. Each pair meets together at most $`O(\min(U_0,U_0'))`$ cells, by the shorter window. Thus the number of cells with a collision in a given family is at most a constant times

```math
\frac{1}{YM}
  \left(\sum_{(q,U_0)\in\mathcal F}q U_0\right)^2.
```

This proves the claimed consequence of (A).

## 2. Choices at one end for a fixed opposite copy

Fix a copy at either end of an ordered pair. Write its angle as $`\theta_i`$, left divisor as $`b_i`$ and let $`s_i=b_i\theta_i`$ with a fixed real representative. The integer determinants and the corresponding integer numerators of the approximation to $`s_i`$ in (8) obey

```math
0<|\Delta|\lesssim H^{d-b},\qquad
|\Delta s_i-n_i|\lesssim H^{d-v}. \tag{10}
```

The bounds use one common subpower factor, taken large enough for all pairs in the graph. They allow the same estimates if a coprimality condition with one additional polynomial-size integer is imposed on paths, since the lower bounds for the number of paths and the threshold for $`J`$ are uniform in this integer.

There are at most $`H^{c+o(1)}`$ possible $`\Delta`$. If the integer pairs in (10) span the plane, the parallelogram count by covolume as in Sparse §3 gives at most a subpower multiple of

```math
H^{2d-v-b}\le H^{c-b}.
```

Otherwise all pairs are proportional. Provided at least one assignment occurs, it gives the common approximation to $`s_i`$. Its lift to $`\theta_i`$ is unique among the assignments since they all lie within $`o(1/b_i)`$ of $`\theta_i`$, while the distinct branches are separated by $`1/b_i`$. If $`(\Delta,n_i)`$ is $`m`$ times a primitive integer pair, division by $`m`$ in both bounds of (10) gives

```math
q_i U_i\lesssim H^d/|m|.
```

Indeed the denominator after lifting divides $`b_i|\Delta|/|m|`$, and the error before lifting is $`|\Delta s_i-n_i|/|\Delta|`$. The product lower bound in §1 now gives $`|m|\lesssim H^{d+d_*-v}\le H^c`$. This proves the count in both cases.

At this fixed copy, every possible denominator at the opposite end divides $`b_{\mathrm{opp}}\Delta`$ where $`b_{\mathrm{opp}}\lesssim H^b`$. The number of opposite denominators is thus at most $`H^{b+c+o(1)}`$ by the divisor bound. If $`b>c`$, the planar case in (10) is impossible, so the assignment at this fixed copy is unique.

Finally, for a pair with an assignment in $`(q,U_0)`$ at either end, its weight is

```math
\lesssim\frac{W H^d}{K q U_0}. \tag{11}
```

In fact (8) gives $`J\lesssim H^{b+2jw}/(q U_0)`$, so apply (7) and $`L_j=S+k`$ with $`d=b+2jw-S`$.

## 3. Weighted families

Suppose first $`b\le c`$. At each copy, separately for the two end positions, retain a rational choice if its total incident weight in that position is at least $`W H^{-c-o(1)}`$. Take the subpower factor sufficiently small. Removing every pair with a failing choice at either end preserves at least half the total weight, by the numbers of copies and choices per copy and the lower bound for the total before removal.

Each retained choice in band $`(q,U_0)`$ had at least $`K q U_0 H^{-d-c-o(1)}`$ distinct opposite copies before removal, by (11). Take one such witness choice for each band occurring at a given end. A fixed opposite copy sees at most $`H^{b+c+o(1)}`$ bands, by §2 and the logarithmic number of offset scales. Counting incidences with the opposite copies at each end therefore gives

```math
\sum_{(q,U_0)\in\mathcal F}qU_0
  \lesssim H^{d+b+2c}.
```

In this case $`j=2`$. Indeed $`d\ge3-c>5/2`$, whereas $`j=3`$ gives $`d\le5/2`$ and $`j\ge4`$ gives $`d\le 2b+1`$ by (5) and the length choices. For $`j=2`$ we have $`d+b\le p+2-3z-y-\rho`$ since $`w\le1-z-b`$. Consequently

```math
2(d+b+2c)-v\le2p-2+5c
  \le k-3(1-2c).
```

This proves (A) with the required margin.

When $`b>c`$, each copy has a unique assignment by §2, taking either end position. In fact every copy occurs as a start. Use its denominator as an additional starting coprimality condition in selecting the paths, preserving any existing condition by taking their product. The same box (10) contains all the new and old pairs, and still has rank at most one. Thus all new assignments agree with the old ones.

For every retained ordered pair of copies we now have $`(A,q_0)\lesssim1`$ and $`q_0\mid A b_0 q_j`$ by (8). At a fixed terminal copy its denominator $`q_j`$ is fixed. Thus each starting denominator divides $`q_j`$ times an integer $`\lesssim H^b`$, giving at most $`H^{b+o(1)}`$ possible starting bands. Each starting copy in band $`(q,U_0)`$ has at least $`K q U_0 H^{-d-o(1)}`$ distinct terminals by the weight lower bound and (11). Taking one start per band gives

```math
\sum_{(q,U_0)\in\mathcal F}qU_0
  \lesssim H^{d+b}.
```

Every terminal band is included since the same copy also serves as a start with the same assignment. Finally $`d\le d_*`$ and $`b\le p`$, so

```math
2(d+b)-v\le 2p+c\le k-(1-2c).
```

This proves (A) in the second case and completes the proof.
