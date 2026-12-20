# Smoothing and winding

[Theorem](README.md) · [Prime averaging](bands.md) · [Sharp intervals](sharp.md)

## 1. The scalar projection

First keep the primitive support from [the band argument](bands.md). We transfer its (5) to $`u=st`$ in (3) of the [statement](README.md#1-statement). Choose distinct indices $`i,k`$ with $`|s_k|L_k\asymp NH`$, so $`|s_k|\asymp H L_i`$. In a frequency box $`|f_l|\le 2M L_l`$, the number of integer vectors with given scalar projection $`s\cdot f`$ is

```math
O(1+M/H).
```

Indeed the solutions differ by integer multiples of $`(s_2,-s_1)`$ by primitivity of $`s`$. In particular the multiplicity is bounded for $`M\le CH`$, with $`C`$ fixed.

Add to $`st`$ a shift $`\tau e_i`$ where $`e_i`$ is the $`i`$-th coordinate vector and $`\tau`$ is independent uniform on $`[-\rho/(H L_i),\rho/(H L_i)]`$ with $`0<\rho<1`$. The resulting law has density $`O(1/\rho)`$ relative to Haar measure on the torus. Conditional on the $`k`$-th coordinate, the other coordinate before shifting is uniform over $`|s_k|`$ equally spaced points.

For every such shift, every Fourier phase of $`S_M`$ changes by $`O_C(\rho)`$ in absolute value. Parseval on the circle and Cauchy–Schwarz over fibers of the scalar projection give

```math
\mathbb E_t|S_M(st+\tau e_i)-S_M(st)|^2\ll_C \rho^2 M/N.
```

Apply (5) at threshold $`\delta/2`$ under the shifted law for each fixed $`\rho`$, and use the last bound for the error. Letting $`\rho`$ decrease to zero proves (5) on the winding.

## 2. Content and collisions

Delete $`j=0`$ throughout. Its cost on the original sum normalized by $`H/N`$ is $`O(H/N)`$ pointwise for the bounded tests. We now allow arbitrary $`b`$ as in (2).

For an individual fixed positive content $`g=\gcd(j_1,j_2)`$, write $`j=g j'`$. The array on primitive $`j'`$ satisfies the same vanishing Fourier supremum with sides $`L_i/g`$ and normalization $`N/g^2`$. Indeed restriction to $`g\mid j_i`$ and then removal of common prime factors of $`j'`$ up to any fixed bound use finite congruence filters. Frequencies for $`j'`$ pull back to frequencies for $`j`$. Nonaxis terms lost by stopping the sieve at $`R`$ are at most $`O((N/g^2)\sum_{d>R}d^{-2})`$, and the axes are negligible for this supremum estimate since $`L_2\to\infty`$.

For fixed $`g`$ the scale assumptions still hold, reducing $`\epsilon,\eta`$ if necessary. In either model the law of $`g u`$ is that of $`u`$. Applying (5) and adjusting the normalization by a constant gives (5) for this part of the array.

For later use, consider any sum $`\sum_{M\le m\le2M} c_m F(mu)`$ with $`|c_m|\le1`$ and $`M\ge1/2`$. For the nonaxis terms restricted to $`g>G_0`$, $`G_0\ge0`$, its squared norm in either model is at most

```math
\ll (1+M/H)\frac M N
\sum_{g>G_0}\sum_{1\le g'\le g}\frac{\gcd(g,g')}{g^3}. \tag{13}
```

To see this, first count equal vector frequencies $`mj=m'j''`$. With contents $`g\ge g'`$ there is a common primitive ray, with $`O(N/g^2)`$ choices since both coordinates are nonzero. There are $`O(M\gcd(g,g')/g)`$ harmonic pairs on the ray, since $`g/\gcd(g,g')`$ divides $`m'`$. Divide by $`N^2`$. Projection onto the circle costs at most the multiplicity from §1. The series converges since the inner gcd sum is at most $`g`$ times the number of divisors of $`g`$.

For any subset on an axis with the origin omitted, the collision count before projection is $`O(M L_1\log(2+M))`$. Indeed for $`m,m'`$ in the band there are $`O(L_1\gcd(m,m')/M)`$ choices, and the gcd sum is $`O(M^2\log(2+M))`$ by summing over common divisors. Thus the axis contribution has squared norm

```math
\ll (1+M/H)\frac M N\frac{\log(2+M)}{L_2}. \tag{14}
```

For $`M\le CH`$ this is $`o(M/N)`$. Combining the finitely many contents $`g\le G_0`$ with (13) and (14), then letting $`G_0`$ increase, proves (5) for the whole array with the origin removed. Negative harmonics are covered by reflection.

## 3. The smooth strip

Use $`F`$ with the origin still omitted. For all sufficiently large $`H`$ periodization of the fixed smooth test gives

```math
\frac H N\sum_{j\ne0} b(j)\phi(H\langle j\cdot u\rangle)
  =\sum_{m\in\mathbb Z}\widehat\phi(m/H)F(mu).
```

The zero harmonic is $`o(1)`$ pointwise by (2). Partition the positive frequencies smoothly into bands, using dilates with ratio $`3/2`$ of a smooth partition function supported in $`[1,2]`$, starting at scale $`H`$ and going in both directions. Such a partition is obtained by dividing a nonnegative bump positive on $`(1,2)`$ by the sum of all its dilates on the positive half-line.

For any fixed $`0<\gamma<1<C`$, the bands $`\gamma H\le M\le CH`$ use just finitely many fixed smooth tests at their own scales, so (5) applies. The bands below $`\gamma H`$ together have squared norm $`O(\gamma H/N)`$ by summing the square roots in (13) and (14). For $`M=T H`$ with $`T>C`$, those inequalities and rapid decay bound the squared norm by

```math
\ll_D T^{-D}(1+T)^2\frac H N
  \left(1+\frac{\log(2+TH)}{L_2}\right)
```

for any fixed $`D>0`$. Since $`L_2\ge H^\eta`$, the bracket is $`O_\eta(1+\log(2+T))`$. The sum of the norms over these bands is $`o_{C\to\infty}(\sqrt{H/N})`$. Treat negative frequencies in the same way. Chebyshev's inequality on the tails, with $`N`$ tending to infinity before $`\gamma`$ decreases and $`C`$ increases, proves the smooth assertion.
