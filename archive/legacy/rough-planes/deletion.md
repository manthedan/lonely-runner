# Exceptional directions after projection

[Results](README.md) · [Short normals](normals.md#3-larger-conductors)

## 1. How much one deletion costs

Use the notation of the [short-normal proof](normals.md), in particular $`W=Z^2`$, $`L=Z/R\asymp R^{50\kappa}`$ and $`V_n=Z/\rho(n)`$. Let

```math
D_r(v)=\sum_{\substack{n\in\mathcal N\\ n\cdot v=0\bmod r}}
V_n/R.
```

We claim that for each band of $`a`$ in §3 there, the deletion changes the sum, in absolute value summed over the assigned points before division by $`W`$, by at most

```math
\lesssim \sum_r\sum_{v\ {\mathrm{exceptional}}}
|f_r(v)|D_r(v). \tag{20}
```

Indeed, fix $`r=ab`$ and an exceptional direction $`v`$ on the line with normal $`n`$. For the projection onto the primitive terms at $`a`$ write the centering operators as identity minus mean. Their expansion after averaging the $`b`$ coordinates consists of signed averages conditioned on the reduction modulo $`c`$ for $`c\mid a`$. The contribution of a unit point mass at $`v`$ to any such average has modulus at most $`c/r`$ and vanishes outside that class modulo $`c`$.

At most $`O(1+V_n/c)`$ primitive points in the plane section are in the class. This uses index $`c`$ for the preimage of the line of scalar multiples in the integral basis, the area bound in rank two and primitivity in rank one. Since $`V_n\ge Z/10\gg r`$, the total charge for this average is $`O(V_n/R)`$. Summing over $`a,c`$ costs only subpower factors and proves (20).

## 2. Counting the normals

We will prove

```math
\sum_r\sum_{v\ {\mathrm{exceptional}}} D_r(v)^2
  \lesssim Z^3. \tag{21}
```

This suffices, since Cauchy and (9) bound (20) after normalization by $`\lesssim \sqrt{R S/Z}\ll R^{-25\kappa}\sqrt S`$.

For one exceptional $`v`$, the normals in $`D_r(v)`$ span exactly two real dimensions for sufficiently large $`R`$. In rank three, membership in the kernel of the primitive linear form $`v`$ modulo $`r`$ imposes index $`r`$. The box for the normals has volume $`O(Z)`$. The number would therefore be $`O(Z/r)=O(L)`$, too small. Rank at most one would give at most two.

Let $`x_0`$ be a primitive integer normal to this span, determined up to sign. Let $`d`$ be the product of the primes $`p\mid r`$ where $`v`$ agrees projectively with $`x_0`$ modulo $`p`$. Within the plane lattice, the congruence on $`n`$ has index $`r/d`$: for each other prime the functional is nonzero in the plane basis. Put $`\sigma(x_0)=\max_i |x_{0,i}|/A_i`$. By the plane covolume formula with radii $`10 C_i`$ the count is at most

```math
O\left(\frac{d}{R\sigma(x_0)}\right),\qquad
\sigma(x_0)\ll\frac{d}{Z R^\kappa}. \tag{22}
```

The second estimate uses exceptionality.

## 3. The squared weights

Work separately at each dyadic $`\rho(n)\asymp t`$ as in (17), at logarithmic cost in (21). The rank of the normals in this band for a given $`v`$ may drop to one. In that case sum squares of individual contributions at a constant cost. For each $`n,r`$ the number of directions on the line is $`\prod_{p\mid r}(p+1)\lesssim R`$. Thus the total for these cases is

```math
\lesssim R\cdot R\sum_n(V_n/R)^2\lesssim Z^3
```

by (17).

When the rank remains two the same plane and $`d`$ apply. Using radii $`t C_i`$ now bounds the number in this band by $`O(t^2 d/(R\sigma(x_0)))`$. The possible $`v`$ for given $`x_0,d,r`$ number $`\lesssim (R/d)^2`$, by specifying the directions at the remaining primes. For $`u>0`$ with $`u\ll1`$,

```math
\sum_{\substack{x_0\ {\mathrm{primitive}}\\\sigma(x_0)\le u}}\sigma(x_0)^{-2}
  \lesssim W u + A_1 A_2+A_1^2.
```

Indeed each shell of radius $`s`$ has $`O(Ws^3+A_1 A_2 s^2)`$ vectors with at least two nonzero coordinates, down to $`s\gg1/A_1`$. The primitive axis vectors contribute $`O(A_1^2)`$.

At fixed $`r,d`$, summing the squared contributions in this band thus costs at most

```math
\begin{aligned}
  &\lesssim \left(\frac R d\right)^2
    \left(\frac{Z}{tR}\frac{t^2 d}{R}\right)^2
    \left(\frac{W d}{Z R^\kappa}+ A_1 A_2 + A_1^2\right)\\
  &\ll L^2 (ZR+R^2)\ll Z^3/R.
\end{aligned}
```

Here we used (22) for the upper radius, $`A_1\ll R`$ and $`d\ll R`$. Summing over divisors, moduli and scales proves (21).
