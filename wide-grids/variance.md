# A square-sum estimate without a weight cap

[Main results and proof index](README.md)

Use the [primitive grids and nonnegative weights](overlaps.md). With an arbitrary choice of complex coefficients $`|b_{qi}|\le a_{qi}`$ put

```math
A(x)=\sum_{q,i} b_{qi} A_q(I_{qi};x),\qquad
R_q(t)=\sum_i a_{qi}1_{[0,s_{qi}]}(t).
```

Use the two quantities

```math
H=\sum_q\phi(q)\int_0^\infty R_q(t)\,dt,\qquad
J_*=\sum_q\phi(q)\int_0^\infty R_q(t)^2\,dt.
```

The first equals the radius sum of the overlap estimate. The second includes all same-denominator cross terms with the smaller radius. Define the coincident contribution

```math
D_0=\sum_q\phi(q)\int_{\mathbb R}
  \left|\sum_i b_{qi}1_{I_{qi}}(t)\right|^2 dt
  \le 2J_*.
```

**Proposition.** For every $`0<\epsilon<1`$,

```math
\operatorname{Var} A\ll_\epsilon J_*+H^{2\epsilon}J_*^{1-\epsilon}. \tag{1}
```

Here variance is the integral of the squared modulus after centering. For $`1/2<\epsilon<1`$ we also have

```math
\left|\operatorname{Var}A-D_0\right|
  \ll_\epsilon H^{2\epsilon}J_*^{1-\epsilon}. \tag{2}
```

In (2) the same bound holds for the sum of the absolute values of the individual weighted errors after removing coincidences. These estimates have no restriction on $`H,J_*`$ or the largest weight. For nonnegative centered terms $`b_{qi}=a_{qi}`$, $`I_{qi}=[-s_{qi},s_{qi}]`$, they give

```math
\int_0^1 A(x)^2\,dx\asymp H^2+J_* \tag{3}
```

with absolute constants. Indeed the mean is $`2H`$ and $`D_0=2J_*`$, giving the lower bound by Jensen and positivity. The upper bound follows from (1).

## 1. Absolute errors

Assume $`H,J_*>0`$. For two subfamilies with respective radius sums $`H_1,H_2>0`$ and caps $`w_1,w_2`$ on total weight per denominator, the sum of absolute weighted errors between the two subfamilies is

```math
\ll_\epsilon H_1H_2
  \left(w_1/H_1+w_2/H_2\right)^{1-\epsilon}. \tag{4}
```

Indeed divide the weights in each family by its own radius sum and apply [the absolute error bound](overlaps.md) to the combined list of radius sum two. The bound includes the cross terms, even for two copies of the same family.

Order the terms at each $`q`$ by decreasing $`s_{qi}`$. Assign successive segments of lengths $`a_{qi}`$ on the positive half-line in this order starting at zero. For each $`w=2^j`$, $`j\in\mathbb Z`$, use the portions of weights in $`(w/2,w]`$ as one layer. Its total weight at any denominator is at most $`w`$. Its radius sum $`H_w`$ satisfies

```math
H_w\le\min(H,2J_*/w),\qquad \sum_w H_w=H.
```

In fact the layer contributes at a given $`q,t`$ only if $`R_q(t)\ge w/2`$. The original errors expand into all ordered layer pairs by splitting each weight.

Take $`\theta=1-\epsilon`$ with $`0<\theta<1/2`$. Summing (4) gives a total at most

```math
O_\theta\left(H \sum_w w^\theta H_w^{1-\theta}\right).
```

For $`w\le J_*/H`$ use $`H_w\le H`$ and for $`w>J_*/H`$ use $`H_w\le2J_*/w`$. The dyadic powers in the two sums are $`\theta`$ and $`2\theta-1`$. Both sums converge with total contribution

```math
O_\theta(H^{2-2\theta}J_*^\theta).
```

This proves (2), including the assertion with absolute values. The integral identity in its statement follows by expanding the variance and using the definition of $`E`$ in [the overlap proof](overlaps.md).

## 2. All exponents

If $`H^2\le J_*`$, (2) with $`\epsilon=3/4`$ gives $`\operatorname{Var} A\ll J_*`$. Assume $`H^2>J_*`$. In splitting the weights as before, split each $`b_{qi}`$ proportionally. Group all layers $`w>\sqrt{J_*}`$ together. Their combined radius sum is $`O(\sqrt{J_*})`$ and their combined square sum is at most $`J_*`$. Hence (2) at $`3/4`$ again bounds their variance by $`O(J_*)`$.

For an individual remaining layer, the [absolute error bound](overlaps.md) and its coincident contribution give the variance bound

```math
\ll_\epsilon w H_w+w^{1-\epsilon}H_w^{1+\epsilon}. \tag{5}
```

When $`w\le J_*/H`$, use $`H_w\le H`$. Summing the square roots geometrically gives

```math
O_\epsilon\big(\sqrt{J_*}+ H^\epsilon J_*^{(1-\epsilon)/2}\big).
```

For $`J_*/H<w\le\sqrt{J_*}`$, use $`H_w\le2J_*/w`$ in (5). The first term is $`O(J_*)`$ and the second is $`O_\epsilon(w^{-2\epsilon}J_*^{1+\epsilon})`$, which also dominates the first bound on this range. Again geometric summation gives the same estimate on the sum of the norms. Apply the triangle inequality for centered functions to prove (1). The infinitely many small layers can first be truncated since their omitted weights tend to zero in a finite list of bounded functions.

In particular if the total weight per denominator is bounded by $`w`$ on the whole family then $`J_*\le wH`$, giving

```math
\operatorname{Var} A\ll_\epsilon
wH+w^{1-\epsilon}H^{1+\epsilon}. \tag{6}
```

Here (6) also follows directly by separating the coincident term, as in (5).

## 3. Small lists of distinct centers

Take one centered interval per denominator with unit weight and let $`M=2H`$ be the mean count. If $`M\le1`$, the sum over all ordered pairs of distinct real centers of their intersection contributions over a period is

```math
\ll_\delta M^{2-\delta}
```

for every $`0<\delta<1`$. This is the [absolute error bound](overlaps.md) with $`\epsilon=1-\delta`$ plus the product of the means, since $`M^2\le M^{2-\delta}`$. In particular

```math
M-O_\delta(M^{2-\delta})\le \Pr(A>0)\le M.
```

Indeed $`\mathbb E[A(A-1)]`$ is the sum over distinct real centers and the inequality follows by the first two inclusion-exclusion terms. This also applies to any subfamily of primitive denominators retained in a widest-interval election, with $`M`$ equal to its actual mean.

## 4. General decreasing profiles

Equations (1) and (3) hold as well for a count

```math
A(x)=\sum_{q\ge1}\sum_{\substack{a\in\mathbb Z\\(a,q)=1}}
R_q(|x-a/q|)
```

with arbitrary nonnegative nonincreasing profiles $`R_q`$ on $`[0,\infty)`$. Indeed take finitely many profiles at a time, truncate in range and support, and round down to multiples of $`2^{-j}`$. Increasing the truncation levels, the number of denominators and $`j`$ together gives increasing approximants of the required centered interval form up to endpoints. Monotone convergence proves (3), allowing infinite integrals. For finite $`H,J_*`$ both first and second moments converge and give (1).
