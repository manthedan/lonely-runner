# A second test on the smaller group

[Main results and proof index](README.md)

## 1. Statement and limiting setup

Use the [hypotheses of the two tests](projection.md#1-the-stronger-lower-range) and the sets $`Y`$ constructed there. Call the first inequality of (2) a test on group one and the second a test on group two. Select $`i`$ minimizing the number of speeds of $`W_i`$ in $`cV'`$ after the [height reduction](README.md#2-both-groups-persist), breaking ties arbitrarily, and write $`j`$ for the other group.

**Theorem.** After decreasing $`\delta,c_0,\lambda`$ if necessary, one can impose two tests on group $`i`$ and one on group $`j`$ simultaneously. Use the same fixed $`\epsilon`$ for all three and choose their parameters independently in the stated ranges. At least $`\lambda`$ of the original winning length in $`Y`$ satisfies all three strict inequalities.

More generally one can put the repeated test on any group $`i`$ for which

```math
1-\mathbb E C_i\ge\tfrac12\mathbb E Z-o(1)
```

in the reduced list. Here $`C_i`$ uses winners on group $`i`$ alone and $`Z`$ uses winners in $`V'`$ restricted to its exterior. This includes the smaller group by the raw size budget.

Suppose this fails. Take a sequence of failures for $`\delta,c_0,\lambda`$ tending to zero, using $`K\to\infty`$ with $`Kc_0\to0`$ in [the averaging estimates (3)](projection.md#3-two-averaging-operators). Each failure gives arbitrarily large examples for some fixed $`\epsilon`$ at that stage. Take one sufficiently large example per stage, requiring the slack $`o(1)`$ in the repeated test criterion to tend to zero as well. All vanishing errors can be required to tend to zero, including those in (3) for the parameters of that stage. Include the size, height and separation estimates of the reduced list, and all the shifted estimates of [the one-time proof](one.md#2-shifted-estimates) and [the comparison on the complement of $`Y`$](projection.md#2-the-tests-and-their-relevant-labels). The latter estimates are uniform in the shifts and exterior sublists for each fixed number of translates, so we can include the first $`n`$ numbers of translates at stage $`n`$ and take errors tending to zero. Include the two-radius variants for (6) below. We only need products of translates of the miss indicators as bounded tests. We can pass to a subsequence fixing the order $`i,j`$.

Work in $`V'`$ using $`C_i,A_i,\mu_i,\gamma_i,Z`$ as in [the one-time estimate](one.md#1-the-assertion), and similarly for $`j`$. Write $`\beta'=\mathbb E Z`$, take limits of the means and denote the limits by the same symbols. In particular

```math
\beta'\le1,\qquad \mu_i\le\gamma_i,\qquad
\beta'+\gamma_i+\gamma_j\le2,\qquad
d=1-\mu_i\ge\max(2\kappa,\beta'/2).
```

Write $`Z_0`$ for the exterior count off $`Y`$. Split the labels of $`Y`$ failing any strict test among their failed tests, in a fixed order. Denote the counts for the two tests on $`i`$ by $`Z_1,Z_2`$ and the one on $`j`$ by $`Z_3`$. Thus $`Z-\sum_{l=0}^3 Z_l`$ has mean $`o(1)`$, by preservation of winning mass. All counts use the winners in $`V'`$ and have bounded second moments.

Choose deterministic realizations $`P,Q,S`$ of the three shift averages, in the order $`1,2,3`$ just given. Use $`V_P`$ for the mean absolute change under a random shift in $`P`$, and similarly for $`Q,S`$. By (3) cited above we can take

```math
\begin{aligned}
  \|P C_i-\mu_i\|_1+\|Q C_i-\mu_i\|_1+\|S C_j-\mu_j\|_1&=o(1),\\
  V_P(A_j)+V_Q(A_j)+V_S(A_i)&=o(1),\\
  V_P(Z_1)+V_Q(Z_2)+V_S(Z_3)&=o(1).
\end{aligned} \tag{1}
```

The [single weight](projection.md#4-positive-weights-on-the-misses)

```math
H_j=A_j S[1/\max(\kappa,S A_j)]
```

satisfies $`A_j\le H_j\le A_j/\kappa`$ and $`V_P(H_j)+V_Q(H_j)=o(1)`$. By self-adjointness and $`S A_j\ge1-S C_j`$,

```math
\int H_j F=\int F+o(1)\quad
\text{if}\quad V_S(F)=o(1),\quad\|F\|_2=O(1). \tag{2}
```

Indeed replacing a shift of $`F`$ in the average by $`F`$ costs at most $`V_S(F)/\kappa`$. The coefficient left is $`(S A_j)/\max(\kappa,S A_j)`$, bounded by one and tending to one in $`L^2`$ by (1).

## 2. A matrix of misses

We need a single bounded weight on $`A_i`$ for both $`P`$ and $`Q`$. The following elementary estimate allows a deficit if the size of the group is large.

Consider any $`m`$ by $`m`$ zero-one matrix $`A`$, writing $`\bar A`$ for its mean. Use normalized degrees, dividing row and column sums by $`m`$. Let $`\Delta`$ be the sum of the mean deficits $`(d-\mathrm{degree})_+`$ on the two sides. There exists a matrix $`w`$ of weights, zero off $`A`$, such that

```math
0\le w\le C,\qquad
\text{all row and column averages are at most one},\qquad
\bar w\ge\min(1,2d)-C\Delta. \tag{3}
```

The constant $`C`$ depends only on $`d>0`$. For $`d>1/2`$ we can also require $`w\ge\zeta A`$ for some $`\zeta>0`$ depending on $`d`$.

First give each row and column capacity $`1/m`$ and each present cell capacity $`C/m^2`$, with $`C=4/d`$. Write $`x,y`$ for proportions of rows and columns in arbitrary subsets $`X,Y`$, exchanging the two sides so $`x\le y`$. Write $`e(X,Y)`$ for the sum of entries of $`A`$ between them divided by $`m^2`$. Then $`e(X,Y)\ge x(d+y-1)-\Delta`$. By max-flow min-cut, to send $`\min(1,2d)-C\Delta`$ units it suffices to have

```math
C e(X,Y)\ge \min(1,2d)+x+y-2-C\Delta.
```

Indeed the other cut edges have total capacity $`2-x-y`$, and $`w`$ is the cell flow times $`m^2`$.
If the right side is positive then $`x+y>1`$ and $`u=d+y-1>0`$. It is at most $`\min(x,2u)-C\Delta`$. For $`u\ge d/2`$ we have $`Cxu\ge2x`$. Otherwise $`x>1-y=d-u>d/2`$ so $`Cxu\ge2u`$. This proves the bound.

When $`d>1/2`$, first put weight $`\zeta`$ at every present cell, with $`\zeta\in(0,1)`$ so small that $`(1-\zeta)/(2-\zeta)>1-d`$. Deduct the corresponding flows from row and column capacities. To send $`1-\zeta\bar A-C'\Delta`$ further units using cell capacities $`C'/m^2`$ it suffices that

```math
C'e(X,Y)\ge x+y-1+\zeta(e(X^c,Y^c)-e(X,Y))-C'\Delta.
```

The right side is at most $`x-(1-\zeta)(1-y)-C'\Delta`$. If positive, then $`y>(1-\zeta)/(2-\zeta)`$, so $`d+y-1`$ is bounded below by a positive constant. Taking $`C'`$ at least the reciprocal of this constant and then $`C=C'+1`$ proves the additional assertion.

## 3. Turning the matrix into a weight

Sample independent shifts $`s_r`$ in $`P`$ and $`u_k`$ in $`Q`$ for $`1\le r,k\le m`$. For a base time $`t`$ use

```math
A_{rk}(t)=A_i(t+s_r+u_k).
```

Its expected $`\Delta`$ over the shifts and time is $`o(1)+O(m^{-1/2})`$. Indeed for a fixed row, conditional on $`t,s_r`$ its degree is an average of independent indicators of mean $`(Q A_i)(t+s_r)`$. The expected deficit at this mean is $`o(1)`$ by (1) and $`Q A_i\ge1-Q C_i`$. Use $`P`$ on columns in exactly the same way.

Choose $`w(t)`$ from (3) by a fixed table for every possible matrix at each $`m`$. Write $`\langle\cdot\rangle`$ for the average over the random shifts and a uniform pair of indices $`(r,k)`$. Set

```math
\begin{aligned}
  H(t)&=\langle w_{rk}(t-s_r-u_k)\rangle,\\
  1-D_1(t)&=\langle w_{rk}(t-u_k)\rangle,\qquad
    1-D_2(t)=\langle w_{rk}(t-s_r)\rangle.
\end{aligned}
```

Then $`0\le H\le C A_i`$, and the column and row bounds give $`0\le D_l\le1`$. Also $`H\ge\zeta A_i`$ when $`d>1/2`$. For any integrable $`F`$, changing variables gives

```math
\left|\int HF-\int (1-D_1)F\right|
  \le C\left\langle\int |F(t+s_r+u_k)-F(t+u_k)|\,dt\right\rangle
  = C V_P(F), \tag{4}
```

and the same bound holds with $`D_2,Q`$.

For each fixed $`m`$, all three functions are averages of fixed linear combinations of products of at most $`m^2`$ translates of $`A_i`$. This follows by expanding the indicator of each entry pattern. Thus $`V_S(H)=o(1)`$ by (1), and all mixed estimates of §1 apply also to these weights and any product of two of their translates. For $`H_j`$ use uniform polynomial approximation as in [the single-weight proof](projection.md#4-positive-weights-on-the-misses). Choose $`m\to\infty`$ sufficiently slowly that all these conclusions still hold. Passing to limits in the means gives

```math
\rho=\lim\int H\ge\min(1,2d)\ge\beta',\qquad
  \lim\int D_l=1-\rho\quad(l=1,2).
```

## 4. The effect of deficits

By (2), $`\int H H_j=\rho+o(1)`$. Almost coverage on the joint misses now gives

```math
\rho\le\int H H_j Z+o(1).
```

Write $`\beta_l=\lim\int Z_l`$ after a further subsequence. The contribution from $`Z_0`$ is $`\rho\beta_0+o(1)`$ by the comparison on the complement of $`Y`$. The contribution from $`Z_3`$ is $`\rho\beta_3+o(1)`$ by (2) with $`F=H Z_3`$, followed by the single-group estimate. Indeed $`V_S(H Z_3)=o(1)`$ by (1), boundedness of $`H`$ and Cauchy using the second moment of $`Z_3`$.

For $`l=1`$ use (4) with $`F=H_j Z_1`$, since $`V_P(H_j Z_1)=o(1)`$ by the same reasoning. Use $`Q`$ for $`l=2`$. By $`H_j\ge A_j\ge1-C_j`$ and [the mixed estimates (2)](one.md#2-shifted-estimates) on these sublists,

```math
\begin{aligned}
  \int H H_j Z_l
  &\le\int H_j Z_l-\int D_l(1-C_j) Z_l+o(1)\\
  &=\beta_l[1-(1-\rho)(1-\mu_j)]+o(1).
\end{aligned}
```

The contribution from the unassigned labels is $`o(1)`$. The bracket is at least $`\rho`$, so addition gives

```math
\rho\le\beta'[1-(1-\rho)(1-\mu_j)]\le\beta'\le\rho.
```

As $`\rho>0`$ and $`1-\mu_j\ge2\kappa`$, necessarily $`\rho=\beta'=1`$. All lower and upper estimates are then equalities in the limit. On the support of $`H H_j`$ the negative part of $`Z-1`$ has integral $`o(1)`$ by almost coverage. Since $`H_j\ge A_j`$, we conclude

```math
\int H A_j |Z-1|=o(1). \tag{5}
```

If $`d>1/2`$, the lower bound $`H\ge\zeta A_i`$ contradicts [the strict one-time gap](one.md#1-the-assertion). Since $`2d\ge\beta'=1`$, we are left with

```math
d=1/2,\qquad \mu_i=1/2,\qquad \gamma_i\ge1/2,\qquad \gamma_j\le1/2.
```

## 5. The balanced case

Denote the exterior departures and their mean from [the shifted estimates](one.md#2-shifted-estimates) by $`I_b=Z-Z_b`$ and $`s(b)=\mathbb E I_b`$ for $`b\ge0`$. Thus $`s`$ is increasing and concave, from zero to $`\mathbb E Z\to1`$. Choose a fixed $`s_0>0`$ smaller than the allowance in [the speed cutoff theorem](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) and less than $`1/2`$. Take $`h_0`$ with $`s(h_0)=s_0`$. In $`V'`$ the total winning length of speeds greater than $`2/(Nh_0)`$ is at most

```math
\gamma_i+\gamma_j+s_0+o(1)\le1+s_0+o(1),
```

because all exterior hits from such speeds are departures at $`h_0`$. Thus for every $`L_N\to\infty`$ the speeds at most $`2L_N/(Nh_0)`$ still almost cover.

Consider first $`\gamma_j=1/2`$, so both size parameters are $`1/2`$. There exist constants $`K_0\ge1`$ and $`\xi>0`$ such that at least $`\xi N`$ of the group $`j`$ speeds in $`V'`$ are at most $`2K_0/(Nh_0)`$ eventually. Otherwise take a subsequence and $`L_N\to\infty`$ slowly enough that only $`o(N)`$ of them are at most $`2L_N/(Nh_0)`$. Apply [the single-group comparison](README.md#2-both-groups-persist) on this truncated almost cover. Indeed $`2|E\cap cV'|/N\le1+o(1)`$ by the two group sizes. Thus even after re-electing on the truncated list the exterior mean is at most $`1+o(1)`$. The height representation and separation for group $`i`$ are inherited unchanged. With group $`j`$ now discarded, that comparison forces more than $`.51N`$ speeds from $`i`$, which is impossible.

Let $`C_j^\cup(b)`$ count the individual intervals of the group $`j`$ election hitting either $`t`$ or $`t+b`$, counting only once if the same real interval hits both. For $`0<b\le h_0/(4K_0)`$,

```math
\int C_j^\cup(b)\le1-\xi
```

eventually. In fact the analogous raw count is an upper bound. Its mean starts at $`2\gamma_j+o(1)`$ before subtracting overlaps. Each of the indicated slow speeds gives an overlap of length at least $`2/N-2K_0 b/(Nh_0)\ge3/(2N)`$ in total. If $`\gamma_j<1/2`$ use $`K_0=1`$ and $`\xi=1/2-\gamma_j`$. Then the bound follows directly from $`2\gamma_j+o(1)`$.

Write $`H'=H(t+b)`$, $`A'_j=A_j(t+b)`$, and let $`K_b`$ count retained exterior intervals hitting exactly one endpoint. Using $`A_j A'_j\ge1-C_j^\cup(b)`$ gives

```math
\xi\,s(b)\int H H'-o(1)
  \le\int H H' A_j A'_j I_b
  \le\tfrac12 C^2\mathbb E K_b(K_b-1)+o(1). \tag{6}
```

The lower estimate uses [the shifted mixed estimates](one.md#2-shifted-estimates) with test $`H H'`$. Here $`C_j^\cup(b)`$ is the sum of two translated counts minus the count containing both endpoints. For this last term apply the same midpoint and radius mesh to group $`j`$ as to the exterior count. Both counts use inherited masks on each sublist, the translations are independent and both mesh errors tend to zero by the product estimate on upper and lower approximations at fixed mesh. The upper estimate follows as in [the change bound](one.md#4-the-upper-bound-from-changes). The term $`|Z-1|`$ on the support is paid by (5) with the second weight bounded by $`C`$. If no interval covers both endpoints but both have hits then $`K_b\ge2`$. An absent hit on the joint misses at either endpoint costs $`o(1)`$.

Fix $`J`$ sufficiently large in terms of $`C`$. Uniformly in $`u`$,

```math
\sum_{k=1}^J\int H(t)H(t+ku)\,dt\ge J/4.
```

Indeed integrate the square of $`\sum_{k=0}^J H(t+ku)`$, whose integral is at least $`(J+1)^2(1-o(1))`$ by its mean. The diagonal contributes at most $`(J+1)C^2`$, and each off-diagonal correlation occurs at most $`2(J+1)`$ times.

Choose fixed $`s_*>0`$ sufficiently small and $`h`$ with $`s(h)=s_*`$. Concavity gives $`h\le h_0 s_*/s_0`$, so take $`2Jh\le h_0/(4K_0)`$. Sum (6) for $`b=ku`$, $`1\le k\le J`$, and average over $`u\in[h,2h]`$. Since $`s(kh)\le ks_*`$, the [product bound for changes](../uniform-turnover/product.md) gives

```math
\xi s_* J/4\ll C^2 J^2 s_*
((Js_*)^{1/10000}+N^{-1/10000})+o(1).
```

This is impossible for sufficiently small fixed $`s_*`$ followed by large $`N`$. The balanced case is excluded and the theorem follows.
