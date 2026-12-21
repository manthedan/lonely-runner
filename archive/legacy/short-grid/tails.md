# Uniform control of all rational layers

[Main results and proof index](README.md)

Use [the tilted basis](README.md#2-a-tilted-basis). Here $`k,\epsilon,\delta`$ are fixed and $`P\ge2`$. Let $`F\ge0`$ be integrable on $`(0,\infty)\times\widehat{\mathbb Z}`$ and supported on $`(J,a)=1`$. We prove

```math
\mathbb E\sum_{\substack{(U,W)\in Z,\ U>0\\|W|\le a,\ a\mid R}}
F(U,J)\ \ll_{k,\epsilon,\delta}\ \int F, \tag{1}
```

uniformly in the denominator $`a`$ and the prime cutoff $`P`$. The difficulty is that a distant peak of $`F`$ could select very atypical divisors of the horizontal label. We average the slope $`z`$ and bound the number of integers composed of these divisors' primes.

## 1. Two elementary estimates

For any prime set $`\mathcal P`$ the number of positive integers up to $`X\ge2`$ with all prime factors in $`\mathcal P`$ satisfies

```math
\#\{n\le X:\ p\mid n\Rightarrow p\in\mathcal P\}
  \ll \frac{X}{\log X}
\prod_{\substack{p\in\mathcal P\\p\le X}}
(1-1/p)^{-1}. \tag{2}
```

Throughout, $`p`$ in a product or divisibility test denotes a prime. Discard at most $`\sqrt X`$ small integers. For each remaining $`n`$, use $`\log X\le2\log n`$ and expand $`\log n=\sum_{p^i\mid n,\ i\ge1}\log p`$. Grouping by $`b=n/p^i`$, with the same prime restriction on $`b`$, the contribution at fixed $`b`$ is $`O(X/b)`$ by the elementary Chebyshev upper bound. Sum the reciprocals of $`b`$ by the Euler product.

In particular the count of integers up to $`X`$, all of whose prime factors exceed $`P`$, is $`O(X/\log P)`$ if $`X\ge P`$. This uses the elementary Mertens bounds $`\prod_{p\le X}(1-1/p)^{-1}\asymp\log X`$. For completeness the lower bound follows by retaining $`n\le X`$ in the product expansion. For the upper bound replace $`1/p`$ by $`p^{-1-1/\log X}`$, at logarithmic cost $`O(1)`$ by $`\sum_{p\le X}(\log p)/p\ll\log X`$ from Chebyshev. The new product is bounded by $`\zeta(1+1/\log X)\le1+\log X`$.

## 2. The zero determinant

In the case $`d=0`$ in (3) of the main proof we have a positive multiple $`m`$ of the first basis column, so

```math
m\le a/z<a,\qquad U=mx,\qquad J=m\xi,\qquad R=m\lambda.
```

Since $`(J,a)=1`$, $`m`$ must be prime to $`a`$ and $`a\mid\lambda`$. Thus $`a>1`$ and all its prime factors exceed $`P`$, so $`a>P`$.

The measure of $`\xi`$ weighted by $`1_{a\mid\lambda}`$ has density bounded by

```math
\frac1a \prod_{p>P}(1-1/p^2)^{-1}
\prod_{p\le P}(1-1/p)^{-1}
  \ll\frac{\log P}a
```

relative to Haar, and is supported on units at primes through $`P`$. Indeed above $`P`$ the first column of the matrix is uniform primitive. Passing to $`(U,J)`$ does not change this density bound apart from the factor $`1/\epsilon`$ for $`x`$, since the real Jacobian and the compact image index of multiplication by $`m`$ agree.
For fixed $`J`$, $`m`$ must have the prescribed valuations $`\nu_p(J)`$ at every $`p\le P`$. Hence the remaining part of $`m`$ determines it and has all prime factors above $`P`$. There are $`O(a/\log P)`$ possibilities by Section 1, so the sum of densities is bounded as required.

## 3. Local factors at nonzero determinants

Fix $`d\ne0`$. After averaging $`Y`$ as in [Section 2 of the main proof](README.md#2-a-tilted-basis), use independent Haar $`\ell`$ and the tilted residue matrix. We claim that on $`(J,a)=1`$ the measure of $`J`$ weighted by $`1_{a\mid R}`$ has density at most

```math
\frac{C_0}{a}\frac{b}{\varphi(b)}
1_{(d,b)=1}\ r(J)
\sum_{\substack{h\mid d\\ h\in\mathcal H(J)}}1, \tag{3}
```

where $`C_0`$ is absolute and

```math
\begin{split}
b&=\prod_{p\le P}p^{\nu_p(a)},\\
\mathcal H(J)&=\{h\in\mathbb N:\ p\mid h\Rightarrow
p>P,\ p\mid J\},\\
r(J)&=\prod_{\substack{p>P\\p\mid J}}(1-1/p).
\end{split}
```

This product is positive for almost every $`J`$ by $`\sum_p p^{-2}<\infty`$. Exponents of primes in $`\mathcal H(J)`$ are unrestricted. At primes up to $`P`$, the argument of the main proof gives exactly $`1_{(d,b)=1}/\varphi(b)`$.

At a prime $`p>P`$ write $`e=\nu_p(d)`$ and $`j=\nu_p(J)`$. Conditional on $`i=\min(e,\nu_p(\ell))`$, $`(J,R)`$ is a uniform primitive pair multiplied by $`p^i`$, by the transitive determinant-one action on primitive vectors at each finite level. If $`p\mid a`$ then $`j=0`$ is required, so only $`i=0`$ contributes. The density is at most $`p^{-\nu_p(a)}(1-p^{-2})^{-1}`$.

If $`p\nmid a`$, put $`m=\min(e,j)`$. The density at $`J`$ equals

```math
m\frac{p-1}{p+1}
+\begin{cases}
  p/(p+1)& e\ne j,\\
  p^2/(p^2-1)& e=j.
\end{cases} \tag{4}
```

Indeed each $`i<m`$ has probability $`(1-1/p)p^{-i}`$ and gives density $`p^i p/(p+1)`$. For $`i=m`$ the probability changes to $`p^{-i}`$ if $`i=e`$, and the density changes to $`p^i p^2/(p^2-1)`$ if $`i=j`$. Larger $`i`$ cannot contribute. Expression (4) is at most

```math
(1-p^{-2})^{-2}(1-1/p)^{1_{j>0}}(m+1).
```

For $`j=0`$ this follows directly. For $`j>0`$ one factor $`(1-p^{-2})^{-1}`$ suffices unless $`e=j`$. In that case, after multiplication by $`p^2-1`$, the difference between (4) and the bound with one factor is $`p-m(p-1)\le1`$. The additional factor covers this since $`(m+1)p(p-1)/(p^2-1)\ge1`$.

The product of local densities is legitimate since, away from the finitely many prime factors of $`ad`$ and primes through $`P`$, every local density is bounded above by $`(1-p^{-2})^{-1}`$ and has integral one. For example the finite products are uniformly bounded martingales. Multiplying the bounds proves (3), by replacing the exponent restriction $`h\mid J`$ with the prime support condition.

## 4. Summing determinants

Fix $`U>0`$. Take $`T=A_k(a+U)`$ with $`A_k`$ a sufficiently large constant that $`T\ge2`$ and $`|zU-d|\le ax`$ implies $`|d|\le T`$. Averaging over $`x,z`$ gives

```math
\mathbb E_{x,z}\frac{1_{|zU-d|\le ax}}x
  \ll_{k,\delta} \frac aT
```

by the length of the interval in $`z`$ for $`U>a`$, and trivially otherwise. Thus (3) will give the desired density bound if

```math
\sum_{\substack{1\le d\le T\\(d,b)=1}}
\ \sum_{\substack{h\mid d\\h\in\mathcal H(J)}}1
\ \ll\ \frac{T\varphi(b)}{b\,r(J)}. \tag{5}
```

Both signs cost at most twice this sum.

For $`h\le\sqrt T`$ the count of possible $`d/h`$ is

```math
\frac T h\frac{\varphi(b)}b+O(2^{\omega(b)})
  \ll \frac T h\frac{\varphi(b)}b,
```

by inclusion-exclusion, using $`b\le a\le T`$, $`2^{\omega(b)}\ll b^{1/4}`$ and $`b/\varphi(b)\ll\log(2b)`$. Here $`\omega(b)`$ is the number of distinct prime divisors. Summing $`1/h`$ over $`\mathcal H(J)`$ costs $`1/r(J)`$.

For $`h>\sqrt T`$ put $`s=d/h`$. Apply (2) to count $`h`$ at each $`s\le\sqrt T`$ to obtain

```math
\sum_{\substack{s\le\sqrt T\\(s,b)=1}}\#\{h\le T/s:\ h\in\mathcal H(J)\}
  \ll \frac{T}{r(J)\log T}
\sum_{\substack{s\le\sqrt T\\(s,b)=1}}\frac1s
  \ll \frac{T\varphi(b)}{b\,r(J)}.
```

For the last inequality use the Euler product over primes up to $`T`$ omitting those dividing $`b`$, all of which are at most $`T`$. This proves (5), hence (1).
