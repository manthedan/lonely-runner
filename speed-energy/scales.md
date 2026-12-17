# Combining three dyadic scales

[Main results and proof index](README.md)

Use the notation and assumptions of [Rational arcs](rational.md), allowing a different $`Q`$ for each sum. All three label sets satisfy the same upper bound $`\mu N`$ and the relative power cutoff there. Suppose that for each prime through $`H^A`$, at least one of the three supports contains no multiple of that prime.

**Claim.** The integral of a product of three such sums, with either sign permitted in each phase, outside the principal interval

```math
q=1,\qquad |u|\le H^\eta\min_i Q_i
```

is $`O(\mu H^{-\gamma}/(YH))`$ for a fixed $`\gamma>0`$. This is a bound on the absolute value of the integral. In particular we retain cancellation across unit residues in one term.

By [Minor arcs](minor.md) and Hölder it remains to work on the rational arcs, which are disjoint since $`N=H^{\omega(1)}`$. Their measure in this chapter is $`\sum_{q\le H^A}\sum_{a\in U_q}\int du`$, already including the normalizing factor $`YH`$. Use the decomposition $`B_Q=R+Z_q`$ from [Rational arcs](rational.md) separately on each factor.

## 1. The constant projection

For $`|u|\le QH^\eta`$, let $`R_0`$ be the average of $`R`$ over $`a\in U_q`$. Use $`R_0=0`$ on the larger offsets, which are treated entirely by the conductor estimates. For any fixed $`B_0`$ we have, with $`X=H/Q`$,

```math
|R_0|\lesssim
  \frac1Q\sum_{\substack{ks=q\\s\ge X H^{-2\eta}\\s>1}}\mu_k/s
  + O(H^{-B_0}).
```

Indeed group labels by $`k=(v,q)`$, $`q=ks`$. Only $`s>1`$ occurs. If $`s<XH^{-2\eta}`$, the phase $`v\theta`$ stays a distance $`\gg H^{2\eta}/X`$ from an integer and smooth decay applies. Otherwise use (4) of [Projection](projection.md) with conductor one. Only $`O(Xl/s)`$ positive multipliers can contribute for $`l\mid s`$, each weighted by $`\lesssim1/l`$ before the normalization by $`H`$.

The duration in $`u`$ is at most $`2QH^\eta`$. Take the cube inside the sum up to divisor losses. Summation over unit residues costs at most $`ks`$. Using $`\sum_{s\ge XH^{-2\eta}}s^{-2}\ll H^{2\eta}/X`$, the cubic cost up to negligible errors is bounded by

```math
H^{3\eta+o(1)}(Q^2 X)^{-1}\sum_k k\mu_k^3.
```

For a second factor $`Z'_q`$ the mixed square integral costs at most

```math
H^{3\eta+o(1)}(Q X)^{-1}\sum_k k\mu_k^2\mu'_k,
```

using $`|Z'_q|\lesssim\mu'_q`$, the full duration of $`R_0`$, and $`\sum_s\mu'_{ks}\lesssim\mu'_k`$ by (3) of [Rational arcs](rational.md). Both estimates are $`O(\mu H^{-\gamma})`$ for some $`\gamma>0`$ since $`QX=H`$, $`\sup_k k\mu_k^2\ll H^{1-\kappa/3}`$ and the sum of either sequence of masses is $`\lesssim\mu`$.

## 2. The other projections

The integral of $`|R-R_0|^3`$ is $`O(\mu H^{-\gamma})`$ by (5) of [Rational arcs](rational.md) and the divisor bound. We still need the integral of $`|Z'_q||R-R_0|^2`$. It suffices to sum the bounds for individual conductor components up to subpower losses.

Let $`Q'`$ be the parameter of the central factor. Its cost is $`\lesssim\mu'_q/Q'`$ and it restricts $`|u|\le Q'H^\eta`$. Use dyadic bands of $`u/Q`$ as in the cubic estimate, so $`U\ll Q'H^\eta`$. On a projected term the lifting and change of variables cost $`kdQ/(Qd)^2=k/(Qd)`$ in the square estimate. We can use $`L\ge H/(Qd)`$. For the integrated square over all angular values, before the central factor, the supremum and (4) of [Two-sided estimates](operators.md) give a bound

```math
\lesssim (krU/H)\,m^2
```

since $`D=rU`$. Using also (3) there with $`T=H/k`$, and $`m^{3/2}P^{1/4}\le m^2+P`$, the two bounds together give

```math
\lesssim Q'H^\eta\,(m^2+P)
\min\left(y,\ 1+y^{1/2}(k/H)^{1/4}\right),\qquad y=kr/H. \tag{1}
```

The factor $`Q'`$ cancels against the central weight. Take the supremum of $`m^2+P`$ over $`d`$, whose sum over $`k,r`$ is $`\lesssim\mu`$ by (3) of [Projection](projection.md). Summing the central weight $`\mu'_{dkr}`$ over $`d`$ costs $`\lesssim\mu'_{kr}`$. For $`y\le H^{-\kappa/8}`$ use the first entry of the minimum. For $`H^{-\kappa/8}<y<H^{\kappa/8}`$ use $`\mu'_{kr}\ll H^{-7\kappa/32}`$ by (2) of [Rational arcs](rational.md) and the first entry. For $`y\ge H^{\kappa/8}`$ use $`\mu'_{kr}\ll1/y`$, $`k/H\le y`$, and the second entry. Each case gives a relative power saving including the factor $`H^\eta`$.

By Hölder on the cubic estimates and Cauchy on the mixed squares, this treats products with at most one central factor.

## 3. Two or three central factors

All three central factors can coexist only on the stated principal interval, by the common-prime hypothesis.

With two central factors, nonzero terms force every label in the remaining support to be a unit modulo $`q`$. If that third factor has large offsets, all conductors besides one integrate to zero in $`a`$ as usual. We spell out the residual constant calculation also on those offsets. For $`q>1`$, $`k=1`$, average over the units by (4) of [Projection](projection.md). For every $`u`$ the result has size at most $`H^{o(1)}/(Q q)`$, by counting the nonzero multipliers as in §1. Moreover if

```math
q < \frac{H^{1-2\eta}}{\max(Q,Q',Q'')},
```

where $`Q',Q''`$ are the central parameters, then on the intersection of the two central supports $`|u|\le\min(Q',Q'')H^\eta`$ the phase remains separated from zero on the scale $`1/X`$ by a power of $`H`$, so the third factor is negligible. The duration after including all three outer factors is at most $`2H^\eta/\max(Q,Q',Q'')`$. If this maximum is at least $`H^{\kappa/8}`$ the saving follows by divisor summation alone. Otherwise the necessary $`q`$ is at least $`H^{1-2\eta-\kappa/8}`$, and (2) of [Rational arcs](rational.md) gives the saving on one central mass. Summing the other supplies the factor $`\mu`$ in both cases. For $`q=1`$ and large offsets of the third factor the elementary bound for a unit residue cannot be used. This case is handled next.

For $`q=1`$ the central decomposition is particularly simple. If $`|u|\le(\min Q_i)H^\eta`$ every term is central. For larger $`|u|`$ use the case of two central factors only when exactly two are central. On the support of those two one has $`|u|\le\min(Q',Q'')H^\eta`$. If this extends above a sufficiently small fixed multiple of $`H`$, then $`Q',Q''\gg H^{1-\eta}`$. Trivial bounds on the three factors and integration over the two central supports cost $`O(\mu^3 H^{-1+2\eta+o(1)})`$. Otherwise Poisson decay of the third factor is rapid whenever $`|u|>QH^\eta`$, since $`|u|v/(YH)`$ stays below $`1/2`$ and above a fixed multiple of $`H^\eta/X`$. The case of fewer central factors is already covered by the unweighted cubic and mixed square estimates, which include $`q=1`$ on the large offsets. This proves the claim.
