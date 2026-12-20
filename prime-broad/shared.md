# A single common center alongside two column marks

[Results](README.md) · [Averaging in a prime block](average.md)

## 1. Conditional means

We use [the single mean with two marked lines](../free-colors/README.md#1-substitution-lemma) before adding any distinguished factors. Let $`\mathcal Z`$ denote the ordinary data and the structured coefficient observations, including those needed for [conditional independence on a plane](../plane-colors/README.md#1-the-law). For the single-mean assertion we may also observe arbitrary horizontal colors at two columns of the factor in use. These can be specified from $`\mathcal Z`$ on countable charts. For proportional columns use their one line.

We need the following extension. Take two sparse lists in the setting of [Theorem 1](README.md#1-the-mixed-count) with **separate** elections. In each list the election uses all labels even if the test is on a sublist. Let $`S`$ count pairs of hits at a common center in the two tests, with arbitrary intervals in a fixed range $`[-K_0,K_0]`$ at each label.

**Lemma.** In the limiting law the conditional mean of $`S`$ given $`\mathcal Z`$ and the two colors is its ordinary limiting mean.

The assertion before the two colors is already part of [the affine sparse moments](../slope-colors/affine.md#1-statement). Here we prove the additional assertion, without any grouping hypothesis on either list.

## 2. The single mean for decreasing retentions

First the single mean with the two colors applies to masks satisfying the [decreasing retention conditions](../slope-colors/README.md#1-statement). These are $`0,1`$ masks $`R_v(n)`$ of period $`v`$ such that

```math
R_v(bn)\le R_v(n)\qquad (b\in\mathbb N,\ b>0),
```

with at most one retained speed per center. We specify the substitutions in [the proof for two arbitrary index marks](../free-colors/README.md#2-a-pair-of-columns-before-adding-the-distinguished-colors).

* The unmarked means, variances, common centers and prescribed residues needed throughout that proof are exactly the affine sparse moments. Each retention depends only on $`\gcd(n,v)`$, by invariance under unit multiplication, and it can only increase on passing to a smaller gcd in the divisibility order.
* In [the low-valuation shift](../pair-sparse/shifts.md#1-labels-of-lower-valuation) the nonzero digits at $`v=p^h u`$ send $`n`$ to $`pn-sMu`$, with $`p\nmid s M u`$. The prime-to-$`p`$ part of the gcd is unchanged and the new numerator is a unit at $`p`$. This gives the same one-digit upper bound. In [removing another observation](../pair-sparse/shifts.md#2-removing-an-observation-when-re) the threshold comparison with a residue subcount uses the same fact, with possible error on the original numerator divisible by $`p`$. Above threshold the local change requires one of the two numerators to be divisible by $`p`$. This is also the test used on the [one-sided lift](../pair-sparse/comparison.md#2-a-one-sided-lift). All subcounts here retain their original masks and may be restricted to any sublists.

* In [the prime batches](../pair-sparse/dilations.md) use the actual retaining list for the loss $`D_p`$. The orthogonality calculation still applies by gcd dependence and monotonicity. For two distinct primes, at a common center $`n/(pv)=l/(qw)`$, if $`v\ne w`$ the two masks $`R_v(qn),R_w(pl)`$ cannot both hold by uniqueness at that new center. Thus the cost is again charged to $`D_p,D_q`$. If $`v=w`$ then $`p\mid n`$ as there. By the affine sparse moments this gives a conditional covariance $`O_{K_0}(\delta^2)`$ on the retained prime batches of [the substitution proof](../free-colors/README.md#2-a-pair-of-columns-before-adding-the-distinguished-colors). Consequently the conditional absolute deviation bound $`O_{K_0}(\sqrt k+k\delta)`$ for $`k`$ dilates is unchanged. No election in a combined list is needed.

The rest of [the lift comparison](../pair-sparse/comparison.md) uses the same structural pair, first moments and deviation bound, giving the assertion. In particular the count still has the uniform integrability used in that argument, since it is bounded by the enclosing distinct-center count. A sublist of the original list with these masks has energy at most that of the full list.

## 3. Approximation of the overlap

Write $`v,n`$ for a retained hit in the first list and $`w`$ for a possible partner speed in the second list. Work at fixed $`A>1`$. Discard pairs with $`w/v\notin [1/A,A]`$, at expected cost at most $`4K_0/A`$. Indeed if $`w>Av`$ then the scaled error at $`v`$ is at most $`K_0/A`$ in absolute value. Each first hit can have at most one second hit there. Interchange the lists for the other inequality.

For the first label and numerator let $`B_v(n)`$ be the set of all labels in the **entire** second election list in $`[v/A,Av]`$ available at that center. Thus $`w`$ is available if $`v\mid w n`$. Also set $`D_v(n)=1`$ if any second label below $`v/A`$ is available and zero otherwise. Both the set, in the sense of inclusion, and the indicator increase under $`n\mapsto bn`$. A partner in the comparable range requires $`D_v(n)=0`$ and then must be the least element of $`B_v(n)`$.

Discard first hits where $`k_v(n)=|B_v(n)|>M`$, a fixed positive integer cutoff. Their expected number is at most $`2A K_0/M`$. In fact every available label in the set has a raw hit in the window $`[-AK_0,AK_0]`$ at the same time. Each such raw hit is charged to at most one first hit by uniqueness there. These estimates work at finite size using the real lift of the center.

Partition the first scaled error $`X=N(vt-n)`$ into fixed intervals of length at most $`\rho`$. Use the first test as given in each interval, intersecting it with the interval. Use a representative $`x`$ of that interval for testing the second hit, whose exact scaled error would be $`X w/v`$. At a given first numerator the second interval cuts out an interval in $`X`$, so the error can occur only in the cells at its two endpoints. This costs $`O(\rho)`$ in expected count by the raw first mean.

Fix one cell. Put $`b_v(n)=1`$ if the set $`B_v(n)`$ is nonempty and its least element $`w`$ belongs to the selected second sublist and passes its error test at $`x w/v`$. Otherwise use zero. With $`R_v`$ the first mask put

```math
r_v=R_v\,1_{\{D_v=0,\ k_v\le M\}}.
```

Both

```math
r_v(M+1-k_v),\qquad r_v(M+1-k_v+b_v)
```

are decreasing nonnegative integer masks in the sense of §2. For the second, on passing between two retained numerators $`n,bn`$ any increase in $`b_v`$ requires strict enlargement of $`B_v`$, hence an increase of at least one in $`k_v`$. Each mask is bounded by $`M+2`$. Its positive integer threshold sets are decreasing masks supported on first winners. Taking the difference of the two sums of these thresholds realizes precisely the desired first count with extra test $`r_v b_v`$.

For fixed $`A,M,\rho`$ this is a finite sum of allowed single counts, so its conditional expectation with the two colors is its ordinary mean. The original $`S`$ is bounded by the first count, hence uniformly integrable. The same holds for every fixed approximant. We may extract all these counts together, so the expected absolute errors pass to the limit. Taking $`A,M`$ sufficiently large in that order and $`\rho`$ sufficiently small gives the lemma by $`L^1`$ continuity of conditional expectation.
