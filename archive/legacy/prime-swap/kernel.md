# Bounding the kernel in the real coordinates

[Theorem](README.md) · [Interchange](swap.md) · [Pairing](pairing.md)

## 1. Local entries with probability measure

Use the notation of (13) and the adjustment in §3 there. To write
$`D_p(\xi)`$ as a kernel in probability measure $`\lambda_p`$, divide
the entry at $`(j,k)`$ by
$`c_p r^{|j|+|k|}`$. Since
$`|j|+|k|-|j-k|=2h(j,k)`$, the kernel is

```math
(p\zeta)^{h(j,k)}\sum_{n\ge0} a_{p,n}(j,k)\zeta^n. \tag{17}
```

The coefficients are as follows, with $`a=1/p`$.

* For $`j=k`$, expand $`(1-2a+a\zeta)/(c_p(1-a\zeta))`$. The
  constant is $`(1-2a)/c_p`$, in $`[0,1]`$. For $`n>0`$ the coefficient
  is $`2(1+a)a^n`$, at most one when $`p\ge3`$.
* For $`j\ne k`$ and $`p>P_0`$, expand $`(1-\zeta)/(1-a\zeta)`$.
  The constant is one and for $`n>0`$ the coefficient is
  $`-(1-a)a^{n-1}`$. For $`p\le P_0`$ multiply these coefficients
  by $`1+a`$.

Consequently each series is absolutely summable and for any finite
set of primes and one choice of $`j,k,n`$ at each of them,

```math
\prod_p |a_{p,n}(j,k)|\le C(P_0). \tag{18}
```

The adjustment ensures this bound even for pairs differing at
arbitrarily many specified primes.

## 2. Products on finite coordinates

Take an initial set of primes up to $`P`$. Replace $`D(\xi)`$ in
(16) by the product on those primes, averaging over the other
coordinates of the input and using constant output there.
These operators converge strongly to (16). Indeed the averages
tend strongly to the identity on $`L^2(d\lambda)`$ by density of
finite-coordinate functions, and the finite products converge
strongly with norm at most one. Use dominated convergence in
the two real frequencies.

For given output and input valuation vectors $`k,k'`$ set

```math
D_0=\prod_{p\le P}p^{h(k_p,k'_p)}.
```

By (17) the kernel of this replacement for $`D(\xi)`$ in the
probability coordinates is

```math
D_0\sum_{d\ge1} a_d e^{-i\xi\log(D_0d)},\qquad
|a_d|\le C(P_0).
```

Indeed the product has absolutely summable coefficients for
fixed $`P`$, and each $`d`$ has at most one representation by the
corresponding powers of primes. Apply (18).

In the coordinates $`(s,v)`$ on $`h`$, the resulting operator in
(16) acts at each $`s`$ with kernel in measure $`dv'\,d\lambda(k')`$
given by

```math
\mathcal K_P(s;v,k;v',k')
  =D_0\sum_{d\ge1}a_d
\psi\big(s-v-v'-\log(D_0d)\big). \tag{19}
```

To see the signs, the output Fourier exponent is
$`\tau s+\xi v`$ and the input at swapped frequencies has
exponent $`\tau s'+\xi(s'-v')`$. Fourier inversion in $`\tau`$
fixes $`s'=s`$. Inversion in $`\xi`$ now gives (19) with the
convention for $`\widehat\psi`$ from (16). One can first test
against smooth compactly supported functions in the two real
variables with finitely many values of the retained coordinates.
For each fixed pair of those values the series used in inversion
is absolutely summable.

Only $`D_0 d\le \exp(s-v-v')`$ can contribute, so

```math
|\mathcal K_P|\le C(P_0)e^{s-v-v'}.
```

## 3. Passing to the whole product

Restore $`\rho=-v`$ and $`F=e^{-\rho}h`$. In measure
$`e^{2\rho'}d\rho'\,d\lambda(k')`$ the kernel picks up
$`e^{-\rho-\rho'}`$. Consequently the bound in the preceding
display becomes $`C(P_0)e^s`$ at each $`s`$.

This bound persists for the full operator. Divide the kernels
by $`e^s`$ and take a weak-star subsequential limit in
$`L^\infty`$ on the joint space of $`s`$ and the two copies of
$`(\rho,k)`$, which has separable $`L^1`$. Testing on a dense
countable set of bounded functions supported on finite real ranges
and multiplying by arbitrary bounded functions of $`s`$ on bounded
intervals identifies the limit after restoring $`e^s`$, by strong
operator convergence. Thus for almost every $`s`$, the fiber $`A_s`$
has a kernel satisfying

```math
|\mathcal K(s;\rho,k;\rho',k')|\le C(P_0)e^s. \tag{20}
```

One may use the resulting bilinear form estimate on the whole
intersection of $`L^1`$ and $`L^2`$ by simultaneous approximation
in the two norms.
