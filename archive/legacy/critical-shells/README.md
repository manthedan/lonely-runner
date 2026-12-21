# A height cutoff for adelic convolutions in dimension $`k-1`$

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For three functions on the two-dimensional adeles, the reciprocal-height estimate for dependent triples loses at most a power of the logarithm of the height cutoff. The same holds with $`k`$ functions in dimension $`k-1`$. The unrestricted sum [already diverges on a box](../endpoint-shells/README.md#3-divergence-below-the-threshold) in these dimensions. We prove the bound for the larger weight given by the reciprocal geometric mean of the coefficients.

## 1. The theorem

Take $`k\ge3`$, $`d=k-1`$, $`q=k/(k-1)`$ and $`r\ge0`$. Use $`G=\mathbb A^d\times\mathbb Q^r`$ with Lebesgue measure at infinity, measure one for $`\mathbb Z_p`$ at each finite prime and counting measure on $`\mathbb Q^r`$. For each ordered tuple of $`k`$ positive integers assign any signs to its entries, giving one representative $`a`$. Put

```math
H(a)=\max_i|a_i|,\qquad
T_a(f_1,\ldots,f_k)
  =\int_{G^{k-1}}\prod_{i=1}^k f_i(x_i)\,dx_1\cdots dx_{k-1},
  \qquad x_k=-\frac1{a_k}\sum_{i<k}a_i x_i.
```

The normalization is independent of the variable solved for by the product formula.

**Theorem.** Let $`\mathcal P`$ be a finite set of primes. For nonnegative $`f_i\in L^q(G)`$ we have

```math
\sum_{a:\ p\mid \prod_i a_i\ \Longrightarrow\ p\in\mathcal P}
  \frac{T_a(f_1,\ldots,f_k)}{|\prod_i a_i|^{1/k}}
  \le \prod_{p\in\mathcal P}(1+C_k/p)
\prod_i\|f_i\|_q. \tag{1}
```

There is no primitivity restriction in (1). In particular for $`M\ge1`$,

```math
\sum_{\substack{H(a)\le M\\ \gcd(a)=1}}\frac{T_a(f_1,\ldots,f_k)}{H(a)}
  \ll_k (\log(2M))^{C_k}\prod_i\|f_i\|_q. \tag{2}
```

All constants are uniform in the rational layers and the sign choices. We allow $`C_k`$ to increase at each use.

To obtain (2) use $`\mathcal P=\{p:p\le M\}`$ and $`|\prod_i a_i|^{1/k}\le H(a)`$. For $`M\ge2`$, putting $`s=1+1/\log M`$ gives

```math
\sum_{p\le M}\frac1p
  \le e\sum_p p^{-s}\le e\log\zeta(s)\le e\log(1+\log M)
```

by the Euler product and the integral test.

**All smaller dimensions and shifts.** For $`1\le d\le k-1`$ the [general cutoff theorem](smaller.md) permits any translated relation $`\sum_i a_i x_i=b(a)`$, with a different right side for each tuple. In this range (1) holds with exponent $`1-d/k`$ in place of $`1/k`$. For the reciprocal-height sum in (2) we obtain

```math
\sum_{\substack{H(a)\le M\\ \gcd(a)=1}}
  \frac{T_{a,b}(f_1,\ldots,f_k)}{H(a)}
  \ll_k M^{k-1-d}(\log(2M))^{C_k}\prod_i\|f_i\|_q.
```

The power of $`M`$ agrees with the lower bound on a box. The proof uses (1) at $`k=d+1`$ and a separate [dimension-one argument](line.md) with three functions, then averages over subsets of the positions.

The [local estimate](local.md) places the nonsummable part of the Fourier shell error entirely in a positive translation of the shell index. In §2 we bound the resulting one-sided sums and in §3 we assemble the estimates at different primes.

## 2. A sum of positive translations

Fix $`p`$, $`\lambda=p^{-1/k}`$ and use the shift $`(Sh)_j=h_{j+1}`$ on $`\mathbb Z`$. For the constant $`C`$ of [the local estimate (3)](local.md), put

```math
A_p=\left(\sum_{m\ge0}\lambda^m S^m\right)(I+C\lambda S)
  = I+(1+C)\sum_{m\ge1}\lambda^m S^m.
```

The coefficient of the identity is exactly one. We claim

```math
\|A_p h\|_k\le(1+C_k/p)\|h\|_q. \tag{6}
```

By positivity take $`h\ge0`$ with $`\|h\|_q=1`$. The tail operator $`A_p-I`$ has $`\ell^k`$ norm at most $`C_k\lambda`$ by the triangle inequality since $`\lambda\le2^{-1/k}`$. It suffices to prove (6) for sufficiently small $`\lambda`$ depending on $`k`$, with the remaining finitely many primes covered by increasing the constant.

Translate so that $`h_0`$ is a maximum, and write $`b=1-h_0^q`$. For any fixed $`\epsilon>0`$ the case $`b\ge\epsilon`$ follows for small enough $`\lambda`$ from

```math
\|A_p h\|_k\le(1+C_k\lambda)\|h\|_k
  \le(1+C_k\lambda)(1-b)^{(k-2)/k}.
```

For $`b<\epsilon`$, the contribution from $`A_p-I`$ at zero is $`O_k(\lambda b^{1/q})`$, since it only sees nonzero indices. Off zero we have $`\ell^k`$ norm $`O_k(b^{1/q}+\lambda)`$ for $`A_p h`$. Therefore

```math
\begin{aligned}
  \|A_p h\|_k^k
  &\le (1-b)^{k-1}
    +C_k\left(\lambda b^{1/q}+b^{k-1}+\lambda^k\right)\\
  &\le 1+C'_k\lambda^k.
\end{aligned}
```

In the last step take $`\epsilon`$ small enough in terms of $`k`$ and use Young's inequality $`C_k\lambda b^{1/q}\le b/2+C'_k\lambda^k`$. This proves (6).

On $`\mathbb Z^{\mathcal P}`$ take the product of the operators $`A_p`$, each acting in its own coordinate. It has $`\ell^q`$ to $`\ell^k`$ norm at most the product of the bounds (6). Indeed after each new coordinate is treated, its new $`\ell^k`$ norm can be moved outside the remaining $`\ell^q`$ norms by Minkowski since $`k>q`$.

## 3. Assembly

Start with $`r=0`$ and a finite subfamily from (1). Use the nonnegative simple inputs of [the successive rearrangement proof](../adelic-triples/README.md#3-successive-rearrangements). At any finite prime outside $`\mathcal P`$ the coefficients are units. The local integral at such a prime is bounded by the product of the $`L^q`$ norms by Young's convolution inequality after rescaling by the units. Thus we may take the $`L^q`$ norm of each input over these places first, pointwise in the remaining variables. Only finitely many operations are needed since all other factors are unit box indicators.

At $`p\in\mathcal P`$ use [inequality (6) at one place](../adelic-triples/README.md#2-one-place). For each current section $`f`$ in the $`p`$-variable replace its rearranged Fourier shells $`\Phi_p f`$ by $`(I+C\lambda_p S)\psi`$, with $`\lambda_p=p^{-1/k}`$ and $`\psi`$ from [the local lemma](local.md). Expand the nonnegative terms and iterate over the primes, taking the $`\psi`$ functions as inputs at the next step. These functions are defined on the full index sets before any shifted evaluation. They depend only on the current sections. As in [the endpoint calculation](../endpoint-shells/README.md#2-the-endpoint-argument) this is measurable, since for fixed old integer indices only finitely many section types occur and we use a common finite interval partition for each type.

Take the real $`L^q`$ norms last to obtain nonnegative functions $`g_i(j,t)`$ on $`\mathbb Z^{\mathcal P}`$ times the product of the shell intervals. The local norm bound (3) gives

```math
\|g_i\|_{L^k_t\ell^q_j}
  \le\prod_{p\in\mathcal P}(1+C/p)\|f_i\|_q. \tag{7}
```

Indeed at each prime the new $`L^k_{t_p}`$ norm can be moved outside the $`\ell^q`$ norms in the old indices and the $`L^q`$ norms in the remaining physical variables by Minkowski.

Write $`m_i=(v_p(a_i))_{p\in\mathcal P}`$ and use $`S_p`$ for the shift in coordinate $`p`$. By [the real-place estimate](../adelic-triples/README.md#2-one-place) with its Hausdorff–Young constant bounded by one, all dilation factors cancel by the product formula, leaving

```math
T_a\le\int_t\sum_j\prod_i
  \left[\left(\prod_{p\in\mathcal P}(I+C\lambda_p S_p)\right)
  g_i\right] (j+m_i,t)\,dt. \tag{8}
```

The valuation vectors determine the absolute tuple, which has a single sign assignment. Multiply (8) by $`\prod_{p,i}\lambda_p^{v_p(a_i)}`$ and sum, extending the right side to independent choices of all $`m_i`$ with nonnegative integer entries. By Tonelli the resulting upper bound is

```math
\int_t\sum_j\prod_i
  \left[\left(\prod_{p\in\mathcal P} A_p\right)
  g_i\right] (j,t)\,dt.
```

Apply Hölder in $`(j,t)`$, the product bound of §2 at each $`t`$, and (7). This proves (1) for the finite subfamily after enlarging $`C_k`$. The case $`\mathcal P=\varnothing`$ uses just Young's inequality.

Pass to general inputs by approximation and Fatou, and then exhaust the tuples. For $`r>0`$ sum the layer indices first, bounding their contribution at fixed adelic variables by the product of the $`\ell^q`$ norms of the sections. This follows by Hölder on the layer relation as in [the earlier transfer proof](../adelic-triples/README.md#4-arithmetic-summation). This completes the proof.

## 4. Application and checks

[Dependent triples in two horizontal dimensions](plane.md) gives a height cutoff, a bound for capped counts, and a tail estimate for the number of winners after election at common centers.

Run the [finite checks](check_critical.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_critical.py
python3 -IB check_smaller.py
```

They test 7,168 one-sided overlaps and 1,215 operator examples, sum 390,625 terms in valuation expansions and check primitive relations on 8,640 triples with independent pairs in the plane. The [second script](check_smaller.py) checks 4,225 power comparisons, 4,000 section variances and 570 pairs of exponents in the subset argument. These are finite diagnostics. The proof does not rely on them.
