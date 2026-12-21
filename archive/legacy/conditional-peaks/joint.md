# Joint levels with only one progression exclusion

[Conditional deletion](deletion.md) · [Peak Energy](../peak-energy/README.md#2-results)

**Corollary 3.** In Theorem 2 of Peak Energy, the hypothesis excluding translated progressions is required only in the first role. All conclusions, including the converses, continue to hold under this change.

**Proof.** Use the notation of [Peak Energy](../peak-energy/README.md#1-notation), with $`r\ge2`$ fixed. We check the uses of the progression hypothesis in [the Fourier estimates there](../peak-energy/frequencies.md).

First, estimate (8) there is available whenever at least one of the two roles is role 1. Indeed the [summed squares inverse](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares) produces an excluded progression in **each** of the two lists. In particular the estimate works for roles $`1,1`$.

For necessity, assume the joint lower bound (2) of Peak Energy. The set of corresponding times lies in $`S_1`$ from [Theorem 2 here](deletion.md#1-statement). Thus by (5) here, for every fixed small $`\xi>0`$,

```math
R_i(t)=\sum_{m:\,|F_i(mt)|>H^{-\xi}}
\psi_i(m/M_i) F_i(mt)+O(N^{-b})
```

throughout this set except on a subset of measure at most $`(M/N)N^{-b}`$, with some fixed $`b>0`$. This is exactly what is used of (9) there. In the selection of one multiplier per role, exclude high ratios with role 1 only, by the preceding version of (8). Their pairwise ratios are then still subpower in reduced height since

```math
R(m_i,m_j)\le R(m_i,m_1)R(m_1,m_j),\qquad
R(x,y)=\frac{\max(|x|,|y|)}{(|x|,|y|)},
```

by multiplying fractions. The rest of [the necessity proof](../peak-energy/frequencies.md#2-necessary-joint-condition) is unchanged.

For sufficiency, consider [the incidence argument at (10)](../peak-energy/frequencies.md#3-a-sufficient-test-at-one-shorter-scale). Each incidence $`(t,d)`$ in that argument has a supporting multiplier $`m=j d`$ in role 1 with $`|F_1(mt)|\gtrsim1`$ and $`|m|\asymp_*M`$. Use this same $`m`$ against all roles to remove incidences at which $`|F_i(nt)|>H^{-\xi}`$ for some $`n`$ in the multiplier support with $`d\nmid n`$. Indeed, exactly as there,

```math
R(m,n)\ge d/(d,n)>N^\tau
```

by the prime factor restriction on $`d`$, so the needed summed square estimate has the first role present. The remaining $`d`$ is unique for each $`t`$ by the same first-role argument.

All the surviving times belong to $`E_\delta`$ of [Theorem 1](README.md#1-assignments-of-arbitrary-widths) in role 1, by their supporting multiplier there. Hence their set satisfies the hypothesis of (5) in [Theorem 2](deletion.md#1-statement). It follows that the replacement of $`R_i`$ by its large individual terms holds simultaneously on these times up to the permitted exceptional measure. As in Peak Energy, this proves (2) from (10). Positivity gives (10) from the joint energy bound (5) of Peak Energy. The final argument in [Popular Sums](../peak-energy/progressions.md) uses no progression exclusion. This proves the corollary.
