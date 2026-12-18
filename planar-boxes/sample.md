# Sampling progressions of the multiplier

[Main results and proof index](README.md)

Use [the setup and frequency regions](all-boxes.md#3-the-frequency-regions). We prove a pointwise square bound with a mean square estimate for its off-diagonal part. Both frequency coordinates are sampled together.

## 1. Lattice counts

For $`1\le D\le T^{5000}`$, the number of integers $`a`$ with

```math
|a|\ll YD,\qquad \|a\omega_i\|\ll D/L_i\quad(i=1,2)
```

is

```math
O(1+D p+D^2 t/X+D^3/X). \tag{7}
```

The implied constants in the defining inequalities can be any fixed ones. Use the lattice

```math
\Gamma_\omega=\{(a/Y,I(a\omega_1-n_1),J(a\omega_2-n_2)):
a,n_1,n_2\in\mathbb Z\}.
```

It has covolume $`X`$. In the indicated cube a nonzero point has $`a\ne0`$ by (1). In rank one use the length lower bound $`1/p`$. If the points in the cube span a plane, the covolume of the lattice in it is $`X`$ times the length of its primitive dual normal, by completing a basis in the lattice. The dual vectors have the form

```math
(Y(l-b\cdot\omega),b/L),
  \qquad l\in\mathbb Z,\ b\in\mathbb Z^2.
```

A normal must have $`b\ne0`$, so the covolume is at least $`X/t`$. In ranks two and three divide the volume bound by the covolume up to an absolute constant, triangulating the hull with every point a vertex. This proves (7).

In particular, at a fixed $`\omega`$ any frequency rectangle with sides $`1/I,1/J`$ is visited by $`h\omega`$, $`|h|\le8Y`$, at most $`O(W)`$ times, by subtraction and $`D=1`$.

## 2. Two samples from the same frequency

Write $`M=\lfloor Y/D\rfloor`$ and assume $`T^4\le D\le T^{4000}`$. Use primes $`b\in[D,2D]`$, with up to $`m_0=\lceil1/\sigma\rceil`$ omitted. By the prime number theorem the set $`\mathcal P`$ of remaining primes has size $`\gtrsim D`$. Let $`\mathbb A_{s,b}`$ denote summation over these primes and integers $`|s|\le10Y`$ coprime to $`b`$, divided by $`Y|\mathcal P|`$.

Take a region $`\mathcal S`$ with $`p\le p_0`$, $`t\le t_0`$. For a trigonometric polynomial $`\mathcal D`$ on $`\mathbb T^2\times\mathbb T^2`$ of coordinate degrees $`O(L_i)`$ on the first factor and $`O(M L_i)`$ on the second factor, we have

```math
\int_{\mathcal S}\mathbb A_{s,b}
|\mathcal D(s\omega,-b\omega)|^2\,d\omega
  \lesssim
  \frac X{D^3}\left(1+D p_0+D^2 t_0/X+D^3/X\right)
\|\mathcal D\|_2^2. \tag{8}
```

To verify this, partition the four coordinates into cells of these reciprocal side lengths. For one cell at a fixed $`s,b`$, the preimage has area $`O(1/(Y^2P))`$. Indeed the second factor of the sample gives $`b`$ intervals in each coordinate of length $`O(1/(b M L_i))`$. At their centers the first factor values are spaced by $`1/b`$, and on each the variation is $`O(1/L_i)`$.
Thus only boundedly many intervals in each coordinate can occur, since $`b\ll I`$.

Fix one contributing $`s,b,\omega`$ in that cell with $`\omega\in\mathcal S`$. Every other contributing $`s',b',\omega'`$ gives

```math
a=b s'-b's,\qquad |a|\ll Y D,\qquad
\|a\omega_i\|\ll D/L_i.
```

Indeed eliminate $`\omega'`$ from the two sample comparisons using multipliers $`b',s'`$. There are boundedly many $`s',b'`$ per $`a`$ since $`b'`$ is determined modulo $`b`$. Use (7) and multiply by the preimage area and the averaging factor $`\lesssim1/(YD)`$. The result divided by the four-dimensional cell volume $`1/(M^2P^2)`$ gives the factor in (8). Summation using [rectangular sampling](../dense-boxes/fourier.md#1-sampling-and-rational-boxes) proves (8).

## 3. The independent off-diagonal polynomial

Let $`G`$ be a trigonometric polynomial in two variables with both coordinate degrees $`O(L_i)`$, Fourier coefficients $`g_c`$ and

```math
\sum_c |g_c|^2\lesssim1,\qquad
\max_c |g_c|\lesssim T^{10000}/\sqrt P,\qquad
g_c=0\quad\text{if }c_1c_2=0.
```

For $`1\le M'\le M`$ set

```math
\mathcal D_\lambda(v,z)=
  \sum_{\substack{1\le j,j'\le M'\\j\ne j'}}
e((j-j')\lambda)G(v+j z)\overline{G(v+j'z)}.
```

We claim $`\|\mathcal D_\lambda\|_2^2\lesssim M^2`$ uniformly.

For a product $`g_c\overline{g_{c'}}`$ and $`a=j-j'\ne0`$ the two frequency vectors are

```math
u=c-c',\qquad v'=a c+j'u.
```

When $`\det(u,v')\ne0`$, $`a`$ divides this determinant, leaving subpower many choices. For fixed $`a`$ the congruences on $`j'`$ leave at most $`1+M\gcd(a,u_1,u_2)/|a|`$ choices, determining both $`c,c'`$. Cauchy–Schwarz over $`a`$, then over $`j'`$, bounds each squared coefficient with these losses. Summing in the original order, for fixed $`c,c'`$ the total multiplicity loss over all $`j,j'`$ costs at most

```math
\lesssim\sum_{1\le|a|\le M} M(1+M\gcd(a,u_1,u_2)/|a|)
  \lesssim M^2
```

by expanding over divisors of a nonzero coordinate of $`u`$. This gives the claim for these terms.

When $`\det(u,v')=0`$, the vectors $`c,c'`$ are parallel. For $`u\ne0`$ the same congruence count summed over all $`a`$ gives at most $`M N^{o(1)}`$ terms per coefficient. For $`u=0`$ use $`v'=a c\ne0`$ and the divisor bound, then count $`j'`$. The total number of parallel ordered frequency pairs in the box away from the axes is $`O(P\log(2I))`$. Indeed the number of primitive directions supporting at least $`l`$ positive multiples is $`O(P/l^2)`$ by shrinking both nonzero coordinates, and $`l\ll I`$. Thus the parallel contribution by Cauchy–Schwarz is

```math
\lesssim M^3 P (T^{10000}/\sqrt P)^4
  \lesssim M^2
```

by (1). Parseval proves the claim.

## 4. The square estimate

Write

```math
B_G(\omega)=\frac1Y\sum_h\psi(h/Y)G(h\omega),\qquad
A_G(\omega)=\frac1Y\sum_{r^2Y/8\le|h|\le8Y}|G(h\omega)|^2.
```

For the region $`\mathcal S`$ of §2 there is a nonnegative $`\mathcal E_G`$ satisfying

```math
\begin{aligned}
  |B_G|^2&\lesssim \frac{r^{-2}D}{Y} A_G+\mathcal E_G,\\
  \int_{\mathcal S}\mathcal E_G^2
  &\lesssim r^{-8}\frac X{Y^2}
    \left(\frac1D+p_0+\frac{D t_0}{X}+\frac{D^2}{X}\right).
\end{aligned} \tag{9}
```

For completeness we give the multiplier restriction, following [the averaging argument with one long side](../narrow-boxes/offdiagonal.md#5-restriction-to-the-multiplier-interval).

Choose an ordered tuple of $`m_0`$ distinct primes from $`[D,2D]`$ uniformly and assign each actual $`h`$ to the first prime not dividing it, which exists since $`D^{m_0}>6Y`$. Average the resulting identity. At a fixed position and with the preceding primes fixed, put $`m`$ equal to their product, possibly one. The prime $`b`$ in that position is uniform among the remaining primes. The two conditions are $`m\mid h`$ and $`b\nmid h`$.

Substitute $`h=s-jb`$, averaging over $`1\le j\le M'=\lfloor r^2 M/100\rfloor`$. Keep only $`s,b`$ admitting some actual multiplier. Then $`|s|\le10Y`$, $`(s,b)=1`$, and the whole block lies in the range for $`A_G`$ since its spread is at most $`2DM'`$. The congruence $`h\equiv0\bmod m`$ specifies one class of $`j`$ modulo $`m`$, with Fourier representation on rational frequencies $`a/m`$ and coefficients of magnitude $`1/m`$. The remaining weight $`\psi((s-jb)/Y)`$ on $`1\le j\le M'`$ has Fourier representation on the circle with coefficient bounded by $`O(\min(M',1/\|\lambda\|))`$ by bounded variation. Consequently the masked block in absolute value is bounded by an integral of the absolute values of

```math
\frac1{M'}\sum_{j=1}^{M'}e(j\lambda)G((s-jb)\omega)
```

against a common measure of subpower mass independent of $`s,b`$, obtained by convolution of the two envelopes.

Apply Cauchy–Schwarz over the averages and this measure. In the resulting squared blocks the diagonal $`j=j'`$ after averaging over $`s,b`$ costs $`O(A_G/M')`$ since each $`h`$ determines one $`s`$ at fixed $`j,b`$. The off-diagonal term is $`\mathcal D_\lambda(s\omega,-b\omega)/(M')^2`$. Use the average of its absolute value for $`\mathcal E_G`$. Jensen, (8) and §3 bound the second moment by

```math
\lesssim \frac{M^2}{(M')^4}
  \frac X{D^3}(1+D p_0+D^2 t_0/X+D^3/X).
```

This is (9), including all the averages.
