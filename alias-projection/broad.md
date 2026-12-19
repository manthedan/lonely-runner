# Estimating the projected pairing

[Overview](README.md) · [Projection](incidence.md#3-integral-translations) · [The finite combinations](filter.md#3-truncating-real-scales)

## 1. The marker deviation

We quantify the tail step of [the broad residual estimate](../marked-profiles/broad.md#3-parallel-lines-on-a-good-frame). Let $`T_W^*`$ be the full count of columns in the horizontal box with $`|z|\le 4W`$. For ordinary-measurable complex weights of absolute value at most one on these columns write

```math
R_W=\frac1W\sum_i c_i(r_i-\mathbb E[r_i\mid\mathcal Z]).
```

Here $`r_i`$ is the bit on the indicated column, and $`\mathcal Z`$ includes the coefficient observations giving independence on each rational plane for nonproportional columns. All choices of columns are read from the ordinary data. The tests may include our restrictions on $`l`$ and on the units of $`v`$. We claim that there are ordinary bad events $`B_W`$ such that for $`\xi=1/(16D^2)`$,

```math
\begin{aligned}
  &\mathbb E[(T_W^*/W)1_{B_W}]\ll W^{-\xi},
    \qquad T_W^*/W\ll W^{(D-1)\xi}\quad\text{off }B_W,\\
  &\Pr\!\left(|R_W|>W^{-1/(4D)}\mid\mathcal Z\right)
    \le \exp(-W^{1/(4D)})\quad\text{off }B_W
\end{aligned} \tag{9}
```

for sufficiently large $`W`$, uniformly in the weights.

Indeed use the short-vector event and both bounds for $`T_W^*`$ in [the frame estimate](../marked-profiles/broad.md#2-removing-short-vectors). Off that event, the columns can be partitioned into $`O(W^{1-1/D+D\xi})`$ parallel lines of length at most $`O(W^{1/D+\xi})`$ in number of points. On each such line except possibly one through the origin the summands are conditionally independent by [the plane law](../plane-colors/limits.md#2-passing-to-the-conditional-law). The exceptional line contributes $`o(W^{-1/(4D)})`$ after normalization. If the event in (9) holds, some other line has unnormalized sum of magnitude at least a fixed constant times $`W^{3/(4D)-D\xi}`$. Apply the exponential bound for independent centered bounded variables to the real and imaginary parts separately. The power in the exponential saving is

```math
1/(2D)-(2D+1)\xi>1/(4D).
```

A union bound proves (9). No independence between different parallel lines is used.

## 2. A single tensor of tests

Consider two vectors $`a,b`$ of sparse affine counts, allowing an auxiliary coefficient Hilbert space and summing over its common coordinates in $`Q(a,b)`$ of (2)–(3). They do not vary with the chosen column. Suppose each is a finite linear combination of counts at positive rational dilations and rational shifts, with the same original bounded intervals and elections as in the theorem. Write $`A_a,A_b`$ for the respective sums of coefficient norms. Then

```math
\mathbb E[|Q(a,b)|\mid\mathcal Z]\le2\|a\|\|b\|,
  \qquad \|Q(a,b)\|_{5/4}\ll A_a A_b. \tag{10}
```

For the second estimate each count has ordinary marginal at uniform time, so has uniformly bounded $`L^{5/2}`$ norm by the [distinct-center bound](../ratio-root/unequal.md#1-statement) with $`\epsilon=1/4`$. Each common-center term is bounded by the product of the two uncentered counts. Expand the finite combinations and use Hölder and the triangle inequality. This needs no uniform bound on the number of affine copies in their joint limiting law.

By (9)–(10), with an absolute $`c>0`$ for all sufficiently large $`W`$,

```math
|\mathbb E[R_W Q(a,b)]|\ll
W^{-\xi}\|a\|\|b\|+\exp(-c W^{1/(4D)}) A_a A_b. \tag{11}
```

Indeed use the conditional bound on the ordinary bad event and where the deviation is small. On the remainder use the $`L^{5/4}`$ bound and the polynomial bound for $`T_W^*/W`$. This is the step allowing a large sum of coefficient norms.

## 3. Summing in the real variable

Put $`F(z)=(\Pi H'f)(z)`$ and $`G(z)=(\Pi H'g)(z)`$, with the finite combination of (8). By (5) these are sums of ordinary averages of fixed shifted sparse counts with coefficient factors containing $`\gamma(qz)`$, where $`\gamma`$ is the given smooth marker factor. There is no dependence on the shift $`\tau`$ in (3). Pass to the expectation over the columns with measure $`dz`$ by using the weight $`1/|z|`$ per column. We can replace $`r-\bar r`$ by $`r-\mathbb E[r\mid\mathcal Z]`$ at each such column since (2) gives conditional mean zero for $`Q`$. All finite sums are integrable by the first estimate of (10) and the full column intensity, including after conditioning on the ordinary data.

Split each sign of $`z`$ into dyadic bands $`W\le|z|<2W`$. Only

```math
P^{M/2}\ll W\ll P^{3M/2}
```

are used by (8) and the original supports. On one band write $`z=\pm W e^t`$ and expand $`F(z),G(z)`$ as Fourier series on $`-1\le t\le2`$ after multiplying by a smooth cutoff supported in the interior and equal to one on $`[0,\log 2]`$. Denote the vector coefficients by $`a_j,b_j`$ respectively. We have

```math
\begin{aligned}
  \sum_j (\|a_j\|+\|b_j\|)&\ll_M 1,\\
  \sum_j (A_{a_j}+A_{b_j})&\le \exp(O_M(P^3)).
\end{aligned} \tag{12}
```

For the first bound, $`\Pi H'`$ has bounded operator norm and commutes with real translations in $`\log |z|`$. Thus for $`F,G`$ the squared norms over the whole line of the functions and their first derivatives are bounded using the same norms of the original marker factors. The bound follows by Parseval and Cauchy–Schwarz with $`\sum (1+j^2)^{-1}<\infty`$, including the fixed cutoff. For the second bound apply the same argument to each translated factor $`\gamma(qz)`$ separately and use (8), noting that each average in (5) has coefficient sum one.

Each pair of Fourier coefficients uses (11), since $`W/|z|`$ times the corresponding phase and indicator of the tested columns has modulus at most one. The series can be integrated termwise by the first estimates of (10) and (12). Summing gives a bound per band of

```math
O_M(W^{-\xi})+
  \exp(O_M(P^3)-cW^{1/(4D)}).
```

Since $`M\ge200D^2`$, summing over the dyadic bands and both signs gives $`O_M(P^{-1/10})`$. This proves the required bound on $`\langle C_S \Pi H'f,\Pi H'g\rangle`$ and finishes [the estimate](README.md#1-the-estimate).
