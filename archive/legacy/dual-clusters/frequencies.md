# The paired Fourier sum

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-the-estimates) and give an application at the critical exponent.

## 1. The second moment in unit squares

Fix a maximal $`1/100`$-separated set of centers in $`G`$. Assign every pair in (3) to a center $`\xi`$ within $`1/100`$ of $`z+w`$, breaking ties in any fixed order. Write $`M_\xi`$ for the number assigned. Then

```math
\sum_\xi M_\xi\lesssim P^{7/3},\qquad
\max_\xi M_\xi\lesssim P^{4/3}. \tag{8}
```

For the first bound apply the unrestricted count of close pairs to $`(rz,-sw)`$, since each multiplier is a unit at the relevant primes and acts bijectively on each frequency group. For the second, the conditions imply

```math
\|(r-s)z+s\xi\|_G\lesssim1,\qquad
\|(s-r)w+r\xi\|_G\lesssim1.
```

Each of $`z,w`$ is therefore in a union of $`\lesssim1`$ squares of bounded side, by taking the $`(r-s)^2`$ possible lifts under multiplication. Now use [the local incidence argument](squares.md#1-lines-at-a-frequency) for each square.

In fact for an absolute $`\epsilon>0`$ we have

```math
\sum_\xi M_\xi^2\ll P^{11/3-\epsilon}. \tag{9}
```

Otherwise we may assume $`\sum_\xi M_\xi^2\gtrsim P^{11/3}`$ by the same diagonal argument as in [Theorem 1](pairs.md). By (8), $`\asymp_* P`$ centers then account for $`\gtrsim P^{7/3}`$ pairs with $`M_\xi\gtrsim P^{4/3}`$ at each center. The square argument for (8) puts all their entries in a list of size $`\lesssim P^{5/3}`$. After applying the two multipliers the union of the two lists still has this size, contradicting Theorem 1.

For the polynomial $`F`$ in (3) we have

```math
\sum_{\xi}\ \sup_{\|u-\xi\|_G\le1/100}|F(u)|^2
  \ll d^{-1}\sum_{y\in Y}|a_y|^2.
```

Indeed choose a Schwartz kernel on $`\mathbb R^2`$ whose Fourier transform equals one on the unit square containing $`Y`$. Convolving with this kernel leaves $`F`$ unchanged. By Cauchy, the square of its modulus at $`u`$ is bounded by a constant times the integral of $`|F|^2`$ with weight $`(1+\|\cdot-u\|)^{-4}`$. Replace $`u`$ by a nearby lift of $`\xi`$ in this weight at bounded cost. On periodizing, the sum of these weights is bounded since all lifts of the centers together are $`1/100`$-separated. Parseval with Lebesgue measure on a fundamental domain gives the displayed bound. Combining it with (9) by Cauchy proves (3), shrinking the saving if needed.

## 2. A progression estimate

Take a fixed Schwartz test $`\Psi`$ on $`\mathbb R^2`$ supported on the Fourier side in the open square of radius $`1/100`$. Let $`r,s`$ be as in Theorem 2. For an arbitrary set $`\mathcal E`$ of ordered adjacent pairs and arbitrary complex numbers $`|\lambda_{LM}|\le1`$ put

```math
S=\sum_{(L,M)\in\mathcal E}\lambda_{LM}
\sum_{y\in Y}\sum_{h\in\Lambda}
a_y\Psi(h)\,1_L(y+r h)\,1_M(y+s h).
```

Then

```math
S=\frac{\widehat\Psi(0)}{d}
  \left(\sum_{y\in Y}a_y\right)
\sum_{(L,M)\in\mathcal E}\frac{\lambda_{LM}}{p_Lp_M}
  + O_\Psi\left(P^{7/3-\epsilon}
  \left(\sum_{y\in Y}|a_y|^2\right)^{1/2}\right) \tag{10}
```

for some absolute $`\epsilon>0`$.

Indeed expand each lattice indicator by character orthogonality at $`z\in L^*/\Lambda^*`$ and $`w\in M^*/\Lambda^*`$ including their zero elements. Poisson summation in $`h`$ gives the terms

```math
\frac{F(z+w)}{d\,p_Lp_M}
\sum_{\ell\in\Lambda^*}\widehat\Psi(\ell-rz-sw)
```

for the inner sum. At most one term in the sum over $`\ell`$ is nonzero by spacing. If just one of $`z,w`$ is nonzero the sum vanishes, since the corresponding dual lattice $`L^*`$ or $`M^*`$ has spacing at least $`1/2`$ by the two independent bounded points in the primal lattice. The two zero elements give the main term. The remaining terms are bounded using (3), since $`1/(d\,p_Lp_M)\asymp_*P^{-1/3}`$. This proves (10).

For indicators $`a_y`$ the error has a power saving from $`P^3`$. The main term can still have exponent three for the full family, the same exponent as the progression lower bound at $`\tau=\omega=2/3`$ with two auxiliary lattices. A further argument would be needed to rule out such incidence families.
