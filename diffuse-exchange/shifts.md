# Void probabilities and translations

[Main theorems and proof index](README.md)

## 1. A shifted comparison

Take $`H`$ as for $`S`$ in Theorem 2, now allowing $`|H|\le CN`$. For each of a fixed number $`b`$ of copies of $`H`$ use a shift $`u_j`$. We allow either of the following.

* One copy, with shift zero.
* Fix a prime $`p`$, take any integer $`a\ge1`$ possibly varying with $`N`$, and suppose $`\nu_p(h)<a`$ throughout $`H`$. Choose $`b\le p`$ distinct residue classes modulo $`p`$. In each choose an independent uniform integer modulo $`p^a`$ in that class and divide by $`p^a`$ to get the shift.

Use uniform $`t`$ modulo one, independent of the shifts. Let $`E`$ be any event in $`t`$, allowed to depend on the shifts, with $`o(N\min H)`$ boundary points uniformly. We claim

```math
\mathbb E\left[1_E\prod_{j=1}^b F_H(t+u_j)\right]
  =e^{-b m(H)}\Pr(E)+o(1). \tag{7}
```

This holds for any sequence of sublists with the same hypotheses. Taking $`E`$ the whole circle and all subsets of the copies gives the joint independent Bernoulli approximation in total variation, with miss probability $`e^{-m(H)}`$.

For two different copies the cost of a hit at $`v`$ in one and $`w`$ in the other is at most $`4p/N^2`$ on average. To see this, the unshifted differences of centers have denominator dividing $`\operatorname{lcm}(v,w)`$, with valuation less than $`a`$ there. The given shift difference rules out zero even modulo one after translation. Replace the difference distribution by uniform on the subgroup of order $`p^a`$, with loss of a factor $`p`$, still excluding zero differences after translation. The differences are now uniform, counted with total weight $`vw`$, on the grid of order $`\operatorname{lcm}(v,w,p^a)`$. On omitting zero, the decreasing overlap on each side has sum bounded by its integral times the grid order. This gives the asserted bound, as in the [distinct-center calculation](../diffuse-speeds/void.md#1-three-estimates). It works also for $`v=w`$ and with a factor $`R^2`$ for phase radii $`R/N`$.

## 2. Diffuse lists

We include the extension of the [two-copy calculation](../diffuse-speeds/void.md#4-averaging-over-a-prime-power) since we will use (7) with other events. First omit the speeds at most $`\sqrt N`$, costing $`o(1)`$ in probability and mass. Thus $`\min H`$ tends to infinity on nonempty lists, allowing the single-count estimate below even for the first piece. For fixed $`J`$ divide $`H`$ in speed order into at most $`J`$ consecutive pieces, each of size at most $`CN/J+1`$. Delete $`o_J(N)`$ labels to ensure that the ratio of the minimum of each nonempty piece to the maximum of its predecessor tends to infinity. Indeed around each cut remove a multiplicative neighborhood with radius tending to infinity sufficiently slowly, using diffuseness in each of the finitely many dyadic intervals for a fixed radius.

Elect separately in the remaining pieces $`H_i`$. Write $`m_i=m(H_i)`$. Then

```math
\sum_i m_i=m(H)+o_J(1).
```

At a center shared between pieces the shorter winning length is at most the ratio of the slower maximum to the faster minimum times the longer one. Sum over pairs of pieces, using the bounded total lengths. Deletions cost at most $`2/N`$ per label in $`m`$ and $`2b/N`$ in the probability.

Given the shifts, the event $`E`$ intersected with the earlier misses has $`o_J(N\min H_i)`$ boundary points. The [single-count estimate](../diffuse-speeds/void.md#1-three-estimates) gives the expectation of the sum of the $`b`$ winning counts of $`H_i`$ on that event as $`b m_i`$ times its probability plus $`o_J(1)`$, uniformly in the shifts. The expected number of ordered factorial pairs, with the shifts now averaged and the event dropped, is $`O_{b,p}(|H_i|^2/N^2)`$ by §1 and the distinct-center bound within one copy. For a single copy no $`p`$ is needed in the constant. Thus imposing these $`b`$ misses multiplies the previous probability by $`1-bm_i`$, up to $`O_{C,b,p}(J^{-2})+o_J(1)`$. This also permits the multiplier $`e^{-b m_i}`$ at the same cost. Iterate and let $`J`$ increase after $`N`$, proving (7).

## 3. One compact range

Take $`H\subset[B/K,KB]`$ with $`K`$ fixed and (3) in the main statement. The [shifted Poisson law](../poisson-rows/shifts.md#1-a-shifted-law) applies with the internal election in $`H`$. We verify the required estimate within its prime groups. They have sizes $`b_iN`$ with $`\sum_i b_i^2=o(1)`$ after the $`o(N)`$ deletions of that proof. Between different copies the total expected simultaneous occurrences in common groups are $`O_p(\sum_i b_i^2)`$ by §1. Thus for $`A(t)=\prod_j F_H(t+u_j)`$ we have $`\mathbb E A(t)=e^{-bm(H)}+o(1)`$. Here and below the $`o(N)`$ deletions can be left out of every test with probability cost $`o(1)`$, retaining the original assignment on the rest. The law permits such assignments.

We explain why we can insert the event $`E`$. Average $`A(t+s/(NB))`$ over $`s\in[0,T]`$ for fixed $`T>2K`$, calling this average $`A_T`$. Since $`\#\partial E=o(NB)`$, the integral against $`1_E`$ changes by $`o_T(1)`$. For the second moment use two parameters $`s,s'`$ in this range with $`|s-s'|>2K`$. The shifted law applies simultaneously to the $`2b`$ copies with these added translations. For distinct original copies use §1 with the phase radius enlarged to $`(1+TK)/N`$. For two occurrences of the same copy, a common center cannot give both hits since the distance exceeds $`2K/(NB)`$. All distinct centers cost $`O_{T,K}(\sum_i b_i^2)`$ by the enlarged radius bound. These estimates give the limiting product of void probabilities for every fixed such pair of parameters, with the same shifts shared in forming the two factors. Bounded convergence and a bound of one on the remaining part of the parameter square give

```math
\limsup_N\mathbb E|A_T-e^{-bm(H)}|^2\le 4K/T.
```

Cauchy–Schwarz and then $`T\to\infty`$ prove (7).

## 4. Several ranges

For finitely many tight parts in the statement restrict each to a fixed compact range as in §3, losing at most $`\epsilon N`$ labels altogether for all large $`N`$. Around each such range omit the diffuse speeds within a multiplicative factor tending to infinity sufficiently slowly. This costs $`o(N)`$ by diffuseness. The remaining list is in finitely many successive ranges with ratios tending to infinity between them, each either diffuse or as in §3.

Apply (7) for the last range, inserting all earlier tests into $`E`$. They add at most $`2bCN`$ times the maximum earlier speed to the boundary count. Continue backwards, using near additivity of $`m`$ across the ranges as in §2. Let $`\epsilon`$ decrease to zero. The same deletion estimate treats approximation by lists of this form.

The hypotheses persist on sublists and finite unions of fixed positive integral dilates of sublists. A fixed multiplier $`r`$ preserves diffuseness and tightness, and the new defect divides the old one, which divides $`r`$ times the new one. Use the original $`G_i`$ on each tight part and its dilates, assigning duplicate labels to just one source. This proves the assertion for each such union as well.
