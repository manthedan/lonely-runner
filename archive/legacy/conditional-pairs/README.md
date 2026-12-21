# Conditioning two small hits on an arbitrary family of phases

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`t`$ be uniform on $`\mathbb T^d`$ and let $`H`$ be a rational subspace of $`\mathbb Q^d`$. We condition on the full collection $`\mathcal H`$ of phases $`P\cdot t\bmod1`$ for $`P\in H\cap\mathbb Z^d`$. The dimension, the subspace and the integer coefficients may all vary with $`N\to\infty`$.

## 1. The estimate

Take two lists of at most $`N`$ distinct integral rows each, all outside $`H`$. The lists may overlap. Write $`X=k_X P_X`$ with positive content $`k_X`$ and primitive row $`P_X`$. Directions are lines through zero. Choose a common primitive orientation on each line, changing the sign of a center coordinate when necessary.

For each ordered pair $`(X,Y)`$ on **distinct directions**, choose real intervals $`I_{XY},I'_{XY}\subseteq[-K,K]`$ with $`K`$ fixed. At the hits

```math
N(X\cdot t-m)\in I_{XY},\qquad
N(Y\cdot t-n)\in I'_{XY},\qquad m,n\in\mathbb Z,
```

assign any weight

```math
\psi_{XY}(\gcd(m,k_X),\gcd(n,k_Y))\in[0,1].
```

This makes sense with any lift of $`t`$. The integers at hits are unique for $`N>2K`$. Write $`J(t)`$ for the sum of the weights of the hitting pairs. Zero weights allow any fixed family of pairs. Let $`\bar\psi_{XY}`$ be the mean of the weight for independent uniform $`m,n`$ modulo $`k_X,k_Y`$.

Assume both of the following.

* At least one list has additive energy $`o(N^3)`$, counting ordered solutions of $`X_1+X_2=X_3+X_4`$ within that list.
* In at least one list, possibly the other one, the active centers are disjoint on each line. A center $`m/k_X`$ modulo one is active for row $`X`$ if any positive weight is allowed there with any partner and any partner residue. Use the chosen orientation in comparing centers. For example, at each center one may elect the least positive content among those representing it.

**Theorem.** With no bound on row sizes or multiplicities of directions,

```math
\left\|\mathbb E[J\mid\mathcal H]
  -\frac1{N^2}\sum_{X,Y}
|I_{XY}|\,|I'_{XY}|\,\bar\psi_{XY}\right\|_1=o(1).
\tag{1}
```

Thus the same approximation to $`J`$ holds inside any integral against an $`\mathcal H`$-measurable function bounded by one in absolute value. The subtracted constant is exactly the unconditional mean by independence of each pair of phases.

A [one-sided extension](capped.md) removes the disjoint-center assumption entirely. Cap the sum of nonnegative scores over one label at each fixed time and each fixed partner. The conditional score then obeys the upper estimate in (1), with the full hit mean on the right, even for intervals depending jointly on both numerator gcds.

The [counterexamples](examples.md) show the need for both conditions, even with unweighted centered intervals in dimension two. For a single sparse list the theorem gives [the conditional second factorial moment](moments.md) counting all pairs of different elected rows, including those on the same line.

## 2. The planar estimate

Work first with two coordinates and $`H`$ the first coordinate axis. The [unweighted argument](conditional.md) reduces to selected differences of pairs of sets of integers. It uses [the arithmetic comparison on transverse coordinates](../angle-products/angular-line.md) and [the mark deletion theorem](../pair-concentration/progressions.md). The key step is to translate randomly sampled pairs of sets apart while keeping only the selected differences. This permits the use of a small second moment of difference multiplicities across the samples.

[The weighted argument](radial.md) introduces masks of the two numerator gcds. After projection their average is a single weight depending on a numerator gcd on each difference grid. The [square-sum estimate](../wide-grids/README.md#1-a-square-sum-estimate) then gives the required concentration.

We spell out the two minor extensions needed to obtain (1). For an arbitrary joint weight, discard rows of the elected list with active fraction below $`\delta>0`$, and let $`\delta\downarrow0`$ after the proof. The cost is $`O_K(\delta)`$ by pair independence. In [the calculation of the projected weight](radial.md#1-projection-of-the-masks), average $`\psi_{XY}`$ itself over the congruence solutions. The same common-unit action works since both gcds are preserved. The mean of the projected weight is $`\bar\psi_{XY}`$.

For the general intervals the unmasked real kernel in [the projection](conditional.md#1-the-projected-interval) is

```math
\frac1b\int_{I_{XY}/N}
\mathbf1_{I'_{XY}/N}\big((a h-z)/b\big)\,dh,
```

up to reflection in $`z`$. Its integral is $`|I_{XY}|\,|I'_{XY}|/N^2`$, and its height and enclosing radius have the same bounds as there. Its positive superlevel sets are intervals, possibly translated. Apply the weighted selected-differences estimate to these intervals with their enclosing radii. Indeed in [the variance bound](radial.md#2-weighted-selected-differences) the mean bound and same-center contribution used for the two square-sum parameters can both use the larger centered intervals. The bound on deleted mass is also unchanged. This proves the planar statement for all the indicated tests.

## 3. Arbitrary dimension

We may assume $`1\le h=\dim H<d`$, the other cases being immediate. Use a unimodular change of coordinates to make $`\mathcal H`$ the first $`h`$ phases. This is possible since $`H\cap\mathbb Z^d`$ is saturated. Each row has nonzero component in the remaining coordinates.

Fix $`N`$. The norm in (1) is the integral of $`J-\mathbb E J`$ against the sign of its conditional mean. Approximate this sign by a continuous function $`f`$ of the first $`h`$ coordinates, bounded by one in absolute value, to make the integral accurate within $`1/N`$. This uses ordinary $`L^1`$ approximation since $`J`$ is bounded at fixed $`N`$.

Use independent uniform $`u,v`$ on the circle, and for an integer parameter $`B`$ set

```math
t_j=B^{j-1}u\quad(1\le j\le h),\qquad
t_j=B^{j-1}u+B^{d(j-h-1)}v\quad(h<j\le d)
```

modulo one. As $`B\to\infty`$ this torus law tends weakly to Haar by testing integer characters, since a nonzero character has eventually nonzero first frequency. The test $`f(J-\mathbb E J)`$ is Riemann integrable.

The projected rows have nonzero second component for sufficiently large $`B`$. They are distinct within each list and preserve all two-sum relations in both directions by the polynomial identity test. The coefficient at exponent $`i-1+d(j-h-1)`$ of a projected determinant is the original minor in columns $`i,j`$ for every $`1\le i\le d`$ and $`j>h`$. At least one such minor is nonzero for any two rows on distinct lines, so their directions remain distinct. On a given line each content grows by the common factor $`b`$ equal to the content of the projected primitive row. We can keep the original weight by reading each old gcd from the new one. Its mean is unchanged. Multiplying any new center by $`b`$ gives its old center, so the election persists.

Choose $`B`$ large enough for all these statements and for the integral error under projection to be at most $`1/N`$. The test $`f`$ now depends only on $`u`$, so the planar estimate proves (1).

## 4. Exact checks

Run with Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_pairs.py
```

[The verifier](check_pairs.py) checks 571 finite gcd tables. It integrates the two signed interval hits directly at a prescribed phase and compares with their projected interval train in 47,152 examples, including 36,554 with positive integral. These checks illustrate the finite identities used in the proof.
