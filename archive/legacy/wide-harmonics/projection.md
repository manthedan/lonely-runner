# Averaging at the shorter scale

[Theorem](README.md#1-the-result) · [Reduction](reduction.md) · [Translated lists](translations.md)

## 1. Hypotheses

Suppose $`V_3\subset g\mathbb Z`$, $`g\asymp_*h_3`$. For some fixed $`0<\zeta<1`$ suppose

```math
\max_{b\in\mathbb Z}|V_1\cap (b+g[-N,N])|\le N H^{-\zeta}. \tag{6}
```

The argument also applies to $`V_2`$ by exchange. We prove (5) for these products.

Let $`j`$ be uniform modulo $`g`$ and $`r`$ independent with a fixed smooth probability density supported in $`[-1,1]`$. For $`\sigma>0`$ fixed, average over

```math
u'=u+j/g+r S,\qquad S=\frac{H^{-\sigma}}{N g D},
  \qquad \mathcal T f(u)=\mathbb E_{j,r} f(u').
```

Use an even density, so this is a self-adjoint averaging operator on the circle. All frequencies of $`G_3`$ are multiples of $`g`$ of magnitude $`\lesssim N g D`$ by (2). Hence

```math
\sup_{j,|r|\le1}\|G_3(u')-G_3(u)\|_{L^2(du)}^2
  \lesssim H^{-2\sigma}D/N \tag{7}
```

by Parseval and (3).

## 2. A square estimate

Use $`\sigma=\zeta/20`$ and the cutoffs of [Reduction §3](reduction.md#3-the-individual-cutoffs) with $`\tau<\sigma/10`$ on list 1. Use the same $`F_B`$ and parts $`\mathcal B`$ as in those cutoffs.
Write

```math
W(u)=\sum_k\sum_{B\in\mathcal B}|F_B(e_1 k u)|^2,
```

summing over the nonzero multiplier support in role 1. We claim

```math
\int W^2\lesssim D/N,\qquad
\int|\mathcal T W|^2\lesssim H^{-\zeta/3}D/N. \tag{8}
```

Indeed the constant coefficient is $`\lesssim D/N`$ and its square suffices. Every other frequency $`e_1 k(v-w)`$ with $`v,w`$ in one part has subpower many choices of $`k`$ by divisors and then at most $`N`$ pairs. Each nonconstant coefficient is thus $`\lesssim1/N`$. Their absolute sum is $`\lesssim D`$, proving the first bound.

After $`\mathcal T`$ we may restrict the frequencies to

```math
g\mid e_1 k(v-w),\qquad |v-w|\le N g H^{2\sigma}.
```

The discarded contribution is negligible to any fixed power by averaging in $`r`$, since $`|k|\asymp_*D`$. Write $`d_*=(g,e_1 k)`$. For $`d_*\le H^{\zeta/3}`$, at fixed $`v`$ the possible $`w`$ lie in at most $`d_*`$ residue classes modulo $`g`$, with length at most $`2Ng H^{2\sigma}`$ in the original variable. By (6) there are $`O(N H^{-\zeta/2})`$ choices. For the remaining $`k`$ use $`\lesssim D H^{-\zeta/3}`$ choices of $`k`$ by summing the counts of multiples of the divisors of $`g`$ with size $`\gtrsim H^{\zeta/3}`$. This gives the second bound in (8) by using the coefficient bound again.
## 3. The joint event

By (7) and the triangle inequality the norm of $`|G_3|-\mathcal T|G_3|`$ in $`L^2`$ is $`\lesssim H^{-\sigma}\sqrt{D/N}`$. Cauchy–Schwarz with (8), self-adjointness and (3) now give

```math
\int W |G_3|\lesssim H^{-\sigma} D/N.
```

On $`\min(|R_1|,|G_3|)\ge H^{-b}`$, for sufficiently small fixed $`b>0`$, the individual cutoff estimate gives a nonzero peak component in role 1 apart from an exception of measure $`\ll H^{-2b}D/N`$. Thus $`W\ge H^{-2\tau}/4`$ there. The event has measure $`\ll H^{-b}D/N`$ by the last bound, if $`2\tau+2b<\sigma`$.

By (4) we may retain the levels of $`R_1,R_2,G_3`$ below $`H^{b/5}`$ at a power cost. Use this measure estimate on the joint event, and on its complement bound one factor by $`H^{-b}`$ and use (3) on the other two. This proves (5).
