# A final projection at an arbitrary modulus

[Results](README.md) · [Witness tiers](tiers.md) · [Entropy estimate](rate.md)

Fix $`k,t`$ as in [the witness test](tiers.md#1-equivariance-and-coverage), a threshold $`0<\xi<1`$ and a disclosure probability $`0<\theta\le1`$. We show how to restrict the labels modulo a large integer $`d`$ of all points in $`[0,1)`$ with $`w_{k,t}>\xi`$ to a short list with high probability.

## 1. Scales and the retained products

Use independent prime draws $`P_i`$ from [the dictionary](../prime-recall/dictionary.md#3-the-dictionary), numbered from one. We recall the notation here. Each draw first chooses $`J`$ with $`\Pr(J\ge j)=1/j`$ for integers $`j\ge1`$, then a prime uniformly by index from $`2^{J-1}`$ through $`2^J-1`$. At dyadic $`n`$ set $`L_n=n\log n`$. Omit an index $`i_n`$ with the largest $`J`$ among the first $`n`$ draws, with index tie breaking, and put $`M_n=\prod_{i\le n,\ i\ne i_n}P_i`$. Almost surely for all sufficiently large dyadic $`n`$

```math
\log M_n\le C L_n
```

for an absolute $`C`$, and the log product of the distinct primes after deleting **any** $`O(\log n)`$ draws among the first $`n`$ is at least $`L_n/16`$.

Fix $`\epsilon=10^{-3}`$. For a rational $`\alpha\in(0,1/4)`$ use the subprobability $`\mu_n`$ on subsets $`S`$ of $`[1,n]`$ defined as follows. Take a uniform integer $`j\in[\alpha n,2\alpha n]`$ and a uniform subset of size $`j`$. Set the weight to zero unless

```math
i_n\notin S,\qquad \log D_S\le\epsilon L_n,
  \qquad D_S=\prod_{i\in S}P_i.
```

Take $`\alpha`$ small enough in terms of $`\xi`$ for the lost mass to be eventually less than $`\xi/4`$, possible by the cited dictionary bounds. Among retained subsets $`D_S\mid M_n`$ and $`D_S\ge2^{\alpha n}`$.

For each $`d\ge2`$ let $`n(d)`$ be the first dyadic $`n\ge2`$ with $`\epsilon L_n\ge\log d`$. Thus $`L_{n(d)}\asymp\log d`$ with absolute constants. At each scale $`n`$ allow a positive integer $`u\le e^{\epsilon L_n}`$ and take tests at moduli

```math
m_S=uD_S. \tag{3}
```

For the main comparison we will take $`u=1`$ up to but excluding scale $`n(d)`$ and $`u=d`$ at the last scale. This final multiplication forces full agreement modulo $`d`$.

## 2. Uniform tests

Fix $`B>|t|+b+5`$. For a candidate label $`\lambda`$ and a given $`n,u`$ call a point $`y`$ exceptional when

```math
|s_y|\le B e^{2\epsilon L_n},\qquad
\int 1_{\{\lambda_y\equiv\lambda\bmod m_S\}}\,d\mu_n(S)
  \ge n^{-3}. \tag{4}
```

Almost surely for every large dyadic $`n`$ and **all** $`\lambda`$ there is at most one such point over the two scales $`n,2n`$ and all allowed $`u`$. Indeed the [large agreement proof](../prime-recall/dictionary.md#4-large-agreement) still works, since a test in (4) requires agreement modulo $`D_S`$ whatever the multiplier. Two possible points would agree at all but $`O_\alpha(\log n)`$ of the first $`n`$ prime draws. The expected number of offending ordered pairs, conditional on a typical dictionary, is at most

```math
4B^2 c^2\exp\big(4\epsilon L_{2n}
  +O_\alpha((\log n)^2)-L_n/16\big)
```

eventually by product pairs. This bound is summable. Also every exceptional point satisfies $`\lambda_y\equiv\lambda\bmod u`$ directly by (4).

For each retained $`S`$ count the points $`y`$ with

```math
\lambda_y\equiv\lambda\bmod m_S,\qquad
  \left|\frac{\lfloor s_y\rfloor}{m_S}-t\right|
  \le\frac{\lfloor n\ell_y\rfloor}{2n}+\frac3n. \tag{5}
```

For large $`n`$ this includes all true contributors at the time $`s+m_St`$ in the indicated residue cover, whenever $`s\in[0,1)`$. Indeed the error in time divided by $`m_S`$ is at most $`2/2^{\alpha n}`$ and the error from length rounding is at most $`1/(2n)`$.

Remove any exceptional point. Write $`N=(N_1,N_2)`$ for the counts in (5) after removal, in the two categories of earlier tiers and the remaining points. Let $`D=(D_1,D_2)`$ count just the disclosures in the same tests. For rational $`v_i\in(0,1)`$ and $`w_i=1-\theta+\theta v_i`$ we have almost surely

```math
\sup_{u,\lambda}
  \left|\int(v_1^{D_1}v_2^{D_2}-w_1^{N_1}w_2^{N_2})\,d\mu_n\right|
  \longrightarrow0. \tag{6}
```

Indeed [the proof with two categories](../prime-pole/tiers.md#3-reconstruction-and-entropy-at-each-tier) applies. Every test participant lies in the window in (4). After truncating at total count $`M`$ for upper and lower estimates, the expectation error is at most $`\max(w_1,w_2)^M`$. The influence weights of the independent disclosure bits sum to at most $`M`$ and are each at most $`n^{-3}`$. The resulting bounded differences estimate gives $`2e^{-2a'^2n^3/M}`$ for a deviation of size $`a'>0`$. It suffices to check the label modulo $`u M_n`$ for a given $`u`$. Even summing over all allowed $`u`$ gives just $`\exp(O(L_n))`$ cases eventually, so the same summable estimates and passage to limits prove (6).

In particular use a fixed finite set of such tests and an error tolerance $`\rho>0`$ such that, for two realizations satisfying these bounds, equality of the disclosed counts at every retained subset implies

```math
\left|\mu_n(N^{(1)}=(0,k-1))-\mu_n(N^{(2)}=(0,k-1))\right|<\xi/4.
\tag{7}
```

This follows from [finite binomial inversion](../prime-pole/counts.md#1-rounded-tests) in two variables by taking subsequential limits of subprobabilities on the integer pairs. Each generating function on the open unit bidisk converges by geometric tails, and a dense rational choice of $`v_1,v_2`$ forces equality of the coefficients by applying uniqueness in each variable.

## 3. Success after the extra projection

Fix one dictionary typical for the preceding assertions and for the almost sure [subset ergodic theorem](../prime-recall/dictionary.md#2-averages-over-subsets-of-independent-draws) in the Palm law for the tests below. This is possible by Fubini. For a root $`x`$ with $`s_x\in[0,1)`$ and $`w_{k,t}(x)>\xi`$ use candidate $`\lambda=\lambda_x`$. Then $`x`$ is exceptional eventually for every $`u`$. With $`u=1`$ we have almost surely for every such point and all sufficiently large dyadic $`n`$

```math
\mu_n(N=(0,k-1))>\xi/2. \tag{8}
```

In detail let $`f=f_{k,t}`$ and let $`b_\gamma`$ be the Palm test for some other point at normalized time $`s'`$ with $`\big|\,|s'-t|-\ell/2\,\big|\le\gamma`$. Use the rooted operators $`T_e`$ of [the witness calculation](tiers.md#1-equivariance-and-coverage). Write $`W`$ for the Palm sample. Almost surely on $`w_{k,t}>\xi`$ we have eventually

```math
\int (f-b_{5/n})(T_{D_S}W)\,d\mu_n(S)>\xi/2. \tag{9}
```

Indeed the full subset average of $`f`$ tends to $`w_{k,t}`$, and truncation loses at most $`\xi/4`$. The upper limit of the average of $`b_{5/n}`$ is at most the conditional expectation of $`b_\gamma`$ on $`\mathcal I`$ for every fixed rational $`\gamma>0`$. This tends to zero almost surely by the product pair bound $`\mathbb E b_\gamma\le4c\gamma`$. At successes counted in (9) without a boundary point the true nonroot counts agree with the rounded tests (5), since the error including the enlargement is below $`5/n`$. Thus (8) follows by the Palm formula and eventual uniqueness of the exceptional point.

The important extra assertion is that for $`n=n(d)`$ and $`u=d`$, (8) holds for all these roots **with probability tending to one** as $`d\to\infty`$. Indeed (9) fails among the indicated roots with Palm probability tending to zero. The same probability bound applies with $`W`$ replaced by $`T_d W`$, since this preserves the law and $`w_{k,t}`$. The composed tests have exactly the modulus $`dD_S`$ and the earlier tier tags of retained points persist by (2).
The same rounding comparison applies. The Palm formula bounds the expected number of failing roots in $`[0,1)`$ by $`o(1)`$ apart from the common exception-uniqueness event, whose failure probability tends to zero separately. We use just one extra projection per final scale, without requiring almost sure convergence simultaneously over all $`d`$.
