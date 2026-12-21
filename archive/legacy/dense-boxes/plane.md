# The planar comparison and its main term

[Main results and proof index](README.md)

Use [the determinant setup](transverse.md) in dimension two. We may pass to a subsequence on which either $`I\ge H^\epsilon`$ for some $`0<\epsilon\le1`$ or $`I=H^{o(1)}`$. We prove the estimate on either such subsequence. Let $`X,Y`$ be the two rows of the linear map

```math
P(a)=\sum_{\ell=1}^3 a_\ell x_\ell:\mathbb R^3\to\mathbb R^2.
```

Set $`\mathcal G=\sum_\ell\mathbb Z b_\ell`$. For a nonzero value of $`\nu`$ we have

```math
\nu=k(B,-A),\qquad 1\le|k|\le12K/g
```

by [the multiplier bound](transverse.md#3-the-multiplier-cuts) and the larger of $`AI,BJ`$. In particular $`g`$ and $`k`$ have $`H^{o(1)}`$ choices and $`R=H/g=H^{1-o(1)}`$. The common factor $`m_0`$ of the three $`h_i`$ divides $`k`$ by primitivity of $`(B,-A)`$. Thus for any fixed $`\zeta>2\rho`$, using (5) there with exponent $`\zeta/2`$, we may require

```math
\gcd(h_i,h_j)\le H^\zeta\quad(i\ne j).
```

## 1. Comparison

Take $`f_\ell`$ supported on the label coordinates and bounded by $`H^{o(1)}`$. On their product support require each pair determinant of normalized coordinates to have absolute value at least $`r/2`$, $`r=H^{-\rho}`$. Write $`D=[\mathbb Z^2:\mathcal G]`$ there. For intervals $`E_\ell\subset[-5,5]`$ avoiding $`(-r^2/2,r^2/2)`$ define

```math
F_{\mathbf x}(z)=\frac{1}{|X\times Y|}
\int_{P(a)=z}\prod_\ell\mathbf1_{E_\ell}(a_\ell)\,d\mathcal H^1(a).
```

This is the density of the image of Lebesgue measure on the product of intervals. The comparison to be used is

```math
\begin{aligned}
  &\frac{1}{N^2 R}\sum_{b_1,b_2,b_3}\prod_\ell f_\ell(b_\ell)
    \sum_{\substack{h_\ell/R\in E_\ell,\ \gcd(h_i,h_j)\le H^\zeta\ (i\ne j)\\
  \sum h_\ell b_\ell=k(B,-A)}}1\\
  &\quad =
    \frac{1}{K N^3}\sum_{b_1,b_2,b_3}\prod_\ell f_\ell(b_\ell)
    D\,\mathbf1_{\{k(B,-A)\in\mathcal G\}}\,
    F_{\mathbf x}\big((kg/K)(\alpha_2,-\alpha_1)\big)
    +O(H^{-c}).
\end{aligned} \tag{1}
```

Here $`c>200\rho`$. The parameter values and proofs are in [two growing sides](intermediate.md) for $`I\ge H^\epsilon`$ and [a short side](short.md) for $`I=H^{o(1)}`$.

Use [the speed gcd weights](transverse.md#4-determinant-formula-and-support-weights), and half-open cells of side at most $`r^{20}`$ in the six normalized coefficient coordinates and three coordinates of $`a=h/R`$, in the bounded ranges concerned. A regular mesh gives $`O(r^{-180})`$ cells. Keep cells meeting the velocity, determinant and multiplier cuts in [§§2–3](transverse.md#2-divisors-and-exceptional-pairs). Every point of a kept cell has $`u_\ell\ge r/2`$, the required pair determinants and $`|a_\ell|\ge r^2/2`$. Bound the kernel $`\mathcal K_u(a)`$ by its supremum on the cell, at most $`O(r^{-1})`$ and within $`O(r^{10})`$ of its value. The determinant formula then gives an upper bound by the sum of the left sides of (1) weighted by these suprema, averaged over the bits. Indeed all remaining hits are included and all scores are at most one. The summed comparison error is $`o(1)`$ since $`c>200\rho`$.

## 2. A sum of parallel sections

For fixed labels let $`G`$ denote the true speed gcd. The only possible $`k`$ in the main term have

```math
k=jD/G,\qquad j\in\mathbb Z\setminus\{0\}.
```

Indeed dot product with $`(A,B)`$ maps $`\mathbb Z^2`$ onto $`\mathbb Z`$ and $`\mathcal G`$ onto $`G\mathbb Z`$. Its kernel in the full lattice has generator $`(B,-A)`$. The index of the restricted kernel in this full kernel is therefore $`D/G`$.

The extra label triples with $`G>H^4`$ from the truncated prime weights have negligible contribution. Whenever the main term is nonzero, $`D\le |k|G\le 12 KG`$. Also $`F_{\mathbf x}(z)\ll r^{-1}`$ on the support. The sum of $`G`$ over these triples, divided by $`N^3`$, is at most

```math
\frac1{N^3}\sum_{a>H^4} a(2NH/a)^3\ll H^{-1}.
```

Even multiplying by $`O(r^{-182})`$ for the cells, kernel and density and by $`H^{o(1)}`$ for $`k,g`$ gives $`o(1)`$.

For the other triples (7) of the determinant setup forces $`g=G`$. For a real parameter $`s`$ write

```math
\Phi(s)=\frac{1}{|X\times Y|}\int_{P(a)=s(\alpha_2,-\alpha_1)}
\mathcal K_u(a)\,d\mathcal H^1(a).
```

At fixed labels and $`j`$ the cell sum of densities with the kernel weights is bounded by $`\Phi(jD/K)+O(r^9)`$. Indeed the portions of the fiber in distinct cells do not overlap, their total length is $`O(1)`$ in the bounded box and $`|X\times Y|\ge r/2`$. Multiplying the error by $`D/K`$ and summing costs $`O(r^9)`$ since $`|j|\le12K/D`$.

The function $`\Phi`$ is the density of the image of Lebesgue measure on $`[-1,1]^3`$ under $`\xi\mapsto-(X\times Y)\cdot\xi`$. In fact $`a=-u\times\xi`$ takes values in the plane $`u^\perp`$. The density there with respect to area is $`\mathcal K_u(a)/|u|`$, since the perpendicular area dilation is $`|u|^2`$ and the fiber length in the cube is $`|u|\mathcal K_u(a)`$. As $`u=\alpha_1 X+\alpha_2Y`$,

```math
P(-u\times\xi)=-(\alpha_2,-\alpha_1)(X\times Y)\cdot\xi.
```

On $`u^\perp`$ the gradient of the resulting coordinate $`s`$ has length $`|X\times Y|/|u|`$. This proves the density formula. Both expressions are continuous, the first by continuity of $`\mathcal K_u`$ and bounded support on $`u^\perp`$, the second by convolution since each pair determinant is nonzero.

The density is even and nonincreasing for $`s\ge0`$. This follows by convolution of centered interval densities, since averaging an even nonincreasing profile over a translated interval preserves that property. Therefore

```math
\frac D K\sum_{j\ne0}\Phi(jD/K)
  \le\int_{\mathbb R}\Phi(s)\,ds=8.
```

The contribution is at most $`(8+O(r^9))|V|^3/N^3+o(1)`$, proving the transverse estimate subject to (1).
