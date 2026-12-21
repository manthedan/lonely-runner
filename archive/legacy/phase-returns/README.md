# Short dual rows return at a full logarithmic count of primes

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A real recurrent class of points gives a lattice depending on a real ergodic component. At a prime $`p`$ a larger finite-coordinate window gives another lattice. We ask whether a specified integral row, divided by $`p`$, is integral on the new lattice. We show that every nonzero row has $`(1+o(1))\log\log T`$ such returns in the prime array below, in probability. One may choose the row after seeing the component, with no need to keep a rational basis fixed. We also give an exact mean count of lattice rows in real frequency intervals.

## 1. Setting

Use the [ordered full extension](../prime-weyl/phases.md#2-ordering-on-the-full-extension) of a stationary all-prime process with product factorial pairs. We write $`X`$ for the process including the ordering, $`D_d X`$ for simultaneous dilation of the real and finite coordinates by a positive rational $`d`$, and $`\omega`$ for the real ergodic component. We use a positive-rate coset of a real recurrent class, selected by index. Work at fixed rank $`r`$ and fixed positive lower thresholds on the two rates as in [the choice of coset](../prime-layers/choices.md#1-lists-fixed-throughout-the-process). Condition on such an event of positive probability. We use the ordinary law, without rooting at points.

Here are the [intrinsic choices](../prime-layers/short.md#1-phase-and-lattice) from the coset. Its direction space $`U\subseteq\mathbb R`$ has dimension $`r`$ over $`\mathbb Q`$. With physical evaluation $`L`$ and drift $`u`$ we have $`Lu=1`$. They remain fixed under simultaneous rational dilation using the common rational identification.
The hidden location $`Y`$ in the component has law $`\mu`$, given up to translation. The hidden space is

```math
\mathscr H=(U_{\mathbb R}/\mathbb R u)\times(U\otimes\mathbb A_f).
```

Use the real body $`K_\infty`$ and the compact open finite modules $`K_\ell`$ from the local marginals of $`\mu`$. Put

```math
\begin{split}
\Gamma&=\{v\in U:v\in K_\ell\text{ at every finite place }\ell\},\\
\xi_w&=wu,\qquad
b(w)=\sup_{\bar v\in K_\infty}|(w-\xi_w L)v|,
  \qquad \|w\|_*=|\xi_w|+b(w)
\end{split}
```

for rational rows $`w\in U^*`$. Here $`\bar v`$ denotes the image in the real quotient. No nonzero row has $`\xi_w=0`$. We write $`\Gamma^*`$ for the rows integral on $`\Gamma`$. Almost surely $`\Gamma`$ is a full lattice in $`U_\mathbb R`$.

Use the [overlap](../prime-layers/short.md#1-phase-and-lattice) at $`B\ge1`$,

```math
\begin{split}
A_B&=(100B)^{-1} K_\infty\times\prod_\ell K_\ell,\\
a_B&=\iint |(y+A_B)\cap(z+A_B)|/|A_B|\,d\mu(y)\,d\mu(z)>0,
\end{split}
```

with Haar volumes. We usually leave the component implicit, writing $`\Gamma(D_dX)`$ and similarly for other quantities to indicate a change.
## 2. Results

**Theorem 1 (frequency intervals).** Fix $`B\ge1`$ and $`\delta>0`$. For bounded Borel $`V\subset(0,\infty)`$ there is an identity

```math
\mathbb E\sum_{\substack{w\in\Gamma^*,\ \xi_w\in V\\
b(w)\le B,\ a_B>\delta}} h(\omega,w)
  = C_h |V|, \tag{1}
```

where $`C_h<\infty`$ is independent of $`V`$. Here $`0\le h\le1`$ may be constant, or more generally a [test from finitely many places and their generated field](scaling.md#1-allowed-tests).

For $`T\to\infty`$ take $`H=\log\log T`$ and the [prime array](../phase-lists/windows.md#1-the-array) $`I\subseteq[H^2,T]`$, using a low cutoff tending sufficiently slowly to infinity. In particular the omitted primes in this interval have reciprocal sum $`o(1)`$. Call $`p\in I`$ a return of $`w\in\Gamma^*`$ when

```math
w/p\in\Gamma^*(D_pX).
```

Call the prime regular when

```math
p\Gamma\subseteq\Gamma(D_pX)\subseteq\Gamma,\qquad
[\Gamma(D_pX):p\Gamma]=p. \tag{2}
```

At a regular prime the return condition says exactly that $`w`$ annihilates the line $`\Gamma(D_pX)/p\Gamma`$ modulo $`p`$.
**Theorem 2 (returns).** For every fixed $`B`$, in probability, simultaneously for all nonzero $`w\in\Gamma^*`$ of norm $`\|w\|_*\le B`$,

```math
\frac{\#\{p\in I:p\text{ is a regular return of }w\}}H
  =1+o(1),\qquad
  \frac{\#\{p\in I:p\text{ is a return of }w\}}H=1+o(1). \tag{3}
```

Consequently (3) holds for any measurably chosen nonzero integral row, by letting the norm bound grow after taking the limit. No independence between returns of different rows is claimed. Nor do we count returns at the primes omitted from the array.

## 3. Proof guide

* [Hidden observations](probes.md) constructs a bounded quadratic form from a finite list of places. Real-frequency rows correspond to the characters of a varying lattice phase.
* [Scaling the frequency](scaling.md) uses the radial dilation theorem on this form. Increasing the place sets and dividing away the resulting weights gives (1).
* [Several primes together](array.md) extends simultaneous control of the overlap to products of a bounded number of primes. A factorial moment proof gives the upper bound in (3) directly from the small pairing estimate.
* [Returns of an integral row](returns.md) uses (1) at one and two primes. The physical intervals divide by exactly the product of the primes.

The upper bound in (3) and the overlap argument for fixed products were also proposed independently by the collaborator studying the concentration of prime digits.
## 4. Finite checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

They test 784 vector coefficients, of which 783 have positive squared norm, and 1,296 rescaled character sums. There are 102,870 dual lattice tests, with 11,962 returns and 27,432 factorial moment comparisons. A seven-label model checks 6,561 lower bounds for the number of tuples avoiding a repeated place, including 2,571 equalities. A final interval model checks 1,152 normalizations. The limiting arguments require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
