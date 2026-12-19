# Ordinary witness tiers

[Results](README.md) · [An arbitrary modulus](modulus.md)

## 1. Equivariance and coverage

At a witness time for tier $`k`$ the same $`k`$ points are the only contributors on a neighborhood. Indeed in a sufficiently small neighborhood there can be no others by local finiteness. At any time there, fewer than $`k`$ contributors would yield a nonempty set of smaller size with nobody in an earlier tier, which is impossible by its own step. The witness rule thus admits rational times in the interiors of all the contributing intervals.

Use the [Palm law and operators $`T_e`$](../prime-recall/dictionary.md#1-a-typical-point-and-the-prime-actions) projecting at the root residue modulo $`e`$. Let $`\mathcal I`$ be their joint invariant field. Define $`f_{k,t}`$ for rational $`t`$ to test whether in the ordinary cover of the rooted process the root and exactly $`k-1`$ others cover $`t`$ in their interiors, no other closed interval covers $`t`$, and none of the $`k`$ contributors is in an earlier tier. Let

```math
w_{k,t}=\mathbb E[f_{k,t}\mid\mathcal I].
```

Then up to null sets

```math
\{\text{root in tier }k\}=\bigcup_{t\in\mathbb Q}
\{w_{k,t}>0\}. \tag{2}
```

For the proof, assume inductively that previous tiers are invariant along the rooted projections. The left side is success of the test after some $`T_e`$. It contains its inverse images under all $`T_e`$ by composition, hence is invariant by preservation of the law. Being invariant and containing every $`\{f_{k,t}=1\}`$ it contains the right side modulo null sets. Conversely a zero conditional expectation excludes even success after any fixed $`T_e`$, also by invariance. This gives (2) and the required equivariance by induction, using the Palm assertions simultaneously at every actual point. The rule also commutes with time translations.

The union $`Y`$ covers, since any time missed would have had all of its full contributors assigned at the step equal to their count. This applies simultaneously in all the residue covers.

For an ordinary minimizing process this implies $`Y=X`$. Indeed $`Y`$ has the required projection laws by equivariance, coverage as just proved, and factorial pair intensity bounded by the original product intensity. By [the recovery of product pairs under this domination](../prime-removal/transfer.md#1-two-facts-about-projection-laws), after an independent common Haar translation of the finite labels we may condition on the length intensity in real ergodic components to obtain ordinary covering laws with exact product pairs. Their average mean is the mean for $`Y`$, which therefore cannot be below the minimum. Every deletion costs positive length, proving the claim by stationarity.

## 2. Reconstruction

Apply [ordinary reconstruction](../prime-recall/reconstruction.md) by induction over the tiers as follows. In any coupling of two completions of the disclosed sequence, with indexing differing by a finite shift, the tier-one sets agree by that result. For step $`k`$, assume that the sets of earlier labels agree. Thus each disclosed point in one process agrees with its disclosed match on the bit distinguishing earlier tiers from the rest. This uses distinctness of the full labels almost surely by product pairs.

For precision, use the [random prime dictionary](../prime-recall/dictionary.md#3-the-dictionary) independently of the coupling. At any point $`x`$ in tier $`k`$ choose $`t`$ with $`w_{k,t}>0`$. The same subset averages and cutoff give positive lower limiting success mass at this point by taking a sufficiently small fixed rational subset proportion. Count the other points in two categories, earlier tiers and the rest, in all the [projected tests](../prime-recall/counts.md#1-counts-for-a-candidate) at $`\lambda_x`$. As in the ordinary proof we remove any exceptional point in the reference window, which here is $`x`$ eventually in the first realization. Use the two-variable version of concentration and binomial inversion from [tier reconstruction](../prime-pole/tiers.md#3-reconstruction-and-entropy-at-each-tier).
In particular the empirical mass at $`(0,k-1)`$ can be compared whenever the disclosed count pairs agree except on tests of vanishing total weight. The [ordinary comparison for times known only in order](../prime-recall/counts.md#2-what-equality-of-the-observations-implies) applies to the count pairs unchanged, because disclosed points agree also on the category bit. Its boundary estimate controls both categories at once, including the replacement of the origin by the root time. Thus in the first process the lower limit of the empirical mass at $`(0,k-1)`$ is positive.

With no exceptional point in the second process, such a count would be impossible by coverage and the earlier steps. If $`x`$ was undisclosed, the comparison therefore forces an exceptional point in the second process eventually at every dyadic scale, as in [the proof for tier one](../prime-recall/reconstruction.md#1-comparing-completions). Adjacent uniqueness and the repeated draws force this point $`y`$ to be fixed with $`\lambda_y=\lambda_x`$. If $`x`$ was disclosed, simply take its disclosed match. By the inductive hypothesis $`y`$ is of no earlier tier.

Now repeat the comparison with the two exact-label removals. At some test in the second process the other contributors have counts $`(0,k-1)`$. Necessarily $`y`$ contributes too, or this would be impossible as before. Thus $`y`$ belongs to tier $`k`$, proving equality of the two tier sets by symmetry.

All sets can be enumerated measurably from the observations by the same [conditional atom argument](../prime-recall/reconstruction.md#2-measurable-recovery) applied to each tier, with the same handling of indexing shifts. This proves [Theorem 1](README.md#2-results).
