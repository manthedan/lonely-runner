# How many points do the strips miss?

[Main results and proof index](README.md)

Let $`p`$ be prime and $`L_1,\ldots,L_k`$ pairwise nonproportional nonzero linear forms on $`\mathbb F_p^2`$. Take sets $`A_i\subset\mathbb F_p`$ and put

```math
n_i=|A_i|,\qquad n=\sum_i n_i,\qquad n_*=\max_i n_i,\qquad
\Omega=\mathbb F_p^2\setminus\bigcup_i L_i^{-1}A_i.
```

Use $`x_+=\max(x,0)`$ and take a maximum of an empty family of sizes to be zero.

**Lemma.** The number missed satisfies both

```math
\begin{aligned}
  |\Omega|&\ge (p-n_*)(p-n+n_*)_+,\\
  |\Omega|&\ge \left(\min\left\{p-n_*,\ p+1-\frac{n+k}{2}\right\}_+\right)^2.
\end{aligned} \tag{1}
```

In particular a full cover by proper strips requires $`n\ge2p+2-k`$.

The first bound follows by looking separately at each of the $`p-n_*`$ lines missed in a direction of largest size. Every other line has only one point on it. This bound is exact for two directions.

For the second bound discard any empty sets, which only strengthens it. The case of no remaining sets is immediate. Suppose

```math
\ell=\min\left\{p-n_*,\ p+1-\frac{n+k}{2}\right\}>0,
  \qquad m=\lceil\ell\rceil.
```

## 1. Low degrees

In the graded algebra $`A=\mathbb F_p[X,Y]/(X^p,Y^p)`$ put $`F=\prod_i L_i^{n_i}`$. We claim that multiplication by $`F`$ on homogeneous polynomials of any degree $`e<m`$ is injective.

Indeed, suppose some nonzero homogeneous polynomial $`R`$ of degree $`e`$ has $`RF=0`$ in $`A`$. We have

```math
e+n_*<p,\qquad 2e+n+k<2p+2. \tag{2}
```

Choose coordinates in which $`RF`$ as a polynomial has nonzero value at $`(1,0)`$. This avoids the $`k`$ linear roots and at most $`e`$ roots of $`R`$, with $`k+e<p+1`$ by $`n\ge k`$ and (2). The ideal $`(X^p,Y^p)`$ is invariant under invertible linear changes since the characteristic is $`p`$.

No monomial of $`RF`$ has both exponents below $`p`$, so $`n+e\ge p`$. Also $`n+e<2p`$ by (2), using its first bound if $`k=1`$. Put $`D=n+e-p`$ and write $`L_i(X,Y)=a_i X+b_i Y`$. Setting $`Y=1`$ gives

```math
f(T)=R(T,1)\prod_i(a_i T+b_i)^{n_i}
  =T^p g(T)+h(T),\qquad \deg g=D,\quad\deg h\le D.
```

This polynomial has no root of multiplicity $`p`$ or higher, since the displayed linear roots are distinct and (2) holds.

Now

```math
g f'-g'f=g h'-g'h
```

is nonzero. Otherwise $`h/g`$ is constant, since after cancellation each coprime part divides its derivative and has degree below $`p`$. This would give $`f`$ a root of multiplicity at least $`p`$. Thus $`D\ge1`$. The left side is divisible by $`\prod_i(a_i T+b_i)^{n_i-1}`$ and the right side has degree at most $`2D-2`$ by cancellation at degree $`2D-1`$. This forces $`n-k\le 2(n+e-p)-2`$, contradicting (2).

## 2. Complementary degrees

Write $`r_e`$ for the rank of multiplication by $`F`$ from degree $`e`$ to degree $`e+n`$ in $`A`$, and put $`t=2p-2-n`$. We have

```math
2m\le 2p-n=t+2.
```

For $`k\le2`$ this follows from $`n_*\ge n/2`$ and $`m\le p-n_*`$. For $`k\ge3`$ use $`\ell\le p-(n+1)/2`$ and round up. In particular $`t\ge0`$. The pairing given by taking the coefficient of $`X^{p-1}Y^{p-1}`$ in a product of complementary degrees is perfect, by matching complementary monomials. It identifies the transpose of multiplication by $`F`$ in degree $`e`$ with multiplication by $`F`$ in degree $`t-e`$. Thus

```math
r_{t-e}=r_e,\qquad r_e=e+1\quad(0\le e<m),
```

the last assertion by §1 since $`m\le p`$. In fact $`r_e\ge m`$ throughout $`[m-1,t-m+1]`$. Indeed the homogeneous polynomials annihilating $`F`$ in $`A`$ form the graded ideal $`(X^p,Y^p):F`$ in the polynomial ring. As soon as one degree of this ideal is nonzero, its dimension increases by at least one in the next degree. Multiply the current space by $`X`$ and also multiply a nonzero element of least $`X`$-adic order by $`Y`$, obtaining an extra independent vector. Therefore once $`r_e<e+1`$ these ranks cannot increase. Since $`r_{t-m+1}=m`$, the assertion follows. Summing gives

```math
\sum_{e=0}^t r_e\ge m(2p-n-m)\ge m^2.
```

## 3. The rank on functions

The algebra of all functions on $`\mathbb F_p^2`$ is $`\mathbb F_p[X,Y]/(X^p-X,Y^p-Y)`$ by interpolation. On this space multiplication by

```math
Q=\prod_i\prod_{c\in A_i}(L_i-c)
```

has rank $`|\Omega|`$, since $`Q`$ is nonzero precisely on $`\Omega`$. The rank is at least $`\sum_{e=0}^t r_e`$. In fact in each degree $`e`$ take $`r_e`$ inputs whose products by $`F`$ are independent in $`A`$. Use their homogeneous representatives as inputs for multiplication by $`Q`$. Reduction by $`X^p=X`$, $`Y^p=Y`$ strictly lowers total degree on any changed monomial, so the parts in degree $`e+n`$ of the outputs are exactly those independent images. Taking all degrees together still gives independence by considering the highest degree of a proposed relation. This proves (1).

The loss $`k/p`$ in the normalized estimate disappears when $`p`$ tends to infinity for any fixed finite family. The resulting bound in terms of normalized sizes is independent of the number of directions.
