# A primitive vector with one prime condition

[Overview](README.md)

Use a real unimodular row lattice in dimension $`r\ge2`$. For a centered open ellipsoid $`E`$ of volume $`V>0`$ set

```math
B(E)=\frac{V}{2\zeta(r)}.
```

We count primitive vectors up to sign. For a [Haar marked lattice](../prime-joinings/README.md#1-lattice-data), the mean number in $`E`$ is $`B(E)`$ by Siegel's formula. The chance of **exactly one** is

```math
(1+o(1))B(E) \qquad (V\longrightarrow0). \tag{1}
```

Indeed by a real determinant-one transformation we can take $`E`$ to be a ball. The [short-vector unfolding](../prime-contact/extensions.md#1-three-lattice-estimates) shows that the proportion of the mean contributed by configurations with more than one tends to zero. The finite marking of a uniquely specified primitive vector is uniform among primitive rows. Writing $`\lambda`$ for the first finite coordinate, the probability of $`p\mid\lambda`$ at a prime is

```math
d_r(p)=\frac{p^{r-1}-1}{p^r-1}\le\frac1p, \tag{2}
```

independently over distinct primes.

## 1. A second primitive vector

Now prescribe a primitive vector $`v\ne0`$ and its full primitive finite marking $`z`$. Use [Haar law with this prescription](../prime-joinings/level.md#2-a-marked-vector). Let $`N_v(E)`$ be the expected number, up to sign, of primitive vectors $`w\in E`$ **outside** $`\mathbb R v`$. Then

```math
0\le N_v(E)/B(E)\le\zeta(r),\qquad
  \limsup_{E\to0} N_v(E)/B(E)\le1 \tag{3}
```

for each fixed $`v`$, where $`E\to0`$ means that the largest semiaxis tends to zero. In fact there is equality to one in the ratio for every $`E`$ when $`r\ge3`$.

To prove this first count all vectors outside $`\mathbb R v`$ with signs distinguished and without the primitivity test. Use the [perpendicular lattice description](../prime-joinings/palm.md). The projected lattice $`L`$ in $`v^\perp`$ has covolume $`1/\|v\|`$ and Haar shape. Given this lattice, the lifts of each nonzero $`y\in L`$ have form $`y+t v`$, where $`t`$ runs over a uniformly shifted copy of $`\mathbb Z`$. This holds for every nonzero $`y`$ by uniformity of the shift homomorphism. Thus the conditional mean is

```math
\sum_{y\in L\setminus\{0\}}\int_{\mathbb R}
1_E(y+t v)\,dt.
```

For $`r\ge3`$ this has mean $`V`$ by Siegel's formula in dimension $`r-1`$ and the volume element $`\|v\|\,dy\,dt`$. Möbius inversion, using the same formula in $`E/n`$ for $`n\ge1`$ and absolute convergence of $`\sum_n V/n^r`$, gives $`V/\zeta(r)`$ for primitive vectors.

For $`r=2`$ the summand as a function of $`y`$ is even and nonincreasing in $`\|y\|`$ by the centered ellipsoid shape. The lattice spacing is $`1/\|v\|`$, so the sum is bounded by $`V`$ by comparison with the integral on the two half-lines. For fixed $`v`$ it is zero once all semiaxes are below the spacing. This proves (3).

In any rank we can restrict the first count to $`0\ne y\in pL`$. Its mean is bounded by $`V/p^{r-1}`$ by the same arguments, changing the covolume. In dimension two this restricted count is zero when $`p/\|v\|`$ exceeds the largest semiaxis.
## 2. A divisibility test

Let $`Q_p(v,z,E)`$ be the probability that there is a primitive $`w\in E`$ outside $`\mathbb R v`$ with $`p\mid\lambda(w)`$. Then uniformly in these data

```math
\frac{p Q_p(v,z,E)}{B(E)}\le 3\zeta(r),\qquad
  \limsup_{p\to\infty}\frac{p Q_p(v,z,E)}{B(E)}
  \le\frac{N_v(E)}{B(E)} \tag{4}
```

where the limit fixes $`v,z,E`$.

Given the real lattice, first take a primitive $`w`$ linearly independent of $`v`$ modulo $`p`$. For $`r\ge3`$ the marking of $`w`$ modulo $`p`$ is uniform outside the span of $`z\bmod p`$, by completing to a basis and adjusting a remaining row for the determinant. Thus the chance of zero first coordinate is at most $`p^{r-1}/(p^r-p)\le1/(p-1)`$. In rank two the marking of $`w`$ is uniform on a translate of the line through $`z\bmod p`$, distinct from that line, by determinant preservation. The chance is either zero or $`1/p`$. This bounds the first contribution by $`N_v(E)/(p-1)`$.

If there is dependence modulo $`p`$, the projected vector $`y`$ lies in $`pL`$. Bound the contribution by $`V/(2p^{r-1})`$ using the last count in §1, with zero contribution for large $`p`$ in dimension two at fixed $`v,E`$. Together with (3) this gives both claims.
