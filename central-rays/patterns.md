# From a positive index density to geometric progressions

[Main results and proof index](README.md)

## 1. Returning to actual speeds

In the class satisfying [the profile inequality (3)](profile.md#1-a-required-structural-probability) write $`B_N'`$ for the shrinking horizontal basis matrix of determinant $`1/N`$, and $`\Phi_N(j)`$ for the integral linear speed at the horizontal index $`j\in\mathbb Z^d`$. This map is injective on every fixed bounded physical window eventually. Fix $`0<\eta<\alpha`$, and any positive integer $`h`$. Then there exists a constant $`c_0>0`$ independent of $`\eta,h`$ such that

```math
\liminf_N\frac1N\#\left\{j\in h\mathbb Z^d:
|B_N'j|<\eta,\quad \Phi_N(j)\in V\right\}
\ \ge\ c_0(\eta/h)^d. \tag{9}
```

Indeed integrate the profile inequality over $`|x|<\eta/T,\ u\in h\widehat{\mathbb Z}^{\,d}`$. In each summand the simultaneous Jacobians under multiplication by $`n`$ cancel. Its image is within $`|x'|<\eta,\ u'\in h\widehat{\mathbb Z}^{\,d}`$. Consequently the integral of $`f_0`$ there is at least $`\kappa\,\operatorname{vol}(B_d(1))(\eta/(Th))^d/(2T)`$, where $`B_d(1)`$ is the real unit ball.

This integral gives a lower bound on the left in (9). To see this sum first over finitely many parts of the zero layer in the common presentation. Their original indices have fixed bounded denominators. The finite-coordinate test $`u'\in h\widehat{\mathbb Z}^{\,d}`$ is clopen and on those rational indices exactly equivalent to $`j\in h\mathbb Z^d`$. The real ball has null boundary. Thus the number of such selected indices divided by $`N`$ tends to the integral for each finite sum. Distinct parts have distinct labels and the original list contains the speed prefix. Now exhaust the parts. No regularity of the actual subsets has been used.

Choose fixed $`0<\eta_0<\alpha`$ and a large fixed integer $`L`$. On the common base indices

```math
\mathcal J_N=\{j\in\mathbb Z^d:
|B_N'j|<\eta_0/(h a^L)\}
```

test $`0\le i<L`$ for membership of $`h a^i\Phi_N(j)`$ in $`V`$. By (9) with modulus $`h a^i`$ and radius $`\eta_0 a^{i-L}`$ at least a constant fraction of the base indices succeed for each $`i`$, with lower bound independent of $`i,L`$. Indeed the shrinking mesh gives $`|\mathcal J_N|\sim N\,\operatorname{vol}(B_d(1))(\eta_0/(h a^L))^d`$, and $`j\mapsto h a^i j`$ bijects onto the corresponding index ball with this modulus constraint. By summation a constant fraction of the base indices succeed on a constant fraction of the $`i`$. The bounds hold for $`N`$ sufficiently large depending on the fixed $`L`$.

Choose $`L`$ sufficiently large and use [Szemerédi's theorem, Theorem 9.1.1 in Zhao's notes](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=301). A common progression $`i_0,i_0+r,\dots,i_0+(k-1)r`$, $`r\ge1`$, works for $`\gg N`$ base indices by pigeonholing and further extraction. For each such index the positive integer $`v=h a^{i_0}\Phi_N(j)`$ gives the desired geometric progression. Distinct indices give distinct speeds by injectivity.

For [the arrays (1)](README.md#1-the-alternative), the successful indices belong to a centered physical ball of fixed radius and have cardinality $`\gg N`$. Enclose this ball in an index box of side parameters tending to infinity with product comparable to $`N`$, using [the reduced shrinking basis](../level-pairs/collapse.md#1-statement). The form $`a^{i_0}\Phi_N`$ in these new coordinates is injective on every fixed enlargement of the box eventually, since each such enlargement is in another bounded physical ball. Apply [the quadratic parameter argument](../central-layers/README.md#3-quadratic-patterns-and-arbitrary-heights) to the successful index set, taking $`l`$ parameters. This gives a common progression of parameters and $`\gg N^2`$ distinct integer pairs $`(X,Y)`$ producing values $`q_j X+(q_j^2+1)Y`$ in the image of the successful indices. Hence the array formula holds. Each pair of entries in different columns determines $`(X,Y)`$ because the corresponding minor is nonzero and the row factors are fixed. Thus any $`o(N^2)`$ exceptional speed pairs, including equality, remove only $`o(N^2)`$ candidates. Within each column positivity and $`a^r>1`$ ensure distinctness.

## 2. Quantifiers and height

If the [main theorem](README.md#1-the-alternative) failed, take failures with $`\delta=1/j`$, $`C=j`$, $`N\to\infty`$. As in [the height reduction](../central-layers/README.md#3-quadratic-patterns-and-arbitrary-heights) pass to an almost-covering sublist of polynomial normalized height by [Fixed height](../fixed-height/README.md). After dividing by its gcd, only $`o(N^2)`$ pairs can have height at most $`N^{\mu-1/j}`$, else the divisor bound yields the short grid and first alternative after undoing the normalization. Apply [the profile argument](profile.md) and §1 on a further subsequence. The pattern parameters and all positive proportional bounds are now fixed, so they contradict failure for large $`j`$. Undoing the gcd division scales $`v`$ and both coordinates $`X,Y`$ by that integer and preserves every divisibility, distinctness and height requirement. The earlier prefix and all its selected classes are sublists of this normalized list.

For the planar version, a failure sequence has $`IJ=N^{1+o(1)}`$ after removing the $`o(N)`$ axis labels, and the upper height reduction, minimal speed prefix, mass bounds and conditional moment tests are precisely those in [the planar argument](../planar-moments/central.md#3-the-centered-progression). Every weight here is a bounded continuous function of finitely many lifted linear observations once clipped. The remaining arguments are ordinary incidences and counting, so the planar substitutions apply unchanged, using the cross-column exceptional height bound specified in [the planar statement](README.md#2-planar-boxes).
