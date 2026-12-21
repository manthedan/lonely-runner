# Comparing all subsets

[Statements](README.md) · [Projection](projection.md)

Take $`I\supseteq J`$ maximizing $`\max(a_{2,I},a_{3,I})`$, choosing an inclusion-maximal maximizer. Fix a role $`i\in\{2,3\}`$ attaining the maximum and write

```math
a=a_{i,I},\qquad C=\mathcal P\setminus I,\qquad s=b_I-a.
```

At $`J`$ the second-role exponent was at least $`a_2\ge a_3/2\ge\delta_0 u`$, so $`a\ge \delta_0 u>0`$. By (31) and (32), $`s>0`$ and $`C\ne\emptyset`$.

For each $`S\subseteq C`$ put

```math
\theta_S=\theta_i(I,I\cup S),\qquad
\alpha_S=a_{i,I\cup S}=a+\theta_S-u_S.
```

The exponents $`\theta_S`$ are nondecreasing under inclusion by (21). We have $`\theta_\emptyset=0`$, and $`\theta_S<u_S`$ for nonempty $`S`$ by the maximal choice of $`I`$. Also $`\alpha_C\le0`$.

## 1. Branch counts

At every $`S\subseteq C`$ take a bin $`Z_{I\cup S}`$ with the largest number $`R_S`$ of different reverse branches to $`I`$. That is, count different tuples of primes on $`S`$ with a digit $`j\bmod q_S`$ there. Pass to limiting exponents $`\rho_S=[R_S]`$. We have

```math
\rho_S\ge\rho_{I,I\cup S}.
```

Indeed, support bounds the entropy in each bin.

Take the role $`i`$ point collection at that bin as in [Projection §2](projection.md#2-stable-widths). It satisfies **all** the hypotheses of [Projective digits §1](../product-branches/README.md#1-branches-and-points) with $`T=T_{i,I}\gtrsim N^{.625}`$. In particular for any branch used, and any $`S'\subseteq S`$, its restriction to $`S'`$ matches $`\asymp_* T N^{\theta_{S\setminus S'}}`$ points. This is (22) with the earlier subset $`I\cup(S\setminus S')`$. The Chinese remainder theorem identifies digits modulo $`q_S`$ with tuples of the projective directions $`(1,-j)`$ at its prime factors, and content does not affect any of these tests.

## 2. The degree inequalities

Put $`\lambda_S=\lambda_{I,I\cup S}`$. We have $`\lambda_S\le u_S`$, with $`u_S-\lambda_S`$ nondecreasing under inclusion by the entropy chain rule applied to the tuples of primes given $`Z_I`$.

By (30) and (24),

```math
n_{I\cup S}\ge[K]-2u_I-2a-b_I+\lambda_S-\rho_S.
```

For an upper bound use (25) and $`b_{I\cup S}\ge b_I-\lambda_S`$ from (24). This gives

```math
\lambda_S+\rho_S\ge2u_S-a+s.
```

When $`\alpha_S>0`$, (26) instead gives

```math
\lambda_S-\rho_S\le u_S+s-3\theta_S.
```

These are exactly [Projective digits (5)](../product-branches/README.md#2-simultaneous-bounds), with $`a\ge\delta_0 u`$ and $`\alpha_C\le0`$ as required there. The intervals were chosen to make this impossible by that theorem. This contradiction proves (3).
