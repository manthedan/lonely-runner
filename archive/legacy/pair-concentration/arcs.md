# Deleting a small set of rational centers

[Main results and proof index](README.md)

Let $`W`$ be a nonempty set of at most $`N`$ distinct integers. Use the edge and mark notation of [Lemma 2](progressions.md). Set

```math
E=|\{(x,y,z,w)\in W^4:x-y=z-w\}|,\qquad
\zeta=E/N^3,\qquad T=\log(e/\zeta).
```

Then $`0<\zeta\le1`$ and $`T\ge1`$. Here and below $`e`$ in a logarithm is Euler's number.

For each edge $`e`$ prescribe $`0\le s_e\le R`$ and $`0\le c_e\le1`$. Assume $`N>4R`$. With $`t`$ uniform on the circle let

```math
X(t)=\frac1N\sum_{e\in\mathcal E}c_e\mathbf1_{\|d_e t\|\le s_e/N},
  \qquad \mu=\mathbb E X=\frac2{N^2}\sum_{e\in\mathcal E} c_e s_e.
```

Each indicator is the sum of the arc indicators of radius $`s_e/(N d_e)`$ at its marks $`n/d_e`$. Deleting a mark removes just its own arc.

**Lemma 3.** One can delete marks depending only on $`W,N`$, producing $`0\le X_*\le X`$ with

```math
\mathbb E(X-X_*)\ll R\zeta^2,\qquad
\mathbb E (X_*-\mu)^2
  \ll (R+R^2)\zeta\exp(C\sqrt{T\log(2T)}) \tag{10}
```

for some absolute $`C`$.

## 1. Off-center pairs

For fixed edges with differences $`d,h`$, the arcs have respective radii $`a,b`$. Let $`K(u)`$ denote the overlap length of the two intervals $`[-a,a]`$ and $`[u-b,u+b]`$ on the real line. It is even and nonincreasing on $`[0,\infty)`$ and integrates to $`4ab`$.
The differences of the two sets of centers, with multiplicities, are the grid of mesh $`1/D`$ repeated $`g`$ times, where $`g=\gcd(d,h)`$ and $`D=dh/g`$. This follows by taking the image and kernel of subtraction on the two cyclic groups.

Since $`a+b<1/2`$, the sum of the overlap lengths over all pairs with distinct centers is

```math
2g\sum_{j\ge1}K(j/D)
  \le 2gD\int_0^\infty K(u)\,du=4dh\,ab.
```

The last term equals the product of the two total arc lengths. Deleting arbitrary marks can only decrease the left side. Thus in the second moment of $`X_*`$, all distinct-center contributions together are at most $`\mu^2`$.

Before deletion the same-center contribution for these two edges, including weights and the $`N^{-2}`$ normalization, is at most

```math
\frac{2g}{N^2}\min(a,b)\le\frac{2R}{N^3 H(d,h)}. \tag{11}
```

These bounds include an edge paired with itself.

## 2. Common centers

Let $`L_0=C_0 T^2`$ with the absolute constant of Lemma 2, increased to at least one. Write $`L_j=2^j L_0`$ and $`G_j=e^{L_j}`$ for $`j\ge0`$. For every $`j\ge1`$ apply Lemma 2 with $`G=G_j`$ and delete all the marked arcs it specifies. Only finitely many shells $`G_{j-1}<H\le G_j`$ contain pairs. The total deleted measure in the notation of that lemma is

```math
\sum_{j\ge1} O(\eta_j)\ll\zeta^2,
  \qquad \eta_j=e^{-100T}L_j^{-100}.
```

Each deleted mark contributes at most $`2R`$ times its measure to $`\mathbb E X`$. This proves the first estimate in (10).

In shell $`j\ge1`$, a surviving common-center pair must have at least one edge in the exceptional family $`\mathcal R_j`$ of that shell. Otherwise apply (4) with the larger difference first. For $`f_j`$ the multiplicity of $`\mathcal R_j`$ we have $`\rho(f_j)\le 2\eta_j`$. Since $`\rho(r)\le\zeta`$, by (11) and [Lemma 1](local.md) with $`m=2`$ the shell costs at most

```math
4R\,\mathcal D_{G_j}(f_j,r)
  \ll R\eta_j^{1/4}(1+4 L_j)^5.
```

These bounds sum to $`O(R\zeta^2)`$.

For $`H\le G_0`$ choose $`m=\max(2,\lceil\sqrt{T/\log(2T)}\rceil)`$. The remaining common-center contribution is at most

```math
2R\,\mathcal D_{G_0}(r,r)
  \ll R\zeta^{1-1/m}(1+2mL_0)^{2m+1}
  \ll R\zeta\exp(C\sqrt{T\log(2T)}).
```

Combining with the distinct-center bound gives the result, because

```math
\mathbb E(X_*-\mu)^2=\mathbb E X_*^2-\mu^2+2\mu\,\mathbb E(X-X_*),
  \qquad \mu\le R.
```

## 3. Pair-dependent signed intervals

There is also a version for intervals away from zero. For each ordered pair of distinct elements of $`W`$ prescribe $`I_{xy}\subseteq[-R,R]`$ an interval and $`|w_{xy}|\le1`$ a complex weight. Put

```math
S(t)=\frac1N\sum_{x\ne y}w_{xy}\sum_{n\in\mathbb Z}
\mathbf1_{I_{xy}}\big(N(t(x-y)-n)\big),
  \qquad M=\frac1{N^2}\sum_{x\ne y}w_{xy}|I_{xy}|.
```

For $`x<y`$ use the reflected interval at the positive difference $`y-x`$. With the **same** deleted marks at each positive difference edge, we have

```math
\mathbb E|S-S_*|\ll R\zeta^2,\qquad
\mathbb E |S_*-M|^2\ll(R+R^2)\zeta\exp(C\sqrt{T\log(2T)}). \tag{12}
```

First use only $`x>y`$, nonnegative real weights, and intervals $`[0,s_e]`$. The overlap function now compares $`[0,a]`$ and $`[u,u+b]`$. Both $`K(v)`$ and $`K(-v)`$ are nonincreasing for $`v\ge0`$, so

```math
g\sum_{j\ge1}(K(j/D)+K(-j/D))\le gD\int_{\mathbb R} K(u)\,du=dh\,ab.
```

This again equals the product of the two total arc lengths. Formula (11) remains an upper bound. The argument with the corresponding mean is unchanged and also applies by reflection to intervals $`[-s_e,0]`$.

Up to null endpoints, an arbitrary interval in $`[-R,R]`$ is a signed sum of at most two initial intervals on each of the two half-lines. Use this decomposition simultaneously across edges, splitting also into positive and negative parts of the real and imaginary weights and treating the two orders separately. This produces a bounded number of the estimates just proved. Triangle inequalities give (12).
