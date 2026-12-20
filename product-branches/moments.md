# A projective moment calculation

[Statements](README.md) · [Counting branches](count.md)

## 1. Testing functions

Use any $`U`$ points from a collection as in (2). For every prime in the pools draw an independent uniform symbol $`\sigma_p\in\mathbb P^1(\mathbb F_p)`$. Write $`\mathbb E`$ for expectation on these symbols. For a nonzero integer point $`x`$ write $`F(x)`$ for the evaluation of a function $`F`$ of the symbols by using the direction of $`x/\gcd(x_1,x_2)`$ at each prime.

Pass to a subsequence so that $`[G]=\gamma\in[0,.4]`$. Suppose $`F`$ is a sum of functions each depending on primes whose product is at most $`\lesssim N^{(1.003-2\gamma)/2}`$. We claim

```math
\left|\sum_x F(x)\right|
  \lesssim (U N^{1.003-\gamma})^{1/2}
(\mathbb E|F|^2)^{1/2}.
\tag{6}
```

Indeed write $`F=\sum_{r} f_r`$ on the product probability space, where $`r`$ ranges over squarefree moduli and $`f_r`$ depends only on the primes dividing $`r`$, with mean zero separately in each such variable. One obtains $`f_r`$ by taking the constant or centered part in each variable. Only moduli in the indicated range occur. The summands are orthogonal, so

```math
\sum_r\frac{\|f_r\|_2^2}{\prod_{p\mid r}(p+1)}=\mathbb E|F|^2
```

with counting norms on the indicated projective spaces.

All primitive representatives $`w=x/\gcd(x_1,x_2)`$ are in an ellipse $`\|L'w\|_2\le1`$ with $`1/|\det L'|\lesssim N^{1.003-2\gamma}`$, taking $`L'`$ to be $`G L`$ times a sufficiently small subpower factor. On $`r\asymp R`$ apply [Rough Planes, Theorem 2](../rough-planes/README.md#1-results). The primes exceed all fixed powers of the logarithm, and $`\prod_{p\mid r}(p+1)\lesssim R`$. With the parameter of that theorem arbitrarily small, its squared norm bound on the representatives is

```math
\lesssim(R^2+N^{1.003-2\gamma})\mathbb E|F|^2.
```

This includes $`r=1`$. Summing dyadic ranges with a subpower loss suffices. Each representative is used $`\lesssim G`$ times, so Cauchy–Schwarz proves (6).

## 2. The choice of moment

Given $`0<u\le.001`$, take the greatest even integer $`l\le(1.003-2\gamma)/(2u)`$. If $`U\gtrsim N^{.62}`$, then

```math
(N^{1.003-\gamma}/U)^{1/l}
  \lesssim N^{.77u}.
\tag{7}
```

Indeed $`\ .383-\gamma\le .77\big((1.003-2\gamma)/2-.002\big)`$ throughout the range. In particular for $`F`$ a sum of terms using products of primes $`\lesssim N^u`$, (6) applies to $`F^l`$. With real $`F`$ this gives

```math
\left|U^{-1}\sum_x F(x)\right|^2
  \lesssim N^{.77u}(\mathbb E |F|^{2l})^{1/l}.
\tag{8}
```

## 3. Independent centered tests

For a fixed set $`J`$ sum over prime tuples $`\mathbf p=(p_i)_{i\in J}`$. Let $`h_{\mathbf p}`$ be any real function of their symbols, with zero permissible for unused tuples. Let $`g_{\mathbf p}`$ denote its part centered separately in all these variables. We will use

```math
\left(\mathbb E\left|\sum_{\mathbf p}g_{\mathbf p}\right|^{2l}\right)^{1/l}
  \ll_{l,|J|}
  \left(\mathbb E\left(\sum_{\mathbf p}|h_{\mathbf p}|^2\right)^l\right)^{1/l}.
\tag{9}
```

Here are details. Fix all colors but one. The sum grouped by primes of this color consists of independent centered variables. Subtracting an independent copy cannot decrease the $`2l`$-norm, by Jensen. In this difference we can insert independent random signs, one per prime. Splitting the difference by the triangle inequality bounds the norm by twice that for the original sum with signs inserted. Repeat one color at a time. Conditional on the symbols, the $`2l`$-norm in the signs is then bounded by a constant times $`(\sum_{\mathbf p}|g_{\mathbf p}|^2)^{1/2}`$. This follows by the scalar Khintchine inequality in the first color and the triangle inequality in $`L^l`$ for the resulting sum of squares, then induction on the other colors. Finally the vector $`(g_{\mathbf p})_{\mathbf p}`$ is obtained from $`(h_{\mathbf p})_{\mathbf p}`$ by applying $`I-\mathbb E_i`$ for each $`i\in J`$, where $`\mathbb E_i`$ averages the entire color. Each costs at most two in $`L^{2l}(\ell^2)`$, giving (9).
