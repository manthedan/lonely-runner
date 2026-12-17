# Rational frequency energy of the far counts

[Main results and proof index](README.md)

Let $`V`$ be a set of at most $`N`$ positive integer speeds bounded by $`N^{C_0}`$, for fixed $`C_0`$. Use $`H=\lfloor H^*\rfloor=N^{o(1)}`$ and $`Y\le H^{1/2}`$ with

```math
\frac{\log Y}{\log\log N}\to\infty.
```

Suppose that for every $`v\in V`$

```math
|v\vartheta-a/q|>Y/(NH^*)\qquad(a\in\mathbb Z,\ 1\le q\le Y). \tag{1}
```

Retain the least speed at each rational center, allowing the assignment to be made in a larger list. Let $`C(t)`$ count the retained hits, $`\mu=\int C`$, with individual marked indicators $`I_v`$ and means $`\mu_v`$.

**Proposition.** For any $`B\ge1`$ with $`\log(2B)=o(\log Y)`$ we have

```math
\boxed{\displaystyle
  \int_0^1\sum_{\alpha\in\mathcal R_B}
  \left|\mathbb E_{0\le m<H} (C(t+m\vartheta)-\mu)e(-m\alpha)\right|^2\,dt=o(1).} \tag{2}
```

The frequency set $`\mathcal R_B`$ consists of the reduced fractions modulo one with denominator at most $`B`$. In particular it contains zero. We need the entire sum to be small even when $`B`$ is appreciably larger than $`\log N`$.

## 1. The comparison

Choose $`Z=N^{o(1)}`$ with

```math
\log(2B)+\log\log N=o(\log Z),\qquad \log Z=o(\log Y).
```

Use the assignments of the [pair comparison](ideal.md). At a speed $`v`$ use the unique rational $`r`$, if any, with

```math
\operatorname{den}(v r)\le N^{1/20},\qquad |v(\vartheta-r)|\le N^{-1+1/20}.
```

For the smaller class satisfying

```math
|v(\vartheta-r)|\le Z^{10^5}/(NH^*)
```

form groups $`V_r`$ with the same $`r`$. If $`r=r_0/s`$ in lowest terms, (1) ensures $`q_v=\operatorname{den}(vr)>Y`$ for these speeds. Write $`C_r`$ for the corresponding part of $`C`$, with mean $`\mu_r`$.

First bound the expression in (2) before centering. Expand the square using two independent shifts $`m,m'`$, with $`j=m'-m`$. For the assigned rationals consider the terms from equal bins $`(r,n/v-mr)`$ at the two shifts, with $`n/v`$ the lifted center at the first. Their entire contribution is $`o(1)`$ by [the exact alignment estimate](frame.md#2-the-exact-alignment-term). This prior removal works on the whole frequency sum. In particular it incurs no factor for the number of frequencies.

For the remaining terms use

```math
\sum_{\alpha\in\mathcal R_B}e(j\alpha)=
  \sum_{d\le B}a_d d\mathbf1_{d\mid j},
  \qquad a_d=\sum_{l\le B/d}\mu_{\mathrm{Mob}}(l), \tag{3}
```

where $`\mu_{\mathrm{Mob}}`$ is the Möbius function. This follows by inversion on the denominators. Under $`d\mid j`$ we average the pair expansions in residue classes $`c\bmod d`$ with weights $`d\,\Pr(m\equiv c\bmod d)^2`$ after including the factor $`d`$. These sum to $`1+O(d/H)`$.

Use [the absolute error estimate](ideal.md) for each class, giving summed absolute error $`O(Z^{-1/1000})`$ in the ordered speed pairs. Since $`\sum |a_d|\ll B\log(2B)`$, the errors total $`o(1)`$. The replacement values depend only on $`d`$ and have bounded sum by the second moment bound $`\int C^2\le6`$, Cauchy–Schwarz and the sum of means. Thus we can use class weights of total one at error $`o(1)`$.

The pairs outside common groups contribute their mean products times $`\sum_{d\le B}a_d=1`$. It remains to sum over the pairs within each group.

## 2. Projection of a group

For $`r=r_0/s`$ let $`\Delta=\vartheta-r`$ and

```math
F_r(t)=\frac1H\int_0^H C_r(t+u\Delta)\,du.
```

If we include the equal projected centers in the replacement for this group, its value is

```math
\mathbb E_{j'}\int_0^1 F_r(t)F_r(t+j'r)\,dt
  =\sum_{k:\ s/\gcd(k,s)\mid d} |\widehat F_r(k)|^2,
```

where $`j'`$ is uniform on the subgroup of multiples of $`d`$ modulo $`s`$. Indeed the two continuous shifts are independent, and the discrete shifts act on the character at $`k`$ with order $`s/\gcd(k,s)`$. By

```math
\sum_{d\le B,\ a\mid d}a_d=\mathbf1_{a\le B}\qquad(a\in\mathbb N),
```

summing with the coefficients in (3) gives

```math
\sum_{k:\ s/\gcd(k,s)\le B}|\widehat F_r(k)|^2
  \le \mu_r^2+O_{C_0}\left(\frac{|V_r|}{N}
  \sqrt{\frac{\log\log N+\log(2B)}{\log Y}}\right), \tag{4}
```

by $`|\widehat F_r(k)|\le|\widehat C_r(k)|`$ and [the low-order estimate](exposure.md).

## 3. The excluded terms have a sign after summation

The full group sum in (4) includes terms excluded in the replacement. We verify that they have nonnegative contribution **after** using the signed coefficients. Insert an independent uniform $`i\bmod s`$, shifting the base time by $`i r`$. This does not change the integrated equal-center terms by translation invariance. For real $`z`$ write

```math
f_z(i,t)=\sum_{\substack{v\in V_r\\v(z+i r)\in\mathbb Z}}
\text{mark}_v\big(v(z+i r)\big)\,
  \frac1H\int_0^H\mathbf1_{\{|t+u\Delta-z|\le1/(Nv)\}}\,du.
```

Here the mark is evaluated at the actual integer numerator, periodically modulo $`v`$, and $`f_z`$ is periodic in $`i`$ modulo $`s`$. Use the finitely many real centers that can contribute on $`0\le t\le1`$ for some $`i`$.

The excluded terms for $`d`$ are

```math
\sum_z\int_0^1\mathbb E_{i,j'} f_z(i,t)f_z(i+j',t)\,dt.
```

Indeed the two lifted centers have difference $`j'r`$, precisely the exclusion in the replacement. Adding or removing a common integer shift just reindexes the real centers. At fixed $`z,t`$ this is again a sum of squares of Fourier coefficients, now of $`f_z(\cdot,t)`$ on $`\mathbb Z/s\mathbb Z`$, over characters of order dividing $`d`$. The same Möbius identity leaves exactly the orders up to $`B`$, giving the claimed sign.

Thus (4) is an upper bound for the contribution within a group after the exclusion. Summing over all groups yields at most $`\mu^2+o(1)`$ for the full uncentered expression including the outside pairs. At each frequency centering simply removes the constant in $`t`$, and at frequency zero this subtracts $`\mu^2`$. This proves (2).
