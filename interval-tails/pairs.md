# Two systems of intervals

[Main results and proof index](README.md)

## 1. Pairs of distinct centers

Take two lists as in [Theorem 1](README.md#1-results), each with local bound $`w\le1`$. Use the full intervals, so the contribution at $`b/q`$ from list $`h\in\{1,2\}`$ is $`F_{qh}(t-b/q)`$ where

```math
F_{qh}(u)=\sum_{i\text{ in list }h,\ q_i=q} a_i 1_{\{|u|\le r_i\}},
  \quad R_{qh}=\sum_{i\text{ in list }h,\ q_i=q}a_i r_i,\quad
m_{qh}=2\varphi(q)R_{qh},\qquad M_h=\sum_q m_{qh}.
```

In pairs $`b/q,c/r`$ of reduced fractions use

```math
D=\frac{qc-rb}{(q,r)}.
```

Write $`\omega_P(D)`$ for the number of distinct primes from $`[P,2P]`$ dividing $`D\ne0`$. For fixed integer $`j\ge0`$ and any $`P,V\ge2`$ we claim

```math
\mathbb E\sum_{b/q\ne c/r}
(1+\omega_P(D))^j F_{q1}(t-b/q)F_{r2}(t-c/r)
  \ll_j M_1M_2\log(2V)+e^{-V}(M_1+M_2)^{3/2}. \tag{3}
```

Both fractions range over the real line. The two lists may even coincide. Only $`j=0`$ will be needed in the proof of Theorem 1.

## 2. Combining scales

Fix $`q,r`$ with $`m_{q1}m_{r2}>0`$. Put

```math
A=\frac{qr}{(q,r)},\qquad
\Delta_* = A\max(R_{q1},R_{r2}),\qquad
L_s=\sum_{\substack{\ell\mid qr/(q,r)^2\\ \ell>s}}\frac1\ell
```

where $`\ell`$ runs over primes. For each choice of rows $`i,k`$ contributing to the two sums, put $`\Delta=A\max(r_i,r_k)`$. By [Weighted Rows, pair estimate (6)](../weighted-rows/pairs.md#2-removing-the-weight), their contribution to the expectation in (3) is

```math
\ll_j a_i a_k\varphi(q)\varphi(r)r_i r_k\exp(L_\Delta).
```

The calculation for an individual pair of widths also holds at $`q=r`$ with different widths, as it just counts the solutions for each nonzero displacement and uses the smaller width for the overlap.

By Mertens, comparing the primes between the two cutoffs gives

```math
\exp(L_\Delta-L_{\Delta_*})
  \ll 1+\frac{\log(2+\Delta_*)}{\log(2+\Delta)}
  \ll 1+\log^+(R_{q1}/r_i)+\log^+(R_{r2}/r_k).
```

The sum over rows at $`q`$ in the first list satisfies

```math
\sum_i a_i r_i\left(1+\log^+(R_{q1}/r_i)\right)\ll R_{q1}.
```

Indeed below $`R_{q1}`$ the radii in $`[2^{-n-1}R_{q1},2^{-n}R_{q1})`$ contribute $`O((1+n)2^{-n}R_{q1})`$. Summing on both sides now bounds the contribution at $`q,r`$ by

```math
\ll_j m_{q1}m_{r2}\exp(L_{\Delta_*}). \tag{4}
```


## 3. Summing over the denominators

On $`L_{\max(V,\Delta_*)}\le1`$, Mertens gives $`\exp(L_{\Delta_*})\ll\log(2V)`$. This includes $`q=r`$. For all remaining pairs, assign to each denominator $`s`$ a fair independent choice of list $`h`$ and use the single radius $`R_{sh}`$ there, zero if absent. The resulting width in the notation of Weighted Rows is $`\psi(s)=sR_{sh}`$. The total mean is at most $`M_1+M_2`$.

For every realization the sum on the exceptional pairs of the products of the chosen masses times their exponential factors is $`O(e^{-V}(M_1+M_2)^{3/2})`$. This is precisely [the summation from (7)](../weighted-rows/pairs.md#3-summing-the-exceptions), using [Koukoulopoulos, Maynard and Yang, Proposition 7.2](https://arxiv.org/pdf/2404.14628#page=10). That arithmetic estimate bounds the sum of the right side of (4) even for $`\Delta_*<1/2`$. For $`q\ne r`$ the probability of choosing list 1 at $`q`$ and list 2 at $`r`$ is $`1/4`$. Taking expectations and multiplying by four gives (3).
