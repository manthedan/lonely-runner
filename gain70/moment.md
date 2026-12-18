# A direct height cutoff for the selected integers

[Statement and proof map](README.md)

Here is an alternative to the height reduction in the [statement](README.md). We work directly on the original list and use the estimates of this supplement. The only earlier paper needed for this route is gain55.md.

## 1. An unrestricted maximizing set

Use [caps](caps.md), [low](low.md) and [high](high.md) through (H8) with **full valuations** in (H7), (H8) and the $`q_{pj}`$. Keep the definition of $`E_u`$ in Section 3 of the high-speed argument unchanged, with its truncated valuations. An upper bound on $`E_u`$ with full valuations still holds by monotonicity of the costs. Maximize on all high integers of our list. The arguments apply unchanged with prime sums taken over the finite set consisting of all primes up to $`2048`$ and all prime divisors of high integers. The uniform estimate (H2) already holds for unbounded lists since its nonzero cost requires both positions below $`16`$. The condition $`g<D_N`$ used for (H7) is unnecessary with full valuations. The lower comparison and any geometry exclusions in [the final calculation](entropy.md) therefore apply before any cutoff.

Omit the optional weighted median refinement (M) in this first pass. Use $`\theta_p=0`$ for $`p\le2048`$ and $`\tau_p=0`$ for $`p\le P_s`$ in this first pass. For larger primes use the choices of Section 3 in the final calculation with the current $`q_p,s`$. Put $`d_1=(d_0+1)/2>1`$ and

```math
H_u^{\mathrm{sum}}(x)=\sum_p\widetilde H_{p,\nu_p(u)}(x).
```

We will bound $`\sum_{u\in S}w_u L_u/N`$ by a constant depending only on the parameter rectangle.

For each prime $`p`$ of our finite set take $`D_p(0)=1`$ and for $`j\ge1`$ take

```math
D_p(j)=
\begin{cases}
  \exp(\alpha_p(G_{pj}-A_{p1})) &p\le P_s,\\
  \exp(\widetilde H_{pj}) &p>P_s.
\end{cases}
```

These majorize the corresponding exponentials for every position and are nondecreasing in $`j`$. For the larger primes the exponent is position independent. The density average

```math
V'_p=(1-1/p)\sum_{j\ge0}D_p(j)p^{-j}
```

is finite by (H3), and equals $`V_p`$ for $`p>P_s`$.

For each $`p`$ expand $`D_p(\nu_p(u))`$ as one plus

```math
\sum_{j\ge1}(D_p(j)-D_p(j-1))\mathbf1_{p^j\mid u}.
```

All coefficients are nonnegative. For every positive integer $`k`$,

```math
\frac1N\sum_{u\ge1,\ k\mid u}e^{-d_1 L(u/N)}
  \le\frac1k\int_0^\infty e^{-d_1L(x)}\,dx
  =\frac{x_0 d_1}{k(d_1-1)}
```

by monotonicity. Expanding the product and summing gives

```math
\frac1N\sum_{u\ge1}e^{-d_1L(u/N)}
\prod_p D_p(\nu_p(u))
  \le C\prod_{p>2048}V_p,\qquad
C=\frac{x_0d_1}{d_1-1}\prod_{p\le2048}V'_p.
```

Jensen's inequality with probabilities $`w_u/(Ns)`$ now gives

```math
\frac1N\sum_{u\in S}w_u(H_u^{\mathrm{sum}}(u/N)-d_1 L_u)
  \le s\log(C/s)+s\sum_{p>2048}\log V_p.
```

Use this in (H8), recalling $`B\ge0`$ and that $`r`$ is bounded. With $`U_p`$ as in (E1),

```math
\begin{aligned}
  \frac{d_0-d_1}{N}\sum_{u\in S}w_u L_u
  &\le -T(\mathcal H_S-\mathcal B_S)
    +Ts\sup r/\kappa+s\log(C/s)+\sum_{p\le P_s}R_p^*\\
  &\quad+\sum_{P_s<p\le2048}G_{p1}q_p^2
    +\sum_{p>2048}U_p(s,q_p,\theta_p)+o(1)
    \le C_1.
\end{aligned}
```

The first term is nonpositive by (H5), the finite terms are bounded, and the sum of the $`U_p`$ over this finite set of primes above $`2048`$ is at most $`0.0089`$ by the uniform tail estimate. Thus $`C_1`$ is independent of $`N`$ and of the actual list. The combination in $`U_p`$ matters here since we do not have to control the product of the $`V_p`$ separately.

## 2. Maximize again after truncation

For $`W_N=\sqrt{\log N}`$ the total weight divided by $`N`$ of selected integers above $`NW_N`$ is $`o(1)`$ by the moment bound, since $`L(W_N)\to\infty`$. Deleting those vertices decreases the objective $`\mathcal H_S-\mathcal B_S-\lambda s`$ by at most twice their mass, since $`s\le1`$, $`0\le f\le1`$ and $`\Pi_u,\lambda\ge0`$.

Maximize again among subsets restricted to $`u\le NW_N`$. By the all-vertex comparison before (H5) and the charge term in Section 6 of [high](high.md), the first maximum was at least

```math
m^2-\lambda m-\mathcal D/\kappa+\Xi_{\mathrm{raw}}+\nu C_L-o(1).
```

Deleting the tail and maximizing again preserves this lower bound up to $`o(1)`$. The term $`\Xi_{\mathrm{raw}}`$ is independent of selection. Retain it over all high integers, including the deleted ones. The proof of [the ratio bound](ratios.md) permits references at these positions and the full correction in (H9) is still available. We may switch to the truncated valuations and prime sums of [high](high.md) on this new selected set. The objective is unchanged by this switch since $`E_u`$ already uses truncated valuations. The proof of (H6) applies to the new maximizing set. The proof of (H7) needs only the height bound on these selected vertices, and the bounds on $`q_p+e_p`$ still hold as before.

Now include the median correction where indicated. Equations (H8) and (E1) apply with $`o(1)`$ errors. Pass to a subsequence with $`s\to s_*>0`$ for the new selected mass. By (H5) the limit is in the certified interval of Section 2 in [the final calculation](entropy.md). For the primes through $`2048`$ the finite upper bounds in Section 5 before subdivision are continuous in $`s>0`$, being maxima over fixed compact cap intervals of minima of finitely many continuous functions. Use the ratio certificate at $`s_*`$ directly as in Section 1 of that calculation. Its error is uniform over all reference positions because the number of breakpoints is bounded and $`\Delta_*\le0.05`$. The uniform tail estimate still applies, and we may take the limit before using the finite subdivisions at $`s_*`$. The same contradiction follows.
