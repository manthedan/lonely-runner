# A Gaussian component in the score

[Main results and proof index](README.md)

Use [the commuting operators and blocks (5)–(6)](representation.md). Define the normal operator

```math
A=H^{-1/2}\left(\sum_{p\in S}p^{-1/2}T_{1/p}-H\right),
  \qquad X_p=\tfrac12(T_p+T_{1/p}).
```

We use finite spectral measures, so the total mass for a vector $`b`$ is $`\|b\|^2`$.

**Lemma.** Let $`b`$ be any vector of the form $`F(Z,t)g`$ for a measurable joint spectral multiplier, with $`\|b\|<\infty`$. Every vague subsequential limit on $`\mathbb R`$ of the measures of $`\operatorname{Re}A`$ at $`b`$ is either zero or has full support on $`\mathbb R`$.

## 1. Local compression

On the radial Hilbert space at a prime, use the orthonormal basis indexed by $`e\in\mathbb Z`$ of normalized valuation shells. The operator $`T_{1/p}`$ is the bilateral shift sending index $`e`$ to $`e+1`$. Let $`b_p`$ be the unit vector constant one on the integral ball, zero outside, with coordinates

```math
b_p(e)=\sqrt{1-1/p}\ p^{-e/2}1_{\{e\ge0\}}.
```

Write $`J_p`$ for projection onto this vector and $`P_p`$ for the sum of $`J_p`$ and projection onto all the negative shells. These are the additional operators used in [the Hilbert space](representation.md#1-vectors-and-actions). The physical vector $`g`$ satisfies

```math
P_p g=g,\qquad \|(P_p-J_p)g\|^2\ll\mu_p. \tag{9}
```

Indeed on the integral ball the retention at $`w`$ uses the full $`p`$-part of $`w`$ in its numerator gcd, so the summand is constant there when other variables are held fixed. Off that ball only labels divisible by $`p`$ can occur. The squared norm there is at most the sum of their single means times $`\|\gamma\|^2`$ since there is at most one winner at each finite coordinate.

We have

```math
P_p X_p(1-P_p)X_p P_p=\tfrac14 J_p+O(p^{-1/2})
\tag{10}
```

in operator norm. Replacing $`b_p`$ by the single basis vector at zero costs $`O(p^{-1/2})`$ in the vector and projection norms. For that replacement the identity is exact, since only the step from zero to one leaves the range of the projection. The calculation holds at every finite size, hence also in the limiting Hilbert space.

## 2. Comparing characteristic functions

First let $`b=F(Z,t)g`$ with $`F`$ bounded and using only finitely many prime phases, while its dependence on $`t`$ is arbitrary. For all primes outside this finite set its multiplier commutes with $`P_p,J_p`$, since the other prime actions preserve the valuation shells. Thus (9) holds also at $`b`$ with a changed constant.

For $`\lambda\in\mathbb R`$ fixed put $`c_p=\lambda/\sqrt{pH}`$. The characteristic function of the score at $`b`$, apart from the scalar $`e^{-i\lambda\sqrt H}`$, is the matrix coefficient of the commuting product of $`e^{ic_p X_p}`$. We may compress each factor by $`P_p`$ since the projections commute with all other factors and fix $`b`$. On the range of $`P_p`$, Taylor expansion with the operator norm bound $`\|X_p\|\le1`$ and (10) gives

```math
P_p e^{ic_p X_p}P_p
  = e^{-c_p^2/8}e^{ic_p P_p X_p P_p}
  +\frac{c_p^2}8(P_p-J_p)
  +O(|c_p|^3+c_p^2 p^{-1/2}).
```

Both the compressed exponential on the left and the first term on the right are contractions. Telescope their products, commuting each local difference through all the other factors before applying it to $`b`$. The norm of the total error on $`b`$ tends to zero. Indeed the scalar remainders sum to $`o(1)`$, and

```math
\sum_{p\in S} c_p^2\|(P_p-J_p)b\|
  \ll_{\lambda,F} \left(\frac1H\sum_{p\in S}\mu_p/p\right)^{1/2}
  =o(1)
```

by (6). Since $`\sum_{p\in S}c_p^2=\lambda^2`$, the characteristic function differs by $`o(1)`$ from

```math
e^{-\lambda^2/8}\,
  \left\langle \exp\!\left(
  \frac{i\lambda}{\sqrt H}
  \left(\sum_{p\in S}p^{-1/2}P_p X_p P_p-H\right)\right)b,b\right\rangle.
\tag{11}
```

For a general $`b`$ as in the lemma, approximate its multiplier in $`L^2`$ of the joint spectral measure of $`g`$ by bounded finite-coordinate multipliers. Both characteristic functions have uniform approximation errors bounded by the norm error times the sum of vector norms. This proves the comparison at every fixed $`\lambda`$.

## 3. Vague limits

Along a subsequence with the stated vague convergence, extract a further vague limit of the spectral measures in the second factor of (11). They have fixed finite total mass, so this is possible without any tightness hypothesis. Test the comparison against smooth compactly supported functions by Fourier inversion and bounded domination. The first vague limit is the convolution of the second with a centered Gaussian of variance $`1/4`$. Indeed the Gaussian convolution of each such test vanishes at infinity, so the second vague convergence applies by uniform approximation. If the second measure is nonzero this convolution gives positive mass to every nonempty open interval. This proves the lemma.
