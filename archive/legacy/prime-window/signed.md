# A signed auxiliary prime

[Main results and proof index](README.md)

We extend [the projected estimate](projected.md). The extra test will allow us to remove a common prime from all three multipliers by averaging products of signs. A single role may now carry two prime windows, of which the larger has random signs.

## 1. Parameters and variants

Use the scales and labels of the projected estimate. The following variants will be used. Choose an arbitrarily small fixed $`s>0`$. An ordinary window has exponent $`0<\beta\le\beta_*`$, where $`\beta_*`$ is sufficiently small given $`s`$. Its prime set is an interval of primes in $`[H^{\beta+o(1)},2H^{\beta+o(1)}]`$ with up to $`O(H^{\beta-c})`$ omissions, $`c>0`$. Its multiplier test is the number of primes on the list dividing the nonzero multiplier. We may omit the ordinary window, in which case set $`\beta=0`$ and use weight one.

In addition there can be an auxiliary window of exponent $`\gamma>0`$ with an arbitrary subset of primes in $`[D,2D]`$, $`D=H^{\gamma+o(1)}`$. The test is

```math
\sum_{\pi\mid m_{\mathrm{mult}}}\varepsilon_\pi,
```

summed over this window with independent uniform signs. Multiply the two tests. We take $`\beta\le\gamma/1000`$ in this case. Without this test put $`\gamma=0`$. The following ranges are allowed:

```math
H/P\le h\le H^{1+\lambda_*+o(1)},\qquad
1\le\lim\log_H P\le1.05,\qquad
3-\delta_*\le\lim\log_H N\le 5,\qquad 1\le Q\lesssim H.
```

Here $`\lambda_*,\delta_*,\gamma,\epsilon,\eta`$ are sufficiently small in absolute terms. Keep $`\eta<\min(\epsilon/20,\kappa/2000)`$ as before. These hypotheses apply also to a shorter scale from an individual prime after decreasing the upper bound on the original prime exponents.

Use a rational family with

```math
qU\lesssim hH^{2+\delta_1}/Q,\quad
|p_B-1|\le1,\quad 0\le p_B\le1+\delta_1,
```

where $`\delta_1>0`$ is sufficiently small in absolute terms. This $`\delta_1`$ denotes slack, independently of the operator amplitude of [Projected](projected.md), which we call $`\delta_{\mathrm{op}}`$ below. Allow any of the three families there, with $`4\gamma`$ in its case 3 replaced by the same slack $`\delta_1`$. Use either the full multiplier or one exact gcd with $`q`$ as there. At each $`q`$ separate out each prime on either list dividing $`q`$, leaving the remaining primes in the aggregate test. In a separated term with one or two specified primes, each such prime is required to divide the multiplier, and signs of specified primes are scalar factors. Thus the inclusion-exclusion in Projected uses a divisor $`D_0`$ also divisible by the specified primes, taking least common multiples. The **remaining** active windows omit all primes dividing $`q`$.

On each band project as in Projected, retaining $`r>1`$ everywhere and $`r=1`$ for $`|u'|>H^\eta`$. Take selections exactly as there, and write $`\beta'`$ for the exponent of the ordinary window if it remains, zero otherwise.

**Claim.** Outside a set of signs of probability smaller than any fixed negative power of $`H`$, a selection of the stated size requires the following conditions.

* The auxiliary window is absent or its prime has been specified as a divisor of $`q`$.
* We have $`l<s`$ and all bounds (12) in [Projected §7](projected.md#7-consequences-on-a-short-interval) with $`s`$ in place of $`\tau`$.

These are statements about limiting exponents. In the second conclusion the upper bounds for $`e+y+v`$ and $`-t`$ apply as stated even when $`l<0`$, as seen below. All uniformity in exponents may be read by subsequence contradiction on compact parameter ranges.

## 2. Uniform control of the signs

For an active auxiliary window, the term at an angular point, or the full circle sum at a given angle, has the form

```math
\sum_{\pi\in\mathcal D_q}\frac{\varepsilon_\pi}{\pi}
F_\pi.
```

The functions $`F_\pi`$ are the terms after replacing the multiplier by $`\pi`$ times a shorter one. For example in the projected operator $`F_\pi`$ has length $`L/\pi`$ and the same physical input with the unit coordinate permuted by $`\pi`$. Its test is the remaining ordinary one or the smooth test alone.

Simultaneously for the projected operators, their first derivatives in the real parameter, and the other circle sums with any of the stated divisor restrictions, we can use

```math
\left|\sum_{\pi\in\mathcal D_q}
\varepsilon_\pi F_\pi/\pi\right|^2
  \lesssim D^{-2}\sum_{\pi\in\mathcal D_q}|F_\pi|^2. \tag{1}
```

An error smaller than any prescribed fixed negative power is understood. Indeed for any fixed values the sign tail with a $`\log^2 H`$ enlargement in absolute value is $`\ll\exp(-c\log^4 H)`$ by the exponential moment inequality, applied to the two coordinates. There are only polynomially many indices with all divisor choices included. The continuous parameters can be sampled on a sufficiently fine inverse-power net since all functions have polynomially bounded first two derivatives, by their explicit finite sums with bounded physical support. Use a countable sequence of accuracies tending to infinity sufficiently slowly. The exceptional probability remains smaller than any fixed negative power. No uniformity over the label list is needed in this argument. It is fixed before taking signs. We also use (1) for the underlying scalar kernels at arbitrary phase by the same argument.

## 3. Ordinary simultaneous squared norm

First suppose (4) of Projected holds, with the ordinary sample separation for $`p=0`$. If the auxiliary test remains active then

```math
p-e\ge\gamma/2
```

by (1) and the first norm bound. The level with $`S`$ samples gives, for some $`\pi`$ at the index, a lower bound

```math
\int_{\text{selected}} |F_\pi|^2
\gtrsim D S\delta_{\mathrm{op}}^2.
```

Use counting and real Lebesgue measure. Pass to a comparable level of $`F_\pi`$ within that set, of measure exponent $`\sigma'\le\sigma`$, preserving this lower bound up to subpowers. The normalization on the right in Projected (2) now agrees with the length $`L/\pi`$ in place of $`L`$, since $`D`$ multiplies both expressions. All gains $`p+f`$ used in the ordinary simultaneous case therefore remain unchanged. The permutation preserves the first norm, squared norm and exact conductor. The same argument with no auxiliary test uses the original level. Denote the length loss by $`b=\gamma`$ if the auxiliary test remains active and $`b=0`$ otherwise.

For $`p>0`$ use the two unsubtracted path counts in [Projected §§4 and 7](projected.md#4-a-preliminary-restriction-when-the-samples-overlap), at the single chosen index. This gives

```math
p+f\le l-b-e+f,\qquad
C<3(l-b),\qquad C\le3l-4b-p-e-2y-2v. \tag{2}
```

Indeed use $`l-b`$ instead of $`l`$ in the two path lower bounds, keeping $`l`$ in $`\sigma=3p+u_0-l-e-y`$ and using $`\sigma'\le\sigma`$. The larger-$`C`$ branch would imply $`p+b+e+2y+2v\le0`$. A negative measure exponent is handled by using one angular point, gaining twice the defect in the count comparison as there.

If $`b>0`$ then $`p\ge b/2>\beta'`$. Thus the coarse smooth estimates in [Operator §1](operator.md#1-individual-estimates) with cost $`\beta'`$ on the shorter operator exclude the diagonal and give

```math
p+f\le(3\sigma-C)/4+\beta',\qquad
p+f\le C/2-3(u_0+y+2v)/4+\beta'.
```

A level of nonpositive exponent already contradicts $`p>\beta'`$ by the angular bound at one point. Eliminating $`u_0`$ gives $`C\ge3l-p-8\beta'`$, which contradicts (2) since $`b\ge1000\beta'`$.

If $`b=0`$ and a primary window remains, the no-loss argument of [Projected §3](projected.md#3-where-there-is-no-loss) shows $`l<s`$ when $`p>0`$. When $`p=0`$, [Projected §7](projected.md#7-consequences-on-a-short-interval) first gives $`C=0`$ irrespective of $`l`$, and hence $`f\le\beta'`$ by the character estimate if $`f>0`$. This forces $`l<s`$ since $`C\ge\ell-\beta'`$ by localization. When neither test remains use the ordinary smooth estimate. The case $`p=0`$ is impossible by the ordinary witness argument of [Rational §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large), including $`C=0`$, since at $`r=1`$ the real band is high and at $`r>1`$ the witness residue is a unit. For $`p>0`$ the ordinary argument through (2) gives $`C=3l-p`$, $`e=f=y=v=0`$. Since $`C\ge3(p+f)`$, we have $`p\le3l/4`$ and the ordinary positive-kernel exclusion applies. This also verifies the smooth use at $`r=1`$ with real frequencies away from zero.

Finally if $`p=0`$ and $`l<0`$, $`0\le\ell=l+f`$ gives $`l\ge-\beta'`$. Thus $`t\ge-y-v=0`$ in this case and the upper bounds of Projected (12) still hold. The argument establishing all other size bounds in (12) is unchanged.

## 4. Overlap

Use [Projected §§4–6](projected.md#4-a-preliminary-restriction-when-the-samples-overlap) with slack $`\delta_1`$ instead of $`4\gamma`$ in the denominator hypotheses. We check its applicability. All extensions here concern parameters tending to zero in that outer compactness argument:

```math
\delta_1,\ \delta_*,\ \lambda_*,\
\epsilon,\ \eta,\ \beta_*,\ \gamma\longrightarrow0.
```

In particular the limiting $`t\le1`$, $`\nu\ge3`$ and $`\alpha\ge0`$ used there all hold. The hypotheses on the scale $`P`$ keep $`\lambda`$ uniformly bounded. For the original angular lower level use (7) there with vanishing cost $`\gamma+\beta_*`$ in the fixed configurations. Indeed when both windows remain active, partition both primes, change the multiplier by their product and use the smooth estimates with length divided by that product, applying Cauchy with the two reciprocal-prime weights. No sign estimate is needed for this step. The unsubtracted path bounds for the original coefficients apply directly. All coefficient absolute values are subpower on nonzero multipliers by divisors.

The first-moment estimate for exceptional frequencies needs only an absolute sum bound on the normalized coefficients. The character estimate and angular estimate on the retained conductor use the same vanishing cost. For the positive test one replaces $`\pi`$ in (3) and (4) of [Operator §2](operator.md#2-pointwise-and-positive-bounds) by the product of any remaining primes and uses their product scale. Divisor counting gives the same coefficient bounds. If no prime remains use the ordinary positive test. The constant term is negligible because the limiting $`\alpha`$ is strictly positive when the choice of $`\zeta`$ is made. The rest of the argument at the quotient uses only the length of the short factor and the absolute coefficient bound. Thus the outer limiting contradiction is unchanged. Combined with §3 this proves the claim.
