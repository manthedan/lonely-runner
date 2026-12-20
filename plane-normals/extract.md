# Extracting the common box and controlling large primes

[Results and notation](README.md) · [Previous chapter](budget.md)

## 1. Closing the estimates

For any dense event of the triples with nonzero first coordinates, pass to the law $`\mu`$ of [Lattice §1](lattice.md#1-a-connected-part). From (9), (12) and the bounded truncation loss in [Real coordinates](real.md),

```math
S+\mathcal J\le 3\mathbb E\lambda
  +3\sum_p\mathbb E g_p\log p+O(1).
```

Use (10) and (16), taking the coefficient of $`W_{3/4}`$ and the loss on $`W_\eta`$ sufficiently small compared with $`\kappa`$. This gives

```math
\mathcal J+\kappa S/2
  \ll 1+\mathbb E\lambda+\log(2+\mathcal J+A),
```

using $`S^-\le\sum_i\mathbb E(F_i)^-`$ if $`S<0`$. Since $`A-S=2\sum_i\mathbb E(F_i)^-`$, (16) again yields

```math
\mathcal J+A+W_{3/4}\ll 1+\mathbb E\lambda. \tag{19}
```

## 2. Low primitive height

Under Theorem 1 on these rows, $`\lambda`$ is bounded. Hence the offsets $`H_i`$ in [Budget §3](budget.md#3-summing-without-a-scale-loss), and the absolute deviations of the pair agreement depths from $`t`$, have bounded expectations. Restrict at positive probability to all these quantities bounded by a sufficiently large constant. Then $`d_i\asymp D=\exp(d_*)`$, with $`1\ll D=N^{o(1)}`$. By (13) only boundedly many direction cells can occur for the first role on these triples. Keep one at positive probability. The pair agreements imply that all three directions are now in a common sector modulo sign of width $`O(\exp(-t))`$.

The selected rows lie in a common centered parallelogram $`P`$ obtained by undoing the original normalization on an oriented rectangle of widths comparable to $`\exp(r),\exp(r-t)`$. Its area relative to $`\Gamma`$ is

```math
\asymp V_0\exp(2r-t)/B=N/D^3.
```

Each role has $`\gg N`$ such rows with $`u_i=d_i x_i\in\Gamma`$. The possible $`u_i`$ are in a fixed enlargement of $`D P`$, giving $`O(N/D)`$ lattice points. Indeed the points used must span by the line bound in [Lattice §2](lattice.md#2-thin-regions-and-common-factors). This proves (1) if $`D`$ diverges. If $`D`$ is bounded along a subsequence, use a fixed common multiple of the possible denominators instead. All pair sums after that dilation belong to $`\Gamma`$ in a fixed enlargement of $`P`$ containing $`O(N)`$ lattice points, as required.

## 3. Large primes

Suppose instead that the exceptional triples of Theorem 2 form a dense event, so $`\lambda\ge L\to\infty`$ under $`\mu`$. At a prime $`p`$ dividing two entries of the primitive normal we necessarily have at least one of the following.

* Some $`e_i+c_i>0`$.
* Two primitive directions agree modulo $`p`$.

This follows from the nonprimitive coefficients in [Finite §1](finite.md#1-the-exact-loss-from-common-factors). At $`p\le N^\xi`$ the probability of this union with no weak test attained in any role is $`O(p^{-3/4})`$, using product domination and fixing one direction before testing the other. If a weak test is attained, its indicator is bounded by $`\sum_i U_i`$ for the weak scores at this prime.

Multiply (2) by $`\lambda`$ **before averaging** so that $`\lambda/p\le1/\sqrt p`$ in each summand. Primes above $`N^\xi`$ cost $`o(1)`$ uniformly since $`h`$ is polynomial. For large $`N`$ we have

```math
\delta\mathbb E\lambda
  \ll o(1)+\sum_{p>L^2}p^{-5/4}
  +\frac{W_{3/4}}{L\log L}.
```

This contradicts (19), proving Theorem 2 when all first coordinates are nonzero.
