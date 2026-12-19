# The shorter equation count outside compatible boxes

[Main results and proof index](README.md)

Keep the hypotheses and notation of [shorter-count](../filtered-winners/shorter-count.md) except for the rank-two exclusion. Assume instead the grid exclusion of [geometry §1](geometry.md#1-boxes-grids-and-maps), separately in all roles. The parameters including $`\tau_0`$ are as in shorter-count, chosen with this grid exponent.

## 1. Conclusions

The power-saving conclusion $`O(N^2X^{1-c})`$ of that count holds in each of the following cases.

1. In some one role, no centered box of rank at most two and volume $`\le N^{1+\epsilon}`$ contains $`N^{1-\epsilon}`$ of its labels, where $`\epsilon>0`$ is arbitrary but fixed.
2. Two prescribed roles are contained in centered boxes of rank two and volume $`\le N^{1+\epsilon}`$ which are not compatible at distortion $`N^\rho`$. Here $`\rho>0`$ is any fixed tolerance and $`0<\epsilon\le\epsilon_*(\rho)`$ sufficiently small. For this case c is independent of such $`\epsilon`$.

All constants may depend on the fixed parameters of shorter-count. It suffices to exclude any sequence of counts $`\ge N^2 X^{1-o(1)}`$, taking $`\epsilon`$ fixed in the first case and allowing $`\epsilon\to0`$ in the second. Indeed if no positive uniform saving holds for any sufficiently small upper bound on $`\epsilon`$ in the second case, diagonalization gives such a sequence. Limiting exponents in the allowed compact ranges may be preserved by the same subsequence convention as in shorter-count.

## 2. A common residual argument

We give the three-residual proof for either the main range of [filter-transfer §5](../filtered-winners/filter-transfer.md#5-three-residual-factors) or the shorter range of shorter-count §2, writing H for either multiplier scale. The roles may use their respective allowed tests and have different heights $`Y_i=Nh_i`$.

Suppose the residual integral $`\mathcal I(|\mathcal T(R_1,R_2,R_3)|)`$ is at least $`H^{-o(1)}`$. Here use the filter of the respective range. By [residual §1](residual.md#1-conclusion), taking normalized conjugate coefficients, and by filter-transfer (12), we have

```math
\mathcal I(\|R_i\|_2^3)\lesssim1,\qquad
|\mathcal T(R_1,R_2,R_3)|\lesssim\prod_i\|R_i\|_2.
```

On dyadic levels retaining this lower bound write $`\|R_i\|_2=H^{-p_i+o(1)}`$. The polynomial support, uniform magnitude bounds and polynomial total volume allow this selection, including the level of the integrand. The set has measure exponent at least $`\sum_i p_i`$ and at most $`3\min_i p_i`$. Thus $`p_i=p`$ are all equal, the measure is $`H^{3p+o(1)}`$ and the integrand is $`H^{-3p+o(1)}`$. The level assertion in residual §1 gives $`0\le p\le1`$.

At $`p=1`$ use the high-multiplier exception estimate and the Möbius filter $`C_\theta`$ of filter-transfer §5. Its exceptional set of normalized measure $`O(H^{3-c_3})`$ is negligible here. Elsewhere the identities (14)–(15) and the subpower operator bound there give

```math
|\mathcal T(R_1,R_2,R_3)|\lesssim
\sum_i \|R_i^L\|_2\prod_{j\ne i}\|R_j\|_2.
```

Some one role has $`\|R_i^L\|_2\gtrsim H^{-1}`$ on a set of measure $`\gtrsim H^3`$. Taking the normalized conjugate of $`R_i^L`$ and expanding into a linear combination of $`R_i`$ produces coefficients satisfying exactly the small-value condition of residual §1 by the calculation in filter-transfer. This contradicts the endpoint assertion there.

Thus $`p<1`$. By residual §6 each list has $`N^{1-o(1)}`$ labels, and none has the exclusion in §1 case 1. For case 2 let the two assigned boxes have larger and smaller heights $`Y_1,Y_2`$, respectively. They are occupied. By residual §1 both boxes have angular witnesses simultaneously on at least half the retained measure, with $`B=H^p`$ and $`L=H^{1-p}`$ in geometry §2 and subpower losses. Indeed a fixed exponent tolerance cannot fail on a fixed fraction in either role by that assertion, so take a slow diagonal choice. Packing at separation $`1/(Y_1 H)`$ gives at least

```math
\frac{Y_1H}{NH^2} H^{3p-o(1)}
  =\frac{Y_1B^2}{NL} H^{-o(1)}
```

angles. The [geometric proposition](geometry.md#2-angular-hypothesis-and-alignment) applies since H is below $`N^{1/2}`$ with a fixed exponent margin and $`L`$ is polynomially large. Thus the two boxes are compatible at subpower distortion, contradicting §1 case 2.

## 3. Finishing the count

Repeat shorter-count §§2–3 exactly except for the estimate on the term with three residuals, now supplied by §2. The single-center proof in filter-transfer §6 and its shorter modifications in shorter-count §2 only use the grid consequence Local (1), both for (17) there and for the constant projection. The two-center and three-center terms there make no structural assumption. All bit weights remain subpower by the polynomial size of the labels, and the estimates in §2 are uniform over these choices. The result follows.
