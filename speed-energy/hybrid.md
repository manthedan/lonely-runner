# A congruence estimate with a real coordinate

[Main results and proof index](README.md)

We transfer the [path inequalities](paths.md) to a smooth Fourier estimate. A related lattice comparison at different scales for prime moduli, and the idea of squaring the multiplier interval by Cauchy–Schwarz, are in [Banks and Shparlinski, §§3.2 and 4](https://arxiv.org/pdf/1907.03943#page=6). Here we need composite moduli and real localization. The parameters are at most fixed powers of $`H\to\infty`$, with $`\lesssim`$ allowing $`H^{o(1)}`$ losses.

## 1. An inverse length sum

Let $`s`$ be a positive integer, $`U\ge1`$, $`D=sU`$. Consider $`M`$ points $`(a_i,t_i)`$, where $`a_i`$ is a unit modulo $`s`$ and $`t_i`$ lies in a fixed compact subinterval of $`(0,\infty)`$. Within a residue require separation $`\gg1/U`$ in the real coordinate, or bounded multiplicity at this scale. The unit group for $`s=1`$ is the trivial group. Put

```math
\lambda_{ij}=\min_{\substack{(x,y)\ne(0,0)\\xa_i=ya_j\bmod s}}
\max(|x|,|y|,U|xt_i-yt_j|),\qquad
A=\sum_{i,j}\lambda_{ij}^{-1}.
```

We claim

```math
A\lesssim M+M^{7/4}D^{-1/4}. \tag{1}
```

More generally, for arbitrary nonnegative weights $`w_i`$ put $`m_1=\sum_i w_i`$, $`P_2=\sum_i w_i^2`$. We claim

```math
\sum_{i,j} w_i w_j/\lambda_{ij}
  \lesssim P_2+m_1^{3/2}P_2^{1/4}D^{-1/4}. \tag{2}
```

Use (E) of the [path estimate](paths.md).

For $`P_2>0`$ take $`Y=(m_1^2 D/P_2)^{1/4}`$. We have $`1\le Y\ll D^{1/2}`$ since $`m_1^2\le M P_2\ll DP_2`$. Pairs with $`\lambda_{ij}>Y`$ cost at most $`m_1^2/Y`$. A shortest vector with a zero coordinate has length $`\gg D`$ and costs $`O(P_2)`$ in total. For other pairs with $`\lambda_{ij}\le Y`$, count the positive multiples of a chosen shortest vector up to norm $`Y`$ and divide by $`Y`$, losing at most a factor two. Bin signed products by residue and real value at width $`Y/U`$. Cauchy over dyadic multiplier sizes, signs and dyadic weight levels reduces to within-piece counts with logarithmic losses. To justify this for arbitrary weights, normalize $`m_1=1`$ first and omit weights below a sufficiently small fixed negative power. Their total contribution to the inverse length sum is $`o(P_2)`$ since $`M`$ is polynomially bounded, $`\lambda_{ij}\ge1`$ and $`P_2\ge1/M`$.

For a level with $`M_b`$ weights comparable to $`w`$, put $`m_b'=w M_b`$ and $`P_b'=w^2 M_b`$. Estimate (E) for $`J_X^{\mathrm{relaxed}}/(YM_b)`$ bounds the contribution of one piece by

```math
\lesssim P_b'+(m_b')^{3/2}(P_b')^{1/4}D^{-1/4}
  +Y(m_b')^2/D.
```

Here $`Ym_1^2/D\ll m_1^{3/2}P_2^{1/4}D^{-1/4}`$ by $`m_1^2\ll DP_2`$, and $`m_1^2/Y=m_1^{3/2}P_2^{1/4}D^{-1/4}`$. Summing the pieces gives precisely

```math
\sum_{i,j}\frac{w_i w_j}{\lambda_{ij}}
  \lesssim P_2+m_1^{3/2}P_2^{1/4}D^{-1/4}.
```

Taking all weights equal to one gives (1). If the physical sample is a measure on the product, use equal-residue real bins of length $`1/U`$ and their masses in (2). Moving each point to a representative in its bin changes $`\lambda_{ij}`$ by at most a constant factor since the norm includes $`|x|,|y|`$.

## 2. A smooth estimate without the area term

Take smooth weights $`\psi`$ supported in a fixed compact subinterval of $`(0,\infty)`$. In a duality calculation we need the following kernel summed over $`i,j`$, with arbitrary weights of absolute value at most one on the two copies of the point set.

```math
\sum_{\substack{x a_i=y a_j\bmod s}}
\psi(x/X)\overline{\psi(y/X)}
\widehat\omega\big(U(xt_i-yt_j)/X\big). \tag{3}
```

Here $`\omega`$ is a smooth nonnegative function supported in a fixed compact subset away from zero. We describe two modifications. All sums allow $`X\gg1`$.
* For $`s>1`$, subtract $`1/s`$ times the unrestricted sum without the congruence.
* For any $`s`$, if $`U\ge H^\eta`$ for some fixed $`\eta>0`$, no subtraction is needed.

After either indicated modification the absolute value for each pair is

```math
\ll X/\lambda_{ij}+O(H^{-B}) \tag{4}
```

for any prescribed fixed $`B`$.

To see this, in transformed coordinates $`(x,U(xt_i-yt_j))`$ the summand is a smooth rapidly decaying function on scale $`X`$, uniformly with its derivatives. For either the congruence lattice or the unrestricted lattice with shortest length $`\lambda`$ and covolume $`d`$, summing differs from the area integral divided by $`d`$ by $`O(X/\lambda)`$. Indeed if the second reduced basis length exceeds $`X`$, use the nonzero point bound $`O(Z/\lambda+Z^2/d)`$ on dilated boxes of size $`Z`$ from the reduced basis and rapid decay, noting that the origin has zero weight. Otherwise compare the integral on each basis cell with its value at the lattice point by the derivative bound. The relative scale of this error is at most a constant times the second basis length divided by $`X`$. The area bound is $`O(X^2/d)`$, and the second length is $`O(d/\lambda)`$. For the unrestricted lattice the shortest length is at least a constant times $`\lambda_{ij}/s`$ since one may multiply by $`s`$. The congruence lattice has index $`s`$ in the unrestricted lattice. Thus the two area contributions cancel exactly under subtraction. In particular the first bound in (4) needs no loss for small $`X`$.

For the second case, in the original coordinates the area integral is

```math
X^2 \int \omega(z)\,\widehat\psi(Ut_i z)
\overline{\widehat\psi(Ut_j z)}\,dz
```

up to harmless sign changes. This gives the required decay.

For the subtracted estimate the support restriction on $`\omega`$ away from zero is unnecessary. If $`U=1`$ the $`t_i`$ may also be in any fixed bounded interval. Use the ordinary $`(x,y)`$ coordinates in the cell estimate in this case. The summand is smooth on scale $`X`$ and the norm defining $`\lambda_{ij}`$ is uniformly comparable to $`\max(|x|,|y|)`$.
