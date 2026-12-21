# Unit orbits on the regular arcs

[Main results and proof index](README.md)

Use [the setup](all-boxes.md). We show that the regular arcs in (2) give the smooth main term with error $`O(T^{-1})`$. We also estimate certain terms of very large multiplier gcd, needed in [the clipping argument](clip.md).

## 1. A phase bound

Fix $`q\le YU`$ and $`l\mid q`$. Let $`a(\gamma)`$ on primitive vectors modulo $`q`$ be bounded by one and invariant under multiplication by units $`\lambda\equiv1\bmod l`$. Then

```math
\left|\sum_\gamma a(\gamma)e(-v_*\cdot\gamma/q)\right|
  \lesssim q l. \tag{4}
```

This includes the restriction to regular centers, which is invariant under all units. To check (4), average over these units. Their number is $`\varphi(q)/\varphi(l)\gtrsim q/l`$. At integer frequency $`n`$, their unnormalized sum of phases has magnitude at most

```math
\sum_{d\mid q/l,\ d\mid n}d.
```

Indeed write $`\lambda=1+l r`$ and enforce coprimality with $`q`$ by Möbius inversion. An imposed divisor $`e_0`$ must be coprime to $`l`$, hence $`e_0\mid q/l`$ and $`r`$ lies in one class modulo $`e_0`$. The complete geometric progression vanishes unless $`(q/l)/e_0\mid n`$. For $`n=v_*\cdot\gamma`$ the number of all vectors modulo $`q`$ with $`d\mid n`$ is $`q^2\gcd(k,d)/d`$ by primitivity of $`(A,B)`$. Summing proves (4) since $`|k|\lesssim1`$.

## 2. Poisson summation on the multipliers

Write

```math
\Psi(z)=\int_{\mathbb R}\psi(v)e(vz)\,dv,\qquad
|\Psi(z)|\ll_j(1+|z|/T)^{-j}
```

for every fixed $`j\ge0`$. At a center and a fixed offset $`w`$ with $`|w|_\infty\le U`$, Poisson summation gives

```math
\frac{B(\gamma/q+w/(YL))}{\sqrt P}
  =\sum_{s\in\mathbb Z} V_s(\gamma),\qquad
V_s(\gamma)=\frac1P\sum_{b\cdot\gamma\equiv s\bmod q}
f(b)\Psi(Ys/q+(b/L)\cdot w). \tag{5}
```

The integration factor in (2) after these three normalizations and the change to $`w`$ is $`K^2`$. We can drop $`|s|>U^3`$ with error $`O(N^{-100})`$ per factor, by taking $`j`$ sufficiently large in the decay bound. For $`q< Y/U^2`$ we may drop every nonzero $`s`$ by the same argument. Polynomially many terms and the normalizations here allow these errors in all subsequent calculations.

For every regular $`\gamma`$ one has $`|V_s|\lesssim1/q`$. Indeed each indicated coset contains $`O(P/q)`$ rows in the box. If the rows span an affine plane, triangulation gives this count by the index $`q`$. On a line use the separation (3), and use $`q<P`$ for a singleton.

First take $`q\le U^{10}`$ so all centers are regular. Only $`s=0`$ is needed. This gives the small-denominator terms in [the unrestricted main term](../dense-boxes/intermediate.md#5-the-unrestricted-main-term), with the smooth factors $`\Psi`$.
Its arithmetic bound (6) uses only the determinant lower bound and applies unchanged. In the real integral the phase is
$`e(-(kg/K)(\alpha_2,-\alpha_1)\cdot w)`$ with $`\alpha=(AI,BJ)/(NH)`$.
At least one transform argument is $`\gg r|w|_\infty`$ by the determinant bound. Thus extending $`|w|_\infty\le U`$ to the plane costs $`O(T^{-10})`$ even after summation, and the full integral is $`O(T^2/r^2)`$. Extending the arithmetic sum costs $`O((T^2/r^2)U^{-9}N^{o(1)})`$ by that bound (6). Real Fourier inversion gives the smooth density and finite character orthogonality gives $`D_*\mathbf1_{v_*\in\mathcal G}`$ as in the cited proof. The prefactor $`K^2/P^3=1/(K N^3)`$ is exactly right.

For $`U^{10}<q< Y/U^2`$, again only $`s=0`$ is needed. This term is invariant under all units in each position. By (4) the total cost is

```math
\lesssim U^2\sum_{q>U^{10}}q^{-2}\le 2 U^{-8}.
```

## 3. Nonzero offsets near $`q=Y`$

Suppose $`Y/U^2\le q\le YU`$. For $`0<|s|\le U^3`$ we approximate $`V_s`$ by a sum of terms depending only on $`\gamma`$ modulo small divisors of $`q`$. Set

```math
f_s(b)=f(b)\Psi(Ys/q+(b/L)\cdot w),\qquad
\widehat f_s(\theta)=P^{-1}\sum_b f_s(b)e(b\cdot\theta).
```

Additive orthogonality, reducing each frequency to its least denominator, gives

```math
V_s=\sum_{l\mid q} V_{s,l},\qquad
V_{s,l}(\gamma)=\frac1q
\sum_{u\in(\mathbb Z/l)^\times} e(-s u/l)\widehat f_s(u\gamma/l).
```

For $`l\le U^{50}`$ we have $`|V_{s,l}|\lesssim1/q`$ pointwise. Indeed the inner phase sum at $`b`$ is a Ramanujan sum bounded by $`\sum_{d\mid l,\ d\mid b\cdot\gamma-s}d`$. For each such $`d`$ at most $`O(P/d)`$ rows qualify, by completing the box to full residues since both sides exceed $`d`$.

For $`l> U^{50}`$ we use an $`\ell^2`$ estimate over all primitive $`\gamma`$ modulo $`q`$. Multiplication on this set by units modulo $`q`$ preserves counting measure. On functions that factor through reduction modulo $`l`$ this induces an action by units modulo $`l`$ since the reduction on units is onto. Thus the operator

```math
F(\gamma)\longmapsto\sum_{u\in(\mathbb Z/l)^\times}
e(-s u/l)F(u\gamma)
```

on that subspace has norm at most the maximum of
$`\big|\sum_u\chi(u)e(-s u/l)\big|`$
over multiplicative characters of the unit group. This follows by simultaneous diagonalization of the commuting unitary permutations. The square of each such character sum is bounded in absolute value by

```math
\sum_{a\in(\mathbb Z/l)^\times}
\sum_{d\mid l,\ d\mid s(a-1)} d
  \le l\,\tau(l)\gcd(l,s)
```

by grouping the two units by their ratio and applying the Ramanujan bound.

Orthogonality on the full grid gives

```math
\sum_{\gamma\bmod q} |\widehat f_s(\gamma/l)|^2
  \lesssim \frac{q^2}{P}(1+I/l)(1+J/l)
```

by counting the maximum number of rows in each residue class modulo $`l`$. Therefore

```math
\sum_{\gamma\ {\mathrm{primitive}}} |V_{s,l}(\gamma)|^2
  \lesssim |s|\left(\frac lP+\frac{2}{I}+\frac1l\right)
  \lesssim U^{-47}
```

by (1). The large divisors in all the nonzero offsets together cost at most $`U^{-20}`$ in $`\ell^2`$ by the triangle inequality. The complete normalized factor and the approximation containing $`V_0`$ and only small divisors at nonzero $`s`$ both have size $`\lesssim U^3/q`$ on the regular set. Hence the integrated product replacement costs at most

```math
\lesssim U^2\sum_{Y/U^2\le q\le Y U}
q\, U^{-20}(U^3/q)^2\lesssim U^{-12},
```

using Cauchy–Schwarz on the primitive vectors.

In the remaining product expand the three approximations. There are at most $`U^9 N^{o(1)}`$ terms at each $`q`$. Each product has magnitude $`\lesssim q^{-3}`$ and is invariant under scaling by units equal to one modulo a divisor of $`q`$ at most $`U^{150}`$, taking the lcm of the small moduli and using full invariance for zero offsets. By (4) the total cost is

```math
\lesssim U^{161}\sum_{q\ge Y/U^2}q^{-2}
  \lesssim U^{163}/Y.
```

This proves the claim for the regular arcs.

## 4. A large common divisor on the regular arcs

Let $`h_i`$ be fixed integers of magnitudes between $`r^2Y/4`$ and $`6Y`$, with

```math
m=\gcd(h_1,h_2,h_3)\ge Y/T^{21000}.
```

Let $`R_i`$ be trigonometric polynomials with degrees $`O(I),O(J)`$ in the two coordinates, with $`\|R_i\|_2\lesssim1`$ and $`\|R_i\|_\infty\lesssim\sqrt P`$. We claim

```math
\left|\int_{\mathrm{regular}} e(-v_*\cdot\omega)\prod_i R_i(h_i\omega)\,d\omega\right|
  \lesssim \sqrt P\, U^{-2}. \tag{6}
```

At fixed $`q,w`$ put $`d=\gcd(q,m)`$. When $`d\le Y/U^{10}`$ use

```math
\sum_{\gamma\bmod q}|R_i(h_i\gamma/q+h_i w/(YL))|^2
  \lesssim P\left(d_i^2+d_i q/I+q^2/P\right),
  \qquad d_i=\gcd(q,h_i)\le d\,T^{22000}.
```

Indeed the tested grid has denominator $`q/d_i`$ with multiplicity $`d_i^2`$. Apply orthogonality at this denominator and Cauchy–Schwarz at each residue class of frequencies, whose multiplicity is $`O((1+I d_i/q)(1+J d_i/q))`$. Use this bound twice, then the supremum at the third position. Since

```math
\sum_{q\le YU}\gcd(q,m)\lesssim YU,\qquad
\sum_{q\le YU,\ d\le Y/U^{10}}d^2\lesssim Y^2/U^9,
```

integrating in $`w`$ with Jacobian $`1/(Y^2P)`$ costs

```math
\lesssim \sqrt P\, U^2 T^{44000}
(U^{-9}+U^2/I+U^3/X).
```

When $`d>Y/U^{10}`$ there are $`\lesssim U^{11}`$ denominators by $`d\mid m`$. For each denominator the product is invariant under units congruent to one modulo $`q/d\le U^{11}`$. Its magnitude is $`\lesssim P^{3/2}`$. Thus (4) and the same Jacobian give total cost $`\lesssim \sqrt P\, U^{25}/Y`$. These estimates prove (6).
