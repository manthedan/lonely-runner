# Uniformity for large moduli

[Main results and proof index](README.md)

Keep the notation of [the interval proof](intervals.md) and assume $`n>Z^5`$. In particular $`m<1/5`$ and $`\Delta(m,h)=0`$ throughout. We prove the required estimate with a loss $`O_\epsilon(Z^\epsilon)`$ for every fixed $`\epsilon>0`$, denoted by $`Z^{o(1)}`$ below. This includes bounded $`Z`$. No loss may depend on the size of $`n`$.

## 1. Short positive ratios of units

We need a weighted form of the [two-anchor argument](../ratio-boxes/pairs.md#2-a-decomposition-with-two-anchors). Let $`l>Z^4`$ be a modulus and $`b`$ any nonnegative function on its units satisfying

```math
(\textstyle\sum b)^2\le Z B_0,\qquad B_0=\sum b^2>0.
```

For two units $`x,y`$ modulo $`l`$, put $`D(x,y)`$ equal to the least $`\max(a,c)`$ over positive integers $`a,c`$ with $`\gcd(ac,l)=1`$ and $`x/y\equiv a/c\pmod l`$. Fractions may be reduced since their coefficients are units. Define

```math
E(T)=\sum_{D(x,y)\le T} b(x)b(y),\qquad
R_*=\max_{1\le T\le Z}\frac{E(T)}{T B_0}.
```

For $`1\le T\le Z`$ and fixed $`x,y`$, count the units $`z`$ with $`D(x,z),D(y,z)\le T`$. Each supplies reduced positive ratios

```math
x/z\equiv a/c,\qquad y/z\equiv u/v\pmod l,\qquad
a,c,u,v\le T.
```

Consequently $`x/y`$ has a reduced lift $`p/q`$ of height at most $`T^2`$ by taking the ratio $`av/(cu)`$. All such lifts are identical as rational numbers, since their determinants have absolute value less than $`T^4<l`$. In particular $`D(x,y)=\max(p,q)`$.

Remove the common factors $`g=\gcd(a,u)`$ and $`d=\gcd(c,v)`$, giving

```math
p=(a/g)(v/d),\qquad q=(c/d)(u/g)
```

by the four coprimalities. There are $`Z^{o(1)}`$ choices of these four quotients by the divisor bound. Once fixed, the number of choices for $`(g,d)`$ is at most

```math
\frac{T^2}{\max(a/g,u/g)\max(c/d,v/d)}\le\frac{T^2}{D(x,y)}.
```

Each fixes $`z`$. Thus the count of common neighbors, even over all units, is at most $`Z^{o(1)}T^2/D(x,y)`$ and vanishes when $`D(x,y)>T^2`$.

By Cauchy,

```math
\begin{aligned}
  E(T)^2
  &\le B_0 \sum_{z\in U_l}\left(\sum_{D(x,z)\le T} b(x)\right)^2\\
  &\le B_0 Z^{o(1)} T^2
    \sum_{D(x,y)\le T^2}\frac{b(x)b(y)}{D(x,y)}
    \le B_0^2 Z^{o(1)} T^2(R_*+1).
\end{aligned}
```

The last sum uses dyadic bands up to $`Z`$ and the bound $`(\sum b)^2/Z\le B_0`$ for all larger heights together. A maximizing $`T`$ gives $`R_*\le Z^{o(1)}`$.

For $`H\le Z`$ every pair counted by $`J_l^\times(H,b)`$ has only one possible reduced fraction. It has at most $`H/D(x,y)`$ integer multiples with both entries at most $`H`$. Summing by the same bands yields

```math
J_l^\times(H,b)\le H B_0 Z^{o(1)}. \tag{1}
```

## 2. Summing over common factors

For nonnegative $`f`$ modulo $`n`$ and $`H\le Z`$ use [the common-factor decomposition (3)](intervals.md#2-all-multipliers). In every term $`d\le H`$, so $`n_d=n/d>Z^4`$. Also $`A^2\le Z B_d`$, and (1) gives

```math
J_n(H,f)\le H Z^{o(1)}
\sum_{\substack{d\mid n\\ d\le H}}\frac{B_d}{d}. \tag{2}
```

We cannot bound the number of these divisors by $`Z^{o(1)}`$ for unrestricted $`n`$.

Identify each $`u`$ with $`u/n`$ in $`\mathbb Q/\mathbb Z`$. For $`d\mid n`$, coincidence of $`u,v`$ modulo $`n/d`$ is exactly the condition that the additive order of $`(u-v)/n`$ divides $`d`$. Thus

```math
\begin{aligned}
  \sum_{\substack{d\mid n\\d\le H}}\frac{B_d}{d}
  &=\sum_{u,v\in U_n} f(u)f(v)
    \sum_{\substack{d\mid n,\ d\le H\\d(u-v)\equiv0\bmod n}}\frac1d\\
  &\le (1+\log H)\mathcal Q(f)\le B Z^{o(1)}
\end{aligned}
```

by [the reciprocal order theorem](orders.md#4-the-product-and-sharpness). This proves

```math
J_n(H,f)\le H B Z^{o(1)}\qquad(H\le Z). \tag{3}
```

## 3. Longer intervals via a shortest vector

Take complex $`f`$ and any $`1\le H<n`$. For units $`u,v`$ put

```math
\Lambda=\{(a,b)\in\mathbb Z^2:au\equiv bv\pmod n\}.
```

Let $`(c,d)`$ be a nonzero vector of least sup norm $`\lambda=\lambda(u,v)`$ in $`\Lambda`$. We have $`\lambda\le\sqrt n`$ by pigeonholing $`au-bv`$ on the grid with coordinates in $`[0,\lfloor\sqrt n\rfloor]`$. Both coordinates of $`(c,d)`$ are nonzero since $`u,v`$ are units.

Write $`N_I(u,v)`$ for the number of lattice points in $`(s,s+H]^2`$ for the interval $`I`$ beginning at $`s+1`$. As in [the lattice estimate](../mixed-energy/intervals.md#1-a-lattice-count),

```math
\left|N_I(u,v)-H^2/n\right|
\le\begin{cases}
  5H/\lambda & \lambda\le H,\\
  1 & \lambda>H.
\end{cases} \tag{4}
```

We justify the use of lines for composite $`n`$, since $`c,d`$ may have a common factor. The lattice has basis $`(n,0),(k,1)`$ with $`k\equiv vu^{-1}\pmod n`$. In this basis the coordinates of the shortest vector are relatively prime by minimality, so Bézout extends it to a lattice basis of determinant $`\pm n`$. Thus the points **of the lattice** on each line $`da-cb=jn`$, $`j\in\mathbb Z`$, form one translate of $`\mathbb Z(c,d)`$, and these lines account for the entire lattice.

The section length of the square in units of $`(c,d)`$ on $`da-cb=w`$ is at most $`H/\lambda`$, rises then falls, and has integral $`H^2`$ over $`w`$, by using coordinates $`(a,b)=(cz,dz-w/c)`$ of absolute Jacobian one. The sum at $`w=jn`$ differs from $`H^2/n`$ by at most the total variation $`2H/\lambda`$. Rounding on each intersecting line costs at most one. There are at most $`1+2H\lambda/n\le3H/\lambda`$ such lines when $`\lambda\le H`$, proving the first case. If $`\lambda>H`$, at most one point occurs by subtraction, and $`H^2/n<1`$.

For $`T\le Z`$, a pair with $`\lambda(u,v)\le T`$ supplies a solution with both absolute multipliers in $`[1,T]`$, with equal or opposite signs. The same-sign contribution is bounded by $`J_n(T,|f|)`$, and the opposite-sign contribution has the same bound by Cauchy against the reflected count. Thus (3) gives

```math
\sum_{\lambda(u,v)\le T}|f(u)f(v)|\le 2J_n(T,|f|)
  \le T B Z^{o(1)}.
```

Sum over dyadic bands to $`Z`$, using the bound $`A^2/Z\le B`$ beyond. This proves

```math
\sum_{u,v}\frac{|f(u)f(v)|}{\lambda(u,v)}\le B Z^{o(1)}. \tag{5}
```

Expanding the variance gives

```math
V_I(f)=\sum_{u,v}f(u)\overline{f(v)}\big(N_I(u,v)-H^2/n\big).
```

For $`\lambda\le H`$, (4) and (5) give a contribution at most $`H B Z^{o(1)}`$. The case $`\lambda>H`$ occurs only when $`H<\sqrt n`$ and costs at most $`A^2`$. For $`I=[1,H]`$ it costs at most $`H^2 A^2/n\le H B`$ since $`N_I(u,v)=0`$ on this range and $`R<\sqrt n`$. This completes Theorem 2.
