# Grouping points by short normals

[Results](README.md) · [Thinning](thinning.md) · [Exceptional directions](deletion.md)

## 1. The normals

We prove (16) of [the reduction](thinning.md#4-averaging-and-the-new-shape), dropping primes from the new parameters. Thus

```math
W\asymp R^{2+100\kappa},\quad A_1\ll R,\quad A_3\gg R^{100\kappa},
  \quad Z=\sqrt W,\quad L=Z/R\asymp R^{50\kappa}.
```

Use [the tests](tests.md) with $`S`$ controlling the coefficient norms as there. On the union of the three coordinate planes (14) gives the required bound after division by $`W`$, since

```math
R^{1+\eta/2}/\sqrt W\ll R^{-50\kappa+\eta/2}.
```

Take the remaining primitive points. Set

```math
C_i=Z/A_i,\qquad \rho(n)=\max_i |n_i|/C_i.
```

Here $`C_1C_2C_3=Z`$ and $`C_i\gg L`$. Let $`\mathcal N`$ consist of primitive integer normals with at least two nonzero coordinates and $`\rho(n)\le10`$. Assign each point $`x`$ to a single such normal perpendicular to it. Indeed the dot products with integer triples in $`0\le n_i\le10 C_i`$ lie in an interval with at most $`60 Z+1`$ integers, from at least $`1000 Z`$ choices. Take a difference and divide by its content. The normal must have at least two nonzero coordinates since the point has all three nonzero.

By [plane covolume](../plane-sieve/normals.md#1-a-first-absolute-moment), in its integral basis the plane section is contained in an ellipse of area $`O(V_n)`$ with $`V_n=Z/\rho(n)`$. For example scale the box to unit size and circumscribe a ball. A basis cross product before scaling is $`\pm n`$, so the scaled plane lattice has covolume comparable to $`\max_i A_i|n_i|/W`$. Thus the number of assigned points is $`O(V_n)`$. At $`t=10,5,5/2,\ldots`$, write $`n\sim t`$ for $`t/2<\rho(n)\le t`$. Counting nonzero coordinates gives

```math
\#\{n\sim t\}\ll Zt^3+A_1t^2,\qquad
\sum_{n\sim t}V_n\ll W(t^2+t/L),\qquad
\sum_{n\in\mathcal N} V_n^2\lesssim Z^3. \tag{17}
```

Indeed $`C_2 C_3=A_1`$ and there are only logarithmically many relevant scales.

## 2. Small conductors

As in [the restriction formula](tests.md#2-restriction-to-a-plane), take $`r=ab`$ and a dyadic band $`A\le a<2A`$, $`b\asymp B=R/A`$. First suppose $`A\le R^{4\kappa}`$. Each projective direction modulo $`b`$ occurs at most

```math
O(1+Z/b^2+A_1/b)\ll A
```

times among $`n\in\mathcal N`$. To see this, consider all primitive normals of this direction in the box of radii $`10C_i`$. If they span three dimensions, the direction lattice has index $`b^2`$ and the bound follows by volume.
In rank two the plane lattice has reciprocal scaled covolume at most a constant times $`C_2 C_3=A_1`$, and the direction restriction there has index $`b`$ because the plane basis induces a bijection onto that plane modulo $`b`$. The lattice counts in both cases use [the bound when the points span](../plane-sieve/planar.md#1-one-prime). Rank at most one gives at most two points by primitivity.

Consequently (13) and the norm bound for $`\gamma`$ yield

```math
\sum_{\substack{r=ab\\a\asymp A}}\sum_{n\in\mathcal N}
\|F_{r,n}^{[a]}\|_2^2
  \lesssim \frac{A^4}{B^2} R^2 S = A^6 S.
```

At each $`n`$ use the norm to bound evaluation, then Cauchy over the $`\lesssim R`$ factor pairs and over normals, weighting by the number of assigned points. By (17) the contribution divided by $`W`$ is at most

```math
\lesssim W^{-1}\sqrt{Z^3 R A^6 S}
  \ll R^{-13\kappa}\sqrt S. \tag{18}
```

## 3. Larger conductors

Suppose $`A>R^{4\kappa}`$. For each $`r`$ call a direction $`v`$ **exceptional** if

```math
m_r(v)=\#\{n\in\mathcal N:v\cdot n=0\bmod r\}> L R^\kappa.
```

Set $`f_r`$ to zero at these directions before restriction and projection, using a tilde for the modified functions. The [deletion estimate](deletion.md) below bounds the change in this band, after division by $`W`$, by $`\lesssim R^{-10\kappa}\sqrt S`$.

Use (10) with the modified tests and Cauchy in $`b`$. Since each retained direction appears on at most $`L R^\kappa`$ modular lines from these normals, (9) gives

```math
\begin{aligned}
  \sum_{n,a\asymp A}\left\|\sum_b\widetilde F_{ab,n}^{[a]}\right\|_2^2
  &\lesssim\sum_{r,n}\|\widetilde F_{r,n}\|_2^2\\
  &\le L R^\kappa\sum_r\|f_r\|_2^2\ll L R^\kappa R S.
\end{aligned} \tag{19}
```

In the left side $`n`$ ranges over $`\mathcal N`$ and the scale restriction applies only to $`a`$. For $`n\sim t`$ apply (2) on each plane at area parameter $`O(Z/t)`$ and use Cauchy on the assigned points. By (17) and (19) the square of the normalized first absolute moment on this group is at most

```math
\begin{aligned}
  &\lesssim W^{-1}(t^2+t/L)R^\eta
    (A+Z/(tA)) L R^{1+\kappa} S\\
  &\ll R^{\eta+\kappa}(1/L+1/A)S
    \ll R^{-3\kappa+\eta} S.
\end{aligned}
```

Taking square roots and summing all dyadic scales gives the first term of (16) with room to spare. Together with the coordinate planes, (18) and the deletion estimate, this proves (16).
