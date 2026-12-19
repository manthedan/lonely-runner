# Projective and Gaussian identities

[Theorem and notation](README.md#1-statement)

## 1. Finite lines

The Chinese remainder theorem identifies $`\mathcal P_q`$ with the product of the spaces at the exact prime powers dividing $`q`$. At $`p^a`$, $`a>0`$, use $`(1,z)`$ with arbitrary $`z`$ and $`(z,1)`$ with $`p\mid z`$. Thus

```math
|\mathcal P_q|=q\prod_{p\mid q}(1+1/p).
```

All the reduction maps to $`\mathcal P_d`$ for $`d\mid q`$ have fibers of equal cardinality. With uniform probabilities let $`E_d`$ denote conditional averaging given reduction to $`\mathcal P_d`$. The product description and the nested projections at a prime give $`E_d E_b=E_{(d,b)}`$.

Any function $`f`$ on $`\mathcal P_q`$ splits into its primitive terms at divisors $`r\mid q`$ by

```math
f=\sum_{r\mid q} f^{[r]},\qquad
f^{[r]}=\sum_{d\mid r}\mu(r/d) E_d f, \tag{2}
```

where $`\mu`$ is the Möbius function. This is inversion at $`E_q`$. Each term is lifted from $`\mathcal P_r`$ and is primitive there, since applying $`E_{r/p}`$ cancels the terms in pairs at the exponents of $`p`$. In (2) all arguments are primitive modulo $`q`$. When using a single term on arbitrary integer vectors we must still impose that restriction, including at primes dividing $`q`$ but not $`r`$.

A product of primitive functions on pairwise coprime moduli is primitive on their product. Also an invertible linear change modulo $`q`$ preserves primitivity, by its bijections on the fibers of all reductions.

## 2. The finite Fourier transform

Write $`\xi^\perp=(-\xi_2,\xi_1)`$ for a pair $`\xi`$, and $`e(t)=\exp(2\pi i t)`$. For every primitive $`f`$ on $`\mathcal P_q`$, extended by zero as specified, we have

```math
\sum_{x\bmod q} f(x)e(-\xi\cdot x/q)
  =q f(\xi^\perp), \tag{3}
```

with the sum over all ordered pairs. At $`q=1`$ this is immediate. For a prime power $`q=p^a`$, $`a\ge1`$, sum first over unit multiples of a representative $`x`$ of each direction. The weight produced by the exponential is

```math
q\,1_{q\mid\xi\cdot x}
  -(q/p)1_{q/p\mid\xi\cdot x}
```

by subtracting the multiples of $`p`$. The second indicator factors through $`\mathcal P_{q/p}`$, so its integral against $`f`$ vanishes. The same holds for the first if $`p`$ divides both entries of $`\xi`$. Otherwise the first indicator selects just the direction of $`\xi^\perp`$, proving (3). To combine prime powers apply this calculation one variable of the product of local spaces at a time, holding the others fixed. Primitivity is exactly the required fiber cancellation in each variable. Chinese remainder changes the local Fourier arguments by units, which do not affect the answer.

## 3. Gaussian summation

Assume $`q>1`$. For every such $`f`$ of modulus at most one,

```math
\sum_{x\notin\ell}G_T(x) f(x)
  =\frac Wq\sum_{x\notin\ell}G_{(W/q)T}(x) f(x)
  +O\big(\tau(q)(1+W/q)\big), \tag{4}
```

where $`\tau`$ is the divisor function and the sums use integer vectors.

Indeed Poisson summation in residue classes, (3), and the Fourier transform $`W G_{T^{-\mathsf T}}`$ of the Gaussian give (4) over the full plane without error. Use the identity $`\|T^{-\mathsf T}\xi\|_2=W\|T\xi^\perp\|_2`$. Let $`v`$ be the chosen shortest vector, necessarily primitive. On $`n v`$ the value is $`f(v)1_{(n,q)=1}`$. For $`D>0`$ inclusion-exclusion and comparison of a decreasing sum with its integral give

```math
\sum_{(n,q)=1}e^{-\pi n^2/D^2}
  =D\varphi(q)/q+O(\tau(q)).
```

Apply this on the original side with $`D=\|T v\|_2^{-1}`$ and on the other side with $`Dq/W`$. The main terms agree, proving (4) on removing the line.

## 4. Two geometric bounds

For $`D>0`$ the number of integer points off $`\ell`$ with $`\|Tx\|_2\le D`$ is $`O(W D^2)`$. Indeed if any such point occurs, the ellipse contains the chosen shortest vector too. Triangulate the convex hull using all integer points in the ellipse. Every triangle has area at least $`1/2`$ before applying $`T`$, and there are at least the number of points minus two triangles. Since the ellipse has area $`\pi W D^2`$ this proves the bound. Summing dyadically gives the Gaussian mass bound $`O(W)`$ off $`\ell`$.

For **any** list of $`m`$ lines through zero different from $`\ell`$, the total mass of their union among integer points off $`\ell`$ is

```math
O(\sqrt{m W}). \tag{5}
```

Discard repeats and lines without a nonzero integer point. Order the remaining lines by the lengths $`D_i`$ of their shortest nonzero integer points in the norm defined by $`T`$. The preceding count gives $`i\ll W D_i^2`$. Summing the Gaussian on the nonzero multiples on each line costs $`O(1/D_i)`$ by comparison with an integral. The sum of $`O(\sqrt{W/i})`$ gives (5).
