# Counting branches

[Statements](README.md) · [Moments](moments.md) · [Freezing coordinates](freeze.md)

We prove Theorem 1 by induction on $`|S|`$. At $`S=\emptyset`$ there is nothing to prove.

## 1. A block of coordinates

For each $`I\subseteq S`$ put

```math
\beta_I=\theta_S-\theta_{S\setminus I}.
```

By (1) there is a nonempty inclusion-minimal $`J\subseteq S`$ with $`\beta_J<u_J`$. Write $`\beta=\beta_J`$, $`u=u_J`$. Thus $`\beta_I\ge u_I`$ for all proper subsets $`I`$ of $`J`$, including the empty set. Restrict the branches to $`J`$. Each restriction matches $`\asymp_* T'=T N^{\theta_{S\setminus J}}`$ points.

Let $`\mathcal B`$ be these distinct restrictions, $`R=|\mathcal B|`$, $`\rho=[R]`$, taking further subsequences as needed. Let $`U`$ be the number of points. We have $`U\asymp_*T'N^\beta`$. For fixed coordinates on $`I\subseteq J`$ (both primes and directions specified), the number of extensions in $`\mathcal B`$ is

```math
\lesssim N^{2(\beta-\beta_I)}.
\tag{10}
```

To see this, among $`\lesssim T'N^{\beta-\beta_I}`$ possible points each extension matches $`\gtrsim (T')^2`$ ordered nonparallel pairs. Indeed the points on any line through the origin number $`\lesssim G\le N^{.4}`$. For such a pair the nonzero determinant of the primitive representatives, polynomially bounded, has to contain every prescribed prime. Thus at most a subpower of extensions are possible by the divisor bound, since the first point determines each prescribed direction.

## 2. The moment bound

With the symbols of [Moments](moments.md) and directions denoted by $`b_i`$ for a branch $`b`$, take

```math
F=\sum_{b\in\mathcal B}\prod_{i\in J}
  \left(1_{\{\sigma_{p_i}=b_i\}}-\frac1{p_i+1}\right).
```

At each branch the sum of the product over the $`U`$ actual points is $`\gtrsim T'`$. Indeed the full indicator gives this lower bound. Each other term retains indicators on a proper $`I\subsetneq J`$ and has absolute sum

```math
\lesssim T' N^{\beta-\beta_I+u_I-u}
  \le T' N^{\beta-u}.
```

Consequently $`U^{-1}\sum_x F(x)\gtrsim R N^{-\beta}`$.

Take $`l`$ as in [Moments §2](moments.md#2-the-choice-of-moment). To apply (9), take $`h_{\mathbf p}`$ to be the indicator that the symbols on $`\mathbf p`$ give one of the prescribed branches on this tuple. The right side of (9) uses the $`l`$th moment of the total number of matched branches. Expand and choose the branches in order. If the next branch shares no primes with any previous one, it costs at most $`R N^{-u+o(1)}`$ in this expectation. If it shares exactly the positions of a nonempty proper $`I`$, there are $`O_{l,|J|}(1)`$ choices of those primes. The directions at shared primes agree with previous prescriptions whenever the term is nonzero. The remaining choices and probability therefore cost

```math
\lesssim N^{2(\beta-\beta_I)-u+u_I}
  \le N^{2\beta-u-d_*},
  \qquad d_*=\min_{i\in J}d_i
```

by (10). Sharing all primes costs a constant. Applying (8) and (9) gives

```math
2\rho\le 2\beta+.77u+
  \max(0,\rho-u,2\beta-u-d_*).
\tag{11}
```

For $`|J|\ge2`$ we have $`\beta\ge u-d_*\ge u/2`$, by deleting a smallest position. Thus in all three cases $`\rho\le 2\beta-.115u`$.

## 3. A single prime

When $`|J|=1`$ and $`\rho>\beta`$ we improve to

```math
\rho\le 2\beta-.23u.
\tag{12}
```

This also works for $`\beta`$ much smaller than $`u/2`$.

Write $`F=\sum_p f_p`$ with $`f_p=h_p-\mathbb E h_p`$. For each actual point let $`V(x)=\sum_p h_p(x)`$. Retain the points with $`V(x)`$ at least half the average. This keeps at least half the sum of $`V`$, and there

```math
V(x)\gtrsim R N^{-\beta},\qquad
\sum_p\mathbb E h_p\lesssim R N^{-u}=o(V(x)).
```

Since $`V(x)`$ grows by a power, on this subset

```math
\sum_{p_1,\ldots,p_l\ {\mathrm{distinct}}}\prod_{j=1}^l f_{p_j}(x)
  \ge (1-o(1)) V(x)^l.
```

In fact the unrestricted sum is $`(V(x)-o(V(x)))^l`$, and a repetition costs $`O_l(V(x)^{l-1})`$ by $`|f_p|\le1`$ and $`\sum_p|f_p|\le 2V(x)`$.

The random polynomial on the left has second moment at most

```math
l!\left(\sum_p \mathbb E |f_p|^2\right)^l
  \lesssim (R N^{-u})^l
```

by independence and centering, since only reorderings contribute. Apply (6) on the retained subset, using $`U`$ as upper bound on its size. By convexity with the discarded values set to zero, this gives

```math
U (R N^{-\beta})^l
  \lesssim (U N^{1.003-\gamma})^{1/2}(R N^{-u})^{l/2}.
```

Rearrangement with (7) proves (12).

## 4. Completing the induction

In all cases $`\rho\le1.90\beta`$, since $`\beta<u`$. For each fixed restriction to $`J`$, take the matching points and the remaining branches on $`S\setminus J`$. They satisfy exactly the original requirements there. Apply the induction hypothesis to a largest such family, taking another subsequence if needed. The exponents add to at most

```math
1.90\beta+1.90\theta_{S\setminus J}=1.90\theta_S.
```

If $`\theta_S\le.1\min_{i\in S}d_i`$, the many-position case for $`J`$ is impossible, since it requires $`\beta\ge u/2`$. For a single position, (12) excludes $`\rho>\beta`$. The stronger conclusion follows by the same induction.
