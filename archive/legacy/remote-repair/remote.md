# Large returns after a small change of frame

[Main results and proof index](README.md)

Here is an estimate for returns created by the lower shear when the real frame is perturbed. It uses only $`\int_0^\infty F(x)\,dx<\infty`$. The scale of that shear can depend measurably on the input lattice.

## 1. Excluding exactly horizontal vectors

Before choosing a missed time in [the input construction](../moment-repair/input.md), one may include an extra family of speeds costing at most $`\epsilon N/8`$ in total, such that no limiting input lattice contains a nonzero vector with vertical coordinate zero.

Indeed for each fixed positive integer $`C`$ set aside a budget $`\epsilon 2^{-C}N/8`$. Choose a fixed finite prime set $`P`$ so that

```math
C\prod_{p\in P}(1-1/p)<\epsilon 2^{-C}/32.
```

This is possible by the harmonic series and the Euler product for the sum of reciprocals of integers supported on $`P`$. Write every $`1\le q\le CN`$ as $`q=hr`$, with $`h`$ supported on $`P`$ and $`r`$ coprime to those primes. There are at most

```math
CN\prod_{p\in P}(1-1/p)+O_P(1)
```

distinct $`r`$ by periodic counting. Fix $`D=\prod_{p\in P}p^A`$ with $`A`$ so large that $`C\sum_{p\in P}p^{-A-1}<\epsilon 2^{-C}/32`$. Include all the labels $`Dr`$ and include $`q`$ itself whenever $`h\nmid D`$. The latter exceptions number at most $`CN\sum_{p\in P}p^{-A-1}`$. This fits the budget for all large $`N`$. All the labels are at most $`CDN`$, and every $`q\le CN`$ has some multiple $`bq`$ on the list with $`1\le b\le D`$. Take a slowly growing initial segment of $`C`$ so all the budgets hold and $`CD\le T_N`$ for every included $`C`$.

At any remaining missed time $`t`$ we have $`|N(qt-l)|\ge1/D`$ for $`q\le CN`$ and $`l\in\mathbb Z`$. This excludes nonzero horizontal vectors in every limit by taking a fixed $`C`$ larger than their absolute horizontal coordinate and changing sign if necessary. The argument also applies to a limit of probability laws, by testing open rectangles for each fixed integral column.

## 2. A choice of scale

Let $`\Lambda`$ be any unimodular lattice with no nonzero horizontal vector. For arbitrarily small positive $`\tau`$,

```math
\left\|(\sqrt\tau\,x,y/\sqrt\tau)\right\|_\infty
  \ge 1/4
  \qquad ((x,y)\in\Lambda\setminus\{0\}). \tag{1}
```

One can choose such a $`\tau`$ measurably below any prescribed positive bound. In fact take $`\tau=2^{-j}`$ and try successive integers $`j`$. Failure at one scale gives a primitive violating vector up to sign, unique since two independent ones would have absolute determinant less than $`1/8`$. Violating vectors at consecutive scales must also agree up to sign, since their absolute determinant would otherwise be a positive integer less than $`(\sqrt 2+1/\sqrt 2)/16`$. Thus perpetual failure would give a fixed nonzero vector with $`|y|\le 2^{-j/2}/4`$ for all large $`j`$, impossible. Taking the first successful index gives the measurable choice, since there are only countably many columns to test.

Consequently, for every $`H>0`$ and fixed $`A>0`$ the number of nonzero vectors of $`\Lambda`$ with

```math
|x|\le A H,\qquad |y|\le A\tau H
```

is $`O_A(\tau H^2)`$. In the coordinates of (1) all points are separated in the maximum norm by at least $`1/4`$ in a square of radius $`A\sqrt\tau\,H`$. If the square contains a nonzero point, its radius is already at least $`1/4`$. Thus packing gives the bound without an additive constant.

## 3. The new hits

In original frame coordinates denote the real point of an integral column $`c`$ by $`(x_c,y_c)`$. Make the real change

```math
x'_c=a x_c+b y_c,\qquad y'_c=y_c/a+u x'_c,
```

where $`1/2\le a\le1-\eta`$ for fixed $`0<\eta<1/2`$, $`|b|\le1`$, and $`u`$ is uniform in $`[-\tau,\tau]`$. Take $`a,b`$ with bounded joint density, independently of $`u`$ given the input. Choose $`\tau`$ as in §2 before sampling these variables. For this estimate the conditional densities of the other, perturbed, data given the input and real variables need only be bounded by a fixed constant times the ordinary Haar laws in frame coordinates. This holds for fixed finite residue and coefficient smoothings with conditional Haar lifts. The bound may depend on those smoothings, and we choose the upper bound on $`\tau`$ afterwards.

Suppose $`x'_c>0`$, $`|y'_c|\le1`$ and $`|y_c|\ge1`$. Then

```math
\tau x'_c\ge\eta,\qquad
|y_c|\le(1+\eta^{-1})\tau x'_c.
```

Take $`\tau`$ small enough in terms of $`\eta`$. Thus $`|x_c|\asymp x'_c`$. On a dyadic range $`H\le x'_c<2H`$, the number of possible $`c=g d`$ with fixed positive content $`g`$ and $`d`$ primitive is $`O_\eta(\tau H^2/g^2)`$, by §2 with scale $`H/g`$. For each such column the cost of imposing the vertical test in $`u`$ is $`O(1/(\tau H))`$. For fixed $`b`$ the change from $`a`$ to $`x'_c`$ costs $`O(1/H)`$.

Write $`f(x,J)=\int G(x,J,z)\,d\nu(z)`$ for the one-column selection mean of [input §2](../moment-repair/input.md#2-the-marking-input), at physical position $`x`$ and original horizontal index $`J`$ in $`\widehat{\mathbb Z}`$. Thus $`\int f(x,J)\,dJ=F(x)`$. Under the Haar residue law the index of a primitive column has density $`\zeta(2)\Psi(J)`$, where

```math
\Psi(J)=\prod_{p\mid J}(1-1/p).
```

Indeed it is the first member of a pair of additive Haar entries conditioned to have no common prime factor. For a column of content $`g`$ its index law has density

```math
\zeta(2) g\,1_{\{g\mid J\}}\Psi(J/g).
```

Its coefficient restriction under Haar still has one-variable Haar law. Therefore, by the bounded conditional densities and the preceding estimates, the expected number of new selected hits in this dyadic range is at most a fixed constant times

```math
\int_H^{2H}\int f(x,J)
\sum_{g\mid J}\frac{\Psi(J/g)}g\,dJ\,dx
  =\int_H^{2H} F(x)\,dx. \tag{2}
```

The equality uses the identity $`(1-1/p)\sum_{i<e,\ i\ge0}p^{-i}+p^{-e}=1`$ at $`e=v_p(J)`$. Exhaust the primes by finite sets, using $`\sum_{p\mid J}1/p<\infty`$ for additive Haar almost every $`J`$.

The constant in (2) is uniform in the input lattice and the successful scale. If $`\tau\le\tau_0`$ always, the sum over all ranges is

```math
O_{\eta,\mathrm{smoothings}}\left(
  \int_{\eta/(2\tau_0)}^\infty F(x)\,dx\right).
```

This can be made arbitrarily small without changing the earlier choices. The lower shear still has positive width at every input, so absolute continuity of the changed frame law does not require any uniform lower bound on this width.

## 4. A first forced hit entering the strip

Use the threshold $`L`$ from [the main statement](README.md#1-statement). We need the following variant of §3. For primitive $`c`$, use the new horizontal data to read

```math
m=L(x'_c,J'_c,Z'_c).
```

For fixed smoothings as in §3, the probability that there exists a primitive column with

```math
x'_c>0,\qquad m<\infty,\qquad |m y'_c|\le1,\qquad |m y_c|\ge1
```

tends to zero as the upper bound $`\tau_0`$ tends to zero.

To see this, take a fixed $`m`$ and $`H\le x'_c<2H`$ with dyadic $`H`$ of any positive size. Then

```math
\tau m x'_c\ge\eta,\qquad
|y_c|\le(1+\eta^{-1})\tau x'_c.
```

As in §3 the number of possible primitive columns is $`O_\eta(\tau H^2)`$ and the horizontal density costs $`O(1/H)`$. The test in $`u`$ costs $`O(1/(m\tau H))`$. Since the conditional density bound for the other variables holds even given the real variables, we can impose the condition $`L=m`$ as well. Summing the resulting bounds over $`H,m`$ gives at most a fixed constant times

```math
\sum_{m\ge1}\int_{mx\ge\eta/\tau_0}
  \frac{1_{\{L(x,J,z)=m\}}}{m}\Psi(J)\,d\sigma.
```

This tends to zero by dominated convergence. Indeed the sum of the integrands without the cutoff is bounded by

```math
\Psi(J)\sum_{a\ge1}\frac{G(ax,aJ,T_a z)}a.
```

If $`L=m<\infty`$ the sum of the first $`m`$ selection probabilities is at least one, which gives the bound. Substitute $`t=ax`$, $`I=aJ`$ termwise. The integral of the majorant is

```math
\int f(t,I)\sum_{a\mid I}\frac{\Psi(I/a)}a\,dt\,dI
  =\int F(t)\,dt
```

by the identity in §3. This proves the variant.
