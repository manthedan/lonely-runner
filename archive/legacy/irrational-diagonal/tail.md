# The uniform tail estimate

[Main results and proof index](README.md)

[Sampling statement](README.md#1-setup)

## 1. Column counts on a short interval of slopes

Let $`\xi`$ either equal $`\lambda`$ or be uniform on $`[\lambda-\eta,\lambda+\eta]`$, with $`0<\eta<1`$. Uniformly in this choice and for $`H,U>0`$ with $`H\le U`$,

```math
\mathbb E_\xi\#\{(m,n)\in\mathbb Z^2:
|n|\le U,\ 0<m+\xi n\le H\}\ll_\lambda U H. \tag{1}
```

If $`H\ge1`$ this follows by counting $`m`$ for each $`n`$. Otherwise $`n=0`$ does not occur. Group the others in blocks $`V/2<|n|\le V`$ with $`V=U,U/2,\ldots`$ down to $`V\ge1`$. Put $`\eta=0`$ for the fixed slope. Any candidate requires

```math
\|n\lambda\|\le H+\eta V.
```

The residues of $`n\lambda`$ are separated from one another and from zero by at least $`c/(2V)`$ on the circle. Hence there are $`O_\lambda(V(H+\eta V))`$ possible $`n`$, including when the interval is too small to contain any. For each, the expected number of choices of $`m`$ is at most $`O(H/(H+\eta V))`$ when $`\eta V\le1`$. Indeed there are $`O(1)`$ possible $`m`$ and for $`\eta V>H`$ each has probability $`O(H/(\eta V))`$. When $`\eta V>1`$ use $`O(\eta V)`$ possible $`m`$, each with probability $`O(H/(\eta V))`$, and the trivial count $`O(V)`$ of indices $`n`$. Thus the block costs $`O_\lambda(V H)`$ in both cases. Geometric summation proves (1).

## 2. A primitive pair

Take an independent Haar determinant-one matrix over $`\widehat{\mathbb Z}`$ and denote its rows by $`(\alpha,\beta),(\gamma,\delta)`$. For a nonzero integral column $`c=(m,n)`$ of content $`g=\gcd(m,n)>0`$, set $`J_c=m\alpha+n\beta`$ and $`K_c=m\gamma+n\delta`$. The law of $`J_c`$ restricted to

```math
d\mid K_c,\qquad \gcd(J_c,d)=1
```

is bounded above by

```math
\zeta(2)\frac gd\,1_{g\mid J}\Psi(J/g)\,dJ,
  \qquad \Psi(u)=\prod_{p\mid u}(1-1/p), \tag{2}
```

where $`dJ`$ is additive Haar probability. The law vanishes if $`g,d`$ have a common prime. Otherwise $`(J_c/g,K_c/g)`$ is a uniform primitive pair. At $`p^a\Vert d`$ restrict its first coordinate to be a unit. The second coordinate must vanish modulo $`p^a`$, costing $`p^{-a}`$ under unrestricted Haar. At any other prime a nonunit first coordinate forces a unit second coordinate, giving the corresponding factor in $`\Psi`$. Conditioning the unrestricted pair on primitivity costs $`\zeta(2)`$, and scaling its first coordinate by $`g`$ gives the remaining factor.

We will use

```math
\sum_{g\mid J}\frac{\Psi(J/g)}g=1
  \quad\text{for almost every }J. \tag{3}
```

This is the [prime-by-prime telescoping identity](../shifted-diagonal/tail.md#2-summing-the-densities) with all primes included. Indeed for $`e=v_p(J)`$ the sum of local factors is $`(1-1/p)\sum_{i<e,\ i\ge0}p^{-i}+p^{-e}=1`$, and $`\sum_{p\mid J}1/p`$ is finite almost everywhere.

## 3. Integrating the profile

For $`d\ge1`$ let $`f_d(x,J)`$ be any nonnegative measurable functions. Write $`l=m+\xi n`$ and $`x=ls/d`$. Independently of $`\xi`$ and the matrix in §2, take $`s,t`$ uniform independently in $`I,B`$. Then

```math
\mathbb E\sum_{\substack{d\ge1,\ c=(m,n)\in\mathbb Z^2\\
l>0,\ d\mid K_c,\ (J_c,d)=1}}
1_{\{|lt+n|\le sd\}} f_d(x,J_c)
  \ll \sum_{d\ge1} d\int_{x>0} f_d(x,J)\,dx\,dJ. \tag{4}
```

The constant depends only on $`I,B,\lambda`$. Replacing the indicator by existence of **some** $`t\in B`$ costs an additional weight $`1+x`$ inside the integral on the right.

Indeed fix $`d,g`$ and restrict to $`Y\le x<2Y`$ for a dyadic $`Y>0`$. Both versions of the test require

```math
|n|\ll d(1+Y),\qquad 0<l\ll dY.
```

The expected number of columns of content $`g`$ satisfying these bounds is $`O((d/g)^2Y(1+Y))`$ by (1) on the divided columns. For each fixed column and $`\xi`$ the change from $`s`$ to $`x`$ costs $`O(1/Y)`$. The probability over $`t`$ costs $`O(1/(1+Y))`$, which we omit in the existence version. Multiplication by (2) therefore leaves weight at most

```math
O\left(\frac dg\,1_{g\mid J}\Psi(J/g)\right)
```

in (4). Now sum by (3) and over the disjoint position ranges. The extra factor $`1+Y`$ in the existence version is at most $`1+x`$.
