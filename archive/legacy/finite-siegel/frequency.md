# Frequency estimates

[Results](README.md) · [Lattices](lattices.md) · [Mean values](means.md)

## 1. A kernel estimate

Use [the hidden coordinates](lattices.md#1-hidden-positions). Fix $`R\ge1`$, and in each component let

```math
A=\{x:|x|_h\le1/(100R)\}\times M_f\subset H,\qquad
\phi_y=1_{y+A}/\sqrt{|A|}\in L^2(H).
```

Write

```math
k(y-y')=\langle\phi_y,\phi_{y'}\rangle,\qquad
b_R=\iint k(y-y')\,\mu(dy)\,\mu(dy').
```

Then $`0\le k\le1`$, and $`b_R>0`$ since $`k`$ exceeds a positive constant near zero. The kernel on differences and the number $`b_R`$ are preserved by (2), as $`A`$ is transported to $`q A`$.

For the points of the chosen coset with times in $`[0,h)`$, form the vector sum

```math
T_h(g)=\sum_i g(z_i)\phi_{y_i}
```

for a locally constant compactly supported complex test $`g`$ on $`F`$. Take zero off the chosen index, dimension and rate restriction. In averaging its squared norm use the component extensions. Differences of hidden positions are fixed by the physical displacements. We claim, for almost every $`h>0`$, that

```math
\mathbb E\|T_h(g)\|^2\le c h\int_F |g|^2
  \quad\text{if }\int g=0, \tag{4}
```

where $`c`$ is the intensity of the whole process.

The diagonal term has this bound by the first intensity. On ordered pairs of different points in the sum, weight by $`k(y_i-y_j)`$. The expected finite position measure is bounded by $`c^2 h^2\,dz\,dz'`$ using the product pair law of the whole process. By translation invariance in $`F`$ its density has the form

```math
h^2 B(h,z'-z)
```

for bounded measurable $`B`$. Here one may disintegrate jointly in $`h`$ using Lebesgue measure. The law is invariant under positive rational multiplication by $`q`$, which sends the interval to $`[0,qh)`$ and divides finite Haar volume by $`q`$. Both the coset and its kernel are transported. Thus

```math
B(qh,qd)=B(h,d)
```

for almost every $`(h,d)`$. The [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) on the full set of primes makes $`B`$ constant almost everywhere. The contribution from different points is therefore zero, proving (4).

## 2. Detecting bounded rows

The lattice translate in each component has the orthonormal characters indexed by rational rows $`a`$. At a point $`(z,y)`$ of the translate the character of row $`a`$ has value

```math
e_f((a u)z)\,\theta_a(y),\qquad
\theta_a(y)=e_f(a y_f)\exp(-2\pi i a y_\infty).
```

Indeed on a lattice vector the finite argument is $`a v_f`$, canceling the real phase. Distinct rational rows yield distinct characters. The inner product of $`T_h(g)`$ with this character, taking component expectation with its complex conjugate, is the vector

```math
wh\,\widehat g(a u)\int\phi_y\,\overline{\theta_a(y)}\,\mu(dy),
\tag{5}
```

by the first intensity in hidden coordinates. The Fourier transform on $`F`$ uses the negative character sign.

For $`|a|_h\le R`$ and $`a|_{\ker\lambda}\in M_f^\perp`$, the vector integral in (5) has squared norm at least $`b_R/2`$. In fact when $`k(y-y')>0`$ the difference belongs to $`A-A`$. Its finite character is one and its real argument before multiplying by $`2\pi`$ has magnitude at most $`2/100`$. This gives the bound by taking real parts in the double integral.

Use Bessel's inequality componentwise followed by (4). For a compact open set $`S\subset F`$ away from zero use $`\widehat g=1_S`$, so $`\int g=0`$. Then

```math
\mathbb E\left[1_{\{b_R>\delta\}}
  \#\{0\ne a:|a|_h\le R,\ a|_{\ker\lambda}\in M_f^\perp,\
a u\in S\}\right]
  \le \frac{2c|S|}{\delta w_0^2 h} \tag{6}
```

for the chosen rate threshold $`w_0>0`$. Here and below put zero outside the index, rate and dimension restriction. The countable collection of compact open sets determines the bound for all Borel sets, since a nonzero row never has $`a u=0`$. We may take a single full-measure set of $`h`$ for (6) at all integer $`R`$ and positive rational $`\delta`$.

## 3. The exact frequency dependence

Let $`\psi(\omega,h,a)\ge0`$ be a measurable weight with

```math
\psi(D_q\omega,qh,a/q)=\psi(\omega,h,a)
```

for every positive rational $`q`$, almost everywhere for all rows. Sum it over nonzero rows satisfying the finite hidden test with $`a u\in S`$. For some $`C_\psi\in[0,\infty]`$ the expectation equals

```math
C_\psi\,|S|/h \tag{7}
```

for almost every $`h`$ and every Borel $`S\subset F`$.

First assume $`\psi`$ is bounded by the row and component cuts on the left of (6), with $`R,\delta`$ as there. By (6) the expected measure has density $`h^{-1}B'(h,\eta)`$ for a bounded measurable $`B'`$. The lattice transformation and weight invariance give

```math
B'(qh,\eta/q)=B'(h,\eta).
```

Indeed the expectation at $`(qh,S/q)`$ equals that at $`(h,S)`$, and $`|S/q|=q|S|`$. Apply the invariant function lemma to $`(1/h,\eta)`$ to obtain (7). Exhaust arbitrary weights by bounding their size, increasing the integer norm bound, and for each such bound decreasing the overlap threshold to zero. These restrictions are invariant and each individual overlap is strictly positive. Monotone limits give (7) with the convention in Theorem 2.
