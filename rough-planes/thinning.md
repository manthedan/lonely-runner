# Choosing sublattices of prime index

[Results](README.md) · [Tests](tests.md) · [Short normals](normals.md)

## 1. Reduction of the long sides

We bound (8) of [the incidence calculation](tests.md#1-the-finite-operators). Our goal for the sum of absolute values divided by $`W`$ is

```math
\ll R^{-\kappa}\sqrt{1+S}
  \quad\text{if } A_3\ge R^{0.29},\qquad
  \ll R^{0.254}\sqrt{1+S}
  \quad\text{otherwise}. \tag{15}
```

Use the first case as the ordinary range. In the other range enlarge the two shorter parameters if needed to be at least $`R^{200\kappa}`$, then reorder. The volume factor is at most $`R^{402\kappa}`$. For the enlarged box it suffices to obtain exponent $`0.252`$ in place of $`0.254`$. In both ranges write $`W`$ for the current volume parameter and $`A_i`$ for the current parameters. In particular $`A_3\ge R^{200\kappa}`$.

We can assume $`W\le R^{14}`$, by the following two reductions. This step also shows that (1) does not need a polynomial upper bound on $`W`$.

If $`A_3\ge R^3`$, extend the test to every integer vector by the original formula with $`c_r`$. The frequency expansion on $`\mathbb T^3`$ uses points $`hv/r`$ for units $`h`$ and one representative per projective direction $`v`$. These are distinct, since their exact orders determine $`r`$ and their projective classes determine $`v`$. The sum of squares of their coefficients is at most

```math
\sum_r \varphi(r)r^{-4}\|\gamma_r\|_2^2\ll S/R.
```

They are separated in some coordinate by at least $`1/(4R^2)`$ for each pair. Therefore the sum of squares on the box is $`O(W S/R)`$. Indeed majorize each coordinate interval by a constant times $`(\sin(\pi x/(2A_i))/(\pi x/(2A_i)))^2`$, with the value one at zero. Its Fourier transform is triangular, supported in $`[-1/(2A_i),1/(2A_i)]`$, by convolution of two intervals. Periodizing this transform leaves only the diagonal in the frequency expansion. Cauchy gives (15).

Otherwise use (14) on $`x_3=0`$. For each remaining point some prime $`p\le C_0\log(3R)`$ does not divide $`x_3`$ by the elementary Chebyshev bounds for the product of primes and $`0<|x_3|<R^3`$. Such a prime avoids every $`r`$. For each choice of $`p`$ and $`i=1,2`$ take $`D_i`$ to be the largest power of $`p`$ at most $`\max(1,A_i/R^4)`$. Split according to

```math
x_i=D_i u_i+a_i x_3,\qquad 0\le a_i<D_i.
```

These integral coordinates exist by the choice of prime. The new vector $`(u_1,u_2,x_3)`$ is primitive. The map back is invertible modulo every $`r`$, so it preserves the class of tests with the same norm bounds. Use new parameters $`2A_i/D_i`$ for $`i=1,2`$ and $`A_3`$ unchanged, since $`A_i/D_i\ge A_3`$.

After reordering, the lower bounds on the volume and the two shorter sides' product still hold, since any shortened parameter is at least $`R^4`$. The new volume is at most $`R^{14}`$. Summing the volumes over classes and primes costs $`O(W\log(3R))`$, a factor absorbed by the slack below. We now use $`A_i,W`$ for the parameters after these reductions.

## 2. A random plane through a point

Put

```math
W_0=R^{2+100\kappa},\qquad Q=W/W_0\ge R^{400\kappa}.
```

Split the primes $`q\in[Q,2Q]`$ into a fixed number of pools of comparable cardinality, with more pools than the number of prime factors from that interval in any $`r`$. This is possible by the prime number theorem and the lower bound on $`Q`$. Assign each $`r`$ to a pool disjoint from its factors, and estimate the sum over moduli in each group separately by the triangle inequality.

Write $`\sigma(x)=\max |x_i|/A_i`$. We can omit points of $`\sigma(x)<2/R`$. By (9) their normalized cost is at most

```math
\lesssim\frac R W
(W/R^3+A_1 A_2/R^2+A_1/R+1)
  \ll R^{-1},
```

using $`A_2A_3\ge R^{1+500\kappa}`$. The last comparison concerns the expression without subpower losses.

Fix any other primitive point $`x`$ in the box. Take $`q`$ uniform in the indicated pool, then $`a`$ uniform among nonzero vectors modulo $`q`$ perpendicular to $`x`$. Consider

```math
\Lambda=\{y\in\mathbb Z^3:a\cdot y=0\bmod q\}.
```

With probability $`1-o(1)`$, uniformly in $`x`$, every nonzero $`y\in\Lambda`$ has $`\sigma(y)\ge1/R`$. Indeed a possible shorter $`y`$ is linearly independent of $`x`$ by primitivity of $`x`$. A nonzero minor of the two rows is polynomially bounded in $`R`$. Only $`O_\kappa(1)`$ primes in the interval divide that minor. Otherwise the conditional probability for $`a`$ is $`1/(q+1)`$. Thus each $`y`$ has probability $`\lesssim1/Q`$. The expected number is at most

```math
\lesssim \frac1Q
(W/R^3+A_1A_2/R^2+A_1/R)
  = W_0\left(\frac1{R^3}+\frac1{A_3 R^2}
  +\frac1{A_2A_3 R}\right)=o(1).
```

## 3. Keeping the dual minimum

In the ordinary range require also that every nonzero vector of the dual lattice have norm at least $`R^{0.28}`$ in the dual scaling $`z\mapsto \max A_i|z_i|`$. We show that failure has probability $`o(1)`$. Each dual vector is $`h/q`$ with $`h`$ integral and its reduction in the direction of $`a`$ or zero. A possible violation satisfies

```math
|h_i|\le q R^{0.28}/A_i<q.
```

Thus the reduction is nonzero. Divide out the content of $`h`$, coprime to $`q`$, to assume $`h`$ primitive. At fixed $`h,q`$ the probability of the direction condition is at most $`1/(q+1)`$ and requires $`q\mid h\cdot x`$.

If $`h\cdot x\ne0`$ the probability including the choice of prime is $`\lesssim Q^{-2}`$. Counting all possible nonzero $`h`$ with $`2Q`$ in place of $`q`$ gives a bound

```math
\lesssim \frac{R^{0.84}}{W_0}+
  \frac{R^{0.56}}{A_2A_3}+\frac{R^{0.28}}{Q A_3}=o(1).
```

If $`h\cdot x=0`$, the [plane covolume formula](../plane-sieve/normals.md#1-a-first-absolute-moment) in the box of radii $`2Q R^{0.28}/A_i`$ gives at most

```math
O\left(1+\frac{Q^2 R^{0.56}}{W\sigma(x)}\right)
```

primitive possibilities. This uses primitivity of $`x`$ for the plane and of $`h`$ in rank at most one. Division by $`Q`$ gives $`o(1)`$ since $`\sigma(x)\ge2/R`$.

## 4. Averaging and the new shape

Call a lattice good if it meets the minimum requirements, including the dual one in the ordinary range. Now choose $`q`$ as before and $`a`$ uniform among **all** nonzero residue vectors. Each retained primitive $`x`$ belongs to a good lattice with probability $`\gg1/Q`$, since the probability of perpendicularity is $`(q^2-1)/(q^3-1)`$ and the preceding conditional bounds are uniform. Thus the original sum of absolute values is bounded by $`O(Q)`$ times the average of its restriction to good lattices, giving bad lattices zero weight.

Use a [reduced basis](../plane-sieve/planar.md#1-one-prime) of each good lattice in the scaling given by $`\sigma`$. Its basis matrix has determinant of magnitude $`q`$, so it is invertible at the moduli of the group. The old primitive points have primitive coordinates in that basis. Taking constant multiples of the reciprocal scaled basis lengths as the new box parameters and ordering them, write $`A'_1\ge A'_2\ge A'_3`$. The coordinates are in this box by the bounded angles of the basis. Also

```math
W'=A'_1A'_2A'_3\asymp W_0,\qquad
A'_1\ll R,\qquad A'_3\gg R^{100\kappa}.
```

Indeed the first comparison is by determinants, the second uses the primal minimum and the third follows from the first two. In the ordinary range we have $`A'_3\gg R^{0.28}`$ since the functional returning the third basis coordinate belongs to the dual lattice and has dual norm $`O(A'_3)`$.

In [the short-normal argument](normals.md) we prove for all boxes of this new shape that the sum of absolute values divided by $`W'`$ is

```math
\lesssim \left(R^{-5\kappa/4}+R^{\eta/2+1/4}/A'_3\right)
\sqrt{1+S}, \tag{16}
```

where $`S`$ is still the original parameter from (8). This suffices for (15), since $`Q W'\asymp W`$ and the ordinary bound in (16) absorbs the logarithm in §1. Inserting (15) into (8) and using $`S\le u\sqrt{1+S}\Rightarrow S\le u+u^2`$ for $`u\ge0`$ gives (1).
