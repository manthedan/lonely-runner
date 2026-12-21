# The planar bound

[Theorems](README.md) · [Short normals](normals.md) · [Plane incidences](incidence.md)

## 1. One prime

In this proof restrict primes to $`P\le p\le(1+\delta)P`$, with $`0<\delta\le1/100`$ a small absolute constant to be fixed. Allow the tests to vanish at any subset of these primes. Normalize $`\sum_p\|f_p\|_2^2=1`$.

In any direction modulo $`p`$ the number of primitive points of $`|Tx|\le1`$ is $`O(1+V/p)`$. Indeed the preimage of the line including zero is a lattice of index $`p`$. If the points have rank at most one there are at most two primitive points. Otherwise both successive minima in the ellipse are at most one and the count follows by area.

We recall the lattice facts used here and in three dimensions. After scaling a box or ellipse to unit size, a lattice in its own span has a basis of lengths comparable to its successive minima, with angles bounded away from degeneracy in fixed dimension. This follows by taking a shortest vector, projecting orthogonally, then lifting a reduced basis with nearest choices along the first vector. The projected shortest length is at least $`\sqrt3/2`$ times the original one, by minimality.

Iteration bounds the product of basis lengths by a constant times the determinant in the span. Cramer's rule in the span bounds each coordinate of a vector of length at most one by a constant divided by the corresponding basis length. In particular if the points in a bounded ball span, their number is bounded by a constant times the reciprocal determinant. The same facts apply with fixed enlargements of a box.

Use the [radial kernel and its identities](../theta-sieve/README.md#2-the-radial-weight)

```math
\psi(r)=(-r\partial_r-1)e^{-\pi r^2},\qquad
L(r)=\sum_{n\ge1}\psi(nr)\quad(r>0).
```

Thus $`L`$ is positive and bounded, bounded below on $`(0,1]`$, and has rapid decay at infinity. Its derivatives in $`\log r`$ satisfy

```math
|(r\partial_r)^j L(u r)|\ll_j L(r/4),\qquad 1/2\le u\le2.
```

Write $`\sum_x^*`$ for the sum on primitive points. The count in one class and dyadic summation give

```math
\sum_x^* L(|Tx|)\sum_p|f_p(x)|^2\ll1+V/P. \tag{3}
```

For the left side of (1) with the same weight $`L`$ in place of the box restriction, write $`S(T,f)`$. A direct application of Cauchy–Schwarz gives $`S(T,f)\ll P+V`$. At fixed $`P,\delta`$ set

```math
\mathcal M=\sup_{T,f}\frac{S(T,f)}{P+V/P}.
```

Thus $`\mathcal M`$ is finite. We prove a bound independent of $`P`$.

## 2. Duality

For distinct primes $`p,q`$, put

```math
L_{p,q}(r)=L(r)-L(pr)-L(qr)+L(pqr).
```

By the [differentiated Gaussian identity and summation on primitive rays](../theta-sieve/README.md#2-the-radial-weight), equations (3)–(4) there,

```math
\sum_x^* L_{p,q}(|Tx|) f_p(x)\overline{f_q(x)}
  =-\frac V{pq}\sum_x^* L_{p,q}(V|Tx|/(pq)) f_p(x)\overline{f_q(x)}. \tag{4}
```

Each prime test qualifies by its zero sum. For example the finite Fourier transform of a test at a nonzero frequency, using unnormalized sums, is $`p`$ times its value on the perpendicular direction. This follows by summing over nonzero scalars in each direction. In two dimensions rotation through a right angle converts the inverse transpose in Poisson summation back to the original shape up to scale. Differentiation gives the minus sign, and excluding the radial multipliers divisible by $`p`$ or $`q`$ gives $`L_{p,q}`$.

Sum (4) over the distinct ordered prime pairs. On the left replace $`L_{p,q}`$ by $`L`$. The total error is

```math
\ll P\sum_x^* L(P|Tx|/4)\sum_p |f_p(x)|^2
  \ll P+V/P^2.
```

Indeed for $`s\ge r/2`$ we have $`L(s)\ll L(r/4)`$ by the bounds on bounded intervals and the defining Gaussian series at large radius. Use Cauchy in the prime variables and (3) at scale $`P/4`$. Including the diagonal now costs $`O(1+V/P)`$.

On the right write

```math
T'=\frac V{P^2}T,\quad V'=P^4/V,\quad
u=p/P,\quad v=q/P,\quad \lambda=(uv)^{-1}.
```

Pull out $`-V/P^2`$. Replace $`\lambda L_{p,q}(\lambda r)`$, $`r=|T'x|`$, by $`\lambda L(\lambda r)`$ and include the diagonal at cost $`O(P+V'/P)`$ before restoring the prefactor, by exactly the same estimates. We have

```math
\frac V{P^2}(P+V'/P)=P+V/P.
```

Replacing $`\lambda L(\lambda r)`$ by $`L(r)`$ would give the nonpositive contribution $`-(V/P^2) S(T',f)`$.

## 3. A short range of primes

To justify this last replacement, write $`K(u,v,r)=\lambda L(\lambda r)`$. On the indicated square the derivatives $`\partial_u,\partial_v,\partial_u\partial_v`$ of $`K`$ are all $`O(L(r/4))`$. Write $`K(u,v,r)-K(1,1,r)`$ as the two integrals along the edges from $`(1,1)`$ and the double integral of the mixed derivative over $`[1,u]\times[1,v]`$.

At each fixed integration parameter, summation in $`p,q`$ gives the product of two partial prime sums of the tests, one conjugated, times the derivative. Applying Cauchy in $`x`$ with the weight $`L(|T'x|/4)`$ costs at most a constant times $`\mathcal M(P+16V'/P)`$ since both partial families have total squared norm at most one. The integrations have total size $`2\delta+\delta^2`$. Restoring the prefactor and taking the supremum yields

```math
\mathcal M\le C_0+C_1\delta\mathcal M
```

with absolute constants. Fix $`\delta`$ sufficiently small to absorb the last term. Use the lower bound for $`L`$ on $`(0,1]`$ and cover the original dyadic range by boundedly many short intervals of comparable scales. This proves (1).
