# Reciprocal reduced height of triples and longer tuples

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

There is an absolute constant $`C`$ such that for every finitely supported nonnegative function $`f`$ on the positive integers,

```math
\sum_{x,y,z\ge1}
  \frac{\gcd(x,y,z)}{\max(x,y,z)} f(x)f(y)f(z)
\ \le\ C\left(\sum_{n\ge1} f(n)^{3/2}\right)^2. \tag{1}
```

One may take [the explicit constant](constant.md) $`C=200\,000`$. For $`f`$ the indicator of a set of size $`n`$ this gives a bound of order $`n^2`$, attained up to constants on an initial interval. No bound on the largest integer in the support is needed. We give a [concentration criterion](#5-concentration-on-initial-multiples) for attaining this order. For pairs the analogous inequality with exponent $`2`$ fails.

## 1. The theorem

For $`k`$ positive integers let

```math
H_k(x_1,\ldots,x_k)=\frac{\max_i x_i}{\gcd(x_1,\ldots,x_k)}.
```

For finitely supported nonnegative functions $`f_i`$ on the positive integers set

```math
G_{k,\beta}(f_1,\ldots,f_k)
  =\sum_{x_1,\ldots,x_k\ge1}
H_k(x_1,\ldots,x_k)^{-\beta}\prod_{i=1}^k f_i(x_i).
```

Tuples are ordered and repetitions are allowed. Write $`f^*(j)`$ for the values of $`f`$ in decreasing order, extended by zero.

**Theorem.** Suppose $`k\ge3`$ and $`0<\beta<k-1`$. Put $`p=k/(k-\beta)`$. Then

```math
G_{k,\beta}(f_1,\ldots,f_k)
  \ll_{k,\beta}\prod_{i=1}^k
  \left(\sum_{j\ge1}j^{k-1-\beta} f_i^*(j)^k\right)^{1/k}, \tag{2}
```

```math
G_{k,\beta}(f_1,\ldots,f_k)
  \ll_{\beta}\prod_{i=1}^k\|f_i\|_{\ell^p}. \tag{3}
```

Thus the constant in (3) is uniform in the tuple length. The expression for each factor in (2) is the Lorentz sequence quasi-norm with indices $`(p,k)`$ in the decreasing rearrangement convention. For equal inputs the estimate is sharp among rearrangement bounds. Indeed, placing the values in decreasing order on the positive integers gives

```math
G_{k,\beta}(f^*,\ldots,f^*)\ge
  \sum_{j\ge1} \big(j^k-(j-1)^k\big) j^{-\beta} f^*(j)^k
  \ge \sum_{j\ge1} j^{k-1-\beta} f^*(j)^k.
```

Here the tuples with maximum $`j`$ all have reduced height at most $`j`$. The choice $`k=3,\beta=1`$ in (3) gives (1).

## 2. An incidence estimate

Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. For a finite set $`S`$ of size $`n`$ and an integer $`M\ge1`$ put

```math
R_d=|S\cap d[2M]|\qquad(d\ge1).
```

We first prove, for every $`s>2`$,

```math
\sum_{d\ge1} R_d^s\ll_s(nM)^{s/2}. \tag{4}
```

Let $`q=s/(s-1)`$. The needed quadratic bound for every finitely supported nonnegative sequence $`a`$ is

```math
\sum_{d,e\ge1}\frac{\gcd(d,e)}{\sqrt{de}}a_d a_e
  \ll_s \|a\|_{\ell^q}^2. \tag{5}
```

We include the proof. For $`0<t\le1/\sqrt2`$ the matrix
$`T_t(i,j)=t^{|i-j|}`$ on nonnegative integer indices is a Gram matrix, using the vectors $`\sqrt{1-t^2}\sum_{\ell\ge0}t^\ell e_{i+\ell}`$ for orthonormal $`e_j`$. Its quadratic form on nonnegative $`b`$ with $`\|b\|_{\ell^q}=1`$ is at most

```math
1+C_s t^s. \tag{6}
```

Indeed let $`m=\max_i b_i`$ and $`u=1-m^q`$. The row sums give an upper bound $`(1+t)(1-t)^{-1}\|b\|_2^2`$. If $`u\ge u_0>0`$ then $`\|b\|_2^2\le m^{2-q}\le(1-u_0)^{(2-q)/q}<1`$, so the bound is at most one for small $`t`$. For the other $`t`$ increase $`C_s`$ after fixing $`u_0`$ depending only on $`s`$.

If $`u<u_0`$, separate one maximal entry. It contributes $`m^2\le1-u`$ on the diagonal. The tail quadratic form is at most $`6u^{2/q}\le u/2`$ by the row sums, $`\ell^q`$ domination of $`\ell^2`$, and the choice of $`u_0`$ sufficiently small. The two cross terms together cost at most

```math
2m\left(\frac{2t^s}{1-t^s}\right)^{1/s}u^{1/q}
  \le u/2+C_s t^s
```

by Hölder's and Young's inequalities. This proves (6).

The kernel in (5) is the product of $`T_{p^{-1/2}}(v_p(d),v_p(e))`$ over primes $`p`$, using prime exponents $`v_p`$. For finite supports only finitely many primes matter. The quadratic bounds multiply. In fact, slice by the first prime coordinate. Cauchy–Schwarz for the remaining product Gram matrix and induction bound the pairing of two slices by the remaining product of constants times their two $`\ell^q`$ norms. Apply (6) to the sequence of these norms, whose $`\ell^q`$ norm equals that of the full array. This proves (5) since $`\prod_p(1+C_s p^{-s/2})<\infty`$.

Now $`|d[2M]\cap e[2M]|=\lfloor 2M\gcd(d,e)/\max(d,e)\rfloor`$. Thus

```math
\left(\sum_d a_d R_d\right)^2
  \le n\sum_{d,e} a_d a_e |d[2M]\cap e[2M]|
  \ll_s nM\|a\|_{\ell^q}^2
```

by Cauchy–Schwarz over $`S`$ and (5). Duality gives (4).

## 3. Sets of different sizes

Let $`S_i`$ be finite nonempty sets of sizes $`n_i`$, let $`m=(\prod_i n_i)^{1/k}`$ and let $`n_*=\max_i n_i`$. We claim that for some $`c=c(k,\beta)>0`$,

```math
G_{k,\beta}(1_{S_1},\ldots,1_{S_k})
  \ll_{k,\beta} m^{k-\beta}(m/n_*)^c. \tag{7}
```

To see the extra decay when sizes differ, separate the tuples into dyadic scales $`M\le H_k<2M`$ for $`M=1,2,4,\ldots`$. At each scale we have both the trivial bound $`M^{-\beta}m^k`$ and the bound

```math
M^{-\beta}\sum_{d\ge1}\prod_{i=1}^k R_{i,d}
  \le M^{-\beta}\prod_{i=1}^k\left(\sum_d R_{i,d}^k\right)^{1/k},
  \qquad R_{i,d}=|S_i\cap d[2M]|.
```

Indeed every tuple at that scale appears for $`d`$ equal to its gcd. The trivial bound counts tuples directly, so it needs no bound on the number of common divisors.

Choose $`2<s<k`$ with $`k-\beta-s/2>0`$. For example in (1) take $`s=8/3`$. By (4) and $`R_{i,d}\le\min(n_i,2M)`$,

```math
\sum_d R_{i,d}^k\ll_{k,s}
(n_i M)^{s/2}\min(n_i,M)^{k-s}.
```

Put $`u=M/m`$, $`v=m/n_*`$, $`b=(k-s)/k`$. After dividing by $`m^{k-\beta}`$ the scale contribution is bounded up to constants by

```math
\min\left(u^{-\beta},
  u^{s/2-\beta}\left(\prod_i\min(1,M/n_i)\right)^b\right).
```

The product inside the parentheses is at most both $`u^k`$ and $`uv`$. Choose $`0<\varepsilon\le b`$ small enough that

```math
A=k-\beta-s/2-(k-1)\varepsilon>0.
```

Use the first bound to the power $`b-\varepsilon`$ and the second to the power $`\varepsilon`$. This leaves

```math
\min(u^{-\beta},u^A v^\varepsilon).
```

The dyadic sum splits at $`u=v^{-\varepsilon/(A+\beta)}`$, giving (7) with $`c=\beta\varepsilon/(A+\beta)`$. For (1) the choices $`s=8/3`$, $`\varepsilon=1/9`$ give $`A=4/9`$ and $`c=1/13`$.

## 4. Passing to weights

Split each support into rank blocks $`2^j,\ldots,2^{j+1}-1`$ in decreasing order of the corresponding function, starting with $`j=0`$. Bound each value by $`f_i^*(2^j)`$ on its block, filling out a final partial block with unused positive integers. Put

```math
a_{i,j}=2^{j/p}f_i^*(2^j).
```

In the expansion over blocks with indices $`j_1,\ldots,j_k`$ we have $`m/n_*\le2^{-(\max_i j_i-\min_i j_i)/k}`$. By (7) the sum is bounded up to constants by

```math
\sum_{j_1,\ldots,j_k\ge0}
2^{-(c/k)(\max_i j_i-\min_i j_i)}\prod_i a_{i,j_i}.
```

Fix all offsets $`j_i-\min_\ell j_\ell`$. Hölder in the remaining index bounds the sum of products by $`\prod_i\|a_i\|_{\ell^k}`$. For maximum offset $`h`$ there are at most $`(h+1)^k`$ choices, so the exponential decay suffices. For each $`j\ge1`$, use the preceding rank block to bound $`a_{i,j}^k`$ by a constant times its contribution to $`\sum_{\ell\ge1}\ell^{k-1-\beta} f_i^*(\ell)^k`$. The first entry handles $`j=0`$, proving (2). Likewise $`\|a_i\|_{\ell^k}\le\|a_i\|_{\ell^p}\ll_{k,\beta}\|f_i\|_{\ell^p}`$. This proves (3) for each fixed $`k`$.

To make the constant in (3) uniform, let $`r`$ be the smallest integer at least three with $`r>\beta+1`$ and let $`p_r=r/(r-\beta)`$. Normalize $`\|f_i\|_{\ell^p}=1`$, discarding the trivial zero case. For each $`r`$-element subset $`I`$ of the $`k`$ slots form the function

```math
F_I(x)= H_r((x_i)_{i\in I})^{-\beta}
\prod_{i\in I} f_i(x_i)^{p/p_r}
\prod_{i\notin I} f_i(x_i)^p.
```

Its sum over all $`x`$ is bounded by the constant for length $`r`$. The geometric mean of the $`F_I`$ dominates the original summand, since $`H_r((x_i)_{i\in I})\le H_k(x)`$ and $`p((r/k)/p_r+1-r/k)=1`$. Hölder gives (3) with the same constant as for $`r`$.

## 5. Concentration on initial multiples

For sets $`S`$ of size $`n`$ and fixed $`k,\beta`$ in the theorem, the following are equivalent along any sequence.

1. $`G_{k,\beta}(1_S,\ldots,1_S)\gg n^{k-\beta}`$.
2. There are fixed $`L<\infty`$, $`\delta>0`$ such that some positive integer $`d`$, which may depend on $`S`$, satisfies $`|S\cap d[Ln]|\ge\delta n`$.

Indeed the tuples in this row have reduced height at most $`Ln`$, proving the first assertion from the second. Conversely, §3 with equal sizes gives a bound for the contribution of a scale, divided by $`n^{k-\beta}`$, of

```math
\ll_{k,\beta}\min\big((n/M)^\beta,(M/n)^A\big)
```

with $`A>0`$. Thus a scale with $`M\asymp n`$ contributes a positive proportion, with constants depending also on the lower bound. At that scale (4) gives

```math
n^{k-\beta}\ll M^{-\beta}\sum_d R_d^k
  \ll M^{-\beta}(nM)^{s/2}(\max_d R_d)^{k-s}.
```

Since $`s<k`$, this forces $`\max_d R_d\gg n`$, proving the claim.

## 6. Endpoint examples

The upper endpoint $`\beta=k-1`$ fails even for $`S=[n]`$ and all functions equal to its indicator. For each $`2\le h\le n/2`$, fix the last reduced entry to be $`h`$ and choose the other $`k-1`$ entries in $`[h]`$ with gcd one. There are at least

```math
h^{k-1}\left(1-\sum_{j\ge2}j^{-2}\right)
```

choices by the union bound over common divisors, since $`k\ge3`$. Each such tuple gives $`\lfloor n/h\rfloor`$ distinct dilates of height $`h`$. Their total contribution is $`\gg n\log n`$, whereas either proposed right side at that endpoint is of order $`n`$. Above that endpoint even the diagonal gives $`n`$, whereas the right side of (2) would be $`o(n)`$.

For $`k=2`$, $`\beta=1`$ take $`D`$ to be the positive divisors of $`\prod_{p\le T}p^L`$ with $`L\ge 2\log_2 T`$ an integer. For $`1\le j\le T`$, the proportion of $`d\in D`$ with $`jd\in D`$ equals

```math
\prod_{p\le T}\left(1-\frac{v_p(j)}{L+1}\right)
  \ge 1-\frac{\log_2 T}{L+1}\ge\frac12.
```

The pairs $`(d,jd)`$ have reduced height $`j`$, so their contribution is $`\gg |D|\log T`$ as $`T`$ tends to infinity. This rules out (1) with two slots and right side $`C\sum_d f(d)^2`$.

## 7. Finite checks

Run the [finite checks](check_gcd.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_constant.py
python3 -IB check_gcd.py
```

The [constant check](check_constant.py) verifies the numerical bounds in [the explicit estimate](constant.md) by rational arithmetic. The second script checks 1,536 row intersections, then compares direct tuple counts to the row and Hölder bounds for 119,164 choices of three sets and a scale. It also checks rank blocks and rearrangement lower bounds on 48 weighted examples, 2,100 subset interpolation identities and inequalities, and the endpoint constructions on small inputs. All checks use integers or rational numbers. The second script illustrates the main arguments on finite examples.
