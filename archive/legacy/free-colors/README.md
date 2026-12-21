# Two marked lines alongside the one-dimensional factors

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Substitution lemma

In the [conditioning and displacement arguments for a single grid](../mixed-subcover/setup.md#2-counts-and-conditioning) allow any fixed polynomial bound on the speeds. The conditional moment and line laws there, including (7), and the prime averaging conclusion $`g<1\Rightarrow m\ge1`$ still hold. This leaves two estimates from that argument separate, namely **(5)** for two sparse winners against a selected structural count and **(6)** for the sparse third factorial moment. We prove neither estimate here. In §3 of the cited argument leave out the products invoking (5).

Here are the underlying conditional assertions. Use [the observations of Relative colors](../relative-colors/README.md#1-ordinary-and-colored-observations), with all restrictions in horizontal dimension one distinguished, and no others. Assume polynomial bounds on speeds in fixed windows. Write $`\mathcal Z`$ for the ordinary and structured data, $`\mathcal G`$ for the distinguished horizontal colors and $`\mathcal H=\mathcal Z\vee\mathcal G`$. For the counts of [Relative colors §3](../relative-colors/README.md#3-sparse-moments) take $`W`$ to consist of at most $`N`$ distinct positive integers of polynomial size with additive energy $`o(N^3)`$. Use the least speed at each center in $`W`$, arbitrary bounded scaled error intervals depending on the label and limiting single means $`m_I`$. Then

```math
\mathbb E[X_I\mid\mathcal H,\mathcal P]=m_I,\qquad
\mathbb E[Y_{I,J}\mid\mathcal H]=m_I m_J.
```

Here $`\mathcal P`$ can record all horizontal colors in one rational plane of the remaining factors or along one rational line in each of two such factors. In particular two arbitrary line patterns are allowed. The choices can be made from $`\mathcal Z`$ on countable charts. The [mixed conditional formulas (4)](../relative-colors/README.md#4-a-mixed-conditional-identity) for one sparse position follow with the same substitution.

## 2. A pair of columns before adding the distinguished colors

The [two-column first moment](../pair-sparse/README.md#1-statement) holds without its lower bound on sparse pair heights. This step includes an arbitrary joint horizontal mark as in that result. We detail the substitutions.

* In [Prime-power shifts](../pair-sparse/shifts.md) use [the covariance theorem](../slope-colors/README.md#1-statement) and its [affine extension](../slope-colors/affine.md#1-statement) throughout in place of the conditional moments with residues. Each sublist with unchanged masks qualifies, including on the dilated list with the intervals multiplied by a fixed prime $`p`$. At the threshold valuation $`e`$, the digit $`s\ne0`$ uses the residue $`-s M(v/p^e)\bmod p`$ of the new numerator. It depends only on the label and fixed parameters. Distinct digits give zero common-center count by the single election and the disjoint residues, hence zero conditional covariance. These are all fixed-prime uses, even if $`e`$ varies. The projection onto fewer observations uses [the same shift lemma](../marked-pairs/shifts.md#2-statement), with the same conditional moments available after every reduction.
* For [batches of prime dilates](../pair-sparse/dilations.md#2-batches-of-dilates) one can now use the common-center bound directly. With $`D_p^*`$ the limiting mask loss there and $`|C_0|\le C_1 N`$ for the containing election list, take primes with $`D_p^*+C_1/p\le\delta^2`$. This removes at most a set of finite reciprocal sum by [the loss estimate](../pair-sparse/dilations.md#1-removing-a-set-of-primes-of-finite-reciprocal-sum). For distinct such primes $`p,q`$ the limiting common-center term is $`O_K(\delta^2)`$, also for any prescribed sublists with their respective dilated masks. The covariance theorem makes this the conditional covariance given $`\mathcal Z`$. Each conditional variance is $`O_K(1)`$. Hence for $`k`$ such primes, coefficients of modulus at most one measurable in $`\mathcal Z`$ and counts $`X_p`$ at $`pt`$ with limiting means $`m_p`$,

```math
\mathbb E\left[\left|\sum_p c_p(X_p-m_p)\right|\ \middle|\ \mathcal Z\right]
  \ll_K \sqrt k+k\delta.
```

* In [Lifting the two observed columns](../pair-sparse/comparison.md), (6) uses the single conditional mean after dropping the horizontal mark. Its height estimate concerns the **structural** positions and follows from [Pair incidence](../pair-incidence/positions.md#1-uniform-integrability). The losses in (7) use only the preceding shift bounds and single residue means for fixed $`p`$. The lift (8) concerns the structural pair alone. The displayed batch estimate suffices in its last step, giving $`O_{K,F}(k^{-1/2}+\delta)`$ from complete batches after normalization. The incomplete batches vanish at fixed $`k,\delta`$ as before. All compact-chart passages use uniform integrability from the covariance theorem.

This proves the same first moment with the pair mark and $`\mathcal Z`$, including the [plane consequence](../pair-sparse/README.md#1-statement) by using a basis of the saturated plane. A single line in a remaining factor can always be completed to an eligible pair.

## 3. Adding the colors and passing to the counts

The sparse list meets every fixed rational window in $`o(N)`$ labels. Otherwise one fixed layer and denominator with $`O(N)`$ pair sums would contradict the energy assumption by Cauchy–Schwarz. Thus [Relative colors, Theorem 1](../relative-colors/README.md#1-ordinary-and-colored-observations) gives conditional independence of $`\mathcal G`$ from the other colors together with the outside counts given $`\mathcal Z`$. The plane or line colors in §1 belong to those other colors. Apply this independence to §2 and use the covariance theorem for the pair count. This proves both conditional assertions. The claim after adjoining $`\mathcal G`$ concerns the indicated colors only.

Now follow [the proof of the mixed conditional identities](../relative-colors/README.md#4-a-mixed-conditional-identity). With one sparse position, every structural product there requires at most two lines. The independence and intensity arguments for the structural lines are unchanged. In particular use the [finite line laws](../line-probabilities/finite.md#1-columns-and-occupied-lines) with the new conditional assertions and the **first** weighted pair formula in [the line probability theorem (2)](../line-probabilities/README.md#2-the-law). The second weighted formula involving two sparse positions is separate and is not used for (7). The [sorted exhaustion](../line-probabilities/limit.md) retains bounded distinguished observations. Omit its steps for $`(X)_2 T_j`$ along with the second weighted formula. The bounds on $`1+X^2`$ and $`T_j^2`$ there give the passages still required. The same argument for [displacements](../mixed-subcover/setup.md#3-displacements-and-mixed-products) uses the original tightness requirement on the scaled velocities. For the products retained here the square bounds and the bound with one sparse and two structural positions suffice for exhaustion by endpoint domination.

## 4. Prime averaging

In [the list reduction](../mixed-subcover/setup.md#1-lists-and-presentations) keep polynomial bounds on fixed windows by the same slab argument. Omit the assertion there that $`G`$ has positive lower limiting proportion. We still have $`\sigma<1`$. Otherwise $`P`$ alone almost covers, since $`|G|+|W|=o(N)`$. Its approximations by progressions would contradict (3) there by [Progressions, Theorem 1](../progressions/README.md#results).

The [prime average](../mixed-subcover/setup.md#4-the-sparse-mean) now works unchanged, including when $`G`$ is empty. Indeed for $`k`$ fixed primes with pairwise limiting common-center counts at most $`1/k`$ as in §2 the cross covariances remain those counts given $`\mathcal H`$. At each prime the decision $`e_p`$ for $`G`$ belongs to $`\mathcal H`$ by the principal levels and colors on rational multiples. Thus the conditional mean absolute deviation of the weighted average there is at most $`\sqrt{(m+1)/k}`$. The [horizontal test on $`P`$](../dilation-mean/mean.md#3-a-common-absence-event-in-the-structural-list) uses only ordinary data on $`P`$ and first moments for the covering bound. Each such first moment is multiplied by $`1-g`$ when weighted by $`1-e_p`$, by §3. This gives (8) of the prime average. If $`m<1`$ the deviation is consequently at least $`(1-m)(1-g)(1-\sigma)/2`$ in expectation on the test, impossible as $`k`$ increases when $`g<1`$.

## 5. Check

[The finite check](check.py) compares direct intersections of dilated center sets with the mask-loss bounds for the batch estimate. Run it with Python 3.10 or later and assertions enabled. The substitution proof is independent of this check.
