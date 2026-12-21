# The auxiliary primes and the tested incidence

[Statement](README.md) · [Normalization](normal.md) · [Transfer](transfer.md)

## 1. Products

Take a fixed positive integer $`r`$, put $`T_0=\lceil\log r\rceil+5`$ and write $`t(l)=\log\log l`$. For a large $`p\in\mathcal P`$ let $`h=\lfloor t(p)\rfloor`$. Split

```math
[h-T_0,h-T_0+1)
```

into $`r`$ equal consecutive half-open intervals. Let $`\mathcal Q_j`$ be the set of $`q\in\mathcal P`$ with $`t(q)`$ in the $`j`$-th interval and put $`H_j=\sum_{\mathcal Q_j}1/q`$. By Mertens' estimate and the finite reciprocal omission,

```math
H_j=1/r+o(1).
```

Use all products $`d=\prod_{j=1}^r q_j`$ with $`q_j\in\mathcal Q_j`$ and probabilities

```math
\pi_d=\frac{1}{d\prod_j H_j}.
```

Every factor is at least $`p^{c_r}`$ with $`c_r=\exp(-T_0-1)>0`$, and $`d\le p^{1/4}`$ since $`r\exp(1-T_0)<1/4`$. Constants below can depend on $`r`$.

Write $`\mathcal X,\mathcal Y`$ for the tested parts, as in [Normalization](normal.md). In this chapter and the two following ones, either part can be the first, denoted $`\mathcal X`$. Keep only $`x`$ equal at $`p`$. In $`\mathcal Y`$ use any profile restriction $`A`$ consisting of high labels at $`p`$, of mass $`\mu=\mu_y(A)`$. Put

```math
\Delta_p(A)=\Delta(\mathcal X\text{ equal at }p,A).
```

For a given $`d`$ impose the following additional tests.

* Require $`x,y`$ at or above threshold at each $`q\mid d`$.
* Require $`p\nmid v'_p`$ and $`q\nmid v'_q`$ for $`q\mid d`$ on the column.
* For each $`q\mid d`$ at the first sparse numerator $`n`$ and the column numerator $`\ell`$ require

```math
n\equiv (x/q^{k_q})\,\ell/v'_q\pmod q. \tag{3}
```

Use the original intervals, masks, and column conditions throughout. In the resulting triple count weight the column by its bit minus its mean given its real and finite horizontal data, with the chosen overall sign. Denote its limiting expectation by $`I_{p,d}(A)`$. We keep the distinct-center requirement. In fact the two tested labels belong to disjoint parts of one election.

## 2. Recovery of the discrepancy

For a single auxiliary prime and arbitrary $`A`$ we have

```math
\sum_d\pi_d d\,I_{p,d}(A)=\Delta_p(A)+o(1) \tag{4}
```

uniformly as $`p\to\infty`$. For any fixed $`r`$ there is the following stronger comparison. After excluding a set of $`\mathcal Y`$-profiles of arbitrarily small measure, for every $`A`$ in the remaining part and every sufficiently large $`p`$,

```math
\left|\sum_d\pi_d d\,I_{p,d}(A)-\Delta_p(A)\right|
  \le \gamma\mu/8+O_r(p^{-c_r}). \tag{5}
```

The constants can also use the fixed tests and $`\gamma`$.

Here are the details. The ordered sparse pair with one ordinary column has product intensity, including fixed sparse numerator residues with prescribed tests at each label. This follows from the [affine moments](../slope-colors/affine.md#1-statement) conditional on the ordinary observations, as in [the one-prime insertion](../phase-filter/high.md#3-summing-independent-numerator-tests). Using the centered bit gives a signed density bounded by a constant with respect to the raw product law. We can integrate out the second numerator, writing the reference law as the product of the two profile measures, Haar probability on the first numerator $`n`$ and the full ordinary column measure in the given windows. Include in the first profile all fixed residues of $`x/q^{k_q}`$ where integral. If these records were not included when taking the rectangle, use the refined measure here, pulling the first profile restrictions back unchanged. Indeed for each finite collection the retained numerator measure is dominated by the raw one, and the ordinary column intensity is the product on its coordinates. Refinement of the finite cylinders gives the bounded density on the stated product. The integral with no auxiliary conditions is $`\Delta_p(A)`$, since the part with the mean bit uses the unmarked formula. The signed density is independent of $`p`$ and the further restrictions.

Extend (3) to a residue prescription $`n\bmod q`$ everywhere, for example by prescribing zero when the right side is undefined. Put

```math
\Phi_h=\sum_d\pi_d d\prod_{q\mid d}1_{\text{prescription at }q}.
```

Given all coordinates except $`n`$, this function has mean one and second moment at most

```math
\prod_{j=1}^r(1+1/H_j). \tag{6}
```

Indeed it factors into $`r`$ independent sums, each the sum of the individual indicators divided by $`H_j`$. The same mean holds after fixing the numerator at any finite set of primes avoided by the block.

The exclusions in the first two bullets cost $`O_r(p^{-c_r})`$ by (2), the horizontal bound and the mean calculation for each $`d`$. For the remaining test approximate the signed density in $`L^2`$ by its conditional expectations on the other variables and the first finitely many numerator coordinates. For $`h`$ large enough the integral against $`\Phi_h-1`$ of this approximation is zero. Equation (6) bounds the error uniformly, giving (4). For (5) choose one such approximation with conditional $`L^2`$ error given the second profile at most $`\gamma/8`$ divided by the uniform norm bound for the test, outside a set of arbitrarily small measure. Apply Cauchy–Schwarz at each remaining profile. This proves (5) even on restrictions of very small mass.

All arguments on measurable profile parts can equivalently be made with cylinder approximation. We need only countably many parts. They may be realized at finite size by the diagonal procedure of [the rank argument](../prime-moving/ranks.md#1-choosing-two-parts), also for the conditional density tests. The bounded product estimates apply to the differences.

## 3. A mask loss

For the full election list use the mean loss

```math
D_d=\lim_N\frac1N\sum_{w\in W}\frac1w
\sum_{n\bmod w}(R_w(n)-R_w(dn)),
```

with $`R_w`$ the original retention in the normalized system. Take limits simultaneously at all fixed $`d`$. We have

```math
\sum_d\pi_d D_d=o(1). \tag{7}
```

Indeed the average law of $`dn`$ for Haar $`n`$ has density $`\sum_d\pi_d d\,1_{d\mid n}`$, weakly tending to one in $`L^2`$ by (6) with zero prescriptions. The mean retained numerator law has a limiting density bounded by one relative to Haar by the raw single bound. Test it against these fixed cylinder densities and then take the weak limit. Each loss is nonnegative by monotonicity of the election.
