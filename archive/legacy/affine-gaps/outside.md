# A sparse count against an inside event and the translated grids

[Statement](README.md) · [The shift rectangle](corners.md)

## 1. The claim

Use polynomially bounded positive integer speeds. Let $`G`$ be a selection on finitely many translated grids of length $`O(N)`$ and $`W`$ a sparse list, each of at most $`N`$ speeds. Use positive integer steps $`d,e`$ of at most polynomial size and bounds $`B,C\ge1`$ with

```math
N\operatorname{lcm}(d,e)/\min(B,C)\to\infty.
\tag{1}
```

For a sparse sublist count hits at $`(v,n)`$ with $`N(vt-n)`$ in a prescribed interval for each label in a fixed bounded range. Use the least-speed election at each center in a specified sublist of $`W`$, allowing subsequent restrictions retaining those masks. Use the following data.

* $`A`$ is an event given by any bounded function with values in $`\{0,1\}`$ of a fixed number of such counts. Their elections are on multiples of $`d`$ at most $`B`$.
* $`Z`$ is a single count, with election on multiples of $`e`$ at most $`C`$. Its tested labels satisfy

```math
d/\gcd(d,D_N^2)\nmid v\quad\text{or}\quad v>B\log N,
\tag{2}
```

where $`D_N`$ is the [subpower projection loss](../projected-hits/cuts.md).
* $`F`$ is any Boolean combination of a fixed number of hit events for sublists of $`G`$ at the initial time at radius $`1/N`$.

Then

```math
\mathbb E[Z1_A1_F]=\mathbb E Z\,\Pr(A\cap F)+o(1).
\tag{3}
```

The estimates are uniform at fixed bounds and specified lower rates of divergence in (1), since the argument applies to arbitrary sequences of all the choices.

## 2. Reduction to structured data

Pass to subsequences for limiting observations and means. Use [one-dimensional presentations](../progressions/bases.md#1-presentations) for the translated grids. In particular each finite system gives finitely many factors with mutually escaping reduced ratios as in [the rectangle estimate](corners.md#1-affine-observations). Indeed each translated progression starts with one horizontal coordinate and one offset. Drop pieces of size $`o(N)`$ at negligible probability cost. Combine comparable steps and remove bounded relations using the cited construction. The horizontal dimension remains one on each positive-density piece. The given masks become arbitrary horizontal colors at fixed bounded layers, possibly with fixed denominators. Speed bounds are preserved on fixed windows, using the occupied layers. We can take time modulo $`N!`$ since all the original events and counts have period one.

For (3) we can replace $`1_F`$ by bounded tests of the ordinary and structured observations in [the rectangle estimate](corners.md#1-affine-observations). To see this, apply [conditional independence of the colors, Theorem 1](../relative-colors/README.md#1-ordinary-and-colored-observations), distinguishing all restrictions. In dimension one they all qualify. The whole sparse list meets every fixed rational window in $`o(N)`$ labels, by Cauchy–Schwarz on pair sums. Thus all counts in $`A,Z`$ are eligible outside counts there. The masks have the required divisibility monotonicity. Each count has bounded second moment by the distinct-center bound. In a joint limiting law one can test arbitrary bounded functions of the finite vector of counts. Indeed its values are discrete and one may take successive limits of the test values on each fixed vector, exhausting by tightness. A factor $`Z`$ can be truncated with uniformly small error.

Now the conditional expectation of $`1_F`$ given the ordinary and structured data together with these sparse counts equals its conditional expectation given the ordinary and structured data alone. The readings for the translated masks follow by compact chart exhaustion with null boundaries. Approximate the resulting bounded function by finite tests on the [coefficient systems](../nil-marks/coefficients.md#2-the-observation), taking products of compactly supported continuous functions at separate factors. Approximation in limiting $`L^2`$ suffices by the second moment bound. This proves the reduction, including for the expression without $`Z`$. All later estimates for these tests are on the original finite sequences, before applying the approximation in the limiting law.

## 3. Keeping the internal variables

Use [the alignment definitions](corners.md#1-affine-observations). For every factor aligned with $`(d,B)`$, replace its test by its conditional mean on the internal restriction. This preserves both integrals in (3) up to $`o(1)`$ by [the rectangle estimate (4)](corners.md#2-the-estimate). Indeed $`1_A`$ has period $`1/d`$ by the inside elections and $`O(NB)`$ boundary points per unit interval. A bounded truncation of $`Z`$ has period $`1/e`$ and $`O(NC)`$ boundaries. These give the two translation estimates. Remove truncation by bounded second moments. Restricting to one fixed product at a time, put all the replaced tests together with $`1_A`$ in a weight $`\Omega_N(t)`$, assumed bounded by one by scaling. Call the product of the remaining tests $`D(t)`$.

There are positive integers $`L\mid d`$ and $`m_0`$ with $`m_0 d/L`$ bounded for which

```math
\Omega_N(t+m_0/L)=\Omega_N(t),\qquad
\|\Omega_N(\cdot+u)-\Omega_N\|_1=o(1)
  \quad\text{if }NB|u|\to0.
\tag{4}
```

Indeed take $`L`$ the gcd of $`d`$ and the internal rows, including the aligned steps, and take $`m_0`$ a common multiple of the levels. All the indicated row entries are $`O(B)`$, with $`Na=O(B)`$ for the horizontal steps. At a period the vertical integer changes by a multiple of the level, leaving the horizontal polynomials unchanged. For small $`u`$ the physical shear and internal offset changes are $`O(NB|u|)`$, also fixing the horizontal polynomials. Use compact localization and continuity, or bounded continuous approximation on the smaller observation. We can work with these continuous conditional means throughout.

## 4. Removing the remaining factors

For fixed unaligned tests $`D`$ we have

```math
\mathbb E[\Omega_N D]=\mathbb E\Omega_N\,\mathbb E D+o(1),\qquad
\mathbb E[Z\Omega_N D]=\mathbb E[Z\Omega_N]\,\mathbb E D+o(1).
\tag{5}
```

First the unaligned observations, at all fixed levels with coefficients, have their usual joint law independently of any fixed vector of weights $`(\Omega_N(pt))_p`$ at fixed positive integer dilations. Use the shifts $`S`$ of [the rectangle construction](corners.md#2-the-estimate) with $`m`$ also divisible by $`m_0d/L`$. They preserve all weights in $`L^1`$ up to $`o(1)`$ by (4). At the unaligned steps the two bases at independent such shifts are separated by [the phase bound (6)](corners.md#3-what-is-common-to-two-corners). Therefore the two resulting systems have independent limiting laws, by [the doubled argument](corners.md#4-haar-law-with-the-extra-slots) with no extra slots. Expanding the squared norm of the average under $`S`$ proves convergence in $`L^2`$ to the mean, as in [the linear calculation](../gap-grids/projection.md#1-a-weight-with-two-ways-to-separate). This gives independence and the first equality.

For the second use [prime averaging for a single winner count](../slope-colors/centers.md#1-prime-averaging), taking the two copies there identical. For primes $`p\equiv1\bmod m`$ and reciprocal sum $`H_P`$ up to $`P`$, and with $`Z_p`$ using the given intervals divided by $`p`$, it gives

```math
\mathbb E[Z\Omega_N D]=
  \frac1{H_P}\sum_{p\le P}\mathbb E[Z_p(t)\Omega_N(pt)D(pt)]
  +O(H_P^{-1/2}).
```

It suffices to take a centered test $`D`$ in the dense span of [the observation test argument](../slope-colors/centers.md#2-observation-tests). In particular one may include constants in forming the centered tests. Let $`T_pD`$ be the average over the new prime data given the old observations. We detail the two estimates in the presence of $`\Omega_N`$.

* The remainders $`D(pt)-(T_pD)(t)`$ in a fixed dyadic block are centered and independent in the limit given the old observations **and** the vector of weights. Indeed the new prime lines and coefficient lifts are determined by finer levels of the same unaligned systems, independent of that vector by the first part of the proof. Given the old observations they satisfy the [independent lift law](../nil-marks/prime.md#2-changing-time-by-a-prime). The maximal partial sum after multiplying by the weights therefore still has fourth norm $`O_D(\sqrt Q)`$ in upper limit on $`[Q,2Q)`$. At each possible hit the primes for the scaled interval form an interval. The enclosing count at radius $`K/Q`$ in scaled error, for fixed $`K`$, has $`L^{4/3}`$ norm $`O_K(Q^{-3/4})`$ as in the observation test argument. Hence the cost is $`O_{D,K}(Q^{-1/4})`$ before normalization, summable over dyadic blocks.
* The same argument's ordinary nonnegative majorant $`G_p`$ for $`|T_pD|`$ has Haar integral $`o_{p\to\infty}(1)`$. Drop the weight in absolute value. By [the unconditional sparse first moment with ordinary observations](../slope-local/README.md#1-statement), at each fixed $`p`$ we obtain

```math
\limsup_N |\mathbb E Z_p(t)\Omega_N(pt)(T_pD)(t)|
  \le (2K/p)\|G_p\|_1.
```

Take $`N\to\infty`$ before $`P\to\infty`$. These bounds give the second assertion of (5) on centered tests and then in general by bounded approximation and the second moment bound.

## 5. The weight itself

It remains to prove $`\mathbb E[Z\Omega_N]=\mathbb E Z\,\mathbb E\Omega_N+o(1)`$. Split by (2). In the divisibility case set $`t=m_0\theta`$ and integrate over a period $`m_0`$ in $`t`$. In the variable $`\theta`$ the weight is measurable modulo one in $`L\theta`$. The speeds $`m_0v`$ still use valid gcd masks, by retaining the same test at numerator $`n`$ as before scaling. The total per center is at most one. Also $`L/\gcd(L,D_N)\mid m_0v`$ would imply $`d\mid D_N^2 v`$ since $`m_0d/L`$ divides $`D_N`$ eventually. This is excluded. Use [the projection corollary](../projected-hits/cuts.md).

For the remaining speeds average the count over translations of radius $`1/(NB\sqrt{\log N})`$. This costs $`o(1)`$ against the weight by (4) and Cauchy–Schwarz since the weight is bounded and the count has bounded second moment. The averaged count concentrates in mean square by [the fast-speed comparison](../overlap-grids/README.md#3-conditioning-in-one-direction). All these averages can use the fixed period $`m_0`$. This proves the assertion, hence (3) by (5) and the replacements in §§2–3.
