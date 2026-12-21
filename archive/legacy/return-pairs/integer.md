# The integer inequalities

[Main results and proof index](README.md)

[check_integer.cpp](check_integer.cpp) verifies (13), (15) and (16) of [the price argument](price.md), including the [common-interval price](mesh.md). It uses the [certificate format](schema.md) and checks every box and every local selector supplied in it. All tests use integer arithmetic. The global and profile checks are separate.

## 1. Forward differences

A polynomial $`P`$ of total degree at most three on a translated orthant satisfies

```math
P(r+n)=\sum_{|\alpha|\le3}
(\Delta^\alpha P)(r)\prod_j\binom{n_j}{\alpha_j},
  \qquad n_j\in\mathbb Z_{\ge0}.
```

Here $`\Delta_j P(r)=P(r+e_j)-P(r)`$. This follows by expanding the translation operators $`(1+\Delta_j)^{n_j}`$, since all differences of higher total order vanish. It suffices to check nonnegativity of the coefficients at $`r`$. The function `terms` expands each order-$`l`$ difference into $`2^l`$ signed evaluations, including one evaluation for order zero.

For (13), take every base vector $`(H,B,C,D,E,F)\in\{0,1,2,3\}^6`$ for which both endpoint totals are positive. The free coordinates are exactly those equal to three. Increasing any of them leaves unchanged all tests of whether the affected endpoint counts equal zero, one or two. It also leaves $`1_{\{H+D=0\}}`$ unchanged. Thus the slack is a polynomial of total degree at most three in the free increments. Every permitted vector is reached by starting with its truncation at three. The recursion in `endpoints` picks the free coordinates in nondecreasing order, with repetition, through length three. This includes every mixed difference.

For (16), hold $`i=0`$ or $`1`$ fixed. Take every $`0\le x\le X_*`$ and $`i\le y\le Y`$ with $`x+y>0`$, and set $`j=y-i`$. Now $`x`$ is free if $`x=X_*`$, and $`y`$ is free if $`y=Y`$. The code tests every pair of orders of sum at most three supported on the free coordinates. The finite impulse caps $`1,2`$ are already reached when $`x\ge3`$ and $`y=0`$. If $`y\ge Y`$ all impulse terms vanish. The polynomial used for the plane price above the cutoff starts **at** $`Y`$, as described below. Consequently the same expansion works on every such orthant.

## 2. Scales and signs

Write $`D_0=10^8`$ for the coefficient scale, $`G=200`$ for the common denominator of $`\gamma`$, and $`K=2G^2=80{,}000`$. The stored prices for $`c,\beta_\gamma,w_h,w_*`$ are nonpositive. The reader checks this and negates them to nonnegative integers, each equal to $`D_0`$ times the corresponding price.

For (13) the slack is multiplied by $`2D_0`$. Each orbit contributes both falling factorial monomials, including two copies for a fixed point. The routine `words` generates the 38 representatives in the prescribed order. Decrementing the chosen count after each multiplication gives the falling factorial for repeated indices. The two endpoint scores are added with no division, since the factor $`2`$ has cleared their average. The first score is integral because $`x(x-3)`$ is even. The indicator on the left has coefficient $`-w_*`$, so the scaled slack includes the positive term $`2D_0 w_*1_{\{H+D=0\}}`$.

For (15) clear $`6YG^2D_0`$. With $`a_\gamma=G\gamma`$ the code tests

```math
6Y G^2(Y-1)D_0 c\ \ge
  (4Y+3)\sum_\gamma (D_0\beta_\gamma)a_\gamma^2.
```

For (16) clear $`KD_0`$. At $`y<Y`$, `planes` computes $`KD_0J(y)`$ by trying every allowed integer plane size $`s`$. Each angular contribution is the sum of $`(D_0\beta_\gamma)(a_\gamma s-j)K/G`$ over positive multiples $`j`$ of $`G`$ strictly below $`a_\gamma s`$. At $`y\ge Y`$ the lower price justified by (15), in the same scale, is

```math
\sum_\gamma(D_0\beta_\gamma)
(a_\gamma^2 y^2-a_\gamma G y).
```

Values through $`Y+3`$ suffice for the differences. The other terms on the right are $`KD_0[(x)_3-a(x)_2y-S(x,y)]`$. On the left `locals` computes the 13 entries of $`L`$ and six impulse functions multiplied by five. The dot product with the stored local coefficients is therefore multiplied by $`K/5`$. For each selector the code separately verifies nonnegative impulse multipliers and their two budget inequalities, one per $`h`$.

## 3. Arithmetic bounds

Use a C++17 implementation with at least 32-bit `int` and signed 128-bit `__int128_t`. Every input token must fit a signed 64-bit integer. Before negating a stored price the code excludes the signed minimum. Products with prices in the inequalities use the 128-bit type from the first multiplication.

The reader limits both caps to 256. Thus counts in the local differences are at most 259, and the endpoint differences use individual counts at most six. A score entry has absolute value at most $`259^3`$. Each entry of the local vector scaled by five is at most $`5\cdot259^3`$. An endpoint entry combines at most two copies, and a difference at most eight signed terms, so all these stored differences have absolute value at most $`8\cdot5\cdot259^3<2^{30}`$. The integer independent-triple expression is bounded by $`3\cdot259^3`$. These bounds also cover the intermediate 32-bit products and sums.

For the large sums use $`2^{63}`$ as an absolute bound on each stored coefficient. The scaled endpoint slack is bounded in absolute value by $`60\cdot 2^{30}2^{63}<2^{99}`$. The quadratic and linear coefficient sums for the plane price are bounded by $`13\cdot2^{63}G^2<2^{83}`$. This gives bounds $`2^{100}`$ for the scaled (15) difference and $`2^{102}`$ for the polynomial plane price. Below $`Y`$ there are at most 128 positive summands per angular parameter, each bounded by $`2^{63}\cdot 25600\cdot K/G`$. Adding the independent term costs at most $`2^{63}\cdot 3\cdot259^3 K`$, so the plane price in either range is bounded by $`2^{107}`$. A bound for the absolute scaled (16) slack, using absolute sums throughout, is

```math
8\big(23 K\cdot 2^{63}\cdot259^3+2^{107}\big)
  +(K/5)\cdot19\cdot2^{63}\cdot2^{30}<2^{115}.
```

This leaves room for every partial sum and for negation when reporting a failure. The tally counters also fit. There are at most $`10^8`$ boxes, at most $`10^8`$ selectors per box and at most $`2\cdot257^2\cdot10`$ local differences per selector.
