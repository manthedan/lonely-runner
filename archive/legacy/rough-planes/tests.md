# Incidence tests and their restrictions

[Results](README.md) · [Planar proof](planar.md) · [Thinning](thinning.md)

## 1. The finite operators

Use (1) of [Theorem 1](README.md#1-results). The symbol $`\lesssim`$ allows factors $`R^{o(1)}`$ with other parameters fixed. Take $`\eta=\kappa/8`$ in (2), and take $`C`$ sufficiently large for (2) on every dyadic scale up to $`2R`$, for moduli all of whose primes exceed $`(\log(3R))^C`$. Include $`C>2`$.

Write $`Z_r(v)`$ for the normalized sum inside $`\Psi`$. Set

```math
\gamma_r(v)=\frac{\overline{Z_r(v)}}{\max(1,|Z_r(v)|)},\quad
f_r(x)=\frac1{r^2}\sum_{v\in\mathcal P_{r,3}}
\gamma_r(v)c_r(v\cdot x).
```

Then $`|\gamma_r|\le1`$, $`\sum_r\|\gamma_r\|_2^2\le4 R^2 S`$ and

```math
S=\frac1W\sum_x b(x)\sum_r f_r(x). \tag{8}
```

In the rest of the proof we bound the absolute sum of $`|\sum_r f_r(x)|`$ on primitive points, allowing arbitrary such $`\gamma_r`$ even on a subset of moduli. Bounds persist under any integral change of variables invertible modulo all the moduli in use, by a permutation of the columns $`v`$.

The map $`\gamma_r\mapsto f_r`$ on projective spaces is a tensor product. At a prime $`p`$ its matrix has entries

```math
K_p(x,v)=\frac{p1_{\{v\cdot x=0\}}-1}{p^2}.
```

The row has absolute sum at most three. The matrix has eigenvalue $`-1/p^2`$ on constants and norm $`1/\sqrt p`$ on the orthogonal complement. In fact two distinct lines meet in one point and each has $`p+1`$ points, so the square of the unnormalized incidence matrix is $`pI`$ plus the all-ones matrix. Therefore

```math
\|f_r\|_\infty\lesssim 1,\qquad
\sum_r\|f_r\|_2^2\ll R S. \tag{9}
```

Here $`3^{\omega(r)}=R^{o(1)}`$ by the elementary divisor bound.

## 2. Restriction to a plane

Let $`n`$ be primitive in three integer coordinates. Choose an integer basis of the lattice $`n^\perp\cap\mathbb Z^3`$. It extends to a unimodular basis, so primitivity on the plane agrees with primitivity of its coordinate pair. The basis identifies its modular line with $`\mathcal P_{r,2}`$ at every modulus in use.

Write $`F_{r,n}`$ for the restriction of $`f_r`$ to this line. For $`r=a b`$, let $`F_{r,n}^{[a]}`$ be its average at the primes of $`b`$ followed by centering at each prime of $`a`$. Thus it is a primitive function at $`a`$ in the sense of Theorem 2, and summing over $`a\mid r`$ recovers $`F_{r,n}`$. We use its norm on $`\mathcal P_{a,2}`$, so

```math
\|F_{r,n}^{[a]}\|_2^2\le b^{-1}\|F_{r,n}\|_2^2. \tag{10}
```

At $`p\mid b`$ the average of $`K_p(x,v)`$ over the line through directions $`x`$ perpendicular to $`n`$ is

```math
J_p(n,v)=
\begin{cases}
  (p-1)/p^2& v=n\text{ projectively},\\
  -1/((p+1)p^2)&\text{otherwise}.
\end{cases} \tag{11}
```

This follows by counting the intersection. Its absolute row sum and its operator norm on counting spaces are $`O(1/p)`$, by symmetry. Therefore

```math
\|F_{r,n}^{[a]}\|_\infty\lesssim 1/b. \tag{12}
```

Indeed the centered factors at the other primes have absolute row sums at most six.

For any family of normals with multiplicity at most $`M_b`$ in each projective direction modulo $`b`$, we will also use

```math
\sum_n\|F_{r,n}^{[a]}\|_2^2
  \lesssim \frac{M_b a^3}{b^2}\|\gamma_r\|_2^2. \tag{13}
```

First apply the tensor of (11) on $`b`$, of norm $`\lesssim1/b`$, and repeat rows to index by the indicated normals. For each such normal, the remaining matrix on $`a`$ has $`\lesssim a`$ rows and $`\lesssim a^2`$ columns with entries $`\lesssim1`$. Its squared norm is at most its sum of squared entries, proving (13).

## 3. A single plane

Consider a set of points in that plane contained in a centered ellipse of area $`O(V)`$ in plane coordinates, $`V\ge1`$. Its primitive points number $`O(V)`$, by the area bound in rank two and at most two points in rank one.

Group $`a`$ dyadically with $`A\le a<2A`$, so $`b\asymp B=R/A`$. Set $`G_{a,n}=\sum_b F_{ab,n}^{[a]}`$ over eligible products. By (12) we have $`\|G_{a,n}\|_\infty\lesssim1`$. By (10), Cauchy–Schwarz in $`b`$ and (9), we also have

```math
\sum_{a\asymp A}\|G_{a,n}\|_2^2
  \lesssim \min(A^2, R S).
```

Here and below the subpower number of factorizations of a given $`r`$ is harmless. Apply (2) to the $`G_{a,n}`$, then Cauchy on the points. The sum of absolute values for this band is at most

```math
\lesssim R^{\eta/2}
\sqrt{V (A+V/A) \min(A^2,R S)}.
```

Since $`\min(A^2,R)/A\le\sqrt R`$, summing bands gives

```math
\sum_{x\ {\mathrm{in\ plane}}}^*
  \left|\sum_r f_r(x)\right|
  \lesssim R^{\eta/2}
\big(R\sqrt V+V R^{1/4}\big)\sqrt{1+S}. \tag{14}
```

The star indicates primitivity. In particular in a box of volume parameter $`W`$ with all side parameters at least one, (14) on a coordinate plane uses $`V\le W/A_3`$.
