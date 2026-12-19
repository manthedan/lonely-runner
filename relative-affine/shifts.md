# A shift preserving the internal observation

[Theorems](README.md) · [Sparse counts](counts.md)

## 1. The internal observation

For each factor take a horizontal lattice $`\mathcal B\subset\mathbb R^b`$ with covolume $`1/N`$ admitting a basis tending to zero, a linear form $`a`$ integral on this lattice and an offset row $`h`$ on $`r`$ layer variables. At time $`t`$ use the extended lattice of points

```math
(x,N((a(x)+h k)t+n),k),
  \qquad x\in\mathcal B,\quad n\in\mathbb Z,\quad k\in\mathbb Z^r.
```

The value $`a(x)+hk`$ is zero only at $`(0,0)`$ on each fixed bounded range of $`(x,k)`$ for large $`N`$. The linear lattice, on layer zero, has dimension $`D=b+1`$. Use [the ordinary observations](../progressions/bases.md#observations), including principal levels in an oriented basis. We may add [coefficient frames](../nil-marks/coefficients.md#2-the-observation). In particular the actual coefficients in physical coordinates depend only on the horizontal coordinate. Use the product Haar limit of the [coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure). Throughout we may pass to further subsequences.

Write $`g>0`$ for the generator of $`a(\mathcal B)`$. Call this factor aligned if

```math
d/\gcd(d,g)=O(1),\qquad \|a\|/B=O(1).
\tag{1}
```

In an aligned factor call a layer internal if

```math
d/\gcd(d,h k)=O(1),\qquad |h k|/B=O(1).
\tag{2}
```

For each of the ratios in (1),(2), and each fixed $`k`$, take the alternative of boundedness or divergence to infinity. The internal layers form a saturated subgroup by clearing bounded denominators and using the triangle inequality. Make a fixed unimodular change so they are the first block of layer coordinates. Call the complementary coordinates free. Write $`h_f`$ for their row. No fixed nonzero free combination satisfies (2).

The internal observation keeps the linear system and internal layers in every aligned factor, omitting all unaligned factors. On coefficients it restricts the polynomials to the same variables. Write $`P`$ for Haar conditional expectation on this observation.

## 2. Choosing the shift

There is a divisor $`Q\mid d`$ with a bounded number of distinct prime factors which gives the same decisions in (1),(2) when substituted for $`d`$. To see this, consider one row $`h`$ at a time and the first condition alone. Start at $`Q=1`$. If its bounded-denominator subgroup is too large, choose one fixed vector in the difference. A prime power in $`d`$ witnesses divergence on this vector, since the largest prime-power factor of a growing integer tends to infinity. Include that prime with its full power in $`d`$ and extract again for all decisions. The subgroup is saturated and its rank drops. Iteration suffices, taking the lcm for all rows including each single $`g`$. Extract so each selected prime is fixed or tends to infinity.

Take independent variables $`j`$ uniform modulo $`Q`$, $`u`$ uniform on $`[-1,1]`$ and $`\log R`$ uniform on $`[-2A_N,-A_N]`$. Use

```math
S=\frac{m_N j}{Q}+\frac{Ru}{NB},\qquad
\Delta=S_1-S_0
\tag{3}
```

with independent copies $`S_i`$. The positive integer $`m_N`$ is eventually divisible by every fixed positive integer, and $`A_N\to\infty`$. Take both sufficiently slow that all divergent ratios in (1),(2) with $`Q`$ still diverge on division by $`m_N e^{3A_N}`$. This is a diagonal choice for countably many sequences, allowing additional requirements in [the label split](counts.md#1-three-kinds-of-labels).

At any fixed level $`m`$, discrete shifts in (3) preserve the aligned linear and internal rows at that level, since the changes in phase are multiples of $`m`$. Real shifts change them by physical shears and translations of norm $`O(e^{-A_N})`$, leaving the actual horizontal polynomials fixed. The weight in [the theorem](README.md#1-the-projection-result) changes by $`o(1)`$ in $`L^1`$, by $`Q\mid d`$ and (1) there.

We record a property for [prime averaging](lift.md). For every fixed prime $`p`$ other than the finitely many fixed primes selected in $`Q`$, multiplication by $`p`$ permutes the discrete index modulo $`Q`$ for large $`N`$. It changes the continuous shift law by $`o(1)`$ in total variation, by translation of the uniform log-radius distribution. The same holds for $`\Delta`$, taking its discrete index modulo $`Q`$ and its real perturbation in $`\mathbb R`$ separately. A change of representative in the index changes the shift by a multiple of $`m_N`$.

## 3. A common base and extra offsets

Use $`t,t+\Delta`$ with $`t`$ uniform independently of $`\Delta`$. Construct the **joint observation** $`\mathcal J_N(t,\Delta)`$ as follows.

* For an unaligned factor take its two systems at these times as separate factors.
* For an aligned factor take just the system at $`t`$, augmented by one new layer slot for each free slot, with constant physical offsets given by the columns of

```math
(0,N h_f\Delta).
```

The new slots have zero speed in the time flow. Extend the coefficient system to all variables by [the same construction](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice), keeping the actual horizontal polynomials.

Read the second system of an aligned factor on the same internal variables and by adding the new offsets to the old free ones. This is the observation at $`t+\Delta`$ up to the vanishing shear and internal translation above. Equivalently change the two free blocks of layer indices by $`(k,l)\mapsto(k+l,l)`$ in the original and added slots. This is unimodular and preserves the coefficient lattices.

The joint observation converges to product Haar over its factors at each fixed level. This remains true with two independent shifts $`\Delta_1,\Delta_2`$, using three separate factors in the first case, and two new blocks of slots in the second. Here is the verification, including the dimension and separation conditions.

For an unaligned system there is a bounded $`x_N\in\mathcal B`$ such that for every fixed $`l\in\mathbb N`$, $`l>0`$,

```math
N\|l a(x_N)\Delta+\beta_N\|_{\mathbb R/\mathbb Z}\to\infty
  \quad\text{in probability} \tag{4}
```

for any prescribed phases $`\beta_N`$, uniformly in them. For an unbounded denominator in (1) choose a shrinking basis vector with largest denominator for $`Q`$. The lcm of the basis denominators is $`Q/\gcd(Q,g)`$, so the largest tends to infinity. We take $`m_N`$ sufficiently slow also for this largest denominator. A cyclic subgroup of order $`q`$ gives probability at most $`2K/N+1/q`$ for distance at most $`K/N`$. For an unbounded norm in (1) take a bounded lattice vector with $`|a(x_N)|\ge\|a\|/2`$, possible by the shrinking basis. Conditional on the radius and all shifts except its uniform variable the bound is

```math
O\left(K/N+K B e^{2A_N}/|a(x_N)|\right).
```

The same proof gives separation between the two added copies by conditioning on one shift.

For an aligned system every fixed nonzero integer combination $`z`$ of the extra columns satisfies

```math
N\left\|\sum_i h_f z_i\Delta_i+\beta_N\right\|_{\mathbb R/\mathbb Z}
  \to\infty \quad\text{in probability}. \tag{5}
```

Indeed on one nonzero block use the same estimates with $`h_f z_i`$ in place of $`a(x_N)`$ and (2) in place of (1).

Take deterministic shifts satisfying the countably many required separations, as in [the relative Haar argument](../relative-lattices/mixing.md#2-proof). The original linear marginal laws are unchanged. In the periodic-orbit argument of [the coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure) the extra slots are vertical and fixed under linear shears. The time-one matrices are integral with new speed entries zero. The linear projections of the tail Lie algebra give the full product. Indeed different original factors are separated by noncomparability as in [Bases](../progressions/bases.md#separating-the-factors), and an inner identification between shifted copies of the same system would give a bounded value in (4) for some fixed $`l`$ and zero phase. This is exactly the intertwiner calculation of the relative Haar argument, which needs only boundedness of $`x_N`$. The transpose exclusion there is unchanged.

For clarity about translations, use [the argument for added slots](../affine-gaps/corners.md#4-haar-law-with-the-extra-slots). In the abelianized quotient a missing translation would give a rational fixed point in a nonzero combination of equivalent modules. Pure polynomial combinations are excluded by [transport of the fixed point](../polynomial-marks/polynomial.md#transport-of-the-fixed-point), using the unchanged horizontal coordinates. An ordinary offset combination can mix with a polynomial only in linear dimension two and degree one, by the standard and dual representations of the special linear group. The physical horizontal coordinate of the transported fixed point is a bounded $`x`$ in a bounded-denominator enlargement of $`\mathcal B`$. Its layer coefficients are fixed rationals, with old part $`k`$. Invariance gives $`a(x)+h k=0`$, whence $`x=0,k=0`$ by the relation hypothesis. The remaining combination on the extra slots is nonzero. Boundedness of its vertical coordinate now contradicts (5) after clearing denominators. The possible degree-one term in dimension two contributes only a deterministic phase, as in the cited proof. The fixed rational combinations and denominator multiples require only countably many phases.

Recover the rest of the algebra by [the offset brackets](../polynomial-marks/polynomial.md#recovering-all-polynomial-translations) and [lower central lifting](../nil-marks/coefficients.md#lifting-the-lie-algebra). This proves the full Haar assertion, first for the deterministic sequences and then by diagonal selection in probability over the shifts. The constructions can be used jointly at every fixed finer level.

## 4. Two conditional consequences

Under this Haar law the two readings are conditionally independent given their common internal observation. On aligned factors this is the [restriction calculation](../affine-gaps/corners.md#5-restricting-the-haar-law). The free blocks after the unimodular change are disjoint. Compatible Lie polynomials $`P_1,P_2`$ with the same restriction $`P_0`$ extend by $`P_1+P_2-P_0`$, also on the scaled integral logarithm lattices. Thus restriction maps onto the group of compatible pairs, and the Haar image is the product over the common data. This argument works in all dimensions.

There is a second assertion, now about the **entire** joint observation including any coefficients not read in either copy. For a bounded continuous test $`F`$ on this observation write $`F_0`$ for its Haar conditional mean on the full first system. Then

```math
\left\|\mathbb E_\Delta F(\mathcal J_N(t,\Delta))
  - F_0(\mathcal L_N(t))\right\|_{L^2(dt)}\to0. \tag{6}
```

In the square use two independent shifts. Their two augmented systems have disjoint extra slots over all the first data, so the same restriction calculation gives the desired square limit. The mixed term follows by single-shift convergence. These assertions can first be used for compactly supported continuous tests, with continuous conditional means by local trivializations and integration of the independent factors. Bounded approximation handles null boundaries.

The assertion also holds with the second system as the reference, conditioning on $`t+\Delta`$. The change of variables to $`t+\Delta,-\Delta`$ preserves the underlying product distribution. For aligned factors use the index change $`(k,l)\mapsto(k,k-l)`$ on the old free and extra slots, giving the new initial offsets and the negatives of the added offsets. This change is integral and invertible at every level. The remaining shear and internal translations tend to zero, so bounded continuous tests have the same comparison by tightness. This proves the second version of (6).
