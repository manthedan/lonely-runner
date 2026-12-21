# A positivity test near lattices with short vectors

[Main results and proof index](README.md)

## 1. Two transforms

Use dimension $`D\ge3`$ and Haar probability on unimodular lattices $`L`$ in $`\mathbb R^D`$. In the second setting also take $`U`$ uniform on $`\mathbb R^D/L`$. A pair $`(v,k)`$ with $`v\in L`$ and $`k\in\mathbb Z`$ is primitive if its coordinates in a lattice basis, together with $`k`$, have gcd one. Consider the following alternatives.

* In the linear setting take an even function $`h\in L^1(\mathbb R^D)`$ and set

```math
S(h)=\sum_{v\in L\ \mathrm{primitive}}h(v).
```

* In the affine setting take $`h_k\in L^1(\mathbb R^D)`$ for $`k=1,2,\ldots`$ with $`\sum_k\|h_k\|_1<\infty`$. Set

```math
S(h)=\sum_{k\ge1}\sum_{\substack{v\in L\\(v,k)\ \mathrm{primitive}}}
h_k(v+kU).
```

These series converge absolutely almost surely by Siegel's formula or integration over the torus. Write $`\mathcal L_u h(z)=\int_{\mathbb R}h(tu+z)\,dt`$ for line integration, with $`u`$ a unit vector and $`z\in u^\perp`$.

**Lemma.** Suppose $`S(h)`$ is bounded below almost surely. In the linear case suppose moreover that along some $`T_0\to\infty`$,

```math
T_0^{D-1}\int_{|y|\le1/T_0}|h(y)|\,dy\longrightarrow0.
```

Then for almost all $`(u,z)`$ the following quantity is nonnegative, using the applicable setting.

```math
\begin{array}{ll}
  \text{Linear}&
    \displaystyle\sum_{n\ge1}\frac{\varphi(n)}n\,\mathcal L_u h(nz),\\[2mm]
  \text{Affine}&
    \displaystyle\sum_{k\ge1}\frac{\varphi(k)}k\,\mathcal L_u h_k(kz).
\end{array} \tag{1}
```

Here $`du`$ is surface probability and $`dz`$ is Lebesgue measure in $`u^\perp`$. Both series converge absolutely in $`L^1(du\,dz)`$ since the change of variables in $`z`$ costs $`n^{1-D}`$ or $`k^{1-D}`$.

We give the details of the limiting argument to handle unbounded functions and the sum over all layers.

## 2. Linear setting

Let $`T\to\infty`$ and use a basis whose first two columns are

```math
T^{-1}u,\qquad z+\gamma T^{-1}u.
```

Allow $`u`$ to vary uniformly on the unit sphere, $`z`$ with surface-independent Lebesgue density constant on an annulus $`c<|z|<C`$ of $`u^\perp`$, and $`\gamma`$ uniformly on $`[0,1]`$. Take the other $`D-2`$ projected columns in the orthogonal complement of $`u,z`$ to have lattice covolume $`T/|z|`$, using an independent oriented frame of determinant one with smooth density of compact support, scaled by $`(T/|z|)^{1/(D-2)}`$. In dimension one take the positive unit frame before scaling. Rotate the construction uniformly, equivalently randomizing the orthonormal basis in the complement. Give the remaining columns independent uniform shear entries in $`[0,1]`$ along the first two basis columns. Also randomize $`T`$ uniformly on $`[T_0,2T_0]`$.

The resulting law is absolutely continuous relative to Haar for every $`T_0`$. These are the usual smooth coordinates of a basis obtained by orthogonal projection away from the first two columns. The length of the first column varies because $`T`$ varies. We may therefore apply almost sure lower bounds on $`S(h)`$.

Divide the observed sum by $`T`$. Inside the span of the first two columns, for a fixed second index $`n\ne0`$ the permitted first indices are the integers $`j`$ prime to $`n`$, and the points are

```math
(j+n\gamma)u/T+nz.
```

For continuous compactly supported $`h`$ their normalized sum tends to $`(\varphi(|n|)/|n|)\mathcal L_u h(nz)`$ by one-dimensional Riemann sums. The convergence holds in $`L^1`$ for general integrable $`h`$. Indeed, averaging in $`\gamma`$ and dropping primitivity gives the full integral of the absolute value along the line. Averaging also in $`z`$ bounds the error of approximation by $`O_{c,C,D}(|n|^{1-D}\|h-h_{\mathrm{app}}\|_1)`$. This is summable. Evenness combines the two signs into twice the first expression of (1).

For $`n=0`$ the only terms are at $`\pm u/T`$. Their normalized contributions tend to zero in probability if

```math
\frac1T h(\pm u/T)\longrightarrow0
  \quad\text{in probability}. \tag{2}
```

The extra assumption gives (2) even in mean, by averaging in $`u`$ and $`T`$.

For the contribution outside the first two columns drop primitivity and take absolute values. Write $`a=D-2`$. At fixed nonzero projected index $`j\in\mathbb Z^a`$ the two independent shear rows make the first two coefficients uniform modulo one. Thus summing over those coefficients amounts to integrating over the plane at density $`T/|z|`$. The projected vector has length $`\asymp T_0^{1/a}|j|`$. For fixed $`|z|`$ and projected frame shape, averaging in $`T`$ and angular variables gives projected density

```math
\ll \frac1{T_0|j|^a}
1_{\{|w|\asymp T_0^{1/a}|j|\}}
```

relative to Lebesgue measure in the complement. For $`a=1`$ the same bound holds on the resulting half-line. This follows from the density of the radius under the power change of variable from $`T`$. The angular variable in positive dimension is uniform by rotating the projected frame. Summing over $`j\ne0`$ costs $`O(1/T_0)`$ pointwise by the elementary integer ball estimate. After division by $`T`$ the expected absolute contribution is $`O(\|h\|_1/T_0)`$, using the independent uniform shear integrations before the radial change of variables. This proves the linear case of the lemma.

## 3. Affine setting

Take the first column $`u/T`$ and a projected frame on $`u^\perp`$ of scale $`T^{1/(D-1)}`$ with the same bounded shape and independent uniform shears along the first column. Take $`U=z+\gamma u/T`$ modulo the lattice, with the same distributions as in §2. Absolute continuity still holds, now including the offset. With zero transverse index, the primitive terms in layer $`k`$ occur at

```math
(j+k\gamma)u/T+kz,\qquad (j,k)=1.
```

For fixed $`k`$, after division by $`T`$ this tends in $`L^1`$ to the corresponding term in (1) by the same Riemann sum and approximation argument.

At fixed $`k`$ the other terms vanish in $`L^1`$ after normalization by $`T`$. Indeed we can average the first index using $`\gamma`$ and use the same projected density bound as in §2 with $`a=D-1`$, translating the projected vector by $`kz`$. For a uniform tail estimate over all $`k`$ there is an even simpler bound. At fixed transverse lattice and unit vector, drop primitivity, average the first coordinate in $`\gamma`$ and sum over all projected vectors after adding $`kz`$. Each summand has projected density $`O(k^{1-D})`$ on a ball of radius $`O(k)`$ around that vector. The number of such balls meeting a point is $`O(1+k^{D-1}/T)`$ by the bounded shape. Hence the expected contribution of layer $`k`$ after division by $`T`$ is $`O(\|h_k\|_1)`$, uniformly. Summability gives the asserted limit and proves the affine case.

## 4. A bilinear consequence

Suppose the functions in §1 are symmetric bilinear in two real, even, compactly supported test functions $`f,g`$ on $`(-1,1)`$, and write $`h[f,g]`$ for their values. Assume that for every $`f`$ the hypotheses of the lemma hold for $`h[f,f]`$. Suppose also that whenever $`\int f=0`$ we have

```math
\int h[f,f]=0
  \quad\text{or, in the affine case,}\quad
\int h_k[f,f]=0\quad\text{for every }k.
```

Then for any such $`f`$ and arbitrary $`g`$ we have

```math
\begin{array}{ll}
  \text{Linear}& h[f,g]=0,\\[1mm]
  \text{Affine}&
    \displaystyle\sum_{k\ge1}\varphi(k)\,h_k[f,g]\,(k\,\cdot)=0
\end{array} \tag{3}
```

as integrable functions.

Indeed integrate (1) over $`z`$ for each direction, using absolute convergence. Its nonnegative expression for $`f,f`$ has zero integral, hence vanishes almost everywhere. Applying (1) to $`f+qg`$ for all rational $`q`$ gives zero also for $`f,g`$ by positivity of a quadratic. In the linear case the $`n=1`$ term then vanishes, since the other terms have total $`L^1(dz)`$ norm at most

```math
\sum_{n\ge2} n^{1-D}\|\mathcal L_u h[f,g]\|_1
  <\|\mathcal L_u h[f,g]\|_1
```

if the latter norm is positive. In the affine case the sum in (3) has line integral equal to the expression in (1), by change of variables. Finally, a function in $`L^1(\mathbb R^D)`$ with zero line integrals for almost all directions vanishes. Its Fourier transform vanishes on the hyperplanes perpendicular to those directions by Fubini, hence everywhere by continuity.
