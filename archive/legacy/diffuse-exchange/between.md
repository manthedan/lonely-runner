# When only one of the two speeds is fast

[Main theorems and proof index](README.md)

## 1. Placing two counts around a missed list

Assume $`H`$ diffuse. For now let

```math
H=H_0\sqcup H_1,\qquad H_0\ll Y_1\ll H_1\ll Y_2. \tag{8}
```

In this chapter $`A\ll B`$ between lists means $`\max A=o(\min B)`$, and the ordering applies between every two nonempty lists in the chain. The two observed roles use $`Y_1,Y_2`$ in either order, with (5) on their union. Use period $`D`$ as in the main theorem. We work on the unit circle after replacing all speeds by $`D`$ times their value and writing the old time as $`D`$ times the new one. The permitted marks refer to the **original** speeds on period $`D`$.

Let $`U,V`$ be any two counts on $`Y_1,Y_2`$ respectively, in bounded phase windows, choosing at most one label per center in each role with the permitted marks. For this paragraph it suffices that each window is one interval per label. Let $`J`$ be any $`[0,1]`$-valued function of a fixed finite number of bits $`F_T(qt)`$ on the unit circle, using sublists of the rescaled $`H`$ and fixed positive integers $`q`$. We have

```math
\mathbb E[J U V]=(\mathbb E J)(\mathbb E U)(\mathbb E V)+o(1).
\tag{9}
```

This includes the version without either count. To see this, expand the function on the finite cube. Products correspond to a single miss on a diffuse list split into lower and intermediate parts as in (8).

First truncate $`U`$ at a fixed bound. The product of the truncated count and the miss indicator has $`o(N\min Y_2)`$ jumps, since the jumps are among endpoints of the specified intervals. Thus small-boundary averaging gives the factor $`\mathbb E V`$. Here and below one uses [the fixed-level version](../prime-exchange/residues.md#1-extension-of-the-comparison), integrating over superlevel sets for bounded step functions. Truncation is removed using the [uniform integrability of the two squared counts](../cluster-pairs/README.md#1-the-theorems) and Cauchy–Schwarz.

For the single $`U`$ factor again truncate. Apply (7) to the intermediate part against the truncated count times the lower miss, using its superlevel sets. Remove the truncation and use small-boundary averaging for $`U`$ against the lower miss. The factors from the lower and intermediate misses multiply to the full miss probability up to $`o(1)`$, by (7) or by the shared-length bound in [Shifts §2](shifts.md#2-diffuse-lists). This proves (9). The arguments are uniform in varying sublists, assignments and functions of the bounded number of bits, for fixed choices of the integers $`q`$. In particular (9) still holds for an average of such functions.

The assertion is for products of two single counts. An arbitrary matrix of coefficients on label pairs need not split into a bounded sum of such products. We next use (9) only to control the exceptional terms of prime exchange.

## 2. The exceptional term at the source

Use [the proof of the pair comparison](../prime-exchange/pairs.md) with the changes in [the finite representation](model.md), still for the ordering (8). Its projections, rectangular estimate and all the transport identities apply. The cost of a bad projection uses uniform integrability at the target and is unchanged. The only step using that **both** observed labels are faster than $`H`$ is the estimate for the last term in (5) of that proof, involving $`J_{w^*}`$. We bound that term directly before returning to the target.

Fix the full schedule, valuation type, ordering of the roles and product $`Q`$. For notation let $`v`$ be the role with higher valuation in the strict type and either role in the equal type, and $`w`$ the other. These names do not specify the speed order. Use the source time $`u`$ and source numerators $`l,l'`$ of [Transport §2](../prime-exchange/transport.md#2-the-lift-identity). For this one product the integrand of the error has factors

```math
c_w\, w_Q^*\, J_{w^*}(u), \tag{10}
```

and the multiplier is bounded by a constant times $`Q`$. Indeed in (5) the term $`\mathbb E_{Q\in\mathcal Q'}w_Q^*`$ is multiplied by $`Q_0|\mathcal Q'|`$ and $`Q_0\le Q`$. The remaining error windows are contained in fixed centered boxes. We may exclude source numerators divisible by a chosen prime also dividing their own speed. The summed cost is $`o(1)`$ in the order $`N\to\infty`$ then $`k\to\infty`$ by [Transport §3](../prime-exchange/transport.md#3-what-happens-to-the-two-numerator-tests), since the source windows before enlargement have radii $`O(1/Q_0)`$ in scaled error. Take all chosen primes prime to $`D`$, as holds for large enough $`k`$.

For this $`Q`$, both binary factors in (10) are now single assignments at the source. We give the details because an upper bound by all raw numerators would lose the single-count calculation.

* Use the original units of speed and period for the marks. In the unchanged-gcd cases the source decision uses the same label and gcd and the reduced numerator residue multiplied by $`Q\bmod D`$, by [the fixed-level transport](../prime-exchange/residues.md#2-the-transport). For any fixed source center with reduced denominator $`d`$, this is the same change for all its labels. A center of denominator $`d`$ with the new residue exists. In fact the new residue is prime to every common prime of $`D,d`$ and one may avoid the remaining primes of $`d`$ by CRT. Hence the transformed test still selects at most one label there.
* In the strict type require that $`Q`$ divide the speed in the higher role, as is necessary under the pair restriction. The new gcd there is $`Q`$ times the source gcd and the reduced numerator is unchanged. This is precisely the decision at the center obtained by multiplying the source center by $`Q`$, because the source numerator is prime to $`Q`$. All labels at the given source center are thus tested at a common image center. Here too at most one can pass.

These facts require only the entry of the array at the current $`Q`$. All entries used to form $`J_{w^*}`$ can be read at the one label $`v`$ and its source marks, using the deterministic extensions for impossible prescriptions in Transport and its fixed-level version. The full schedule and type are fixed. In particular they require no knowledge of the subblocks determined by the pair.

Enlarge both source windows to fixed centered boxes and discard all remaining pair restrictions by positivity. Partition the $`v`$ count by the entire array, writing $`X_a`$ for the part giving $`w^*=a`$. The single assignment just proved bounds $`\sum_a\mathbb E X_a`$ by a constant. Write $`X'`$ for the other count. By [Model §3](model.md#3-the-rectangular-estimate), $`J_a`$ is an average of the tests allowed in (9), with

```math
\limsup_N\mathbb E J_a\le\exp(-e^{15k}).
```

For each fixed $`k`$ and tolerance the number of arrays is finite independently of $`N`$. Thus by (9),

```math
\limsup_N\sum_a \mathbb E[X_a X' J_a]\ \ll_{C,R}\ \exp(-e^{15k}).
```

Here the bound uses the sum of the means, so there is **no factor counting arrays** in the main term. The number of schedules, orders, types and products, as well as the maximum multiplier $`Q`$, are bounded by $`\exp(O(e^{12k}))`$ as in [the exceptional set calculation](../prime-exchange/exception.md#1-a-projected-exceptional-function). The error therefore vanishes. This proves the upper comparison for (8).

With the full common error box the two observed counts give equality by (9). Common centers contribute $`o(1)`$ by separation, using the shorter length at every common center and the bounded sum of longer lengths. Upper comparison for a test and for its complement within the box gives equality for both. Rectangular complements split into bounded sums of rectangles with coefficients. For continuous tests use a fixed fine mesh and bounded second moments.

## 3. Inserting still faster speeds

We may add a further diffuse $`H_2`$ above **both** observed ranges, separated from them and the other conditioning lists by factors tending to infinity. The integral is multiplied by $`e^{-m(H_2)}`$ up to $`o(1)`$. Indeed use first a fixed mesh of rectangles in the scaled errors, with arbitrary coefficient matrices. Majorants and minorants give arbitrarily small unconditioned integral difference by the pair mean formula. For rectangles depending on the labels, round each side in and out to that mesh. For a fixed mesh the pair sum changes only at endpoints from individual-label tests of the mesh intervals, hence at $`O_{C,D,R,\mathrm{mesh}}(N\max Y)`$ points. The exclusion of the same center is constant while the two numerators are fixed. Truncate at fixed height and integrate over superlevel sets, including any previous miss events. Apply (7) to $`H_2`$. Remove truncation by uniform integrability and refine the mesh. Again $`m`$ is additive up to $`o(1)`$ across these separated conditioning lists.

This argument also works with both observed roles on a single range, when all other conditioning labels lie below that range. Use [Model §4](model.md#4-completing-the-comparison-with-a-faster-list) for the lower labels there. This gives the upper comparison in that case.

## 4. Arbitrary ordering

Divide $`H`$ by speed into at most $`J`$ intervals of population at most $`CN/J+1`$, extending the first and last to cover the whole positive axis. For fewer than $`J`$ labels the result follows from the trivial upper bound, so assume there are at least $`J`$. Discard the $`H`$ labels within multiplicative distance $`R_N^2`$ of any cut, where $`R_N\to\infty`$ slowly enough for the loss to be $`o_J(N)`$ by diffuseness. Leave $`Y`$ unchanged and split both observed roles according to the original intervals.

For any two such intervals, possibly identical, drop for an upper bound all remaining $`H`$ labels in **both** intervals. This loses an additional at most $`2CN/J+2`$ labels. Every remaining $`H`$ label below, between or above these intervals is on the corresponding side separated from the observed speeds by at least $`R_N`$. If the intervals are distinct and the intermediate part is nonempty, the observed ranges are themselves separated. Apply §§1–3. If the intermediate part is empty treat the union of the two observed ranges as a single range for §3. Empty conditioning lists cause no difficulty. The probability of the reduced miss event is at most

```math
e^{-m(H)+4C/J}+o_J(1)
```

by (7) and the length loss. Sum over the fixed partition, using the bounded sum of the unconditioned means, and let $`J\to\infty`$. This proves (6) in the diffuse case.

The separated assertion in [Theorem 3](README.md#2-conditional-pairs) follows from §§1–3 directly, with no discards in observed ranges. Equality in general cannot be inferred from the last upper bound. For instance an intersecting list can have an observed role whose hits force failure of the entire miss test.
