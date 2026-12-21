# Large ratios

[Main results and proof index](README.md)

We use the [character expansion](phases.md). Fix $`\sigma>0`$. The case considered here is $`H\ge L^\sigma`$. The exponent $`\tau>0`$ in $`\beta<L^\tau`$ will be chosen sufficiently small in terms of $`\sigma,\epsilon,d`$. We prove that the total signed contribution of this case with the auxiliary weight tends to zero at each fixed $`q,T`$ and fixed prime cutoffs in that expansion.

## 1. The alias equation

Work first at one $`v,G,D,H,Z`$ and one piece of (3) of the expansion. Fix $`l=k t`$ as in that chapter. Let $`A_{k,t}(W)`$ be the corresponding sum of characters with $`b_l(w)`$ stripped off and with the formula extended to all integral $`W`$. Sum at actual partners $`W`$ divisible by $`k t`$, satisfying the given restrictions and class conditions. For a fourth moment upper bound discard all restrictions except $`W\in[1,C_3 A]`$ and $`k\mid W`$, where $`C_3`$ is a fixed comparability constant.

Use a nonnegative smooth majorant $`f(W/A)`$ for this interval with compactly supported Fourier transform and rapid decay, for instance by squaring a suitably dilated inverse transform of a compact smooth bump. Poisson summation on multiples of $`k`$ shows that a tuple of four characters costs at most $`O(A/k)`$ for each integer $`r_0`$ with

```math
k\sum_i\pm\lambda_i\equiv r_0\pmod R,\qquad
|r_0|\ll k R/A\le k\beta. \tag{1}
```

Indeed the real frequency $`k\sum_i\pm\lambda_i/R`$ must differ from an integer by $`O(k/A)`$. The signs correspond to the fourth power.

Write the four fractions in (1) of the expansion as $`a_i/c_i`$, with the signs absorbed in $`a_i`$. All $`c_i`$ are divisible by $`k`$ and $`(k,A)=1`$ at nonempty partner lists.

Since $`s_i=\beta_* j_i'`$ with $`j_i'`$ a unit modulo $`R/\beta_*`$, (3) of the expansion gives

```math
c_i(\pm\lambda_i)\equiv \beta a_i\,(\eta_{\xi_i}/D)
\pmod{R/\beta_*}.
```

Multiply (1) by $`\beta_*(\prod c_i)/k`$. Since the dual index $`\eta_\xi/D`$ on $`\Lambda_{v,D}^*`$ has kernel $`B^{-\top}\mathbb Z^d`$, and $`a^\top D/v`$ has index one, we obtain

```math
\beta_*\left(\prod_i c_i\right)
  \left(\beta\sum_i(a_i/c_i)\xi_i-\frac{r_0}k\,\frac{D a^\top}v\right)
\in B^{-\top}\mathbb Z^d.
```

Here the index-one assertion follows by pairing with $`Bj`$. Each $`c_i,|a_i|`$ is $`O(R_0)`$ from the original bounds on $`u_i,s_i`$ and $`\delta U\le v/N`$. The truncated dual vectors have lengths $`O(R_0^{\epsilon/4})`$. Thus this vector has length $`O(R_0^{4+\epsilon/4}\beta^2 D)`$ and must vanish for $`2\tau<\epsilon/2`$, since $`L\ll R_0`$. This proves the exact relation

```math
\sum_i(a_i/c_i)\xi_i=(r_0/k)\,D a^\top/(\beta v). \tag{2}
```

## 2. Summation

Pass to [dual coordinates](local.md#4-dual-coordinates) for $`\Lambda_v^*`$ and apply [the affine fourth moment](affine.md) to (2), enlarging the box to sides $`O(Z T_j)`$ of volume parameter $`\asymp U Z^d`$ and first side $`\gg U^{1/d}`$. The first axis is absent by the transform of the signed test. The fraction bounds are $`2H,2H\delta`$, with $`\delta\ll L\le H^{1/\sigma}`$ and $`H\ll U`$. All constants in that moment are uniform at fixed $`\sigma`$.

Use (5) of the expansion to sum repetitions for each term even though they may have different characters. Equation (2) is a necessary condition independent of those repetitions. With $`\mathcal W`$ the actual partner list in this piece we get

```math
\begin{aligned}
  \frac1N\sum_k\sum_{W\in\mathcal W,\ k t\mid W}|A_{k,t}(W)|^4
  &\ll_J\left(\frac{\beta Z^{-J}}{U\delta H t}\right)^4
    \frac{A}{N}\cdot\beta(U Z^d)^3 H^{4-\eta}\delta^2\\
  &\ll_J \beta^4 Z^{3d-4J} t^{-4} H^{-\eta}\delta^{-1}.
\end{aligned}
```

Here the sum over $`k`$ in the moment estimate includes only the integers with nonempty actual partner list, as required in the derivation. All classes can be chosen independently of $`k`$.

Put $`x_G=N^{-1}\#\{w:(v,w)=G\}`$ with the orientation restrictions. Group $`t`$ dyadically at $`T_1\ge1`$. For each $`W`$ the number of $`(k,t)`$ occurring here is $`(H T_1)^{o(1)}`$, uniformly by [the local divisor bound](local.md#3-pairs) since $`kt\mid W`$ and $`kt\ll H\delta T_1`$. The same bound holds for the divisor coefficients. Hölder thus bounds the normalized absolute sum over $`W,k,t`$ on this range by

```math
O_J\left(x_G^{3/4}(H T_1)^{o(1)}\beta
Z^{3d/4-J}T_1^{-3/4} H^{-\eta/4}\delta^{-1/4}\right).
```

Sum over the dyadic ranges taking $`J>d`$, then over the at most $`\beta^{20}L^{o(1)}`$ pieces and $`D`$ choices. For fixed $`\beta`$ we have at most one $`G`$ per $`\delta`$, so

```math
\sum_G x_G^{3/4}\delta^{-1/4}
  \ll (1+\log L)^{1/4}.
```

There are $`L^{o(1)}`$ choices of $`\beta`$ by the same local divisor bound. Taking $`22\tau<\sigma\eta/8`$ makes the total vanish, proving the claim.

## 3. A large residual denominator

We also obtain a vanishing bound, this time for positive counts, when

```math
H<L^\sigma,\qquad L^\mu\le\delta\ll L,\qquad
\beta<L^\tau
```

with $`\tau\ll\sigma\ll\mu`$ sufficiently small. Dominate the auxiliary weights by two, dropping all mask and numerator restrictions except $`D\le L^{o(1)}`$. Replace $`F`$ by $`\phi`$ on each physical $`u`$-slice before any Fourier splitting or truncation, since both translates are subtracted. Apply the same expansion for raw lifts with fixed $`D`$, which just omits all digit restrictions except this gcd. Thus $`k=t=1`$ in the divisor step. There is no axis deletion here. We can sum over the full period $`R`$ at bounded cost relative to $`A`$, since $`A/R=D\delta/\beta\gg1`$. Orthogonality now gives (2) with $`r_0=0`$.

We record an elementary counting bound used here and also for smaller ratios. For a tuple of reduced fractions $`t_i=a_i/c_i`$ with $`|a_i|\le 2H`$, $`1\le c_i\le2H\delta`$, write $`t`$ as a positive rational multiple of a primitive integral vector of maximum norm $`D_t`$. Then

```math
\sum_t D_t^{-1}\ll H^5\delta (H\delta)^{o(1)}. \tag{3}
```

Indeed if $`D_t\le X`$, the denominator $`n`$ of the rational multiplier satisfies $`n\le2H\delta X`$ by evaluating one nonzero entry. Every $`c_i`$ divides $`n`$. Thus there are at most $`O(H^5\delta X)(H\delta)^{o(1)}`$ choices of the four fractions at this scale since $`X\ll(H\delta)^4`$ suffices. Sum the dyadic ranges.

At fixed $`t`$, the relation lattice has covolume comparable to $`D_t`$ by primitivity and each minimum is $`O(H^2\delta)`$ by pair relations. Thus the product of the three minima truncated at the first side of the frequency box is $`\gg D_t/H^6`$ since this side is $`\gg L`$. Counting the coordinate columns, even the first one alone gives a saving $`D_t/H^6`$ over the bound $`O((UZ^d)^3)`$ from [the affine estimate](affine.md#2-counting-coordinate-columns). The fourth moment estimate in §2 is now replaced by

```math
\begin{aligned}
  \frac1N\sum_{W\in\mathcal W}|A_{1,1}(W)|^4
  &\ll_J\left(\frac{\beta Z^{-J}}{U\delta H}\right)^4
    \frac AN (U Z^d)^3 H^{11}\delta\, L^{o(1)}\\
  &\ll_J \beta^3 Z^{3d-4J} H^7 \delta^{-2} L^{o(1)}.
\end{aligned}
```

Sum exactly as before, using $`\sum_{\delta\ge L^\mu} \delta^{-2}\ll L^{-\mu}`$. The fourth root and piece counts suffice as soon as $`22\tau+2\sigma<\mu/4`$.
