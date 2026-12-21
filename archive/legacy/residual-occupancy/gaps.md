# Congruence classes and gaps on the residual process

[Main results and proof index](README.md)

## 1. Unit tags

Keep only the bit-one clusters in [Theorem 1](README.md#2-the-covering-law). This leaves the same symmetries and the product pair identity with the corresponding restricted intensity. Assume for this section a compact range of speed labels in $`(0,\infty)`$ on $`Y`$, and suppose

```math
\#\{v\in Y:\nu_p(v)\ne b_{p,N}\}=o(N)
  \qquad(p\in\mathcal P).
```

There is no assumption of this kind on $`H`$. Set $`K=\prod_{p\in\mathcal P}\mathbb Z_p`$ with Haar probability $`d\lambda`$.

At each ordinary cluster, meaning one with some root of integral finite coordinate, keep the least speed label $`x`$ among such roots and the common tuple $`\lambda=(a_p/u_p)_{p\in\mathcal P}`$. The tuple is common by the exact identity $`a_p/u_{v,p}=p^{b_{p,N}}(\beta_p-z)`$ in the finite processes and grouping on compact windows. Unit tags hold in the limit by the first moment bound. These cluster intensity properties persist by Theorem 1.

Thus the resulting stationary simple process $`(s,x,\lambda)`$ has intensity $`ds\,\alpha^\circ(dx)\,d\lambda`$ for some finite $`\alpha^\circ`$, with ordered distinct-point measure the square of this intensity. The Haar factor follows from integral shears as in [the original congruence argument](../joint-occupancy/lattice.md#2-the-mark-of-a-cluster). Its mean number of ordinary covering intervals at zero is

```math
\int(2/x)\,d\alpha^\circ=m^\circ.
```

For every positive integer $`d`$ supported on $`\mathcal P`$ and residue $`r\bmod d`$, the restriction to $`\lambda\equiv r\bmod d`$, under

```math
(s,x,\lambda)\mapsto(s/d,x,(\lambda-r)/d),
```

has the same law as the full process. Indeed the shear and dilation used in [the class restriction](../joint-occupancy/lattice.md#3-restriction-to-a-class) leave the bit unchanged. In particular the intervals $`[s-d/x,s+d/x]`$ in each such class cover the line. All the covariance formulas in [the simultaneous constraints](../joint-occupancy/lattice.md#4-simultaneous-count-constraints) hold with $`\alpha^\circ,m^\circ`$.

## 2. A common limiting speed

**Corollary 3.** If for every fixed $`\epsilon>0`$ at most $`o(N)`$ of $`Y`$ have $`|v/A-1|>\epsilon`$, then

```math
\liminf_N M_V(Y)\ \ge\ m_{1/4}+\delta_C.
```

If also all but $`o(N)`$ of $`Y`$ have one common dyadic valuation, which may vary with $`N`$, replace $`m_{1/4}`$ by $`m_{1/2}`$. Here the [constants of the gap calculation](../nested-gaps/README.md#1-a-finite-conclusion) satisfy $`m_{1/4}>1.5415257773`$, $`m_{1/2}>1.6008284187`$, and $`\delta_C>0`$ depends only on the size bound.

Take a subsequence realizing the lower limit. The speed labels in the limit equal one by the raw bound and the assumed concentration. For the additional valuation assumption include the corresponding tag at $`2`$. The residual process restricted to ordinary clusters has intensity $`\lambda=m^\circ/2\ge1/2`$. Multiply times by $`\lambda`$ to normalize intensity to one. The resulting gaps are at most $`m^\circ`$ almost surely by coverage and local finiteness.

With no valuation assumption, at each $`d\ge1`$ the subset having a root with $`a\in d\widehat{\mathbb Z}`$ has the law of the ordinary process scaled in time by $`d`$. This follows by dilation since the residual bit is unchanged. Thus [the adjacent-pair argument](../nested-gaps/process.md#3-adjacent-pairs) gives the density bound with $`\beta=1/4`$. In the common dyadic valuation case §1 gives it with $`\beta=1/2`$. The [density calculation](../nested-gaps/dual.md) applies with $`m^\circ`$ as the gap bound. The [strictness proof](../nested-gaps/strict.md) uses in addition only the normalized raw intensity bound of $`2C`$ on the ordinary finite gate. This holds on the residual clusters by restriction and $`\lambda\ge1/2`$. Thus $`m^\circ\ge m_\beta+\delta_C`$, and (4) proves the corollary.

For varying speed labels the [gap tail inequality](../nested-gaps/README.md#2-arbitrary-lengths) still holds on the residual process. Use $`m^\circ`$ in place of $`m`$, and use for $`\alpha`$ the intensity measure of the least eligible speed among the selected labels at an ordinary residual cluster. Here one may select by any fixed measurable label set in a compact speed range, of positive resulting intensity. The proof uses only the nested sublists, the pair formula and the loss of the lengths discarded from this very process.
