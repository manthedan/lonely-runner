# A planar square norm at rough moduli

[Theorems](README.md#1-results) · [Incidence tests](tests.md)

## 1. Restriction at a divisor

Fix $`\eta>0`$ and take $`R_0`$ large. Throughout use squarefree moduli with primes exceeding $`P=(\log(3R_0))^C`$, where $`C>6/\eta`$. We prove (2) on short intervals $`D\le d\le(1+\delta)D`$ for $`1/2\le D\le 2R_0`$, with $`0<\delta\le 1/100`$ to be chosen. A missing modulus has zero function. This suffices by taking $`R_0=R`$ and covering a dyadic interval by boundedly many such intervals.

Use the [positive radial weight](../theta-sieve/README.md#2-the-radial-weight)

```math
L(t)=\sum_{n\ge1}(2\pi n^2t^2-1)e^{-\pi n^2t^2},\qquad t>0.
```

Write $`\sum_x^*`$ for summation on primitive integer pairs. Let $`\mathcal M`$ be the least constant making

```math
\sum_x^* L(|Tx|)\left|\sum_d f_d(x)\right|^2
  \le \mathcal M\, B(D,V) E_1,\qquad
B(D,V)=D^\eta(D+V/D),\quad
E_g=\sum_{g\mid d}\|f_d\|_2^2 \tag{3}
```

hold in the indicated ranges over all invertible $`T`$ and primitive tests. This is finite at fixed $`R_0`$, since the total radial mass is $`O(1+V)`$ by [the count off a shortest line](../projective-composite/identities.md#4-two-geometric-bounds), and the shortest line has at most two primitive points. The same argument suffices for $`D\le2`$ with constant independent of $`R_0`$.

In (3), restrict the sum to $`g\mid d`$. The right side can then be replaced by

```math
\mathcal M B(D/g,V/g) E_g. \tag{4}
```

Indeed fix a projective class modulo $`g`$. The pairs reducing to all multiples of the class form a lattice of index $`g`$. Write $`x=A y`$ in a basis of this lattice. Primitive $`x`$ require primitive $`y`$. Fixing the coordinates of $`f_d`$ at $`g`$ leaves a primitive test modulo $`d/g`$, and $`A`$ acts invertibly there by squarefreeness. Use (3) with $`TA`$, enlarging to all primitive $`y`$ by positivity. Summing over the classes preserves the total squared norm by the product decomposition of the direction spaces. This proves (4), with $`D/g\ge1/2`$ whenever any terms occur.

## 2. Discarding the restrictions

Use kernels $`K_{d,d'}(t)`$ expressible as sums of

```math
a_i(d)\overline{b_i(d')}\,K_i(t),\qquad
|a_i|,|b_i|\le1,\quad |K_i(t)|\le C_i L(t/4),
  \qquad \sum_i C_i\le C_*.
```

Consider

```math
\sum_{(d,e)=1}\sum_{c\mid de}\mu(c)
\sum_x^* K_{d,e}(c|Tx|) f_d(x)\overline{f_e(x)}. \tag{5}
```

Here $`\mu`$ is the Möbius function. We may replace (5) by the unrestricted double sum with $`c=1`$ at cost

```math
o_{R_0\to\infty}(1)\, C_*\mathcal M B(D,V) E_1, \tag{6}
```

uniformly in the other parameters. The unrestricted sum itself is bounded by $`16 C_*\mathcal M B(D,V)E_1`$, by (3) and Cauchy–Schwarz.

To prove (6) factor $`c=c_1 c_2`$ with $`c_1\mid d,\ c_2\mid e,\ (c_1,c_2)=1`$, then expand the coprimality of $`d,e`$ by summing $`\mu(h)`$ over common divisors. Write $`u=c_1/(c_1,h),\ w=c_2/(c_2,h)`$. These restrictions now require $`h u\mid d,\ h w\mid e`$. All these numbers are squarefree with primes exceeding $`P`$, and $`c\ge uw`$.

Apply Cauchy–Schwarz in $`x`$ at weight $`L(c|Tx|/4)`$ to each separated term. By (4), for $`g=hu`$ or $`hw`$, the square of the respective norm after including the bounded scalar coefficients is at most

```math
\mathcal M E_g B(D/g,16 V/(g c^2))
  \le \mathcal M E_g B(D,V) g^{-\eta}
(1/g+16/c^2).
```

For given $`h,u,w`$ there are at most $`3^{\omega(h)}`$ choices of which prime factors of $`h`$ occur in $`c_1,c_2`$, with $`\omega(h)`$ their number of distinct prime factors. After removing $`17 C_* \mathcal M B(D,V)`$, the cost of the errors is at most

```math
\sum_{huw>1}3^{\omega(h)}h^{-\eta}
(uw)^{-(1+\eta)/2} \sqrt{E_{hu}E_{hw}}. \tag{7}
```

For fixed $`h`$, Cauchy bounds the square of the $`u`$ sum by

```math
\left(\sum_{u\ge1}u^{-1-\eta/2}\right)
\sum_{\substack{u\ \mathrm{allowed}\\(u,h)=1}}
u^{-\eta/2} E_{hu}.
```

It is $`O_\eta(E_h)`$ and $`o(E_h)`$ if restricted to $`u>1`$. Indeed for every modulus under consideration,

```math
\prod_{p\mid d}(1+4 p^{-\eta/2})
  \le\exp(O(P^{-\eta/2}\log(3R_0)))=1+o(1).
```

The same product shows $`\sum_{h>1}3^{\omega(h)} h^{-\eta} E_h=o(E_1)`$. At $`h=1`$ at least one of $`u,w`$ exceeds one. This proves (6).

## 3. The negative dual weight

Apply the [differentiated Gaussian identity](../theta-sieve/README.md#2-the-radial-weight) to each coprime pair in (5), with $`D>2`$. For clarity, on each ray $`n x`$ with $`x`$ primitive, the zero-extended product has the extra factor $`1_{(n,de)=1}`$.
Thus the sum (5) for $`K=L`$ equals $`-V/D^2`$ times the same expression at

```math
T'=(V/D^2)T,\qquad V'=D^4/V,\qquad
K_{d,e}(t)=\lambda L(\lambda t),\quad \lambda=D^2/(de).
```

This uses primitivity at each prime, invertibility of the rotation through a right angle in the finite Fourier identity and the sign change under differentiating the Gaussian.

Split the new kernel into $`L(t)`$ and the difference. For the first, $`C_*\ll1`$. For the difference, $`C_*\ll\delta`$ by [the short-interval Fourier expansion](../theta-sieve/README.md#5-the-negative-dual-term). Indeed on writing $`d=D(1+\delta u),\,e=D(1+\delta v)`$, the difference times a smooth cutoff to a fixed larger square has derivatives up to order four bounded by $`O(\delta L(t/4))`$, giving summable Fourier coefficients with that factor.

Since $`(V/D^2) B(D,V')= B(D,V)`$, we may use (6) on both sides. The unrestricted dual sum for $`L`$ enters with a nonpositive sign. Bounding the difference in absolute value and taking the supremum gives

```math
\mathcal M\le O_\eta(1)+O_\eta(\delta+o(1))\mathcal M.
```

First fix $`\delta`$ sufficiently small, then take $`R_0`$ large. Since $`L`$ is bounded below by a positive constant on $`(0,1]`$, this proves (2).
