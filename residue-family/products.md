# Multiplicities of integer products

[Main results and proof index](README.md)

## 1. A moment just above two

Write

```math
L=\log N,\quad \lambda=\log L,\quad B=L/\lambda,\quad
W=\exp(\sqrt B),\qquad \rho=2+1/\lambda.
```

Use these parameters only for sufficiently large $`N`$. In particular $`2<\rho\le3`$ and $`B^{1-1/\rho}\ll\sqrt B`$ since $`1/2-1/\rho\le1/(4\lambda)`$.

For a set $`U\subseteq[1,N^C]`$ of distinct positive integers, with $`C`$ fixed, and a positive integer $`Y\le N^2`$, let

```math
m(k)=\#\{(a,u):1\le a\le Y,\ u\in U,\ au=k\}.
```

Then

```math
\sum_{k\ge1} m(k)^\rho\le Y |U| W^{O_C(1)}. \tag{1}
```

To prove this take the primes through $`N^{C+2}`$ and represent integers supported on them by their vectors of exponents. Use the operator

```math
Tz(k)=\sum_{u\mid k}(u/k)^{1/\rho} z(u).
```

It is a product of nonnegative matrices on the exponent coordinates, one per prime. On the coordinate for $`p`$ it sends $`(z_i)_{i\ge0}`$ to

```math
y_j=\sum_{i=0}^j p^{-(j-i)/\rho}z_i.
```

We use nonnegative sequences. For $`p\le B`$ its norm on $`\ell^\rho`$ is at most $`(1-p^{-1/\rho})^{-1}`$ by summing the norms of the shifts.

For $`p>B`$ precompose this matrix with multiplication of $`z_i`$ by $`\exp(-i\delta_p)`$, where

```math
\delta_p=\min\left(1,\frac{16\log p}{B^{1/\rho}\log B}\right).
```

Then $`p^{-1/\rho}\le\delta_p/16`$ and $`y_0=z_0`$. By the shift bound on the positive indices,

```math
\|(y_j)_{j>0}\|_\rho\le (p-1)^{-1/\rho}z_0+
  \frac{e^{-\delta_p}}{1-p^{-1/\rho}}\|(z_i)_{i>0}\|_\rho.
```

The second coefficient is at most $`e^{-\delta_p/2}\le 1-\delta_p/4`$. Apply convexity of the $`\rho`$th power with weights $`\delta_p/4`$ and $`1-\delta_p/4`$ to the two terms. After adding $`z_0^\rho`$ this gives

```math
\sum_{j\ge0} y_j^\rho
  \le \left(1+\frac{(4/\delta_p)^{\rho-1}}{p-1}\right)
\sum_{i\ge0}z_i^\rho. \tag{2}
```

The product of the norm bounds is at most $`W^{O_C(1)}`$. Indeed the logarithmic cost below $`B`$ is $`O(B^{1-1/\rho})`$ even summing over integers. By (2) the cost above $`B`$ is

```math
\ll \sum_{p\le N^{C+2}}\frac1p+
  (B^{1/\rho}\log B)^{\rho-1}\sum_{p>B}\frac1{p(\log p)^{\rho-1}}
  \ll_C \lambda+B^{1-1/\rho}.
```

Here we use the dyadic prime upper bound $`O(Z/\log Z)`$ on $`[Z,2Z]`$, obtained for integer $`Z`$ by considering the prime factors of $`\binom{2Z}Z`$.

Apply the matrices one at a time, fixing the other coordinates and summing the norm inequalities over them. To obtain $`T\mathbf1_U`$ take as input

```math
\mathbf1_U(u)\exp\left(\sum_{p>B}\nu_p(u)\delta_p\right)
```

where $`\nu_p`$ is the exponent of $`p`$. The exponential factor is at most

```math
\exp\left(\frac{16C\log N}{B^{1/\rho}\log B}\right)=W^{O_C(1)}.
```

Since $`m(k)\le Y^{1/\rho} T\mathbf1_U(k)`$ on the support of $`m`$, this proves (1).

## 2. Restricting the multipliers

Fix $`C`$ and put

```math
H=\exp(A_C\sqrt{L\lambda})=W^{A_C\lambda},
  \qquad Y=\lfloor N W\rfloor.
```

Here $`A_C`$ is sufficiently large depending only on $`C`$. Suppose $`|U|\le N`$. For each $`u\in U`$ use at most $`O(Y/H)`$ signed nonzero multipliers $`a`$ with $`|a|\le Y`$. Let $`m_*(k)`$ count these products $`a u=k`$ with the restriction. Then

```math
\sum_k m_*(k)^2\ll N^2 W^{-4}. \tag{3}
```

Indeed $`\sum m_*\ll N Y/H`$ while (1) gives $`\sum m_*^\rho\le N Y W^{O_C(1)}`$, allowing both signs. Interpolating by Hölder gives

```math
\sum m_*^2\le
  \left(\sum m_*\right)^{(\rho-2)/(\rho-1)}
  \left(\sum m_*^\rho\right)^{1/(\rho-1)}
  \ll N^2 W^{O_C(1)} H^{-1/(\lambda+1)}.
```

The exponent implicit in $`O_C(1)`$ is independent of $`A_C`$, so a sufficiently large $`A_C`$ works. The same bound holds if all the labels $`u`$ are multiplied by any common positive integer, since this just dilates the product list.
