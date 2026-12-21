# Primitive lattice sums with bounded negative discrepancy

[Main results and proof index](README.md)

Work in dimension $`D\ge3`$. Let $`L`$ have Haar probability among unimodular lattices, write $`L^*`$ for its dual, and put

```math
S_L(h)=\sum_{y\in L_{\mathrm{prim}}} h(y),\qquad
c=\frac1{\zeta(D)}.
```

Both signs are included. Siegel gives $`\mathbb E S_L(h)=c\int h`$ for integrable $`h`$.

## 1. Statement

**Lemma.** Suppose $`h\in L^1(\mathbb R^D)`$ is even and nonnegative. Assume that a single $`C<\infty`$ works at all scales $`T>0`$ in the inequality

```math
F_T(L)=C+S_L(h(\cdot/T))-cT^D\int h\ge0 \tag{1}
```

almost surely for each $`T`$. Then there is an even $`g\ge0`$ in $`L^1`$, with $`c\int g\le2C`$, such that

```math
F_T(L)=C-\frac c2\int g + \frac{T^D}2 S_{L^*}(g(T\cdot)).
\tag{2}
```

More precisely, define

```math
\rho(n)=\sum_{\substack{a\ge1\\a\mid n}}\frac{\mu(a)}{a^{D-1}},
  \qquad
\mathcal D h(w)=\frac1{|w|}\sum_{n\in\mathbb Z}\rho(n)
\int_{x\cdot w=n} h(x)\,d\sigma(x), \tag{3}
```

where $`\mu`$ is the Möbius function, $`\rho(0)=1/\zeta(D-1)`$ and $`d\sigma`$ is Euclidean hyperplane measure. Then $`g=\mathcal D h-c\int h`$ almost everywhere. If $`h\ne0`$ then $`g\ne0`$.

For a bounded Borel set $`U`$ lying in one open half-space through the origin,

```math
\lim_{T\to\infty}\mathbb E\left[F_T(L)
  1_{\{T L^*_{\mathrm{prim}}\cap U\ne\varnothing\}}\right]
  =c\int_U g. \tag{4}
```

In particular, if the limit is zero for all such $`U`$, then $`h=0`$.

## 2. Incidence and a shrinking target

The incidence average of $`S_L(h)`$ at a prescribed primitive dual vector $`w`$ is (3). Indeed the primal lattice in $`w^\perp`$ has covolume $`|w|`$ and Haar shape, and an extra generator is $`w/|w|^2`$ plus uniform shear modulo that lattice. This is the usual primitive incidence disintegration, equivalently obtained from invariance under the stabilizer of the dual vector. On the central layer use Siegel in dimension $`D-1`$. On any layer $`n\ne0`$ keep those points whose $`D-1`$ lattice indices have joint gcd with $`n`$ equal to one. For each $`a\mid n`$, the shear multiplied by $`n`$ is uniform modulo the sublattice of multiples of $`a`$ and integration gives density $`a^{1-D}/|w|`$. Inclusion-exclusion gives (3). This calculation applies to all nonnegative functions by monotone convergence.

The operator $`\mathcal D`$ is symmetric under integration of nonnegative tests, by the symmetric incidence relation $`x\cdot w=n`$ with measure $`\delta(x\cdot w-n)\,dx\,dw`$ away from the null exceptional origins. For example one can use the coarea formula on annuli and then exhaust both spaces.

Fix $`x\ne0`$ and let $`\Pr_{Tx}`$ denote incidence at the primitive **primal** vector $`T x`$. Under this law,

```math
\lim_{T\to\infty}T^D\Pr_{Tx}(T L^*_{\mathrm{prim}}\cap U\ne\varnothing)
  =\mathcal D1_U(x). \tag{5}
```

Indeed the dual lattice scaled by $`T`$ has covolume $`T^D`$ and layers $`x\cdot w=n`$. The mean count in $`U`$ is $`T^{-D}\mathcal D1_U(x)`$ by the preceding calculation. There are only boundedly many layers for fixed $`x,U`$. The central layer lattice has covolume $`T^D|x|`$. In transverse dimension at least three, the ordered pairs of different primitive points there in a bounded window have mean $`O_{x,U}(T^{-2D})`$ by the independent second intensity, since opposite points cannot both occur in $`U`$. In dimension two, the area of the parallelogram of two independent points is at least the covolume, so the same bound holds eventually.

If a primitive point on a nonzero layer and any different primitive point both occur in $`U`$, some nonzero central vector has bounded length. To see this, cancel the layer coordinates using the two indices $`n,n'`$ and use nonproportionality. By Siegel this property of the central lattice has probability $`O_{x,U}(T^{-D})`$. Conditional on that lattice the expected nonzero-layer count is $`O_{x,U}(T^{-D})`$ uniformly by the shear integral. The total expected loss in replacing the count by the indicator is therefore $`O_{x,U}(T^{-2D})`$, proving (5).

Unconditionally, the same indicator has expectation $`c T^{-D}|U|+O_U(T^{-2D})`$ by the independent second intensity in dimension $`D`$.

## 3. Finite nonnegative density

Let $`B_T`$ be the indicator in (4). From (1),

```math
C\ge \mathbb E[F_T B_T]
  = c T^D\int h(x)\Pr_{Tx}(B_T=1)\,dx
  +\left(C-cT^D\int h\right)\mathbb E B_T.
```

Fatou's lemma, (5) and symmetry give

```math
C\ge c\int h(x)\mathcal D1_U(x)\,dx - c^2 |U|\int h
  =c\int_U \left(\mathcal D h-c\int h\right). \tag{6}
```

This first proves local integrability of $`\mathcal D h`$, including at the origin by reflection. Taking $`U`$ to be a half ball also gives

```math
\int h(x)\frac{dx}{|x|}<\infty. \tag{7}
```

Indeed the central layer in $`\mathcal D1_U(x)`$ is a constant times $`1/|x|`$ for almost every $`x`$.

At a fixed primitive dual point $`w`$, the incidence mean of (1) is

```math
C+T^D\left(\mathcal D h(Tw)-c\int h\right).
```

This is nonnegative for almost every $`w`$. Changing variables and then taking $`T\to\infty`$ through integers proves $`g\ge0`$ almost everywhere. Now (6) and evenness give $`c\int g\le2C`$.

## 4. Fourier inversion

Take Fourier transform with exponent $`-2\pi i x\cdot w`$. Define

```math
f(x)=\sum_{a\ge1}\mu(a)h(ax).
```

The series converges absolutely in $`L^1(dx)`$ and $`L^1(dx/|x|)`$ by (7), since $`D\ge3`$. Its integral is $`c\int h`$. Summing $`f(kx)`$ over $`k\ge1`$ recovers $`h`$ in $`L^1`$ and almost everywhere. We claim

```math
2\widehat f(w)=\sum_{j\ge1}\mu(j)g(jw) \tag{8}
```

as distributions and hence almost everywhere, with the right side absolutely convergent in $`L^1`$.

For a Schwartz test $`\phi`$ and $`x\ne0`$ use one-dimensional Poisson summation across hyperplanes,

```math
\frac1{|x|}\sum_{n\in\mathbb Z}\int_{w\cdot x=n}\phi(w)\,d\sigma(w)
  =\sum_{j\in\mathbb Z}\widehat\phi(jx).
```

The two sums of absolute values are bounded by $`C_\phi(1+|x|^{-1})`$ by rapid decay. Integrate against $`f(x)`$. Expanding $`f`$ on the left and changing variables by $`x\mapsto ax`$ produces the weights $`a^{1-D}`$ on the layers with $`a\mid n`$, giving $`\int h\,\mathcal D\phi`$. The zero Fourier mode on the right contributes $`(c\int h)\int\phi`$. Therefore, using evenness,

```math
\int g(w)\phi(w)\,dw
  =2\sum_{j\ge1}\int f(x)\widehat\phi(jx)\,dx. \tag{9}
```

In particular the sum on the right is absolutely convergent after taking absolute values inside each integral.

For a squarefree $`M`$ replace $`g(w)`$ in (9) by $`\sum_{a\mid M}\mu(a)g(aw)`$, using the corresponding rescaling of $`\phi`$. Exactly the terms $`(j,M)=1`$ survive on the right. Take $`M`$ the product of all primes up to a growing cutoff. The left converges by $`L^1`$ summability and only $`j=1`$ survives on the right by dominated convergence. This proves (8) without any logarithmic integrability assumption. It gives a continuous representative of $`f`$ with

```math
f(0)=\frac c2\int g,\qquad
\|f\|_\infty\le\|\widehat f\|_1\le\frac{\zeta(D)}2\int g.
```

In particular $`g=0`$ implies $`f=0`$ and $`h=0`$.

## 5. Poisson summation and localization

Since $`f,\widehat f\in L^1`$, Poisson summation holds for almost every lattice in the form

```math
f(0)+\sum_{x\in L\setminus\{0\}} f(x/T)
  =T^D\left(\widehat f(0)+\sum_{w\in L^*\setminus\{0\}}
\widehat f(Tw)\right).
```

Indeed first smooth by an approximate Gaussian identity and multiply by a Gaussian tending to one. The resulting Schwartz functions and their transforms converge in $`L^1`$ on the respective sides and uniformly by Fourier inversion. Use Siegel to pass the two nonzero sums in $`L^1`$ of lattices, with the two values at zero converging as well. Grouping the nonzero terms by primitive lines gives (2) by (8) and Möbius inversion.

In (2) multiplied by $`B_T`$, the constant has vanishing contribution. Both $`U`$ and $`-U`$ are counted on the other side with the indicator then automatic, yielding $`c\int_U g`$. The remaining terms need another nonproportional point in $`U`$. By the independent second intensity their total expectation including the factor $`T^D`$ is at most $`O_D(T^{-D}|U|\int g)`$. This proves (4).

The proof also applies to a signed integrable even $`h`$ if (7) holds absolutely and $`\mathcal D h-c\int h`$ is integrable. Formula (2) then holds without the nonnegativity condition. When (1) is retained, incidence at a dual primitive point still gives $`g\ge0`$ and (4) still implies $`c\int g\le 2C`$.
