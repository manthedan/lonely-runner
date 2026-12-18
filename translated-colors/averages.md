# Bilinear increments with either variable longer

[Main results and proof index](README.md)

This is the only use of quantitative concatenation in the argument. We use [Kravitz, Kuca and Leng, Corollary 6.3](https://arxiv.org/pdf/2407.08636#page=45). Their corollary applies to finite multisets in integer intervals. In particular our application does not require the averaging range to be a fixed power of the length of the color table.

## 1. A one-dimensional estimate

Let $`f=f_N:\mathbb Z\to\mathbb C`$ be bounded by one, supported in $`[-C N,C N]`$ with $`C`$ fixed. Assume its zero extension to a prime cyclic group of any sufficiently large constant times $`N`$ has $`U^l`$ norm tending to zero for each fixed $`l\ge2`$. Here the prime may be chosen between $`C' N`$ and $`2C'N`$ for any sufficiently large fixed $`C'`$. The residuals of [the color decomposition](../ray-colors/colors.md#2-approximation-on-the-box) in one variable have this property after scaling by a fixed constant, by the cyclic inverse argument there.

For finite nonempty multisets $`D_1,\ldots,D_s`$ in the integers put

```math
{\mathcal{B}}(f;D_1,\ldots,D_s)=
  \frac1N\sum_{x\in\mathbb Z}
\mathbb E_{t_j^0,t_j^1\in D_j}
\prod_{\alpha\in\{0,1\}^s}
\mathcal C^{|\alpha|} f\left(x+\sum_j t_j^{\alpha_j}\right),
```

with $`\mathcal C`$ denoting complex conjugation. The two samples at every index are independent draws with multiplicities. This is the $`2^s`$ power of the unnormalized box norm divided by $`N`$. For each fixed $`x`$ the expectation is nonnegative by taking the last pair of averages as a squared modulus. The whole expression is $`O_C(1)`$ by summing just the absolute value at a single vertex.

Suppose $`Q,M\to\infty`$ and $`QM\asymp N`$. Take $`a`$ uniformly distributed on the full integer box $`[-Q,Q]^h`$, $`h`$ fixed. For $`1\le j\le s`$ let

```math
d_j(a)=\ell_j(a)+c_{j,N},
```

where $`\ell_j`$ is a fixed nonzero integral linear form and $`c_{j,N}\in\mathbb Z`$ has size $`O(Q)`$. The forms can coincide. With $`[T]_\pm=[-T,T]\cap\mathbb Z`$, we claim

```math
\mathbb E_a {\mathcal{B}}\big(f;(d_j(a)[M]_\pm)_{j=1}^s\big)=o(1). \tag{1}
```

All dimensions, coefficients of the linear forms and comparison constants are fixed. Taking fixed constant multiples of $`Q,M`$ is allowed.

### When $`M\gg Q`$

For every $`j`$, $`d_j(a)`$ has point masses $`O(1/Q)`$ by solving in a coordinate with nonzero coefficient. Suppose (1) fails along a subsequence. Apply the cited Corollary 6.3 with indexing set the $`a`$ box and integer dimension one. Translate the support of $`f`$ into $`[1,N']`$ for $`N'\asymp N`$ and take a sufficiently large fixed bound $`A`$ on the direction sizes in units of $`N'`$. These operations change the normalizing factor by at most a fixed ratio. The corollary gives $`t=2^s`$ independent samples $`a_1,\ldots,a_t`$ for which the **average** of the new normalized box quantities is bounded below by a positive constant. Their directions are all the multisets

```math
d_j(a_i)[M]_\pm-d_j(a_{i'})[M]_\pm,
  \qquad 1\le j\le s,\quad i<i'.
```

Outside arbitrarily small probability each sampled integer has magnitude comparable to $`Q`$, and each of the indicated pairs has bounded gcd. Indeed the small values are controlled by the atom bound. For nonzero values, the chance of a common divisor above $`B`$ is $`O(\sum_{b>B} b^{-2})`$ by independence and counting multiples in an interval of size $`O(Q)`$. All constants here may depend on the allowed exception probability.

For such samples each new direction has point probabilities $`O(1/N)`$. In fact for the difference of progressions with steps $`d,d'`$, the solutions of $`d u-d' v=n`$ in $`[M]_\pm^2`$ number $`O(1+M/Q)`$ by the primitive solution direction. Divide by $`(2\lfloor M\rfloor+1)^2`$ and use $`M\gg Q`$. Thus the new directions are supported in a fixed multiple of $`[-N,N]`$ and have bounded densities at this scale.

Every box quantity with a fixed number $`r`$ of directions of these sizes and densities tends to zero uniformly. Embed it in a prime cyclic group as above with room for the support and every vertex sum, using the base variable at the all-zero vertex and the independent differences of the two samples. The normalization changes by a bounded factor. Each difference density relative to uniform measure is bounded, with additive Fourier coefficients of total absolute sum $`O(1)`$ by Parseval applied to the original direction density. After expanding the difference densities, move each character to two vertices using their difference. The multilinear Gowers inequality bounds each term by $`\|f\|_{U^r}^{2^r}`$ if $`r\ge2`$, since linear phases preserve these norms. For $`r=1`$ use $`\|f\|_{U^2}`$ to bound each Fourier coefficient instead. The bounded exceptional contribution can be made arbitrarily small. This contradicts the lower bound from the corollary.

### When $`Q\ge M`$

First rebase at the all-zero vertex. The integer differences $`n_j`$ of the two samples from $`[M]_\pm`$ have independent laws, supported on $`[2M]_\pm`$ with largest atom $`O(1/M)`$. For fixed $`n=(n_j)`$ the expression to average is

```math
\frac1N\sum_x\mathbb E_{a\in[Q]_\pm^h}
f(x)\prod_{\varnothing\ne S\subseteq[s]}
\mathcal C^{|S|} f\left(x+\sum_{j\in S}n_j d_j(a)\right). \tag{2}
```

For each nonempty $`S`$ choose a coordinate $`i(S)`$ so that

```math
e_S(n)=\sum_{j\in S} n_j\ell_j(e_{i(S)})
```

is a nonzero linear form of $`n`$, where $`e_i`$ are standard unit vectors. For a parameter $`0<\gamma<1`$ shift $`(x,a)`$ by

```math
t(e_S(n),-e_{i(S)}),\qquad t\in[\gamma Q]_\pm.
```

This fixes the argument at $`S`$ and translates the distinguished argument $`x`$ by $`t e_S(n)`$.

Apply Cauchy–Schwarz successively to remove the nonempty-subset factors, in any fixed order. At each step average over the corresponding shifts before squaring. Each copy of the factor being removed, including its earlier translates, is invariant under that shift, so one can drop those copies when squaring the inner average. Expand the square with two independent samples for this new direction. For clarity one can take the outer $`x`$ domain to be $`[-C_1 N,C_1 N]`$ with $`C_1`$ fixed sufficiently large. Returning the translated ranges of $`(x,a)`$ to the original ranges at each step costs $`O(\gamma)`$ in normalized absolute value, since the shifts are $`O(\gamma N)`$ and $`O(\gamma Q)`$ respectively. There are a bounded number of steps. At the end the $`a`$ variable drops out and enlarging the $`x`$ sum is allowed by pointwise nonnegativity. Consequently the absolute value of (2) raised to the power $`2^{2^s-1}`$ is at most

```math
C_2 {\mathcal{B}}\big(f;(e_S(n)[\gamma Q]_\pm)_{\varnothing\ne S\subseteq[s]}\big)
  +O(\gamma),
```

where constants are independent of $`\gamma`$. The law of $`n`$ is dominated by a fixed multiple of the uniform law on the full box $`[2M]_\pm^s`$. The first case now applies to the nonnegative right-hand box quantities with the roles reversed, since $`\gamma Q\gg_\gamma 2M`$ and $`2M\gamma Q\asymp_\gamma N`$. Let $`\gamma`$ decrease to zero after taking the limit. This proves (1).
