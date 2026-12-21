# Building simultaneous hits

[Theorem 1](README.md#1-the-characterization) · [Necessity](common.md)

Assume (2), (3) and the properness and label conditions in Theorem 1. Use $`M=\max_i M_i`$, $`A=\max_i A_i`$, $`L=M/A\asymp_*L_i`$. Put $`P=P(a,b;I,J)`$ with dilation factor $`R\asymp_* A`$. Work with integer pairs

```math
C_i=\{(x,y): |x|\le I,\ 0<|y|\le J,\ a x+b y\in V_i\},
  \qquad n_i=|C_i|\gtrsim N.
```

These pairs give distinct labels within each role.

## 1. Choosing a scale and prime denominators

Choose a positive integer $`Q\asymp_* L`$ so that with $`B=M/Q\asymp_* A`$ we have

```math
\frac{B}{R}\to0,\qquad \frac{(\log N)^2}Q\to0,\qquad
\max_i\frac{I J\log N}{Q n_i}\to0. \tag{15}
```

This is possible by multiplying $`L`$ by a sufficiently large subpower since $`A/R`$ and $`I J/n_i`$ are subpower. Also $`Q/I`$ saves a fixed power as $`I\gtrsim\sqrt N`$ and $`Q\lesssim H`$.

We use the $`\gg Q/\log Q`$ primes $`q`$ in $`(Q,2Q]`$. For completeness, the bound
$`\vartheta(m)=\sum_{p\le m}\log p\le(2m+O(\log m))\log2`$
over primes follows by iterating
$`\vartheta(m)-\vartheta(\lceil m/2\rceil)\le m\log2`$
from the central binomial coefficient. In $`\binom{2Q}{Q}`$ each prime power contribution $`p^{\nu_p}`$ is at most $`2Q`$ since the exponent is a sum of terms at most one over powers $`p^j\le2Q`$. Primes between $`2Q/3`$ and $`Q`$ exclusive of the lower endpoint make no contribution for large $`Q`$.
Thus

```math
2Q\log 2-O(\log Q)\le\log\binom{2Q}Q
  \le O(\sqrt Q\log Q)+\vartheta(2Q/3)+\vartheta(2Q)-\vartheta(Q),
```

treating primes up to $`\sqrt{2Q}`$ by the prime power bound. This yields the claim.

## 2. A large sieve on the longer coordinate

For $`q`$ in this prime range and $`z\bmod q`$, put

```math
X_i(q,z)=\#\{(x,y)\in C_i:q\nmid y,\ x\equiv z y\bmod q\},
  \qquad n_i(q)=\#\{(x,y)\in C_i:q\nmid y\}.
```

We show that for all but $`o(Q^2/\log Q)`$ pairs $`(q,z)`$ one has simultaneously

```math
X_i(q,z)\ge n_i/(4q). \tag{16}
```

There are $`O(\log N)`$ primes with $`n_i(q)< n_i/2`$, by summing the prime divisor count of each nonzero $`y`$. For the rest we use

```math
\sum_q\sum_{z\bmod q}|X_i(q,z)-n_i(q)/q|^2
  \ll \frac{J}{Q}(I+Q^2)n_i. \tag{17}
```

For each $`y`$ let $`f_y(\theta)=\sum_{x:(x,y)\in C_i}e(x\theta)`$ with $`e(u)=\exp(2\pi i u)`$. Use Cauchy–Schwarz over $`y`$, then finite Parseval over $`z`$. Since multiplication by $`y`$ permutes $`z`$ for $`q\nmid y`$, this bounds the left side by

```math
\frac{2J}Q\sum_{0<|y|\le J}
\sum_q\sum_{c=1}^{q-1}|f_y(c/q)|^2.
```

The fractions in this sum for each $`y`$ are spaced by at least $`1/(4Q^2)`$ on the circle.
On disjoint arcs of length $`\ell=1/(4Q^2+I)`$ centered at them, averaging the fundamental theorem of calculus and using Cauchy–Schwarz bounds their sum of squares by

```math
O\left(\ell^{-1}\int_{\mathbb T}|f_y|^2+
  \ell\int_{\mathbb T}|f'_y|^2\right)
  \ll (Q^2+I)\#\{x:(x,y)\in C_i\}.
```

This proves (17). It gives at most $`O(J Q(I+Q^2)/n_i)`$ bad pairs outside the counted exceptional primes. This is $`o(Q^2/\log Q)`$ by (15) and the power saving in $`Q/I`$. The exceptional primes contribute $`O(Q\log N)`$ further pairs. This proves (16).

## 3. Returns with nonzero determinant

Take the set $`\Omega`$ of real $`\theta\in[0,1)`$ with

```math
|a\theta-r|\le c/(B I),\qquad |b\theta-s|\le c/(B J)
```

for integers $`r,s`$ and $`c=1/10`$. Its measure is $`\gg 1/(B^2 I J)`$. In fact partition the two-dimensional torus into equal rectangles of the indicated side lengths up to a bounded factor, rounding down the lengths. For two independent uniform $`\theta`$ the images $`(a\theta,b\theta)`$ lie in the same rectangle with probability at least the reciprocal of the number of rectangles. The difference is uniform on the parameter circle and then lies in $`\Omega`$.

Write $`g=\gcd(|a|,|b|)`$ and $`D=\max(|a|I,|b|J)/g`$. Properness on the dilation by $`R`$ implies $`D>RIJ`$, since otherwise the nonzero kernel vector $`(b/g,-a/g)`$ belongs to the dilated box. The subset with

```math
\Delta=b r-a s=0
```

has measure $`O(1/(B D))`$. Indeed then $`(r,s)`$ is an integer multiple of $`(a/g,b/g)`$, forcing $`\|g\theta\|\le c/(B D)`$. Hence this subset is negligible by (15).

Fix a remaining $`\theta`$. Only $`O(\log N)`$ primes divide $`\Delta\ne0`$ since the steps and hence $`|\Delta|`$ are polynomially bounded. For each remaining $`q`$ and $`0\le j<q`$ take

```math
t=(\theta+j)/q,\qquad
r_j=r+a j,\qquad s_j=s+b j.
```

For all but at most one $`j`$ the quotient $`z_j=-s_j/r_j\bmod q`$ is defined, and it is injective on that domain by $`\Delta\not\equiv0\bmod q`$. By (15) and (16), for each such $`\theta`$ there are $`\gg Q^2/\log Q`$ choices of $`(q,j)`$ for which (16) holds at $`z_j`$ and $`q\nmid\Delta`$.

For every pair $`(x,y)`$ counted at this slope,

```math
n=(r_j x+s_j y)/q\in\mathbb Z,\qquad
|(a x+b y)t-n|\le2c/(B q)\le1/M.
```

The center $`n/(a x+b y)`$ determines the ratio $`x/y`$ by $`\Delta\ne0`$, so at most $`2J`$ such hits share any center within a role. As $`n_i/(4q)\gtrsim N/L`$ and $`J\lesssim\sqrt N`$, these hits give the required counts even after deleting a center.

## 4. Distinct branches

For fixed $`q`$ the map $`(\theta,j)\mapsto t`$ is injective on the indicated ranges. Also the contributing times are disjoint across distinct $`q`$. Indeed, in the first role, the hits just obtained yield two independent images $`(a x+b y,n)`$ since at least two centers occur. Hence [Lemma 2](concentration.md#3-a-plane-of-hits) makes the plane containing all those points unique, including all other integer points in the box with the same hit tolerance $`1/M_1`$. The equation $`q n=r_j x+s_j y`$ for the contributing hits is primitive by $`q\nmid\Delta`$. Thus the uniquely normalized plane determines $`q`$.

Finally $`dt=d\theta/q`$ on each branch. Therefore the total measure obtained is

```math
\gg \frac{1}{B^2 I J}\frac{Q}{\log Q}
\gtrsim\frac L{N A^2}\asymp_*\sigma.
```

This proves (1), completing the converse.
