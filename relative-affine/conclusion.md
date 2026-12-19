# Projection and the covering theorem

[Theorems](README.md) · [The product identity](counts.md#3-conditional-bounds-and-the-product-identity)

## 1. Removing the free observations

We prove Theorem 2. First take a compactly supported continuous test $`H`$. Use the [internal observation](shifts.md#1-the-internal-observation) and put $`H^0=H-PH`$. One may use continuous versions of the conditional means by compactness of the fibers over the aligned linear systems and integration over the independent unaligned factors. The following comparisons with continuous tests also work with constants.

Write $`U(t)=H^0(\mathcal L_N(t))`$. From [the two readings](shifts.md#4-two-conditional-consequences),

```math
\|\mathbb E_S U(t+S)\|_2^2
  =\mathbb E_{t,\Delta}\overline{U(t)}\,U(t+\Delta)\longrightarrow0.
\tag{1}
```

Indeed the two readings are conditionally independent over the internal data and have conditional mean zero. In forming the square, translate the initial time by the first shift, preserving uniform time independently of the shifts. The condition on $`\Omega_N`$ makes (1) sufficient for the assertion without a count, by translating the whole integrand by $`S`$ and then removing the shift from the weight.

For a count on [the first type of labels](counts.md#1-three-kinds-of-labels) we may also remove the shift from the count by the invariance proved there. The change of the weight in the presence of a count costs $`o(1)`$ by the uniform second moment, boundedness of the weight and the $`L^1`$ translation bound. Apply (1) against $`Z\Omega_N`$.

For either other type translate as before and remove the shift from the weight alone. It suffices to show

```math
\|\mathbb E_S Z(t+S)U(t+S)\|_2^2
  =\mathbb E_{t,\Delta} Z(t)Z(t+\Delta)\overline{U(t)}U(t+\Delta)
  \longrightarrow0.
\tag{2}
```

Apply [the product identity](counts.md#3-conditional-bounds-and-the-product-identity) to the product of the two readings. It is a bounded continuous test on the joint observation, up to a vanishing error in probability by [the construction](shifts.md#3-a-common-base-and-extra-offsets). The weighted error tends to zero by uniform integrability. Its Haar integral is zero by the same conditional independence as in (1). This proves (2).

The omitted labels have arbitrarily small cost, proving (4) of [the statement](README.md#1-the-projection-result). Continuous bounded tests follow by taking compact cutoffs, approximating both the test and its conditional mean in limiting $`L^2`$, and using the second moment bound. The argument works along every subsequence with the specified alignment decisions. Auxiliary extractions to choose $`Q`$ do not change the conditional mean.

## 2. Factoring the remaining weight

We now prove Theorem 1. It suffices to treat continuous compactly supported $`H`$. Theorem 2 leaves the weight

```math
\Psi_N=\Omega_N (PH)(\mathcal L_N).
```

Let $`L`$ be the gcd of $`d`$, the generators of the aligned linear systems and their internal offset entries, so $`d/L`$ is bounded. With no aligned system take $`L=d`$. For a fixed common multiple $`m`$ of the levels this weight has period $`m/L`$. It changes by $`o(1)`$ in $`L^1`$ under $`NB |u|=o(1)`$. Indeed the internal observation at such a translation undergoes a physical shear and translations of size $`O(NB|u|)`$, fixing the physical coefficients. Use compact localization and continuity. At $`m/L`$ the integral change of frame is trivial on the levels.

For the labels in $`S`$ with $`\omega_d(S)\to0`$ set $`t=m\theta`$ and integrate over a period $`m`$ in $`t`$. The weight becomes a function of $`L\theta\bmod1`$. Use speeds $`mv`$ with the unchanged marks on the numerators, still functions of the new gcd and of total weight at most one per center. For every integer $`j`$,

```math
L\mid jmv\quad\Longrightarrow\quad d\mid (md/L)jv.
```

Hence $`\omega_L(mS)\le (md/L)\omega_d(S)`$, by averaging $`j`$ modulo $`d`$ and bounding the multiplicity of multiplication by $`md/L`$. The [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) now factors this part of the count against $`\Psi_N`$.

On the remaining labels $`v/B\to\infty`$ uniformly. Average the count over a symmetric interval of radius $`r`$ with $`NBr\to0`$ and $`Nvr\to\infty`$ uniformly there. This costs $`o(1)`$ against $`\Psi_N`$ by its translation bound and Cauchy–Schwarz. The averaged count concentrates in mean square by [the same fast-speed comparison](counts.md#2-projection-of-one-count). This proves Theorem 1.

## 3. The outside estimate with translated progressions

Use the setup of [the outside estimate](../affine-gaps/outside.md#1-the-claim), with the following simplification. We need **no** second step or speed bound $`e,C`$, and no separation between sparse grids. Keep the polynomial bounds there for the application. Let $`A`$ be a Boolean event on finitely many sparse counts with elections in multiples of $`d`$ of speed at most $`B`$. The outside count $`Z`$ can have any election in the sparse list, with every tested speed satisfying

```math
d/\gcd(d,D_N^2)\nmid v\quad\text{or}\quad v>B\log N,
```

where $`D_N`$ is the [subpower divisor loss](../projected-hits/cuts.md). Let $`F`$ be a Boolean combination of finitely many hit tests at the initial time on sublists of a fixed finite union of translated progressions of length $`O(N)`$. Then

```math
\mathbb E Z 1_A1_F=\mathbb E Z\,\Pr(A\cap F)+o(1).
\tag{3}
```

For the label set failing the divisibility condition, $`\omega_d=o(1)`$ by the sum over distinct denominators in the cited divisor-loss proof. The rest are fast. The weight $`1_A`$ has period $`1/d`$ and $`O(NB)`$ boundaries per unit interval. In particular it satisfies the translation condition of Theorem 1.

Before applying that theorem use [the reduction to structured data](../affine-gaps/outside.md#2-reduction-to-structured-data). For clarity, [the conditional color theorem](../relative-colors/README.md#1-ordinary-and-colored-observations) allows joint observation of all the sparse counts defining $`A`$ as well as $`Z`$. It does not require the exterior count to have its own step. All the horizontal tests used for $`F`$ are on dimension-one factors after the merger, so all their individual restrictions qualify. The sparse list meets any fixed rational window in $`o(N)`$ labels by the pair-sum energy test. The limiting conditional mean of $`1_F`$ on the ordinary and structured data with these counts included is the same as without them. Approximate this common function by continuous tests on finitely many of the ordinary and coefficient observations. Bounded second moments of $`Z`$ control the error in limiting $`L^2`$. Apply Theorem 1 to each approximation on the original sequence. This gives (3). The condition that the weight is a function of sparse counts is used for the color reduction, while Theorem 1 itself permits arbitrary weights as stated there.

## 4. Three sparse grids

Theorem 2 of [the translated three-grid result](../affine-gaps/README.md#1-theorems) holds with the sole grid requirement on $`W`$ being containment in three arbitrary grids of length $`N^{4/3+\rho}`$. We detail the modifications.

* In [the diagonal selection](../affine-gaps/transfer.md#1-the-two-estimates) use (3) of this chapter as the second estimate. It is uniform with all the indicated bounds fixed, by taking arbitrary sequences of the choices. Keep the separate first estimate, including the displacements for the translated tests. No separation exponent or lower rate is needed.
* After polynomial reduction, minimal prefix selection and pruning, use the [nested enlargements](../gap-grids/README.md#2-preparing-the-lists) directly, without mergers. Each grid still has length at most $`N^{4/3+o(1)}`$. One can repeat nonempty grids, or use [the two-grid argument](../affine-gaps/transfer.md#2-one-or-two-grids) when applicable. An empty residual contradicts the lower bound on the miss of the translated list.
* In [the three-grid comparison](../affine-gaps/transfer.md#3-three-separated-grids) the only use of separation was to supply the outside estimate at the initial translated miss event. The estimates at the enlarged grids, on the shared labels, and in the changeover calculation now all follow with (3) in its place. As there, retain the family elections on restricted counts. Truncate scaled velocities at a fixed bound when representing sparse counts at mesh sites as bounded interval tests at time zero. The first estimate with displacements still gives the path identities. The [same scalar inequalities](../gap-grids/balance.md#3-verification) give the contradiction.

This proves the uniform finite version. The [deduction for tight translated lists](../affine-gaps/README.md#1-theorems) applies verbatim with this grid requirement. In particular one first obtains more than $`.51N`$ labels on finitely many translated progressions. [Removal of translates](../affine-reduction/README.md#1-translated-progressions) gives the single-grid conclusion, and the sparse labels on an arbitrarily slowly growing linear scale are negligible by Cauchy–Schwarz on pair sums. This proves Theorem 3.
