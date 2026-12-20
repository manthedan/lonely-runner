# A variance argument at one center

[Main results and proof index](README.md)

Fix the two labels $`x,z`$ and consider their contribution to $`\nu_s`$ in Theorem 1. Write $`g=(x,z)`$. The pair condition and both hit errors are invariant under translations by $`1/g`$. Conditional on time modulo $`1/g`$ we are uniform over these translations. Integer shifts of our lift have no effect on the tests.

Write $`a_r=\nu_r(z/g)`$ and $`e_r=\nu_r(g)`$ at a prime $`r\mid g`$. Put

```math
V_r=\max(0,\min(e_r,\nu_r(n_z)-a_r)),
```

taking $`\nu_r(0)=\infty`$. Over all the translations, $`n_z`$ runs through one coset modulo $`z/g`$ in the integers modulo $`z`$. Thus if $`r^{a_r}\nmid n_z`$, the coordinate $`V_r`$ stays zero. Otherwise $`V_r`$ is the valuation of a uniform residue modulo $`r^{e_r}`$, capped at $`e_r`$. All these coordinates are independent by the Chinese remainder theorem. In particular

```math
\Pr(V_r\ge j)\le r^{-j}\quad(j\ge1),\qquad
\operatorname{Var}(V_r)\ll 1/r. \tag{3}
```

For primes not dividing $`g`$ take $`V_r=0`$.

A label $`w`$ gives a hit at the center of $`z`$ precisely when

```math
z/(z,w)\mid n_z,\qquad
(w/z)|zt-n_z|\le s/N.
```

The error test is fixed and the divisibility test is increasing in the $`V_r`$. Indeed all lower digits at primes where the valuation is below $`a_r`$ are fixed. In particular $`F=\min(K,|\mathcal C_z|)`$ is increasing. For each $`r`$ and $`w\in\mathcal C_z`$ we have

```math
\nu_r\!\left(\frac{g}{(g,w)}\right)\le V_r.
```

When this left side is positive, changing $`V_r`$ to zero removes $`w`$ from the count. Thus on $`|\mathcal C_z|\le K`$ if any $`w`$ gives a positive value at $`r`$, we have $`F(V)-F(V^{r\to0})\ge1`$. Consequently the integrand of (1) is bounded above by

```math
\sum_{r\in\mathcal P}\beta_r V_r
\big(F(V)-F(V^{r\to0})\big).
```

With all other coordinates fixed the covariance of $`V_r`$ with $`F`$ is at least half the conditional mean of the product in this sum without $`\beta_r`$. In fact it equals half the expectation of

```math
(V_r-V'_r)\big(F(V)-F(V^{r\to V'_r})\big)
```

for an independent copy. All terms are nonnegative, and keeping the cases where one coordinate is zero gives the assertion by symmetry and $`\Pr(V_r=0)\ge1/2`$.

Average over all coordinates. Independence makes the covariance with $`V_r`$ equal to the mean of the conditional covariances. The conditional integral given time modulo $`1/g`$ is therefore at most

```math
2\operatorname{Cov}\left(F,\sum_{r\in\mathcal P}\beta_r V_r\right)
  \ll K\left(\sum_{r\in\mathcal P}\beta_r^2/r\right)^{1/2}
```

by Cauchy and (3). Now $`\nu_s(1)\ll_C1`$ by the [individual-pair count](../prime-gap/inputs.md#1-projection-to-a-pair), proving Theorem 1.
