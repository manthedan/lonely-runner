# Sampling at rates that depend on speed

[Main results and proof index](README.md)

We need to avoid ordinary centers in a prescribed interval of rescaled time. Individual root intensity on a compact speed interval is bounded, but the bound need not be uniform as that interval grows. We therefore sample the faster roots at a lower rate. This chapter verifies the use of [predictable recovery after sampling](../forecast/strict-sparse.md#1-statement-for-processes) at this variable rate.

## 1. The process and the kernel

Let $`R`$ be the limiting process of the fixed low-energy list $`W`$ of [Sparse prediction](../sparse-prediction/README.md#3-the-conclusion). Its speed variable is $`x\in(0,\infty)`$ and the finite coordinate of each root belongs to $`\mathbb A_f`$. Given $`R`$, independently retain each root with probability $`u(x)`$, and group retained roots at common times as usual. Write $`P`$ for the sampled process and $`K`$ for the subprobability kernel sending a cluster mark to its sampled mark with empty results dropped. Use the dyadic rates

```math
u(x)=\lambda\,\min(1,2^{-j})\qquad(2^{j-1}<x\le2^j),\qquad 0<\lambda<1/2. \tag{1}
```

The assertions here also work for Borel rates in $`(0,1)`$ taking only finitely many values on any compact speed interval.

Write $`A_R,A_P`$ for the predictable compensators of the two **cluster** processes in their own augmented filtrations. Then

```math
A_P(ds,dD)=\int K(C,dD)\,A_R(ds,dC),
  \qquad A_R\text{ is predictable in the filtration of }P. \tag{2}
```

## 2. Verifying the sampling argument

The [mixed identity](../forecast/mixed.md#1-statement) applies to the pair $`R,P`$. The sampling probabilities depend only on $`x`$, which is unchanged by either shifts or dilations. At distinct times the joint factorial moment is a product by independent sampling, and the required moments and intensity domination for $`R`$ are provided by [the sparse limit](../sparse-prediction/support.md#1-parts-and-processes). We give the precise replacements in [the recovery proof](../forecast/strict-sparse.md).

Use a bounded root window $`D`$ for earlier observations, with speeds in a compact interval, and write $`P^r`$ for the observed roots before grouping. In the exchange of a disclosed root and a hidden root $`y`$ in $`D`$, the factor on the hidden side becomes

```math
\rho(y)=\frac{u(x_y)}{1-u(x_y)}.
```

For a tuple of distinct occurrences it is the product of these factors. This follows directly by changing the coins conditional on the full configuration. Both $`\rho`$ and its reciprocal are bounded on the fixed window. In the single-root test multiply the hidden-root integrand by $`\rho`$ before exchanging to the observed side. This gives exactly the deletion identity [Strict past (4)](../forecast/strict-sparse.md#2-deleting-one-observed-root), with no residual factor. Absolute continuity under any finite deletions follows from the same exchange, so the pathwise argument there proves that deleting earlier observed occurrences leaves the later compensator unchanged. Exchanging a tuple in each direction cancels all the factors, giving the full factorial moment identities in §3 there.

For the exponential bound of that section let $`\ell>0`$ be a lower bound on retention rates on $`D`$. Conditional on $`n`$ full roots there and their labels, the probability of at most $`L`$ retained roots is at most

```math
C_{\ell,L}(1+n)^L(1-\ell)^n,
```

by domination of a binomial sample with retention $`\ell`$. This gives the same exponential moment for $`c>0`$ with $`(1-\ell)e^c<1`$. Thus the enlarged-filtration compensation proof applies, and the projected kernel calculation of §4 gives the first part of (2).

For inversion subdivide each finite root window into cells $`V_i`$ on which $`u`$ is constant, say $`u_i`$. For counts $`n_i=C(V_i)`$ in a full mark and $`k_i=D(V_i)`$ in a sampled mark, use $`1-u_i<z_i<1`$ and $`w_i=(z_i-1+u_i)/u_i`$. The identity is now

```math
\int\left(\prod_i w_i^{k_i}-\mathbf1_{\{k=0\}}\right)K(C,dD)
  =\prod_i z_i^{n_i}-\prod_i(1-u_i)^{n_i}.
```

As the $`z_i`$ vary over this nonempty open box the tests on the right span a dense subspace of the functions vanishing at infinity on nonzero count vectors. Indeed an absolutely summable annihilator has a generating function constant on the box, hence constant on the unit polydisk, with zero constant coefficient. The same approximation and predictable cumulative-measure argument as [Strict past §5](../forecast/strict-sparse.md#5-predictable-inversion) proves the second part of (2).

## 3. A finite cost for excluding all ordinary speeds

Write $`\xi`$ for the limiting speed measure normalized by $`N`$, of mass at most one. The raw intensity is bounded by $`ds\,x\,\xi(dx)\,da`$, with Haar measure $`da`$ on the finite adeles normalized by $`|\widehat{\mathbb Z}|=1`$. Since $`x u(x)\le\lambda`$, for any $`D_0>0`$ and integer $`d_0\ge1`$,

```math
\mathbb E\,P^r\{ |s|\le D_0,\ a\in d_0^{-1}\widehat{\mathbb Z}\}
  \le 2 D_0 d_0\lambda. \tag{3}
```

Thus the probability cost of deleting all these observations can be made small **before** choosing the speed interval and modulus required by a finite decision rule. In particular for $`d_0=1`$ we may ignore all ordinary returns in the indicated time range.
