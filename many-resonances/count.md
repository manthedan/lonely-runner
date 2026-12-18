# Counting groups at the midpoint

[Main results and proof index](README.md)

## 1. Two bounds for the miss probability

We give the finite argument in terms of the quantities from [the interval estimates](intervals.md). Let $`Z=\sum_i Z_i`$ be the sum of finitely many indicators, $`p_i=\mathbb E Z_i`$, $`A_{ij}=\mathbb E Z_i Z_j`$ for $`i\ne j`$. Suppose there are nonnegative numbers $`m_i`$ such that

```math
\begin{gathered}
0<s\le1/5,\qquad K=2-s,\qquad \sum_i m_i\le K,\qquad
x=m_1=\max_i m_i,\qquad s=\min(1-x,1/5),\\
m_i+m_j\le1+1/1000,\qquad
m_i-m_i^2/2\le p_i\le m_i,\qquad w_i=m_i-p_i,\\
A_{ij}\ge p_i p_j-w_i w_j,\qquad
\mathbb E Z_i Z_j Z_l\le m_i A_{jl}.
\end{gathered} \tag{6}
```

Conditions involving multiple indices use distinct indices. We prove $`\Pr(Z=0)\ge 11s^2/20`$.

For any integer $`k\ge2`$ let $`a=2k-1`$ and $`d=k(k+1)`$. With $`(z)_i`$ the falling factorial,

```math
P_k(z)=\frac{(1-z)(k-z)(k+1-z)}d
  =1-z+\frac{a(z)_2-(z)_3}d\le 1_{\{z=0\}}
```

on nonnegative integers. Using $`P_k(Z)`$ as a lower bound gives

```math
\Pr(Z=0)\ge 1-\sum_i p_i+
  \frac1d\sum_{j\ne l}(a-K+m_j+m_l) A_{jl}. \tag{7}
```

Here and below the pair sums are ordered. For each pair, the third index contributes at most $`(K-m_j-m_l)A_{jl}`$ by (6).

Next use $`(1-Z_1)P_k(Z-Z_1)`$. Write

```math
u=p_1,\quad v=\sum_{j>1}p_j,\quad w=x-u,\quad
L=K-x-v\ge\sum_{j>1} w_j,\qquad h=a(1-x)-(K-x).
```

The constant and linear terms contribute at least

```math
1-u-v+\sum_{j>1}A_{1j}\ge(1-u)(1-v)-wL.
```

For the quadratic term use $`\mathbb E(1-Z_1) Z_j Z_l\ge (1-x) A_{jl}`$, and in the negative cubic term use $`1-Z_1\le1`$. Thus

```math
\Pr(Z=0)\ge(1-u)(1-v)-wL+
  \frac1d\sum_{j\ne l,\ j,l>1}(h+m_j+m_l)A_{jl}. \tag{8}
```

## 2. When $`s=1-x`$

Here $`L=1-v`$ and $`h=as-1`$. Choose $`k=\lceil 1/s\rceil+1`$ and put $`c=h/d`$. Then

```math
(7/10)s^2\le c\le s^2.
```

Indeed with $`z=ks\in[1+s,1+2s]`$ we have $`c/s^2=(2z-s-1)/(z(z+s))`$. The upper bound follows from $`(z-1)^2+s(z+1)\ge0`$. For the lower bound the difference $`2z-s-1-(7/10)z(z+s)`$ is concave in $`z`$, and on either endpoint it is concave in $`s`$ and nonnegative at $`s=0,1/5`$.

Take $`b=s+1/1000`$, so $`m_j\le b`$ for $`j>1`$. The ordered sum of $`A_{jl}`$ for these indices is at least

```math
v^2-bv-L^2=1-b-(2-b)(1-v)
```

by (6). Dropping $`m_j+m_l`$ from (8) gives

```math
\Pr(Z=0)\ge s(1-v)+c[1-b-(2-b)(1-v)]
  \ge c(1-b)>\frac{11}{20}s^2.
```

We used $`0\le1-v`$, $`2c\le s`$ and $`b\le201/1000`$.

## 3. When $`s=1/5`$

Here $`K=9/5`$ and $`0\le x\le4/5`$. Use $`b=x`$ on $`[0,1/2]`$ and $`b=1-x+1/1000`$ on $`[1/2,4/5]`$. Both choices give $`m_j\le b`$ for $`j>1`$ on the respective domains. Put $`r=\sum_{j>1}p_j^2`$.

In (7) each coefficient of $`A_{jl}`$ is positive. Substitute (6). For the terms in $`p_j p_l`$ retain $`m_1=x`$ and use $`m_j\ge p_j`$ for $`j>1`$, with $`\sum_{j>1}p_j^3\le br`$. For the terms in $`-w_j w_l`$ use upper bounds $`x`$ on the first mean and $`b`$ on the others. This gives the lower bound

```math
\begin{aligned}
  G_k=1-u-v+\frac1d\big[&
    (a-K)(v^2-r+2uv)+2(xuv+(u+v-b)r)\\
  &-(a-K+2b)L^2-2(a-K+x+b)wL\big].
\end{aligned}
```

If $`h\ge0`$ the same substitutions in (8) give

```math
C_k=(1-u)(1-v)-wL+
  \frac1d\big[h(v^2-r)+2(v-b)r-(h+2b)L^2\big].
```

We can always use $`U=1-u-v`$. The calculation below verifies

```math
\max\big(\{U,G_2,G_3,G_4\}\cup
\{C_k:2\le k\le6,\ h\ge0\}\big)>11/500.
```

This proves the claim.

## 4. The exact certificate

In each of the two $`x`$ intervals put

```math
u=x(1-xy/2),\qquad v=(K-x)q,\qquad r=z b v
  \qquad(0\le y,q,z\le1).
```

This covers the full range by (6) and $`0\le r\le bv`$. Each bound in §3 has degrees at most $`(4,1,2,1)`$ in $`(x,y,q,z)`$ separately.

[The checker](check_groups.py) evaluates each polynomial on the equally spaced tensor grid of these degrees, endpoints included. Inverting the Bernstein evaluation matrix on each axis gives its 60 Bernstein coefficients. On any box the least coefficient is a lower bound since the Bernstein basis is nonnegative and sums to one. The checker uses $`C_k`$ only if $`h\ge0`$ at the right $`x`$ endpoint, hence throughout that box. If no bound certifies strict positivity above $`11/500`$, the checker bisects in the cyclic order $`x,q,y,z`$ by the midpoint Bernstein subdivision formula, which averages the corresponding prefixes and suffixes with binomial weights.

All computations use rational arithmetic. The two domains take 116 and 191 final boxes, respectively, with least selected coefficients $`4329749/196608000`$ and $`35245271/1600000000`$.
