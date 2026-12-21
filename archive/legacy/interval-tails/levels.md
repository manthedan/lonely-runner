# Separating large counts from many scales at one center

[Main results and proof index](README.md)

## 1. The distribution at one fraction

Normalize $`w=1`$ by dividing all weights, $`M`$ and $`K`$ by the original $`w`$. Use $`B_x=1+\log^+(1/x)`$ for $`x>0`$. We dominate $`|Y|`$ by the count from full intervals, writing the latter as

```math
Z(t)=\sum_{b/q} F_q(t-b/q),\qquad F_q(u)=\sum_{i:q_i=q}a_i1_{\{|u|\le r_i\}}.
```

Here and below the fractions are reduced, including integer translates. The mean of $`Z`$ is $`M`$. For $`s>0`$ let $`\rho_q(s)`$ be the radius of $`\{F_q\ge s\}`$, using zero and omitting that denominator if the set is empty. Let $`X(s)`$ count the fractions contributing at least $`s`$, with mean

```math
m(s)=2\sum_q\varphi(q)\rho_q(s).
```

For $`s\ge1`$, putting $`h=\lfloor s\rfloor-1`$, we have

```math
2^h\rho_q(s)\le\sum_{i:q_i=q}a_i r_i,\qquad m(s)\le4M\,2^{-s}. \tag{5}
```

Indeed when the radius is positive, the rows with radii from $`\rho_q(s)`$ up to but excluding $`2^h\rho_q(s)`$ have total weight at most $`h`$. At least one unit of weight must come from radii at least $`2^h\rho_q(s)`$.

Write $`X_j=X(2^j)`$ and $`m_j=m(2^j)`$ for $`j\in\mathbb Z`$. The sum of the powers of two up to any positive value is between that value and twice it. Thus

```math
Z\le\sum_j 2^jX_j\le2Z,\qquad \sum_j2^jm_j\le2M. \tag{6}
```

## 2. When each center contributes little

Take $`2^b`$ the largest power of two at most $`K/64`$, so $`2^b>K/128`$ and $`b\ge0`$. Suppose $`Z\ge K`$ and each center contributes less than $`2^b`$. For some $`j\le b`$ we must have

```math
X_j\ge K_j=2+2m_j+\frac{K\,2^{-j}}{64(1+|j|)^2}.
```

Indeed $`\sum_{j\le b}2^j K_j\le4\cdot2^b+4M+3K/64<K`$, so this follows from (6).

Apply [Weighted Rows, Theorem 1](../weighted-rows/README.md#1-statement) with width $`q\rho_q(2^j)`$ in the speed coordinate. The probability for this $`j`$, omitting zero means, is

```math
\ll_\epsilon B_{m_j} m_j^2 K_j^{-3+\epsilon}.
```

Take $`0<\epsilon<1/2`$, which suffices. By monotonicity of $`x^2B_x`$, using (6) for nonpositive indices and (5) otherwise,

```math
B_{m_j}m_j^2\ll B_M M^2
\begin{cases}
  2^{-2j},& j\le0,\\
  (1+2^j)2^{-2^{j+1}},& j>0.
\end{cases}
```

The factor $`2^{(3-\epsilon)j}(1+|j|)^{6-2\epsilon}`$ from $`K_j^{-3+\epsilon}`$ leaves both series summable. The total is $`O_\epsilon(B_M M^2 K^{-3+\epsilon})`$.


## 3. A large contribution at one center

The probability that any center contributes at least $`K-1`$ is at most $`m(K-1)\ll M2^{-K}`$. Otherwise, if some center contributes at least $`2^b`$ and $`Z\ge K`$, all the other centers together must contribute more than one.

Apply [the mixed estimate (3)](pairs.md#1-pairs-of-distinct-centers) with $`j=0`$ to the rows of $`X_b`$ and the original full intervals. The first system has at most one row per denominator with weight one, and $`m_b\le4M2^{-K/128}`$. The restricted event has probability at most the expected pair sum. Taking $`V=2K+2B_M`$, this costs

```math
\ll M^2 2^{-K/128}\log(2V)+e^{-V}M^{3/2}
  \ll B_M M^2 K^{-3}.
```

Combining the three bounds proves (1).

## 4. Necessity of the two terms

For integer $`K\ge64`$ use denominator one with weight one at each of the $`K`$ radii $`r, r/2,\ldots,2^{1-K}r`$, where $`r=2^{-2K}`$. Then $`w=1`$ by the half-open convention, $`M\asymp r`$, and with full intervals

```math
\Pr(Y\ge K)=2r\,2^{1-K}\asymp M2^{-K}.
```

The second term in (1) is negligible here. Thus even the exponential rate in the first term cannot be increased while keeping the second term.

Conversely the examples in [Distinct Tails, Theorem 2](../distinct-tails/README.md#1-the-bound) have $`w=1`$, $`M\le2`$ and unbounded third moments. Take one row for each reduced denominator, of radius $`1/(Nv)`$ with $`v`$ the smallest speed divisible by that denominator. As $`B_M M^2`$ is bounded in this range, any uniform exponent strictly above three in the polynomial term would give a bounded third moment.
