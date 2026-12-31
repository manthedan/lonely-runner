# An elementary estimate for shifted inverse fractions

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

This is a qualitative argument for arbitrarily translated numerator intervals, useful when the original speeds dwarf the number of changes. [Applications](local.md) and [literature comparison](sources.md). No power rate is claimed.

## I1. Statement

Write $`e(y)=\exp(2\pi i y)`$, $`e_f(y)=e(y/f)`$. Fix C and a finite collection of integral forms $`a_i n+b_i f`$. Let I be **any** interval of at most Cm consecutive integers. All weights are arbitrary complex functions on the integers bounded by one in modulus, varying with the data. For any sequence of nonzero integers k with

```math
H_m(k)=\sum_{\substack{\ell\le m^{1/4}\ \mathrm{prime}\\ \ell\nmid k}}1/\ell\ \longrightarrow\ \infty
```

one has, uniformly over the intervals and weights,

```math
\sum_{1\le f\le Cm}\sum_{\substack{n\in I\\(n,f)=1}}
e_f(k\overline n)\,A_0(f)\prod_{i=1}^r A_i(a_i n+b_i f)=o(m^2).
\tag{4}
```

Here the bar means inversion modulo f, and the phase is 1 at f equal to one. Absorb $`a_i=0`$ into $`A_0`$. If necessary include the constant weight on n to make $`r\ge1`$.

In particular $`\log(2+|k|)=m^{o(1)}`$ suffices. For $`X=\max(3,\log(2+|k|))`$, primes above X dividing k have reciprocal sum at most $`\log(2+|k|)/(X\log X)`$. Compare primes through X and through $`m^{1/4}`$ by the classical estimate $`\sum_{p\le x}1/p=\log\log x+O(1)`$. The condition in (4) persists under multiplying k by a fixed nonzero integer and passing to any nonzero integer divisor.

## I2. One prime carried by the denominator

Take large fixed powers of two $`H<R`$. Ignore f without a prime factor in $`[H,R)`$, and f divisible by the square of any prime in this range. By periodic counting and the sum of reciprocal squares the lost proportion, relative to m, is at most

```math
C\prod_{H\le p<R}(1-1/p)+O_C(1/H)+o_{H,R}(1).
```

Assign f its least such prime p. In a dyadic block $`P\le p<2P`$ write $`f=px,\ (p,x)=1,\ x\le Cm/P`$. For each fixed x put the f restrictions, the prime condition, $`A_0(px)`$, the inverse phase, coprimality and $`1_I(n)`$ in $`G_x(p,n)`$, extended by zero on the integer plane. The remaining factors are functions of $`a_i n+b_i px`$.

## I3. Removing the weights without moving x

Let $`B_x`$ be the sum for this x divided by $`Pm`$. Average translations by $`h(a_i,-b_i x)`$ in the $`(p,n)`$ plane, with $`0\le h<P`$. This fixes the ith argument. Cauchy–Schwarz removes that weight and produces two translates, the second conjugated. Iterating gives

```math
|B_x|^{2^r}\ll
\mathbb E_{\mathbf h}\frac1{Pm}\sum_p
  \left|\sum_n\prod_{\omega\in\{0,1\}^r}
{\mathcal{C}}^{|\omega|}G_x(p_\omega,n_\omega)\right|,
  \quad
(p_\omega,n_\omega)=(p,n)+\sum_i h_{i,\omega_i}(a_i,-b_i x),
\tag{5}
```

with independent uniform $`h_{i,0},h_{i,1}`$ and complex conjugation $`\mathcal{C}`$. To see the iteration, after each step take absolute values for each previous shift tuple, apply Jensen to square the average, and translate the entire remaining product. All copies of the next weight are unchanged because their earlier shifts are fixed. The expanded support has at most $`O(Pm)`$ points at every step since $`Px\le Cm`$. Thus constants depend only on C and the fixed forms. The tuples with some $`h_{i,0}=h_{i,1}`$ contribute $`O(1/P)`$ to (5).

## I4. The common modulus still oscillates

For all other tuples and p giving a nonzero inner product, all $`p_\omega`$ are positive primes in the fixed block, coprime to x. Repetitions are allowed. All $`n_\omega`$ equal n modulo x. By the Chinese remainder theorem, after intersecting the shifted intervals in n, the inner summand is a scalar of modulus at most one times

```math
1_{(n,x)=1}e_x(kD\overline n)\,\Psi(n),\qquad
D=\sum_\omega(-1)^{|\omega|}/p_\omega,\qquad
\Psi\ \text{periodic modulo }b=\operatorname{lcm}_{\omega}p_\omega,\quad |\Psi|\le1.
```

Rational denominators prime to x are read by inversion. The rational number D is nonzero. It is, up to sign, a mixed finite difference of $`1/s`$ with nonzero increments $`a_i(h_{i,1}-h_{i,0})`$. The integral representation over the unit cube has integrand $`(-1)^r r!/s^{r+1}`$ times the product of the increments. The affine argument s is positive at all vertices and hence everywhere on the cube. At fixed P only finitely many D and b occur.

## I5. Cancellation without a complete-sum estimate from the literature

Exclude finitely many primes, including all primes through $`2P+50`$ and all prime divisors of the numerators and denominators of the possible D. For all but $`o_P(m)`$ of the integers $`x\le Cm/P`$, the number of remaining primes $`\ell\le m^{1/4},\ \ell\nmid k,\ \ell\parallel x`$ tends to infinity in probability. Indeed the mean of the count for uniform x is $`H_m(k)+O_P(1)`$. Single and pair densities differ from the corresponding products of $`1/\ell-1/\ell^2`$ by $`O_{P,C}(1/m)`$ by expanding divisibility indicators. Thus variance is at most the mean plus $`o_P(1)`$, and Chebyshev applies.

Every normalized Fourier coefficient on the period $`M=bx`$ tends uniformly to zero on this typical set, by taking for instance half the mean as the cutoff. Each listed prime gives by factorization a normalized local sum of $`e_\ell(A/t+Bt)`$ on nonzero residues, $`A\ne0\bmod\ell`$. Every value of $`A/t+Bt`$ has at most two preimages by the quadratic equation. In the arc of length $`1/4`$ centered at the mean direction at most $`\ell/2+2`$ terms occur. The other projections are at most $`\cos(\pi/4)`$, giving modulus below $`0.95`$ after dividing by $`\ell`$. All other factors have modulus at most one. This step samples the factors of x, with no uniformity assumption on the factors of k beyond I1.

## I6. Incomplete intervals and summation

If the largest normalized Fourier coefficient is $`\epsilon`$, complete periods cost at most $`\epsilon`$ times their length. For any remaining interval on the cyclic period, smooth its indicator by averaging over the first $`h=\lceil\delta M\rceil`$ translations, $`0<\delta<1`$. The error in the unnormalized sum is at most $`2(h-1)`$. The normalized Fourier coefficients of the smoothed indicator have sum of absolute values at most $`\sqrt{M/h}`$ by Parseval and Cauchy–Schwarz. The remainder is bounded by $`M(2\delta+\epsilon/\sqrt\delta)`$. As $`M=O_P(m)`$, first send m to infinity at fixed P and then $`\delta`$ to zero. The inner sum is $`o_P(m)`$, uniformly over its initial point.

There are $`O(P)`$ outer p in (5). Summing the bound $`|B_x|\ll P^{-1/2^r}+o_P(1)`$ on typical x and using the trivial estimate on the exceptional x gives a block cost divided by $`m^2`$ with limsup $`O(P^{-1/2^r})`$, with constant independent of P. Sum over the fixed dyadic blocks. Then let R tend to infinity and finally H tend to infinity. This proves (4).

## I7. Two boundaries

If k is a multiple of every f through Cm, the phase is identically one, and constant weights give positive limiting density of coprime pairs on the unshifted square. Also the number and coefficients of the linear forms are fixed. No growing family of arbitrary masks or power saving is asserted. The large translation is essential to the intended application.
