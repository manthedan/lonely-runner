# Counting nonzero aliases

[Main results and proof index](README.md)

We prove the [improved shape bound](README.md#1-statement) by modifying [the proof with exponent four](../slope-radial/README.md#2-proof-of-the-comparable-case). Keep its notation, and write

```math
X=R_0=M/N,\qquad
\|B\|\ll X^{-3+1/(2d)-\epsilon},\qquad \|a\|\ll M.
```

We may decrease $`\epsilon`$ to take $`0<\epsilon<1/(2d)`$. Keep $`\mu,\eta`$ as before, take $`\sigma=\min(\mu/100,\epsilon/100)`$ and choose $`0<\tau\le\sigma\eta/1000`$ and $`\rho>0`$ so $`10^5d(\tau+\rho)<\epsilon`$. In the frequency truncations retain $`|\xi|\le X^\rho`$. Rapid Fourier decay still gives any fixed power of saving in $`X`$.

## 1. Clearing the denominators

Here are the unchanged estimates.

* For [local arithmetic](../slope-radial/local.md#2-divisors-near-this-length) replace the divisor cutoff $`R_0^3`$ throughout by $`R_0^2`$. This needs only $`\|B\|X^2=o(1)`$. In the moment proof there replace $`3`$ by $`2`$ in the cutoff comparison, so in the complementary case $`R_0`$ costs at most the local length parameter to the power $`a_1 k/2`$. The reciprocal tail above $`R_0^2`$ now costs $`O(M/R_0^2)=o(N)`$, and the pair divisor test only uses $`\beta\ll R_0`$.
* In [projection over lifts](../slope-radial/lifts.md#2-a-projected-norm) the vector forced to vanish has length $`O(X^{2+\rho})`$. The [transverse bound](../slope-radial/transverse.md#4-averaging-transverse-rotations) uses vectors of length $`O(X^2)`$ before the normal correction. Its separation estimate now has $`X^{3-1/(2d)+\epsilon}`$ in place of $`X^{4+\epsilon}`$, still sufficient.
* The [small ratios](../slope-radial/low.md#2-character-weights-in-the-fourth-power) use $`H<L^\sigma,\delta<L^\mu`$ with $`\sigma,\mu\le1/1000`$ and $`L\ll X`$. Clearing the denominators there gives a vector of length $`O(X^{4\sigma+3\mu+\rho})`$, again forced to vanish.

Use the [large-ratio setup](../slope-radial/high.md#1-the-alias-equation) at one anchor $`v`$, partner gcd $`G`$ and numerator class $`D`$. The four reduced fractions $`a_i/c_i`$ with signs included have

```math
0<|a_i|\le2H,\qquad k\mid c_i,\qquad 1\le c_i\le2H\delta.
```

By [the local identities](../slope-radial/local.md#3-pairs) and [the ratio definition](../slope-radial/phases.md),

```math
H\ll U,\qquad \delta\ll L\ll U,\qquad
\delta\mid\gamma_v,\qquad \gamma_v U=v/N\asymp X.
\tag{1}
```

Here $`H`$ is dyadic, $`\beta_* \mid \beta`$ and $`\beta<L^\tau`$. Write $`m=\operatorname{lcm}(c_1,c_2,c_3,c_4)`$, reusing the letter for the numerator. Multiply the character relation there by $`\beta_*m/k`$. This is integral since $`k\mid m`$, and $`c_i\mid m`$ clears the individual congruences modulo $`R/\beta_*`$. Thus a necessary condition is

```math
\beta_*m\left(\beta\sum_i(a_i/c_i)\xi_i-
  \frac{r_0}k\,\frac{D a^\top}v\right)
  = B^{-\top} j,\qquad j\in\mathbb Z^d,
  \qquad |r_0|/k\ll R/A=\beta/(D\delta). \tag{2}
```

This condition is independent of the particular repetitions of each fraction.

After a permutation let $`c_4`$ be smallest. Put $`\theta=1/(2d)-\epsilon/2`$ and $`\nu'=1+\theta`$. Since $`c_4\le 2H\delta`$, the triangle inequality gives

```math
|j|\ll\|B\|\,\beta^2 X^\rho H m/c_4
  \ll X^{-4+\nu'} H m/c_4
  \ll X^{-1+\nu'} H. \tag{3}
```

The last bound uses $`m/c_4\le c_1 c_2 c_3\ll X^3`$. We also have $`\delta^2\ll X`$ by (1), so the middle bound is $`O(X^{-3/2+\theta}H^4)`$. Thus $`j=0`$ whenever $`H<L^\sigma`$, and all nonzero aliases require $`H\gg X^{3/10}`$. This verifies also the [large residual denominator estimate](../slope-radial/high.md#3-a-large-residual-denominator), where $`r_0=0`$ and the first dual axis need not be absent. At larger $`H`$ the terms with $`j=0`$ in the upper bound for the fourth power are estimated exactly as before.

## 2. A count at fixed target

Consider the signed estimate at $`H\ge L^\sigma`$. In [dual coordinates](../slope-radial/local.md#4-dual-coordinates), each $`\xi_i`$ has an integral coordinate vector $`x_i`$ with

```math
|x_{i,l}|\ll Z T_l,\qquad
1\le Z\ll X^\rho,\quad
T_1\ge\cdots\ge T_d\to\infty,\quad
T_1\gg L,\quad \prod_l T_l\asymp U.
```

By the choice of translation in the signed test, there is an $`l\ge2`$ with $`x_{i,l}\ne0`$ at each position. Given $`k,r_0,c_1,\ldots,c_4,j`$, equation (2) fixes

```math
\sum_i (m/c_i) a_i x_i=z \tag{4}
```

for a single target $`z`$, necessarily integral on a nonempty system.

Put

```math
Q_i=\frac{m}{\operatorname{lcm}_{l\ne i} c_l}.
```

A prime occurs in $`Q_i`$ only at a unique maximum among its valuations in the four denominators. Its exponent is the excess over the second largest. In particular $`Q_i\mid c_i`$, $`(Q_i,m/c_i)=1`$, and $`Q_i\mid m/c_l`$ for $`l\ne i`$. We also have

```math
\frac{c_i}{Q_i}\le \frac{\prod_l c_l}{m},\qquad
\prod_i \frac{c_i}{Q_i}
  \le \left(\frac{\prod_l c_l}{m}\right)^2. \tag{5}
```

Indeed the exponents in $`c_i/Q_i`$ are at most the sum outside a maximal position. Their sum over $`i`$ is this latter sum plus the second largest exponent.

For any three positions use the congruences

```math
(m/c_i)a_i x_i\equiv z\pmod {Q_i}. \tag{6}
```

The product of numerator and vector at the fourth remaining position is then fixed by (4). Its nonzero coordinates have polynomial size in $`X`$ on any surviving choice. One such coordinate determines the numerator up to $`X^{o(1)}`$ choices by the divisor bound, and then the vector is determined.

## 3. Summing at all nonzero targets

Let $`\mathcal N`$ count solutions of (2) with $`j\ne0`$ in these ranges, weighting by $`1/k`$ and summing the denominators, $`k,r_0,j`$ and the choices in (4). We show that

```math
\mathcal N\ll\beta\,U^3H^4\delta^3 X^{-\epsilon/3}. \tag{7}
```

Use dyadic ranges for $`m,c_i,Q_i`$, costing $`X^{o(1)}`$. For a rigorous exponent comparison we may work on any sequence of nonempty ranges, passing to a subsequence on which all the logarithms to base $`X`$ of the indicated parameters converge. Write $`[F]`$ for the limiting exponent of $`F`$ in such a comparison. Put

```math
\begin{gathered}
[H]=h=1-x,\qquad [H\delta]=1-y,\qquad [U]=u,\qquad [T_l]=t_l,\\
[c_i]=1-y-\alpha_i,\quad
[Q_i]=q_i=1-y-\alpha_i-\lambda_i,\qquad
b_*=\sum_{i=1}^3\alpha_i,\qquad
\omega=\left[\frac{\prod_i c_i}{m}\right].
\end{gathered}
```

These parameters are nonnegative. By (1), (3) and (5),

```math
\begin{gathered}
0\le y\le x,\qquad \max(1-x,x-y)\le u\le h+y\le1,
  \qquad \lambda_i\le\omega,\quad\sum_i\lambda_i\le2\omega,\\
[m]=4-4y-b_*-\alpha_4-\omega,\qquad
0\le e=\nu'-3y-x-b_*-\omega.
\end{gathered} \tag{8}
```

Thus $`e`$ is the exponent of $`X^{-4+\nu'}Hm/c_4`$.

For this comparison put $`a=x-y=[\delta]`$, unrelated to the original row of the lattice, and $`B_0=b_*+\omega`$. Sort the four numbers $`b_i=\alpha_i+\lambda_i`$ in increasing order, carrying along the corresponding slots. Keep $`\alpha_4,b_*`$ in their original meanings. We have

```math
b_3\le B_0,\qquad b_1+b_2+2b_3\le2B_0+\alpha_4,
  \qquad e=\nu'-4y-a-B_0. \tag{9}
```

Indeed the original first three slots each satisfy $`\alpha_i+\lambda_i\le B_0`$, and the sum over all four is at most $`b_*+\alpha_4+2\omega`$.

Define the nonnegative slack

```math
E=2B_0+\alpha_4-\tfrac43(b_1+b_2+b_3)\ge0.
```

By (9) and the bound on the sum over all four we have

```math
4b_4\le 2B_0+\alpha_4+3E,\qquad
b_4\le 2B_0/3+E,\qquad
q_4+E\ge(1-2\theta+2e)/3. \tag{10}
```

For the first bound subtract the sum of the three smallest. The second follows since $`\alpha_4\le b_4`$, and the third follows by substituting $`q_4=1-y-b_4`$ and $`B_0=1+\theta-4y-a-e`$.

We omit position four in this new ordering and use [averaging in the omitted denominator](free.md), which in turn uses [the lattice estimates in one congruence](degrees.md). This writes $`m=m_0t_4`$ with $`t_4=Q_4`$ free to vary. At given $`m_0`$ and fixed divisors as there, apply Hölder on $`(t_4,j)`$ with measure $`X^{-q_4}`$ times counting measure to the three counts in (6). The last product in (4) costs a subpower as in §2. After restoring the measure and summing the choices of $`m_0`$, divisors, $`k,r_0`$ as in that argument, it suffices to pay for $`\beta`$, the denominator exponent $`[m]`$ and the three normalized $`\ell^3`$ norms.

## 4. Exponent comparison

For $`i=1,2,3`$, let $`F_i`$ denote

```math
e+3u-(1-y)+4b_i
```

minus the maximum of the two expressions in [the count (2)](free.md), before the common allowance $`5d\rho+3\tau`$. The exponent of $`U^3H^4\delta^3`$ is $`3u+4-x-3y`$. Subtracting $`[m]`$ leaves $`3u-a+B_0+\alpha_4`$. Thus the exponent left after the three normalized norms, apart from the common allowance, is at least

```math
3u-a+B_0+\alpha_4-\tfrac13\sum_{i=1}^3(e+3u-1+y+4b_i-F_i)
  =3y+E+\tfrac13\sum_{i=1}^3 F_i-\theta.
```

In [averaging the three losses](balance.md) we prove

```math
3y+E+\tfrac13\sum_{i=1}^3 F_i\ge 1/(2d).
```

Since $`\theta=1/(2d)-\epsilon/2`$ and $`5d\rho+3\tau<\epsilon/6`$, this proves (7) uniformly, with a strict margin for all subpower losses. Otherwise failure would persist on some sequence of dyadic ranges up to subpower factors and contradict the comparison just made.

## 5. Final fourth moment

Insert (7) into [the fourth-power summation](../slope-radial/high.md#2-summation). In the first display there the extra contribution for $`j\ne0`$ to the upper bound is at most

```math
\begin{aligned}
  &\ll_J \left(\frac{\beta Z^{-J}}{U\delta H t}\right)^4
    \frac AN \,\mathcal N\\
  &\ll_J \beta^4 Z^{-4J} t^{-4} X^{-\epsilon/3},
\end{aligned}
```

since $`A/N=U\delta/\beta`$. The repetitions use precisely [the coefficient bound (5)](../slope-radial/phases.md#3-a-divisor-of-the-second-label). This is an upper bound after adding the contribution with $`j=0`$ as before.

Use Hölder and the dyadic sums as in that chapter. No decay in $`\delta`$ is needed for this extra term. Indeed (1) shows there are $`X^{o(1)}`$ choices of $`\delta`$ at fixed $`v`$. In the given range $`H\gg X^{3/10}`$ even that loss is subpower in $`H`$. The fixed-power costs in $`X`$ outside the fourth root are at most $`X^{22\tau}`$, so the saving $`X^{-\epsilon/12}`$ after the fourth root suffices. This verifies the required estimates for the comparable case. The reduction for the local version is unchanged.
