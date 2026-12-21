# The dimension threshold for reciprocal-height averages

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove the missing endpoint of the [adelic convolution inequality](../adelic-triples/README.md). With $`k`$ functions the sum is bounded exactly in dimensions $`d\ge k`$. For three functions the endpoint is dimension three. It gives a uniform quadratic bound on the number of dependent triples in the limiting progression lattice, down to that dimension.

## 1. The theorem

Take integers $`k\ge3`$, $`d\ge1`$, $`r\ge0`$ and put $`q=k/(k-1)`$. Use the group $`G=\mathbb A^d\times\mathbb Q^r`$ with product Haar measure on the adeles, normalized by Lebesgue measure at infinity and measure one on $`\mathbb Z_p`$ at each finite prime, and counting measure on $`\mathbb Q^r`$.

For each ordered primitive tuple of $`k`$ positive integers choose a signed representative $`a=(a_1,\ldots,a_k)`$, assigning a sign to each of its entries. Write

```math
H(a)=\max_i |a_i|,\qquad
T_a(f_1,\ldots,f_k)=
  \int_{G^{k-1}}\prod_{i=1}^k f_i(x_i)\,dx_1\cdots dx_{k-1},
  \qquad x_k=-\sum_{i<k}(a_i/a_k)x_i.
```

The normalization is independent of the coordinate solved for, by Haar invariance under nonzero rational dilation.

**Theorem.** For $`d\ge k`$ and nonnegative $`f_i\in L^q(G)`$,

```math
\sum_a\frac{T_a(f_1,\ldots,f_k)}{H(a)}
  \le C_{k,d}\prod_{i=1}^k\|f_i\|_q. \tag{1}
```

The constant is independent of $`r`$ and of the signs. For $`d<k`$ the sum can be infinite on an indicator of finite measure, for any choices of signs.

For $`d>k`$ the result is in the [adelic transfer theorem](../adelic-triples/README.md#1-a-transfer-principle), with explicit estimates including exponential decay for fixed $`k`$ and large $`d`$. We give a finite constant at $`d=k`$ without attempting to optimize it. The endpoint argument uses the specific reciprocal-height weight.

**Application to a progression lattice.** In [the dependent triple theorem](../adelic-triples/dependent.md#1-statement), one may take $`d=3`$ with $`C_d=C_{3,3}`$ from (1). In particular, for three selections of sizes asymptotic to $`m_i N`$ in the sense of limiting ratios, the expected number of ordered triples in the limiting law with independent pairs but joint rank two and errors in $`[-K,K]`$ is at most

```math
16K^2 C_{3,3}\,(m_1m_2m_3)^{2/3}. \tag{2}
```

Use $`12`$ in place of $`16`$ for positive speeds. Indeed [the argument for a fixed relation](../adelic-triples/dependent.md#3-a-fixed-relation) uses only pair intensity, valid in dimension three, and (1). The same extensions to elections, rational denominators and increasing exhaustion hold. The masses $`m_i`$ refer to the selections before any further deletions.

## 2. The endpoint argument

Set $`d=k`$. At the finite prime $`p`$ the optimal order of the local mixed norm loss in [the sharper Fourier bound](../adelic-triples/sharper.md#5-order-in-q) is $`1/p`$. Multiplying these positive losses would not give a finite constant. We use two facts.

* [The local calculation](local.md) separates the part of the error arising from adjacent shells. It gives a pointwise upper bound by a function of controlled norm together with two small translates in the shell index. The remaining norm losses are summable over the primes.
* [The arithmetic estimate](arithmetic.md) proves that the reciprocal-height form on positive rationals remains bounded when each function is first summed over the rational dilations produced by those translates. The coefficients of the dilations are not summable, so this requires counting the possible dilations at each height.

We give the passage from these estimates to (1) in detail. First take $`r=0`$ and a finite family of tuples. Take simple nonnegative inputs as in [the successive rearrangement argument](../adelic-triples/README.md#3-successive-rearrangements) and a finite set $`S`$ of primes covering their finite-place dependence and all prime divisors of the tuples. Outside $`S`$ the finite factors are unit box indicators and all coefficients are units.

Put $`\delta=1/(100k^2)`$, and take a common $`C=C(k)\ge1`$ in [the pointwise majorant (3)](local.md). For fixed $`p`$ set

```math
\lambda_p=C p^{-1+\delta},\qquad
\varepsilon_p=C p^{-1-\delta},\qquad
b_p(0)=1,\quad b_p(1)=b_p(-1)=\lambda_p.
```

For each $`p\in S`$ perform the local Fourier and shell rearrangement calculation [(6) of the earlier proof](../adelic-triples/README.md#2-one-place). On its right side replace each factor

```math
\Phi_p f_i(j_p+v_p(a_i),t_p)
  \quad\text{by}\quad
\sum_{e=-1}^1 b_p(e)\psi_i(j_p+v_p(a_i)+e,t_p).
```

Here $`f_i`$ denotes the current section in the $`p`$-variable, and we use a majorant chosen for that section alone. The input to the next prime is the function $`\psi_i`$ evaluated at the newly indicated indices, with previous parameters and remaining physical variables retained. All terms are nonnegative, so expand the choices of shifts and proceed one prime at a time.

These operations define one transformed function per input, on the full index sets, before evaluating at any translated index. The choices are measurable. For fixed old integer indices there are finitely many section types in the other physical variables and old interval parameters. For each type use the finite interval partition at the end of [the local proof](local.md#2-recovering-a-pointwise-majorant). This preserves the asserted simplicity at fixed integer indices, and there are only countably many such indices.

Let $`g_i(j,t)`$ be the real $`L^q`$ norm of the final transformed section, with $`j\in\mathbb Z^S`$ and $`t=(t_p)_{p\in S}`$ in the product of the corresponding shell intervals. By [the same mixed norm argument](../adelic-triples/README.md#3-successive-rearrangements),

```math
\|g_i\|_{L^k_t(\ell^q_j)}
  \le\prod_{p\in S}(1+\varepsilon_p)\|f_i\|_q.
\tag{7}
```

Indeed each local bound controls the mixed norm of $`\psi_i`$ itself. As one adds a prime, moving the new $`L^k_{t_p}`$ norm outwards through the old $`\ell^q`$ indices and remaining physical $`L^q`$ variables costs at most one by Minkowski. These bounds refer to the functions **before** applying the translates.

Write $`v_i=(v_p(a_i))_{p\in S}`$. Applying [the real-place bound](../adelic-triples/README.md#2-one-place) last and using the product formula gives, with $`R_k=q^{(k-1)/2}/\sqrt{k}`$,

```math
T_a\le R_k^d\int_t\sum_j\prod_i
  \left(\sum_{e\in\{-1,0,1\}^S}
  \Big(\prod_{p\in S} b_p(e_p)\Big)
g_i(j+v_i+e,t)\right)dt. \tag{8}
```

Identify $`j`$ with $`r_j=\prod_{p\in S}p^{j_p}`$ and write $`h_i(r_j)=g_i(j,t)`$ at fixed $`t`$, extended by zero elsewhere on the positive rationals. For each $`e`$ the coefficient in parentheses is $`A(r_e)`$ from [the arithmetic lemma](arithmetic.md). Thus the expression in parentheses for $`i`$ is bounded by

```math
(\mathcal A h_i)(r_j|a_i|).
```

The map $`(a,j)\mapsto(r_j|a_i|)_{i=1}^k`$ is injective because the absolute tuple is primitive and has only one assigned sign pattern. Its image has reduced height $`H(a)`$. Multiply (8) by $`1/H(a)`$ and sum. The arithmetic lemma bounds the resulting integrand up to a constant depending only on $`k`$ by $`\prod_i\|h_i\|_q`$. Integrate using Hölder and (7). The product of $`1+\varepsilon_p`$ converges, giving a uniform bound over finite families and the indicated simple inputs.

Pass to general nonnegative functions by approximation and Fatou, and then exhaust the tuples. For nonzero $`r`$ apply Hölder on the rational layers exactly as in [the earlier transfer argument](../adelic-triples/README.md#4-arithmetic-summation). This proves (1).

## 3. Divergence below the threshold

Take each input to be the indicator of

```math
[-1,1]^d\times\widehat{\mathbb Z}^{\,d}
\times\{0\}.
```

Use primitive tuples whose absolute entries all lie in $`(M,2M]`$, with $`M`$ a large power of two. There are $`\gg_k M^k`$ such tuples. Indeed at most $`\sum_{n=2}^{2M} (M/n+1)^k`$ are nonprimitive, which is at most $`M^k\sum_{n\ge2} n^{-k}+O_k(M^{k-1})`$ by expansion.

At infinity take every free real variable in $`[-1/(2k),1/(2k)]^d`$, so the solved variable is in the required box. At the finite places the other $`k-1`$ terms must sum to zero modulo $`|a_k|`$ in every coordinate, a condition of probability $`|a_k|^{-d}`$ by primitivity. Thus $`T_a\gg_{k,d} M^{-d}`$. Each dyadic block contributes $`\gg_{k,d}M^{k-1-d}`$, proving divergence for $`d<k`$.

## 4. Checks

Run the [finite check](check_endpoint.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_endpoint.py
```

It tests 10,230 adjacent shell comparisons and 1,000 sets of arithmetic exponents. On 76,608 rational tuples it checks the row sum identity at 12 choices of tuple length and height cutoff combined. It also tests 2,064 signed congruences from the divergence argument. These are finite diagnostics. The proof does not rely on them.
