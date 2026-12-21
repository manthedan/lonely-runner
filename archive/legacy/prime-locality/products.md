# Products and a second regular coordinate

[Results](README.md) · [Poisson input](poisson.md) · [Gaussian input](gaussian.md)

## 1. Conditioning on an independent background

Work with $`G`$ and the actions in [the operator lemma](multiplier.md#1-a-criterion). Let $`B`$ be a random background and $`Y`$ an independent stationary random measure, both invariant under dilation. Let $`X`$ be another random measure with the joint symmetries and assume the [variance bound (5)](marks.md#1-hypotheses) and finite intensity for both $`X,Y`$. All random measures here are nonnegative. Write $`Y^\circ(g)=Y(g)-\mathbb E Y(g)`$.

Then for some square integrable $`v(B)`$ invariant by rational dilation, for bounded compactly supported tests $`f,g`$,

```math
\mathbb E[X(f)\overline{Y^\circ(g)}\mid B]
  =\int f(y)\overline{g(y)}v(\theta_y B)\,dy, \tag{9}
```

where $`\theta_y`$ translates by $`-y`$. If $`X,Y`$ have no common atoms then this is zero. Thus independence of $`Y`$ from $`B`$ ensures the same decorrelation from disjoint counts even with nonlinear observations of $`B`$ present. The independence concerns the inputs $`Y,B`$ only. We allow $`X`$ to depend on both.

Indeed by independence the map on tensors

```math
g\otimes u\longmapsto Y^\circ(g)u(B)
```

extends to a bounded map from $`L^2(G\times B)`$ to square integrable random variables. For finite sums apply (5) to each fixed value of $`B`$ and integrate. Its adjoint applied to $`X(f)-\mathbb E X(f)`$ gives an operator $`T_0`$ with

```math
\langle T_0 f,g\otimes u\rangle
  =\mathbb E[X(f)\overline{Y^\circ(g)u(B)}].
```

Both translations and dilations on the target act simultaneously on $`G,B`$. Set

```math
(Tf)(y,w)=(T_0 f)(y,\theta_{-y}w).
```

This is a unitary change of output coordinates by stationarity, and now translations act only on $`y`$. Dilations still act on both variables. Bounded background tests depending on $`y`$ are allowed in the adjoint formula by approximation on compact sets in $`y`$ and the $`L^2`$ bound, or directly by conditioning on $`B`$.

Consequently the right side of [(1)](multiplier.md#1-a-criterion) bounds the pairing, with $`\rho`$ the displacement measure per unit volume from $`Y`$ to $`X`$ plus the same from $`\mathbb E Y`$ to $`X`$. The second term has no diagonal and the first gives it mass only from common atoms. Both are locally finite by the variance bounds. Apply the lemma and undo the coordinate change. This gives (9), since the term from centering $`X`$ was zero.


## 2. No intertwining into two or more regular coordinates

Translation and dilation act on $`G^k`$ by the same shift or multiplier in every coordinate. For $`k\ge2`$ and any sigma finite measure preserving action on a standard Borel $`W`$ of the same affine group, **every bounded intertwining map**

```math
L^2(G)\longrightarrow L^2(G^k\times W)
  \quad\text{is zero}. \tag{10}
```

No kernel hypothesis is required here.

Indeed take output coordinates

```math
y=y_1,\qquad h=(y_2-y_1,\ldots,y_k-y_1),\qquad w'=\theta_y w.
```

The new measure is still product. As in [the multiplier construction](multiplier.md#2-the-multiplier-and-real-scaling-of-its-averages), the operator now has a multiplier $`M(\xi)`$ with values in $`L^2(G^{k-1}\times W)`$, bounded in norm with

```math
M(q\xi)(h,w')=M(\xi)(qh,D_q w').
```

The norm is constant on each half-space. If it is positive on one half, take $`\xi`$ there. Write $`\nu_\xi`$ for the first $`G`$ coordinate law of $`(h,w')`$ at density $`|M(\xi)|^2/\|M(\xi)\|_2^2`$. This is a measurable probability kernel, absolutely continuous relative to Haar, with

```math
\nu_{q\xi}=(h_1\mapsto h_1/q)_*\nu_\xi.
```

Every coordinate of $`\xi`$ is nonzero almost everywhere. Therefore under $`\nu_\xi`$ the law of the coordinatewise product $`\xi h_1`$ on $`\mathbb R\times\prod_p\mathbb Q_p`$ is independent of $`\xi`$ on this half-space up to null sets. Indeed it is invariant as a probability kernel under the positive rational dilations of $`\xi`$. Apply the invariant function lemma on a countable determining family.

Take $`\xi`$ uniform on a bounded interval on the given half-line times $`K`$, and then draw $`h_1`$ from $`\nu_\xi`$. Thus $`z=\xi h_1`$ is independent of $`\xi`$. For Haar-almost every pair $`(\xi,h_1)`$,

```math
\sum_{p:\ z_p\in p\mathbb Z_p}\frac1p
  <\infty. \tag{11}
```

To see this, exhaust $`h_1`$ by bounded real intervals times $`d^{-1}K`$ for increasing denominators. Away from the divisors of $`d`$ the probability of the condition on a normalized product box is at most $`2/p`$, giving a summable expectation. The same conclusion holds under our law by absolute continuity.

For any fixed $`z`$ as in (11), the complementary primes have divergent reciprocal sum. Infinitely many of these primes divide an independent uniform $`\xi`$ in the sense $`\xi_p\in p\mathbb Z_p`$, by independence across primes. Then $`z/\xi`$ is nonintegral at infinitely many primes and does not belong to $`G`$. This contradicts $`h_1=z/\xi`$. Thus (10) holds.

This proof of (10) uses the regular coordinates in both position and frequency. The obstruction is that multiplying them preserves the product under simultaneous rational action, while independent Haar coordinates have too few common constraints to recover an element of $`G`$ by division.


## 3. Orthogonality to products

In a jointly invariant law let $`Y_1,\ldots,Y_k`$ be independent random measures as in §1 and $`B`$ independent of this tuple. For any $`X`$ as in §1, any $`k\ge2`$ and bounded background test $`u`$,

```math
\mathbb E\left[X(f)\overline{u(B)}
  \prod_{j=1}^k\overline{Y_j^\circ(g_j)}\right]=0.
```

Indeed the map sending a simple tensor of tests to the product $`u(B)\prod Y_j^\circ(g_j)`$ is bounded on the Hilbert tensor product by independence and the individual variance bounds. Its adjoint composed with the centered $`X`$ count map is zero by (10). This assertion also holds for independent centered linear fields defining bounded maps on $`L^2(G)`$, with the same symmetries, by exactly this argument.
