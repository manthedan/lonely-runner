# From doubling to distinct sums

[Results](README.md) · [Finite test](test.md) · [Application](hits.md)

For a finite nonempty set $`Z\subset\mathbb Z`$ write $`n=|Z|,\ K=|Z+Z|/n,\ t=\log(2K)`$. Use [Plünnecke–Ruzsa](https://arxiv.org/pdf/1101.3507) in the form $`|iZ-jZ|\le K^{i+j}n`$. Here $`iZ`$ is the sum of $`i`$ copies of $`Z`$, while $`i\cdot Z=\{iz:z\in Z\}`$.

## 1. Covering by translates

**Lemma 4.** There is a symmetric progression $`P\subset8Z-8Z`$ of rank $`O(t^2)`$ with integral steps such that $`Z`$ is covered by

```math
\exp\big(O(t^2\log(2+t))\big)
\tag{5}
```

translates of $`P`$.

The rank uses [Kościuszko, An Application of Fourfold Almost Periodicity to Invariant Equations, Theorem 1.3](https://hexagonmath.org/pdf/2612.02999v1#page=4), a December 2026 preprint.

Take $`s=12`$ and a prime $`M`$ strictly between $`4|sZ-sZ|`$ and $`8|sZ-sZ|`$. Choose $`\theta`$ with $`\|\theta w\|>1/M`$ for all nonzero $`w\in sZ-sZ`$, possible by a union bound with uniform $`\theta`$ modulo one. Keep at least $`n/s`$ labels with $`\{M\theta z\}`$ in a common half-open interval of length $`1/s`$. Send them to $`\lfloor M\theta z\rfloor\bmod M`$, with image $`A`$. This preserves and reflects equalities of two sums of $`s`$ elements. The difference of the rounding errors has absolute value less than one, so equal original sums give equal integer sums. Conversely congruent integer sums force the original difference $`w`$ to satisfy $`\|\theta w\|<1/M`$. Pad shorter equalities with identical elements. In particular the map is injective.

As $`M\le8K^{24}n`$ we have $`\log(2M/|A|)=O(t)`$. By the cited theorem $`4A-4A`$ contains all $`m\in\mathbb Z/M\mathbb Z`$ satisfying

```math
|1-e(\gamma_i m/M)|\le\rho \quad(1\le i\le d),
  \qquad d=O(t^2),\qquad \rho\gg t^{-2}.
```

Include frequency one, increasing $`d`$ by at most one. Take the lattice $`\mathbb Z^d+\mathbb Z\gamma/M`$ with determinant $`1/M`$. Its successive minima $`\lambda_i`$ in maximum norm have product at most $`1/M`$ by Minkowski's second theorem. Choose independent lattice vectors realizing them and put $`b=\min(1/4,\rho/(2\pi))`$. Use integer coefficients of absolute value at most $`\lfloor b/(d\lambda_i)\rfloor`$. The resulting vectors lie in $`[-b,b]^d`$, hence are distinct modulo $`\mathbb Z^d`$. Via $`m\mapsto m\gamma/M\bmod\mathbb Z^d`$ they give a symmetric progression of size at least $`\prod_i b/(d\lambda_i)\ge M(b/d)^d`$ in $`4A-4A`$. Drop axes with zero half-length.

The inverse map induces a well-defined map on $`4A-4A`$ by lifting all eight terms. Equality of representations needs order eight. Addition wherever all three terms are in $`4A-4A`$ needs order twelve. These follow by collecting positive and negative terms. The induced map is injective by the forward equality property. Following partial sums within the coefficient box therefore lifts it to a proper symmetric progression $`P_0\subset4Z-4Z`$ of the same size.

Take a maximal disjoint family of translates $`z+P_0`$ with $`z\in Z`$. There are at most $`|5Z-4Z|/|P_0|`$ of them, which satisfies (5). Enlarging to $`P=P_0-P_0`$ covers all of $`Z`$ with the same shifts. This proves Lemma 4.

## 2. Enlarging the progression

**Lemma 5.** For any symmetric progression $`P\subset8Z-8Z`$ as above and any integer $`m\ge1`$,

```math
|mP|\le n\exp\big(O(t\log(2m))\big).
\tag{6}
```

We give a short dyadic argument in the spirit of [Bukh's sum of dilates theorem](https://arxiv.org/pdf/0711.1610#page=2). Write $`D=8Z-8Z`$, $`S_0=D`$, and $`S_j=D+2\cdot S_{j-1}`$ for $`j\ge1`$. Then

```math
mP\subset S_j\qquad (m\le 2^{j+1}-1).
```

Indeed any sum of at most $`2^{j+1}-1`$ copies of the progression box can be written using the weights $`1,2,\ldots,2^j`$ restricted to powers of two, with a single box at each weight. In each coordinate of half-length $`a`$, split the target coefficient as a sum of $`a`$ integers of magnitude at most $`2^{j+1}-1`$, then use their signed binary expansions. Collect digits independently in each coordinate.

The Ruzsa triangle inequality through $`2\cdot D`$, using symmetry and injectivity of doubling, gives

```math
|D+S_j|
  \le\frac{|2D+2\cdot D|\,|D+S_{j-1}|}{|D|}
  \le K^{64}|D+S_{j-1}|.
```

Here $`2D+2\cdot D\subset4D`$ and $`|D|\ge n`$. Start with $`|2D|\le K^{32}n`$ and take the least admissible $`j`$. This proves (6).
