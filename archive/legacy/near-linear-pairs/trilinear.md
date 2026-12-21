# Trilinear estimates with at least one grid role

[Main results and proof index](README.md)

Use [Exterior §3](../near-linear-grid/exterior.md#3-tensor-estimates-after-changing-the-labels) and [Shorter §2](../near-linear-grid/shorter.md#2-a-common-residual-argument) in their respective scales. We use the notation of [Filter](../filtered-winners/filter-transfer.md), [Local](../filtered-winners/filter-local.md), and [Sampling](../grid-sampling/README.md). Write H for the multiplier scale in either application, $`H^{3-o(1)}\le N\le H^{C_*}`$, and $`\mathcal I=NH^2\int_{\mathbb T}`$. The phase sign can be chosen independently in the roles. Symbols $`\lesssim`$ and $`\gtrsim`$ permit loss $`H^{o(1)}`$.

## 1. Setup

Use the roles, arcs, coefficient bands and parameter conventions of Filter in the main application, and of [the shorter count](../filtered-winners/shorter-count.md) in the other. Each role is supported on a dyadic band $`Nh_i/2<v\le Nh_i`$ of positive integer labels with $`1\le h_i\le H`$ in the main range (allowing $`H^{-o(1)}\le h_i`$ for a grid role) and $`h_i=H^{1+\tau_0+o(1)}`$ in the shorter range. There are two types of roles.

* An ordinary role has the fixed grid exclusion of [Grids](../near-linear-grid/geometry.md#1-boxes-grids-and-maps) with exponent $`\kappa>0`$. Use Local and its parameters for this role, including an ordinary prime window in the main range, and the [residual conclusions](../near-linear-grid/residual.md) which need only this grid exclusion.
* A grid role has labels $`a n`$ with $`1\le n\le N H^{o(1)}`$ for a positive integer a, $`h_i/a=H^{o(1)}`$. Use the scalar estimates below. Its coefficients are arbitrary of subpower size.

Suppose at least one role is on a grid. Assume a fixed $`0<\rho<.01`$ with these properties.

* Any two assigned grid steps $`a,b`$ satisfy $`\max(a,b)/(a,b)\ge H^{3\rho}`$.
* For each grid step a, every ordinary role satisfies Sampling (1), the exclusion of a large part in a translate of $`a[-NH^\rho,NH^\rho]`$.

Use $`Q_i`$ for the multiplier scale divisors, $`B_{i,E},Z_{i,E},R_{i,E}`$ as in Local §1, with common arcs of Filter and a positive strip exponent $`\eta_i`$ for each role. The filter $`\mathcal T`$ is as in Filter (10), with the corresponding shorter formulation in the shorter range. All bounds apply uniformly in subpower-bounded separated coefficients and admissible tensor tests as there.

**Proposition.** The terms of Filter (11) with no center or exactly one center save a fixed power of H in $`\mathcal I`$ of absolute value. The available bound on the ordinary prime exponents is chosen after $`\rho,\kappa`$ and the fixed divisor cutoff. The grid prime exponents may be chosen successively sufficiently small, after the ordinary parameters, in disjoint compact subintervals of positive exponents. In the shorter range every prime test is absent.

All these assertions persist after small enough fixed power increases of the grid lengths and $`h_i/a`$ ratio bounds. This follows by diagonalization from the estimates with these exponents tending to zero, provided all other fixed gaps are kept. We specify the choices and the relevant power margins below.

## 2. Basic estimates

Write

```math
r_i=\|R_i\|_2,\qquad s_i=\max_E |R_{i,E}|,\qquad
z_i=\sum_E |Z_{i,E}|.
```

The notation $`s_i`$ here is a supremum, separate from divisor indices. The filter admits estimates from Hölder in D with any three exponents whose reciprocals sum to one, with only subpower loss by the divisor multiplicities. For example the integrand of the one-center term is at most $`H^{o(1)} z_i s_j s_k`$.

For every role

```math
\mathcal I(r_i^2)+\mathcal I(z_i^2)
  \lesssim H^{1+\eta_i}
```

by Local (4)–(5), where the envelope bounds the full sum of the absolute central summands. For an ordinary role $`\mathcal I(r_i^3)\lesssim1`$, with power saving on the small-value region by [residual §7](../near-linear-grid/residual.md#7-full-small-value-conclusion), on taking normalized conjugate coefficients. The tests and allowed multipliers are those of Local §1.

We use the following estimates for a grid role from [the scalar estimate §1](../scalar-grid/README.md#1-statement).

* For every prescribed $`\sigma>0`$ one may secure

```math
s_i\lesssim H^{-1+\sigma},\qquad
\mathcal I(r_i^3)\lesssim H^\sigma. \tag{1}
```

The upper bound on the prime exponents is taken sufficiently small, as is the strip exponent at this role.
* For fixed $`\zeta_0>0`$ sufficiently small one has a fixed power saving for the cubic outside the union of the high multiplier and rational return events of §3. The positive saving may depend on the prime range chosen sufficiently small after $`\zeta_0`$. It can be taken uniform for sufficiently small positive strip exponent.

For the ordinary small-value saving we explain uniformity in the strip exponent in §6.

For a grid role of step a we have two direct estimates. On the arcs with reduced rational part $`c/q`$, put $`d=q/(q,a)`$. By Local (4),

```math
z_i\lesssim 1/(Q_i d),\qquad
z_i>0\Longrightarrow
\|d a\theta\|\lesssim d Q_i H^{\eta_i}/(NH). \tag{2}
```

For the bound use that $`q\mid s a n`$ means $`d/(d,s)\mid n`$, with $`n\le N H^{o(1)}`$, and sum $`(d,s)/(sd)`$ over $`s\ll H`$. The strip gives the assertion about the angle. Moreover

```math
\sum_E |B_{i,E}|\lesssim H^{-1}\sum_{1\le m\ll H}|P_i(m a\theta)|
\tag{3}
```

with $`P_i`$ the normalized Fourier sum on the n-coordinate. This follows by counting divisor choices at each m.

## 3. A high value in another role

Let $`\zeta,c`$ be the exponents of Sampling for the gap $`\rho`$. Take

```math
\zeta_0=\zeta/1000.
```

For any role j define $`\mathcal A_j`$ to consist of the angles where a test from Local (2) at exponent $`\zeta_0`$ reaches $`H^{-\zeta_0}`$ at some multiplier $`1\le m\ll H`$. Both signs are allowed. At a grid role we use the analogous scalar tests on $`b\theta`$, where b is its step. In that case also include the angles satisfying

```math
\|k b\theta\|\le H^{\zeta_0}/N
  \quad\text{for some }H^{1-\zeta_0}\le k\le H^{1+\zeta_0}.
```

Since there are at most $`H^{3\zeta_0+o(1)}`$ tests, Parseval and counting k give

```math
|\mathcal A_j|\lesssim H^{1+5\zeta_0}/N.
```

In an ordinary role outside $`\mathcal A_j`$ the stated cubic saving holds, since all actual multipliers satisfy the small-value condition. The second assertion of the scalar estimate above gives the corresponding saving in a grid role.

For a different grid role i consider $`\mathcal A_j`$. We claim a subset $`\mathcal E_{ij}`$ of measure at most $`H^{1-\zeta/2}/N`$ can be removed so that

```math
\mathcal I\left(\mathbf1_{\mathcal A_j\setminus\mathcal E_{ij}}
  \sum_E |R_{i,E}|\right)\le H^{2-\zeta/10}. \tag{4}
```

Use Sampling on each high multiplier event after discarding witnesses at $`m<H^{1-\zeta}`$, which cost $`\lesssim H^{1-\zeta+5\zeta_0}/N`$. Every high test is supported on the given labels of role j and uses subpower-bounded coefficients (in particular a twist has modulus one), so the hypothesis (1) of Sampling holds. At the scalar return events use [Sampling §5](../grid-sampling/README.md#5-a-second-grid-returning-to-zero). That argument also covers the shorter range $`b\le H^{1+\tau_0+o(1)}`$, since its proof takes $`h=b`$ in Sampling §1, which allows any fixed polynomial bound. By (3) this proves (4) for the B vector with a larger saving since $`c>30\zeta`$. Take the union of the exceptional sets in these uses of Sampling.

For the central part use (2) with $`\lambda=\zeta/4`$ and $`\eta_i<\lambda/10`$. On $`dQ_i>H^{1+\lambda}`$ the pointwise bound is $`\lesssim H^{-1-\lambda}`$, so the integral is $`\lesssim H^{2+5\zeta_0-\lambda}`$. On $`d\le H^{1-\lambda}`$ the integral for each d is $`\lesssim H^{1+\eta_i}`$ by the two bounds of (2), giving the required saving. In the remaining case

```math
H^{1-\lambda}<d\le H^{1+\lambda},\qquad
\|d a\theta\|\lesssim H^{\lambda+\eta_i}/N.
```

Use Sampling once more on the same set, replacing $`P_i`$ by the normalized sum of exponentials over $`1\le n\le N H^{-2\lambda}`$ with coefficients one. Its modulus at $`d a\theta`$ is $`\gtrsim H^{-2\lambda}`$. Include the exceptional sets for these uses of Sampling as well. Thus this remaining event outside the exceptions has measure $`\lesssim H^{1-c+3\zeta_0+2\lambda}/N`$ by the sampling integral. The central amplitude is $`\lesssim H^{-1+\lambda}`$, so its integral is acceptable. This proves (4).

## 4. Three residuals

Take grid roles with the prime hierarchy described in §1, using each successively smaller upper endpoint to secure arbitrarily small rough exponent $`\sigma`$ in (1). Always take these exponents less than $`\zeta/10^4`$, and put $`\alpha=\zeta/1000`$. The following calculations also specify their order in relation to the power savings needed. We justify uniformity in the strip choices in §6.

First suppose there is an ordinary role. If $`r_j\ge H^{-1+\alpha}`$ in any ordinary role j the event has normalized measure at most $`H^{3-3\alpha+o(1)}`$. With i a grid role and l the remaining role, the absolute integrand is $`\lesssim s_i r_j r_l`$. By (1) and Hölder with the indicated cubic estimates the contribution is at most

```math
H^{-1+\sigma+(3-3\alpha)/3+\sigma/3+o(1)},
```

which saves a power. Else all ordinary norms are below $`H^{-1+\alpha}`$.

Choose one ordinary role j. Outside $`\mathcal A_j`$ use Hölder on the three cubic estimates, with the saving on $`r_j`$. This suffices on taking the grid rough losses small enough after this saving. On $`\mathcal E_{ij}`$ apply the preceding small-measure estimate with normalized measure at most $`H^{3-\zeta/2}`$. On the rest of $`\mathcal A_j`$ bound the integrand by

```math
H^{-2+2\alpha+o(1)}\sum_E |R_{i,E}|,
```

using the entry suprema at both other roles and the subpower multiplicities of the filter. Equation (4) suffices.

When all three roles use grids choose as j the first in the prime hierarchy, so that its small-value saving is available before fixing the other two rough losses. Use the same argument outside $`\mathcal A_j`$, choosing these losses sufficiently small. The exception again costs a power saving by its measure and (1) on the three roles, using the entry supremum on one of them. Else use (4) and the entry bounds on both other roles as above. This proves the no-center estimate.

## 5. Exactly one center

Write l for the role of the center. If both remaining roles are ordinary and l is a grid role, use [the weighted square argument](../near-linear-grid/central-grid.md#2-weighted-squares-at-equality). For each ordinary role j,

```math
\mathcal I(z_l r_j^2) \ll H^{-c_1} \tag{5}
```

for some $`c_1>0`$.

Indeed $`z_l`$ is bounded by the same central envelope $`b'_q/Q'`$ on its strip even with an additional prime, since Local (4) sums over all $`s\ll H`$. At equality, after letting the auxiliary real smoothing and the central strip exponents tend to zero, that argument gives $`[b'_{kr}]=0`$, $`[kr/h_l]=0`$ and a translated progression of step $`kr`$ and length $`N H^{o(1)}`$ containing $`N H^{-o(1)}`$ labels of j. By the first paragraph of [that calculation on a grid](../near-linear-grid/central-grid.md#4-a-center-on-one-grid), $`kr/a`$ has subpower reduced height if a is the step of l. Hence this progression splits into subpower many translates on step a of length $`N H^{o(1)}`$. This violates the assumed translate gap. This proof of (5) uses no filter shortening conclusion from that argument, only its single square at equality. In the shorter range use the same square, replacing $`H^\epsilon`$ in smoothing and other losses by $`(H^{1+\tau_0})^\epsilon`$ where needed. The change of the common-arc bound to $`qU\lesssim H^{2.05+\tau_0}`$ and the spacing-loss estimate in [the shorter count §2](../filtered-winners/shorter-count.md#2-the-circle-integral) have a fixed power margin. All exponent equalities in the remaining case of that square use only $`t+2m_0\ge\kappa`$ and the stated envelope bounds, without an upper bound of one on the exponent of $`h_j`$. This proves (5) in both ranges. Cauchy now bounds the trilinear form as claimed.

Suppose instead that i is a grid role among the two residuals, writing j for the other residual. If both are grid roles take j earlier in the prime hierarchy. Thus the rough loss of i may be arbitrarily small after the saving on $`r_j`$ outside $`\mathcal A_j`$. We have

```math
|\mathcal T|\lesssim z_l s_i s_j.
```

We work by exponent comparison, letting all strip exponents tend to zero after selecting the indicated ordinary and grid data. If the estimate fails, take dyadic levels $`z_l=H^{-1+v+o(1)}`$ retaining a contribution with nonnegative limiting exponent. The square estimates exclude $`v<0`$ at once. For $`v\ge0`$ the measure bound is

```math
\mathcal I(\mathbf1_{\mathrm{level}})\lesssim H^{3-2v}.
```

With $`s_i\lesssim H^{-1+\sigma_i}`$, $`s_j\le r_j`$, and $`\mathcal I(r_j^3)\lesssim H^{\sigma_j}`$, the contribution has exponent at most

```math
-v/3+\sigma_i+\sigma_j/3. \tag{6}
```

Here $`\sigma_j=0`$ for an ordinary role. We may therefore assume $`v\le\alpha`$ by our upper bounds on all rough exponents. Outside $`\mathcal A_j`$ the same estimate holds with $`\sigma_j`$ replaced by a strictly negative exponent. This is sufficient by the choice of $`\sigma_i`$.

When j is ordinary and $`r_j\ge H^{-1+\alpha}`$, we may in addition bound its integral there by $`H^{2-2\alpha+o(1)}`$ via its cubic. Using $`v\le\alpha`$ this costs at most $`H^{-\alpha+\sigma_i+o(1)}`$. On all remaining angles of the level $`s_j\lesssim H^{-1+\alpha}`$. On $`\mathcal E_{ij}`$ the pointwise estimate and the measure saving $`\zeta/2`$ suffice. On the remaining part of $`\mathcal A_j`$ the bound is $`\lesssim H^{-2+2\alpha}\sum_E|R_{i,E}|`$, so (4) gives the contradiction. This proves all the required one-center estimates.

## 6. Order of choices

The ordinary prime ranges can first be fixed sufficiently small as in Filter and Local, independently of the grid prime ranges. We explain why the needed ordinary small-value saving can be taken uniform as its strip exponent decreases.

Use the same slow diagonalization as in [the scalar estimate §4](../scalar-grid/README.md#4-global-levels). In detail, failure would give a sequence of strip exponents tending to zero and, at each fixed strip, violations of successively smaller savings along a sequence of growing scales. The proof of [Residual §7](../near-linear-grid/residual.md#7-full-small-value-conclusion) applies in the successive limits. Its reductions to Local use the strip powers only in upper errors, except that on the high real band at conductor one the real offset exceeds $`H^{\eta_j}`$. There take enough integrations by parts at each fixed $`\eta_j`$ before passing to the limit. The same applies to the shorter strip obtained in the single-prime alternative by using a fixed smaller positive exponent at each stage. The graph estimates use any fixed path length, so choose the scales to impose these estimates at the first successively many lengths, to impose the required Poisson accuracies and to make all subpower losses tend to zero. Every limiting exponent comparison remains valid with $`\eta_j=0`$. In particular the excluded constant projection has the fixed grid margin in Local (1), and the high actual value contradicts the same fixed test exponent $`\zeta_0`$. This gives the claimed uniformity.

Now choose the grid roles successively, always giving each $`\sigma_i<\zeta/10^4`$ and also taking it smaller than one hundredth of every small-value saving already chosen. This is possible by [the scalar estimate §1](../scalar-grid/README.md#1-statement), taking $`\zeta_0`$ there, and by its uniformity for small strips. Take the strip exponents sufficiently small after these choices. One may in particular use a common strip exponent. The weighted-square argument in (5) uses successively small auxiliary smoothing and strip exponents with the original prime data fixed. Thus for all sufficiently small fixed strip exponents every contradiction above gives a fixed power saving, by the same diagonal reasoning. The progression and sampling gaps are fixed independently throughout.

## 7. A weaker separation hypothesis

In the main range, still assuming pairwise separation of all the grid steps, it suffices to require the translate exclusion at just one designated pair, one grid and one ordinary, whenever there is an ordinary role.

There is nothing to change in §4. In that argument choose the designated pair as i and j in the presence of an ordinary role. In §5 we use these additional bounds, with an ordinary residual j.

* If the center l is ordinary, $`\mathcal I(z_l r_j^2)`$ saves a fixed power by [Filter §6](../filtered-winners/filter-transfer.md#6-one-center), requiring only grid exclusion in its two roles. If the center l is a grid role we have (5) for the designated pair. Both savings depend on the ordinary prime ranges but **not** the grid ranges, and hold uniformly for all sufficiently small strip exponents by the weighted-square arguments. For the ordinary center use the fixed margins in Filter §6. For the grid center use the successive limits in (5).
* For an arbitrary grid center l and ordinary residual j, even without a translate exclusion, the bound on $`\mathcal I(z_l r_j^2)`$ has arbitrarily small positive loss by [Central-grid §2](../near-linear-grid/central-grid.md#2-weighted-squares-at-equality), item 1, with the same envelope as in (5) above.
* With a grid residual i and any center l,

```math
\mathcal I(z_l s_i^2)
  \le (\sup s_i)\left(\mathcal I(z_l^2)\mathcal I(r_i^2)\right)^{1/2}
  \lesssim H^{\sigma_i+(\eta_i+\eta_l)/2}
```

by (1) and the square bounds.

Choose every grid loss and strip loss sufficiently small also after the fixed savings in the first item.

If both residuals are grids the original §5 applies. If both are ordinary, use Cauchy with the first two items, since one of them forms the designated pair with the center. When the residuals are a grid and an ordinary role, use the first and third items by Cauchy if the center is ordinary or if it forms the designated pair with the ordinary residual. In the remaining case the residuals themselves form the designated pair, so §5 applies. This proves the assertion.
