# Minimizing the rate of individual marks

[Theorems](README.md) · [Limits](limits.md) · [Consequences](bounds.md)

## 1. A compact minimization

Fix $`\beta_0`$ from the first version of [Lemma 4](sampling.md#1-a-sampling-lemma). Work with laws of point measures with multiplicities satisfying items 1–3 there, counting every individual mark. The set of such laws is nonempty by the lemma and compact by [Limits §1](limits.md#1-weak-convergence). Write the first intensity of such a law as $`dg\,b(dx)`$, using translation invariance. Minimize the total rate $`b(S)`$. This is lower semicontinuous by using a nonnegative continuous position test of compact support and integral one, with the entire compact mark space $`S'`$. Hence there is a minimizer.

For intervals it has at most $`k`$ marks at any position almost surely. Otherwise keeping just the $`k`$ longest there, breaking ties in a Borel order, preserves coverage and decreases the total rate. The two bounds in the minimization can only improve. A nonempty deleted process with positive probability has positive rate by stationarity and countable exhaustion.

Use [Limits §§2–3](limits.md#2-grouping-coincident-points) on the minimizing law. Given $`\eta`$ the cluster process is affine-invariant with first intensity $`dg\,\eta`$ and product factorial pairs including cluster marks. Let $`\lambda`$ denote the distribution of $`\eta`$ and put $`\gamma=b(\eta)`$ as in the [sampling lemma](sampling.md#1-a-sampling-lemma), the rate of individual members given $`\eta`$. We have

```math
\int\gamma\,d\lambda\le\beta_0,\qquad
\int\gamma^{\otimes2}\,d\lambda\le\beta_0^{\otimes2} \tag{8}
```

by (7). Almost surely the conditional law satisfies coverage, $`0<\gamma(S)<\infty`$ and $`\int |D_x|\,d\gamma(x)<\infty`$. Restrict attention to such parameters.

## 2. Replacing one law

If either recurring list is nonempty with positive probability in one such conditional law, use the **second** version of Lemma 4 on it with the multiset input. The members removed have strictly positive expected rate. Indeed at least one cluster is removed with positive probability in the original process, and the removed selection is equivariant. Its rate in individual members is bounded above by $`\gamma(S)`$.

Consequently for this parameter there is a new affine-invariant law satisfying coverage with first intensity bounded by $`dg\,\gamma`$, total individual rate at most $`\gamma(S)-\delta`$ for some $`\delta>0`$, and pair intensity on distinct real times bounded by $`(dg\,\gamma)^{\otimes2}`$. In fact the surviving rate in each term of the two bounds of the lemma is at most $`\gamma`$. We call this a replacement with gain $`\delta`$.

## 3. Replacing enough laws at once

We show for each fixed $`\delta>0`$ that the set of parameters allowing this gain has $`\lambda`$-outer measure zero. This avoids any measurable choice of replacement or of a family of charts across parameters.

Suppose the outer measure is $`r>0`$. We use countable partitions into bins of quantities determined by $`\gamma`$. Take nonnegative continuous compactly supported tests $`v_l(g,x)`$ with values in $`[0,1]`$, for $`l\ge1`$, approximating the coverage indicator $`u`$ of Limits §1 so that

```math
e_l(x)=\int|u(g,x)-v_l(g,x)|\,dg,\qquad
\int e_l\,d\alpha<1/l.
```

At stage $`n`$, bin the following real numbers with mesh $`1/n`$.

* Use $`\gamma(S)`$, $`\gamma(S)^2`$ and the integrals of the first $`n`$ tests in countable uniformly dense lists of nonnegative continuous functions on $`S'`$ and $`(S')^2`$, respectively against $`\gamma`$ and $`\gamma^{\otimes2}`$.
* Also use $`\int e_l\,d\gamma`$ for $`l\le n`$. These quantities are finite almost everywhere by (8).

In each bin meeting the set in question choose **one** parameter admitting the gain and use one replacement for that parameter throughout the bin. On all other bins use the original conditional laws. This defines a mixture by countably many choices. The total mass of the affected bins is at least $`r`$. Thus its total individual rate is at most the original minimum minus $`r\delta-1/n`$.

For each binned nonnegative test, a replacement contributes at most the original value plus $`1/n`$ throughout its bin. This follows from the defining measure inequalities for the replacement and the choice of bins. In particular, writing $`b_n`$ for the individual rate measure of the new mixture,

```math
\int e_l\,db_n\le1/l+1/n\qquad(l\le n). \tag{9}
```

The total rate is bounded uniformly. The pair measures on distinct real times are bounded above by position product measure times the mixture of the bounds $`\gamma^{\otimes2}`$ at the chosen or unchanged parameters. These latter mark measures have uniformly bounded mass by the square bin. For their integrals and those against $`b_n`$, (8) and the continuous test bins give the required upper bounds $`\beta_0^{\otimes2}`$ and $`\beta_0`$ in any weak limit of the bounds.

Take subsequential weak limits of the laws and the bounds by tightness. The proof of Limits §1 preserves both intensity bounds by truncation. The limiting law thus has no marks outside $`S`$. For coverage, use the same deficit argument with $`v_l`$ fixed. Estimate the error before the limit by (9) and in the limit by $`\int e_l\,d\beta_0\le1/l`$. Then send $`l`$ to infinity. This checks coverage even though the individual intermediate laws need not have a common dominating mark measure.

We have an admissible law with total rate at most the original minimum minus $`r\delta`$ by lower semicontinuity. The contradiction proves the outer measure assertion. Taking $`\delta`$ through positive reciprocals and using §2, almost every conditional cluster law of the minimizer has both lists empty. With (8) this proves [Theorem 3](README.md#2-results).
