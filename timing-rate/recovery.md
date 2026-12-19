# Recovery from points outside a prescribed ball

[Statement and proof index](README.md)

Use [Candidates](candidates.md) and write $`P=X-S`$ for the points of $`X`$ away from the opportunity times. Let $`\mathcal I`$ be the completed real-shift invariant sigma field of $`X`$. We use only the original process in this section apart from the additional information in $`\mathcal G_0`$.

## 1. The compensator in the smaller filtration

By [the diffuse compensator argument](../profile-clocks/diffuse.md) and [the Poisson independence argument](../profile-clocks/independence.md), conditional on $`\mathcal I`$ the process $`P`$ is Poisson and independent of $`S`$. These results apply with just one process $`X`$, one class at the prime $`p`$ and the natural filtration. In particular the shear used in the independence proof is a symmetry, and at the step combining classes only the common-shear theorem for one class is needed. The field $`\mathcal I`$ is known in every natural past, by translating finite-window approximations.

Write $`A^a`$ for the part of $`A`$ at time atoms. This is the compensator of $`S`$ in the original filtration by predictable restriction. It is also the compensator in the filtration of $`S`$ with $`\mathcal I`$ initially given. Indeed, first take the latter compensator. It remains one on adding the past of $`P`$ at each time, by conditional independence given $`\mathcal I`$. To test elementary predictable intervals with multipliers from the past of both processes, use products of bounded tests of the two pasts and condition out the $`P`$ test given $`\mathcal I`$ and the full $`S`$. A monotone class argument gives all bounded multipliers, first for the raw past. For the right-continuous augmentation test on intervals $`(u+1/n,v]`$ first with a multiplier available by $`u+1/n`$, then increase to $`(u,v]`$. With the two processes present the filtration agrees with the original one, since $`S,P`$ are adapted there and sum to $`X`$. Uniqueness proves the assertion.

We use a pathwise implication of this fact. On a single probability-one set, if two samples have the same $`\mathcal I`$ data and identical $`S`$ strictly before some time $`t`$, then their time-atom measures $`A^a(\{t\},dC)`$ coincide. For clarity, represent the initial field by a standard Borel observation. A predictable scalar process in the indicated filtration has outside an evanescent set the same value for two paths agreeing in this sense. This holds on the generators $`H\mathbf1_{(u,v]}(t)`$ with $`H`$ measurable in the augmented history through $`u`$. Represent $`H`$ simultaneously at the raw cutoffs $`u+1/n`$, up to null sets. When $`u<t`$, one of these cutoffs is strictly before $`t`$. The assertion passes to the predictable sigma field by countable operations. Apply this to the jump sizes of the predictable cumulative compensator on a countable determining family of mark tests, using finite-intensity windows and bounded time intervals first. These jump processes are predictable since the cumulative measures and their left limits are predictable. The tests determine each time-atom measure, giving the pathwise implication.

## 2. Deleting the candidate

For candidate $`i`$, the observations of the other candidates are their actual future events in $`S`$ if present, with full times and marks, and an empty symbol otherwise. Conditional on $`\mathcal G_0`$ these candidate identities and their coordinates are fixed. We claim that these other observations together with $`\mathcal G_0`$ determine $`T_i`$.

Take two independent conditional copies given all the indicated observations. They have the same initial invariant data and the same $`S`$ past up to zero. Almost surely all future $`S`$ points have the candidate coordinates and opportunities asserted in [Candidates](candidates.md). If the two $`T_i`$ differ, one copy has the earlier finite opportunity time $`t>0`$. Strictly before $`t`$ the two $`S`$ trajectories agree, since neither can have an actual event at candidate $`i`$ before its opportunity and all other actual events agree. By §1 both compensators have the same time atom with the candidate's coordinates at $`t`$. This is impossible by the uniqueness of the opportunity. Thus $`T_i`$ is equal in the two copies, including when the value is infinity, proving the claim by conditional measurability. The argument applies simultaneously in a countable earlier enumeration.

## 3. Deleting an entire ball

For any fixed finite test $`g`$ of the normalized times, use the target $`Z_i=g(T_i/h_i)`$, with a real encoding of its alphabet. For $`k\in\mathbb Z`$ put

```math
M_{i,k}=\mathbb E\left[Z_i\ \middle|\
  \mathcal G_0,\ S|_{s>0,\,\lambda_r\notin y_i+r^k\mathbb Z_r}
\right].
```

At each fixed candidate the conditioning fields increase with $`k`$. As $`k\to+\infty`$ they supply all the other candidates' actual observations, since all $`y_j`$ are distinct. Thus $`M_{i,k}`$ converges to $`Z_i`$ in mean square by §2. For each fixed $`i`$ the sum over $`k\in\mathbb Z`$ of

```math
b_{i,k}=|M_{i,k+1}-M_{i,k}|^2
```

has finite expectation by orthogonality of successive differences. For an enumerated index absent from the list use a constant dummy variable. The conditional expectations transport under the two translations and under $`D_p`$ without an index change in $`k`$, and under $`D_r`$ with $`k`$ changed to $`k+1`$. This uses the bijective covariance of the conditioning data, as $`p`$ is a unit at $`r`$. A reindexing by a symmetry is measurable in the earlier observation, so uniqueness of conditional expectations applies also after reindexing.

The [shell argument](candidates.md#3-distinct-candidates-in-the-two-coordinates) makes all these differences zero. Consequently $`T_i`$ is known from $`\mathcal G_0`$ and actual future $`S`$ outside **any** positive-radius bounded ball of the second coordinate containing $`y_i`$. Indeed each such ball belongs to the displayed chain, and a countable family of $`g`$ recovers $`T_i/h_i`$. In particular all the times of the candidates in one prescribed ball can be recovered simultaneously from outside that same ball.
