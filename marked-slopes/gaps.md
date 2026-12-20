# Fixed ratios force recurring displacements

[Results](README.md) · [From pairs to grids](grids.md)

By the first assertion of Theorem 1 we need only consider one prescribed $`S`$-ratio $`a`$ at a time. We adapt the [real displacement count](../prime-ratios/counts.md#3-a-bound-for-arbitrary-target-sets) to the subgroup $`U`$.

## 1. Local counts

Let $`Z`$ be the points without a recurring $`S`$-displacement. This is an equivariant selection. Indeed membership is read using countably many component measures on compact displacement and complementary windows. Translations and rational dilations transport the $`U`$ action into itself, sending these measures to the corresponding ones with transformed windows and positions, up to the fixed volume factor from the unit of first points. Changing compact exhaustions does not affect the union.

Use $`Q_n,V_n`$ of [Grids §1](grids.md#1-a-uniform-lower-bound). For every fixed compact symmetric window $`D\subset U`$, count ordered pairs of distinct points with first point in $`Q_n`$, both $`H`$ positions in $`B_1^H`$, and $`U`$-difference in $`D`$. The count is $`O_{\Pr}(V_n)`$, meaning bounded in probability after division by $`V_n`$. Indeed this holds in expectation by product pairs. If we require the first point in $`Z`$ and group the pairs by exact $`U`$-difference, the largest group has size

```math
o_{\Pr}(V_n). \tag{4}
```

To prove (4) form the measure on $`D`$ of these differences divided by $`V_n`$. It converges weakly in probability to the corresponding component intensity measure. In fact test with a continuous function and replace the first-position window in $`U`$ by the average of translates of a fixed unit-volume box over $`B_n^U`$, normalizing by volume. The mean absolute error tends to zero by the pair bound and the Følner property of these boxes. At finite places any fixed compact set of translates is eventually absorbed by the increasing subgroups. At the real place the relative boundary loss tends to zero. The mean ergodic theorem gives convergence to the conditional expectation on the invariant field of $`U`$, first for bounded observables and then by truncation in $`L^1`$. Use a countable determining family on $`D`$.

The conditional limit is nonatomic almost surely. Indeed its mass at each atom of the unrestricted conditional measure is zero because every such pair is excluded by the restriction of the first point to $`Z`$. This can be checked on a measurable countable enumeration of these atoms. Any further atom is impossible by domination. On a compact set weak convergence to a nonatomic measure forces the maximum atom to vanish, as one sees by taking any converging subsequence of proposed atom locations. This proves (4) by subsequence extraction.

## 2. Many representations of one value

Suppose a triple with fixed ratio $`a`$ and first point in $`Z`$ occurs with positive probability. By Grids §1, $`a`$ and $`1-a`$ are idèles on $`U`$. Set $`q=(a-1)/a`$ and for $`w\in U`$ let

```math
A_n(w)=\#\{x,y\in X\cap Q_n:x\in Z,\ x\ne y,\
y_U-q x_U=w\}.
```

We claim

```math
\sum_w A_n(w)^2=o_{\Pr}(V_n^3). \tag{5}
```

Fix $`m`$. Partition $`B_n^U`$, $`n\ge m`$, into $`O(V_n/V_m)`$ subsets each in a translate of $`B_m^U`$. Indeed we have cosets at the finite places and intervals of length at most $`2m`$ if the real place is used. The constant is absolute. Splitting the representations by the part containing $`x_U`$ and applying Cauchy gives an upper bound for the left side of (5) by $`O(V_n/V_m)`$ times the number of ordered pairs of representations with

```math
v=x'_U-x_U\in D=B_m^U-B_m^U,\qquad y'_U-y_U=qv.
```

When $`v=0`$ the two representations coincide, giving at most $`X(Q_n)^2`$. When $`v\ne0`$ there are $`O_{\Pr,m,q}(V_n)`$ choices of $`y,y'`$ by §1 on $`qD`$. Each fixes $`v`$, leaving at most $`o_{\Pr,m}(V_n)`$ choices of $`x,x'`$ by (4). Divide by $`V_n^3`$ and use convergence in probability of $`X(Q_n)/V_n`$ to its fixed mean. Letting $`m`$ increase then gives (5).

For the pairs of Grids §1 we have $`w=z_U/a`$ with $`z\in Q_n'`$. Thus there are $`O_{\Pr}(V_n)`$ target values and the number of successful pairs with $`x\in Z`$ is $`o_{\Pr}(V_n^2)`$ by Cauchy and (5). This contradicts the positive probability lower bound in Grids §1. Permuting the roles excludes either other point in $`Z`$ by the same fixed-ratio argument. This proves Theorem 1.
