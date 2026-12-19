# Removing blocks to force a path across the gap

[Main results and proof index](README.md)

We prove the anchored graph assertion in [the main theorem](README.md) using the [path inequalities](paths.md#3-the-interval-missed-by-every-even-path) and [specified divisors](prediction.md). Suppose on a large family $`|c|`$ has largest prime factor of limiting exponent at most

```math
\eta=\nu^3/4096.
```

As in [Prediction §1](prediction.md#1-a-short-part-cannot-be-omitted), assume the largest square divisor of $`|c|`$ is subpower. Each maximal prime power dividing $`|c|`$ thus has size at most $`N^{\eta+o(1)}`$.

Pack these prime powers successively, closing a block whenever the product in it reaches $`N^\eta`$. Include the final remainder if present. The number of blocks is bounded in terms of $`\eta`$ since $`[c]=\alpha\le1`$. Take common bands on a further large restriction, so all blocks have limiting exponents $`\theta_j\le2\eta`$. Merge any blocks of exponent zero into a positive block. Such a block exists since $`\alpha>0`$.

Use the simultaneously attainable functions $`\rho,e,r`$ in [Prediction §2](prediction.md#2-the-effect-of-a-block). Start with every index present and remove any one index. Now

```math
0<\rho\le2\eta<\min(\nu,1/2),\qquad e\ge\nu
```

by the short-part claim. In particular $`\alpha\ge\nu`$. Use the threshold

```math
\gamma=\nu^2/32.
```

As long as some index would raise $`e`$ by more than $`\gamma`$, remove such an index. At the end of these removals denote the current values by $`e_0,\rho_0,r_0`$. Since $`e`$ is nondecreasing, at most $`e_0/\gamma`$ extra indices were removed and

```math
\nu\le e_0\le\alpha,\qquad
\rho_0\le2\eta(1+e_0/\gamma)\le\nu e_0/50. \tag{1}
```

The last inequality uses $`\nu\le1`$ and $`66/4096<1/50`$. In particular some indices remain since $`\rho_0<\alpha`$. From now on remove the remaining indices in any order. Each step raises $`e`$ by at most $`\gamma`$, even after other removals, by supermodularity. It raises $`\rho,r`$ by at most $`2\eta`$ each.

For the fixed positive integer $`i=\lfloor1/e_0\rfloor`$ consider the path comparison value

```math
L=i e+\rho+(i-1)r.
```

At the start of this last stage we have $`L\le i e_0+i\rho_0\le1+\nu/50`$ by (1). Hence $`L\le1`$ by the excluded interval $`(1,1+\nu)`$ from the even paths. Thereafter its increase at any one step is at most

```math
i(\gamma+2\eta)\le(\gamma+2\eta)/\nu<\nu.
```

At the end all indices have been removed, $`\rho=\alpha`$, and

```math
L\ge i e_0+\alpha\ge(i+1)e_0>1.
```

The first step above one contradicts the same excluded interval. This proves the assertion for $`c`$. Swapping the endpoints proves it for $`b`$.
