# The relative first moment with arbitrary horizontal marks

[Main results and proof index](README.md)

## 1. Statement

Use the [mixing hypotheses](mixing.md#1-the-relative-haar-law). Let $`\Omega_N`$ be any measurable function on the unit circle taking values in $`[0,1]`$, with $`\int\Omega_N\to\lambda`$. We may pass to subsequences for this and all other limits. We prove that [the conditional first moment formula of Incidence §1](../progressions/incidence.md#1-conditional-counts) is unchanged by the weight $`\Omega_N(Gt)`$, except for a factor $`\lambda`$.

More precisely, in one factor take arbitrary bounded-denominator horizontal and layer indices as in that formula, restricted to a fixed bounded region in the scaled coordinates. The speeds on the chosen indices are nonzero integers. Write $`X_N`$ for their raw count at radius $`1/N`$, counting both signs if selected. Let $`F`$ be a fixed bounded continuous test of all the observations at any fixed finite levels. Then

```math
\mathbb E[\Omega_N(Gt) X_N(t)F(L_N(t))]
  -\lambda\,\mathbb E[X_N(t)F(L_N(t))]\longrightarrow0. \tag{1}
```

The test may also be bounded with a discontinuity set of product Haar measure zero. This follows by approximation and uniform integrability of the counts. Thus when $`\lambda>0`$ the conditional first moment given the observations under the normalized weight is exactly the same in the limiting law as for uniform time. The statement for countably many observations uses (1) on finite cylinders and uniqueness of finite measures.

In horizontal dimension one we allow zero layers in (1) provided that the **offsets of that factor** are omitted from $`F`$ when testing a zero layer. All other factors can be observed in full. Nonzero layers are allowed with their own offsets included.

## 2. Reduction to primitive incidences

We give the changes needed to [the incidence proof](../progressions/incidence.md), in particular to its prime averaging and its identification of the density. In an extended lattice a primitive point means a point whose integral column including the layer has content one. For the moment fix an integral layer $`k`$, a horizontal box, a level $`m`$ and the residue of the integral column modulo $`m`$. Mark primitive points by arbitrary zero-one functions of the original horizontal integer columns, possibly changing at every $`N`$.

All unmarked full-window counts used below are uniformly integrable. In the homogeneous layer this includes horizontal dimension one, since the mesh first moment tends to volume after removing the origin and the limiting Siegel mean equals that volume. For nonzero layers use the torus mean, as in [Incidence §1](../progressions/incidence.md#1-conditional-counts). In particular restricting to compact frame sets and then exhausting gives a loss tending to zero in first moment, even with the extra weight. We work first with bounded continuous incidence tests supported on bounded positions, using local frame charts and omitting the origin in the homogeneous case.

As in [Incidence §2](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit), for given real point position and original column residue the unmarked incidence law gives invariant probability on the remaining fiber, including independent copies of the other observations. We first show that the weighted marked integral of any test of mean zero on each such fiber tends to zero. This step allows arbitrary horizontal marks, with no limit required of them.

## 3. Prime averaging with an additional weight

Write $`I(F)`$ for the integral of the marked incidence sum with the extra weight. In the transformed integral $`I_p(F)`$ use time $`pt`$ and the transformed point as in [Incidence §4](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence), **including the weight $`\Omega_N(pGt)`$ at the transformed time**. As there, keep the transformed point only if primitive. The prime average with cutoff $`P`$ and reciprocal sum $`H_P`$ satisfies

```math
\left|I(F)-H_P^{-1}\sum_{p\le P} I_p(F)\right|
  \ll_F H_P^{-1/2}. \tag{2}
```

Use exactly the primes in the cited argument, so in particular the old residues agree and $`H_P\to\infty`$. Indeed, when one changes back to the target time, the weight for each fixed target point is common to every prime and every preimage. It depends only on that time modulo $`T_N`$. The absolute discrepancy estimate by the divisibility indicators of its vertical integer is unchanged. No coprimality between $`G`$ and the averaging primes is needed.

For the fiber-mean part of the transformed tests now drop the marks and the extra weight after taking absolute values. For each fixed $`p`$ the integral in the upper limit as $`N\to\infty`$ is bounded by the unmarked integral of the absolute value of the conditional mean at the old information. As $`p\to\infty`$ this costs $`o(1/p)`$ by [incidence-fiber mixing](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber) and the vertical change of variables $`z'=pz`$, including [other factors](../progressions/incidence.md#6-other-independent-observation-factors).

For clarity, the only case additional to that mixing proof is $`d=1`$, $`k=0`$, without its own offsets. The canonical primitive point is the last basis vector. The stabilizer in the linear group is the shear group and the quotient base $`\mathrm{SL}_1`$ is trivial. For primes $`p\equiv1\bmod m`$ the horizontal enlargement matrix is $`1/p`$, compatible with the old level. The $`p`$ lifts of the single horizontal line give the shear coordinates $`\xi/p+ma/p`$ for $`0\le a<p`$, modulo $`m`$, up to a common translation from the real frames. Indeed in the canonical coordinates the lifts of the new first generator are the first vector divided by $`p`$ plus these multiples $`ma/p`$ of the last vector. The exceptional vertical line destroys primitivity and has probability $`1/(p+1)`$. Every fixed nonzero shear frequency is killed for all sufficiently large $`p`$. This proves the required mixing by density. The transitivity and stabilizer lift in the homogeneous case hold here too, by the same shear matrices.

It remains to estimate the centered differences. In a fixed dyadic block $`Q\le p<2Q`$ take the absolute value of the sum of the centered differences multiplied by their respective weights at $`pGt`$, then discard the mark. The unmarked integrals needed here have the original limiting law, **jointly independently of the vector**

```math
(\Omega_N(pGt))_{p\ \mathrm{in\ the\ block}}.
```

Indeed, take any subsequential limit of the vector in its finite-dimensional compact cube. For products of a continuous function of the vector and a continuous observation test, independence follows from [the relative Haar law](mixing.md#1-the-relative-haar-law), since the whole vector is a function of $`Gt\bmod1`$. Take levels containing all the primes in the block as well as the old levels. The incidence sums pass to this product limit by local frame charts, approximation and uniform integrability, exactly as for unmarked incidence convergence. The conditional means here are finite averages over the extra lines, so the same local argument applies to them.

In the limiting law condition on that vector, the old observations and the point at which the sum is evaluated. The centered differences use independent new prime data. Their weighted sum has conditional first absolute moment $`O_F(\sqrt Q)`$ by the second moment, even if the weights are highly correlated with one another. The source window has vertical width $`O_F(1/Q)`$ and hence incidence mass $`O_F(1/Q)`$. This gives $`O_F(Q^{-1/2})`$ in the upper limit, summable over the dyadic blocks including partial blocks. Together with the mean estimate and (2), taking $`N\to\infty`$ before $`P\to\infty`$ proves the assertion for fiber-mean-zero tests. Subtracting the unmarked fiber mean of a compactly supported test is legitimate as in [Incidence §4](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence), using continuity and the bounded position support.

## 4. The marked position marginal

We can now use a test of the real position and the fixed residue alone. First impose primitivity only at primes up to a fixed cutoff. These conditions, together with the old residues, are a finite list of congruences on the original horizontal and vertical integers. Arbitrary horizontal marks cause no difficulty. By [the vertical residue estimate](centers.md#3-arbitrary-fixed-vertical-residues) the weighted and ordinary marked integrals differ by $`o(1)`$ after multiplying the ordinary integral by $`\lambda`$. The point at zero in the zero layer is omitted. The tail cost of imposing full primitivity is bounded even with the weight by the ordinary tail from [Incidence §5](../progressions/incidence.md#5-identification-of-the-density). For nonzero $`k`$ only its finitely many prime factors matter. For $`k=0`$ the count of nonzero horizontal columns in $`p\mathbb Z^d`$ is $`O(N/p)`$ by the packing argument there, and a multiple of $`p`$ in the vertical position costs another factor $`1/p`$ because the speed is divisible by $`p`$. This gives a vanishing tail including $`d=1`$.

This proves (1) for the primitive tests by Section 3, also applied with constant weight one. Finally every rational point in the selected count is a positive rational multiple of a primitive point. On compact frame sets only finitely many such multipliers occur for fixed denominator and position bounds. For each multiplier the mark is still on the original horizontal column, with one further fixed congruence imposing integrality of the scaled vertical integer. This is the decomposition of [Incidence §5](../progressions/incidence.md#5-identification-of-the-density). Use (1) on each term, then exhaust the frame sets. This proves (1) and, together with the original identification of the marked density, the relative first moment formula.
