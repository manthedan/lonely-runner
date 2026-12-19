# Quantized disclosure

[Results](README.md) · [Real resolution](scales.md) · [Entropy cost](entropy.md)

## 1. Rounded tests

Fix rational $`t`$, a small $`\alpha`$ as in [Scales §2](scales.md#2-the-prime-products), $`R>1`$ and $`B>|t|+b+4`$. With the dictionary there set

```math
\delta_n=2^{-\lceil L_n/\log 2\rceil}.
```

Round each point's time down at mesh $`\delta_n`$ relative to its tile $`l+D`$, $`l\in L`$. That is, replace $`s_y`$ by

```math
\bar s_{y,n}=l+\delta_n\lfloor(s_y-l)/\delta_n\rfloor.
```

Its tile is known from $`s_y,z_y+\mathbb Z_p`$, since $`l+\mathbb Z_p=z_y+\mathbb Z_p`$ fixes $`l`$ modulo $`\mathbb Z`$ and $`l\le s_y<l+1`$ fixes the integer. Round each length down at mesh $`1/n`$, writing $`\bar\ell_{y,n}`$.

For each candidate $`(u,\lambda)`$ with $`u\in\delta_n\mathbb Z\cap[-R,R]`$ and each retained subset $`S`$, test the points $`y`$ satisfying

```math
z_y\in p^{-k_S}\mathbb Z_p,\qquad
\lambda_y\equiv\lambda\bmod d_S,\qquad
  \left|\frac{\bar s_{y,n}-u}{r_S}-t\right|
  \le\frac{\bar\ell_{y,n}}2+\frac3n. \tag{8}
```

For large $`n`$ this includes every actual point in the indicated restriction whose interval of length $`r_S\ell_y`$ covers $`s+r_St`$, where $`|s-u|\le\delta_n`$. Indeed the normalized error from the two time roundings is at most $`2\delta_n e^{3\epsilon L_n}=o(1/n)`$ by [(6)](scales.md#2-the-prime-products). In particular some point passes by coverage. Also every point passing lies within the time range and pole range of the [exception test (7)](scales.md#3-a-simultaneous-exception-bound).

Remove any exceptional point for the candidate at this scale. Write $`N_S`$ for the count in (8) after removal, $`D_S`$ for the corresponding count among independent disclosures at probability $`\theta`$. We suppress dependence on the scale and candidate. For each rational $`v\in(0,1)`$ and $`w=1-\theta+\theta v`$,

```math
\sup_{(u,\lambda)}
  \left|\int (v^{D_S}-w^{N_S})\,d\mu_n(S)\right|
  \longrightarrow0\quad\text{almost surely}. \tag{9}
```

This is the [bounded differences estimate for sparse disclosures](../prime-recall/counts.md#1-counts-for-a-candidate). Indeed for each term with $`N_S>M`$ use just $`M`$ tested points for an upper bound on $`v^{D_S}`$ and zero for a lower bound. Either expectation differs from the desired one by at most $`w^M`$. The influence weights of the disclosure bits on the integral are bounded by $`n^{-3}`$ by (7) and sum to at most $`M`$.
Thus the probability of deviation above a fixed $`a'>0`$ for either bound is at most $`2\exp(-2(a')^2 n^3/M)`$. There are just $`O_R(M_n/\delta_n)`$ distinct candidates to check, including every label since the test and removal use only its residue modulo $`M_n`$. This cost is $`\exp(O_R(L_n))`$ eventually. Apply the summable bound conditional on a typical dictionary and take $`a'\downarrow0`$, $`M\to\infty`$.

Here is the finite consequence needed for comparisons. Given any $`\eta>0`$ there is a finite list of rational $`v`$ as above and $`\rho>0`$ such that if two empirical count measures on the nonnegative integers, each of mass at most one, have generating functions differing by at most $`2\rho`$ at the corresponding $`w`$, their masses at zero differ by less than $`\eta`$. Otherwise take a subsequential limit at each integer, using increasing finite lists exhausting the rational choices and $`\rho\downarrow0`$. The limiting generating functions agree at all those $`w`$ by geometric tails, hence have the same constant term by uniqueness of analytic functions. This is [binomial inversion](../prime-recall/counts.md#3-binomial-inversion) and requires no bound on the tails at high counts.

## 2. A positive fraction of empty tests

Fix $`0<\xi<1`$. Choose $`\alpha`$ sufficiently small in terms of $`\xi`$ for the mass lost in [(5)](scales.md#2-the-prime-products) to be eventually below $`\xi/4`$. Consider all points $`x`$ with $`|s_x|\le R-1`$ and $`w_t(x)>\xi`$ in [(3)](scales.md#1-projecting-around-a-point). At each one put

```math
u_n=\delta_n\lfloor s_x/\delta_n\rfloor,
  \qquad\lambda=\lambda_x.
```

Almost surely, for every such point, at all sufficiently large dyadic $`n`$ the unique exceptional point at $`(u_n,\lambda)`$ is $`x`$ and

```math
\int 1_{\{N_S=0\}}\,d\mu_n(S)>\xi/2. \tag{10}
```

Indeed $`z_x\in p^{-k_S}\mathbb Z_p`$ for every term eventually by $`k_S\log p\ge2\tau L_n`$. Thus $`x`$ is exceptional by the total mass bound, and the pole coset around $`x`$ for a projected test is the very subgroup in (8). The exact success test $`f_t(V_S X)`$ at this root has retained mass at least $`3\xi/4`$ eventually by [(4)](scales.md#2-the-prime-products). Discrepancies from rounding and widening can cost only $`o(1)`$ in mass. For each fixed $`\gamma>0`$ and large $`n`$, they require another point in that projection at normalized time $`s'`$ with

```math
\left|\,|s'-t|-\ell/2\,\right|\le\gamma.
```

This event has Palm probability at most $`4c\gamma`$ by product pairs. Its untruncated subset average converges to the conditional probability given $`\mathcal I`$, by (4) again. Along a countable sequence $`\gamma\downarrow0`$ these conditional probabilities decrease to zero almost surely. This proves (10).

## 3. Comparing at one scale

At dyadic $`n`$ the following finite observation suffices to compute the disclosed counts in (8) **before** removing the exceptional point.

* Use all tiles meeting $`[-R-B,R+B]\times p^{-K_n}\mathbb Z_p`$. There are finitely many, since $`L`$ is discrete with compact tile closure.
* In each tile record the count of disclosed points and, for each, its two rounded values and its label modulo $`M_n`$. The pole tests in (8) are determined by the tile since $`k_S\ge0`$.

Take the finite list and tolerance $`\rho`$ from §1 with $`\eta=\xi/4`$. Consider two realizations with the same finite observation, each satisfying the simultaneous uniqueness conclusion of [Scales §3](scales.md#3-a-simultaneous-exception-bound) and the bound by $`\rho`$ in (9) for this list. Suppose $`x`$ in the first realization is undisclosed, is exceptional at $`(u_n,\lambda_x)`$ and satisfies (10). Then there must be an exceptional point for that candidate in the second realization too.

Indeed otherwise the disclosed counts agree even after the specified removals, since $`x`$ is undisclosed. By (9) the two empirical laws of $`N_S`$ have generating functions differing by at most $`2\rho`$ on the finite list of arguments. The second law must therefore have positive mass at zero. But without an exceptional point there, coverage gives $`N_S\ge1`$ for every retained term. This proves the comparison.

## 4. Exact recovery

Take two conditionally independent copies given the complete disclosed observation in [Theorem 1](README.md#2-results), with one independent dictionary shared between them. Require all almost sure statements for rational choices of the parameters, with $`R,B`$ integers. At any active point $`x`$ of the first copy choose $`t,\xi,\alpha,R,B`$ as in §2 using (3). If $`x`$ is undisclosed, §3 gives an exceptional point in the second copy at every sufficiently large dyadic scale, at the candidates $`(u_n,\lambda_x)`$. The adjacent-scale assertion in [Scales §3](scales.md#3-a-simultaneous-exception-bound) makes these the same point $`y`$ throughout. It satisfies $`s_y=s_x,\lambda_y=\lambda_x`$ by the last assertion there. If $`x`$ is disclosed, use its disclosed match $`y`$, which has the same time and label directly and hence is exceptional eventually.

Now the disclosed counts agree after the respective removals in both copies. Thus the empirical count law in the second copy has positive mass at zero for large scales by the same comparison. In some retained term no point other than $`y`$ covers $`u_n+r_S t`$, by the enlargement used in (8). The remaining closed intervals there are locally finite, so they miss a neighborhood of that time. By coverage, $`y`$ alone covers that neighborhood. This proves activation of $`y`$, and the reverse inclusion follows by symmetry.

For measurability, condition the sum of atoms of the active $`(s,\lambda)`$ with weights

```math
e^{-|s|}(1+|z|_p)^{-2}
```

on the observation. It is finite in expectation by the intensity bound. Its atoms are exactly the recovered pairs by the two-copy identity, and can be enumerated measurably as for [ordinary reconstruction](../prime-recall/reconstruction.md#2-measurable-recovery). To suppress observations on a fixed bounded window, one may first thin the disclosed list further if $`\theta=1`$. For $`\theta<1`$, conditional on the process and the observations outside the window there is positive probability of no disclosures inside it. The same decoder thus works with those observations simply omitted almost surely. Auxiliary independent thinning can be removed by conditioning again. This proves Theorem 1.
