# Projection onto multiples

[Theorems](README.md) · [Geometry](geometry.md) · [Common divisor](divisors.md)

## 1. Common neighbors

Use any list $`U`$ of at most $`N`$ distinct positive integers in (1). Write

```math
H(v,w)=\max(v,w)/\gcd(v,w),\qquad
\Delta(U)=\frac1N\sum_{v\ne w\in U}\frac1{H(v,w)}.
```

We claim $`\Delta(U)=o(1)`$, with no upper bound on the integers. For fixed $`J>0`$ join two different labels when $`H(v,w)\le JN`$. At an edge write

```math
\frac wv=\frac{m+k}m
```

in lowest terms. Then $`m,m+k\le JN`$ and $`1\le |k|\le CJ`$ by (1).

For distinct $`w,w'`$ write $`w/w'=a/b`$ reduced. A common neighbor $`v`$ gives $`w/v=(m+k)/m`$ and $`w'/v=(n+l)/n`$ in the form just given. Thus $`a,b\le J^2 N^2`$ and

```math
((a-b)m-bk)((a-b)n+al)=-abkl. \tag{7}
```

For each of the boundedly many $`k,l`$, the number of choices of $`m`$ is at most twice the number of divisors of $`|abkl|`$, since $`a\ne b`$. Each $`m`$ determines $`v`$. Hence there are $`N^{o(1)}`$ common neighbors uniformly, by the divisor bound on polynomial size integers.

The sum of squared degrees is at most $`N^{2+o(1)}`$ by counting ordered pairs with a common neighbor, allowing also the at most $`N^2`$ cases with $`w=w'`$. Thus there are at most $`N^{3/2+o(1)}`$ ordered edges by Cauchy–Schwarz. Distinct labels have $`H(v,w)\ge N/C`$ by (1), so the contribution from the edges to $`\Delta(U)`$ tends to zero. Nonedges contribute at most $`1/J`$. Taking $`J`$ large proves the claim.

## 2. Concentration

Let $`G`$ be any positive integer and put $`d_v=G/\gcd(G,v)`$. For a list $`U`$ as above let $`X_v`$ be its raw hit indicator at $`v`$, using any centered scaled radii in $`[0,K]`$, and $`X=\sum_{v\in U}X_v`$. Write $`P_G`$ for conditional expectation given $`Gt`$ modulo one. We have

```math
\|P_GX-\mathbb E X\|_2^2\le
  2K\left(\Delta(U)+\frac1N\sum_{v\in U}\frac1{d_v}\right).
\tag{8}
```

In fact (8) applies to arbitrary labels, though $`\Delta(U)`$ may then be large.

To see this, $`\mathbb E[P_GX_v\, P_GX_w]`$ equals the integral of $`X_v(t)X_w(t+j/G)`$ averaged over $`j\bmod G`$. Put

```math
d=\gcd(v,w),\quad L=\operatorname{lcm}(v,w),\quad
D_*=G/\gcd(G,L).
```

By [the pair formula](geometry.md#1-a-pair-at-different-centers) with the shift included, this average is

```math
\frac dG\sum_{j\bmod G}\sum_{r\in\mathbb Z}F(r/L+j/G)
  =\frac{d}{D_*}\sum_{i\in\mathbb Z}F(i/(LD_*)).
```

Here $`F`$ is the convolution of the two centered interval indicators in time units. The equality holds since $`Lj/G`$ modulo one runs uniformly through the multiples of $`1/D_*`$ modulo one. Reversing the sign of the shift has no effect on the sum. The nonzero terms are at most $`dL\int F=\mathbb E X_v\,\mathbb E X_w`$ by inward integration. The zero term is at most $`2K/(NH(v,w)D_*)`$. On the diagonal $`D_*=d_v`$ and $`H(v,v)=1`$. Summing proves (8).

Consequently the raw counts have bounded second moments by taking $`G=1`$. Also

```math
\|P_G X-\mathbb E X\|_2=o(1)
  \quad\text{if }\ \min_{v\in U} d_v\to\infty, \tag{9}
```

allowing empty lists and arbitrarily slow divergence.

## 3. Consequence for the three positions

If two positions consist of multiples of $`G`$ and the remaining position satisfies the hypothesis of (9), then (2) holds. Indeed denote the raw counts of the two positions by $`Y,Z`$ and that of the remaining one by $`X`$. The number $`T`$ of ordered pairs in $`Y,Z`$ at different centers is measurable in $`Gt`$ since translation by $`1/G`$ translates their centers together. It has expectation at most $`\mathbb E Y\,\mathbb E Z`$ by (4). Use

```math
S\le XT,\qquad S\le K_1 X(Y+Z).
```

The second inequality uses the cap for a fixed pair of labels. On $`Y+Z\le R`$ use (9) against the bounded truncated $`T`$. On the complement use (9) against $`(Y+Z)1_{\{Y+Z>R\}}`$, bounded in $`L^2`$ by §2 and with mean $`O(1/R)`$. First sending $`N`$ and then $`R`$ to infinity gives (2). This step works with any of the three choices for $`X`$. The truncation argument also appears in [the general projection corollary](../projected-hits/README.md#2-consequences-for-products).
