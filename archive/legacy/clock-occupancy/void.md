# Conditional void laws under translates

[Main results and proof index](README.md)

## 1. An estimate for a finite family

Take a list $`L`$ of the class in [Theorem 2](README.md#3-the-finite-comparison). Use a fixed finite number of copies with random shifts $`\sigma_i`$ of denominators supported on fixed primes and with the difference domination of [the pair estimate](election.md#2-different-centers), including the case of zero differences. For a choice of sublists $`T_i\subseteq L`$ let $`F`$ be their joint vacancy at these shifts, and $`m_\sigma`$ the mean number of distinct hits at the given shifts.

For any deterministic $`b_N=o(N\min L)`$ we claim

```math
\mathbb E_\sigma\sup_{(T_i),\,E}
  \left|\mathbb E_t[\mathbf1_E F]-|E|e^{-m_\sigma}\right|\to0, \tag{8}
```

where $`E`$ ranges over events with at most $`b_N`$ boundary points on the time circle. The supremum is after the shifts are known. The shifts have countable range, so there is no measurability difficulty. We may assume $`L`$ nonempty.

Use the approximate assignment (5) of [the election argument](election.md#1-recognizing-a-winner) at fixed precision $`K`$. This loses at most (6) in probability and mean, uniformly. Below we first work at fixed precision and then take $`K`$ large.

## 2. One compact part

First suppose all $`h\in L`$ lie in $`[A/D_0,D_0A]`$ with $`D_0`$ fixed and obey the denominator condition for one integer $`G`$. We prove (8) using the [shifted Poisson law](../poisson-rows/shifts.md#1-a-shifted-law) in its [fixed-level form](../poisson-rows/levels.md#1-the-level), as in [the residue argument](../residual-occupancy/residues.md#2-shifted-voids). Use period $`M`$ in (5). Each count on the unit circle has the same law on this period, including all its translates, by the periodicity there.

Use the prime groups of that proof for the **whole** list. Their sizes divided by $`N`$ have sum of squares $`o(1)`$ after the preliminary reductions. Assignments in any fixed group of copies use only allowed tests on this one list, with zero masks outside the relevant sublists. In particular the groups can be used simultaneously. At different copies, simultaneous hits from a common prime group cost $`o(1)`$ in expectation over shifts and time, summed over groups, by (7), since the election retained no two hits at the same shifted center. This estimate is uniform under arbitrary choices of the sublists after the shifts are given, by the raw majorant in (7).

It follows that the shifted law gives the product Poisson approximation in total variation, in mean over the shifts, uniformly for those choices. Indeed if the expected supremum error failed to vanish, there would be shifts and sublists with error bounded below and with same-group overlap tending to zero. This follows by Markov's inequality for the raw majorant. The shifted law applies to this deterministic sequence with the chosen shifts and masks, a contradiction. Any preliminary deletions in that proof leave the retained masks on the other labels unchanged, and the expected loss in a count is at most $`2/N`$ per deleted label per copy. The void of the retained counts therefore has probability close to the exponential of minus their total mean, uniformly in the sense of (8).

For precision, the compact list already has the required large pair heights in measure by [the linear-scale observation](../poisson-rows/close.md#1-a-linear-scale-observation). Thus we need no preliminary reduction depending on the assignments. Only the $`o(N)`$ labels that are exact multiples of the common projection divisor need to be omitted in forming the groups.

To justify arbitrary $`E`$ in (8), average the approximate miss over additional displacements $`s/(NA)`$, $`0\le s\le T`$, with $`T`$ fixed and large. Call this average $`F_T`$, and the mean count of retained centers $`m'`$. For fixed $`s,s'`$ with $`|s-s'|>2D_0`$ a common shifted center cannot hit at both displacements. At different centers, (7) with radius $`1+D_0T`$ bounds the simultaneous group costs, including two occurrences of the same copy. Thus the same deterministic-sequence argument gives the product approximation for the double family. Integrating as in [the real averaging argument](../diffuse-exchange/shifts.md#3-one-compact-range) gives

```math
\limsup_N\mathbb E_\sigma\sup_{(T_i)}
\mathbb E_t|F_T-e^{-m'}|^2\le4D_0/T.
```

This uses bounded convergence outside the diagonal band and the bound one inside it. Against $`\mathbf1_E`$ the displacement averaging changes the integral of the approximate miss by $`O(T b_N/(NA))=o_T(1)`$ uniformly. Cauchy–Schwarz and then $`T\to\infty`$ prove the required assertion after removing the precision cut.

## 3. Diffuse speeds and separation

If $`L`$ is diffuse, split in speed order into at most $`J`$ pieces of size at most $`CN/J+1`$, with separation ratios tending to infinity after $`o_J(N)`$ deletions as in [the diffuse void proof](../diffuse-exchange/shifts.md#2-diffuse-lists). We may take $`J`$ arbitrarily large but fixed before $`N\to\infty`$. Work with the actual sublists in the remaining pieces and elect separately within each piece across all the shifts. The means $`m_i`$ in these pieces sum to $`m_\sigma+o_J(1)`$ uniformly. Indeed the original deletions cost at most $`2b/N`$ per label. Between separated pieces a slower maximum $`A_0`$ and faster minimum $`A_1`$ give at most $`bCN A_0`$ slower centers per period and at most $`2/(NA_1)`$ lost length at each one, including after any translations.

Use (5) in each piece and write $`m_i'`$ for the corresponding approximate mean. The cost (6) for all these approximations together does not have a factor $`J`$, by summing over the partition of the labels. For a single piece the sum of the selected counts against the intersection of $`E`$ and earlier misses has expectation $`m_i'`$ times the probability of the intersection, up to $`o_{J,K}(1)`$ uniformly. This is [single-count averaging](../speed-dispersion/slow.md#2-averaging-the-first-moment) at fixed period $`M`$ for each shifted copy. Diffuseness gives the pair-height hypothesis there. Repeating an event on this period and translating it does not affect the boundary hypothesis, since $`M`$ is fixed. The added earlier jumps are at most $`2bCN`$ times the earlier maximum, which is $`o_J(N\min L_i)`$ for the current piece $`L_i`$.

For the error between the sum of counts and the indicator of a hit, drop all restrictions except that the shifted centers are different. By (7) the expected size of this common majorant over shifts and time is $`O_{C,b,B}(J^{-2})+o_J(1)`$, uniformly in the sublists. Thus each miss can use multiplier $`e^{-m_i'}`$ with that error, since $`m_i'=O_{C,b}(1/J)+o(1)`$. Iterate, then send $`J`$ and the precision to infinity. This proves (8).

For the full class of lists, use the [separation into compact and diffuse pieces](../diffuse-exchange/shifts.md#4-several-ranges) at fixed deletion tolerance $`\epsilon`$. Insert all earlier tests into $`E`$ when treating the last piece, and continue backwards. Their additional boundary count satisfies the required bound as in the diffuse argument. Apply the same estimate for the sum of the means. The deleted labels cost $`O_b(\epsilon)`$, and approximation of $`L`$ by sublists is handled by the same bound. Let $`\epsilon`$ decrease to zero.

## 4. Two consequences for the comparison

First take the shifts $`[\kappa u_i]`$ of (2). For any fixed finite family of choices of sublists and positive integer multipliers $`Q`$ on $`t`$, form the vector of their vacancy bits. Use one Poisson process of intensity $`\nu`$ on $`\mathbb R\times\mathbb A_f`$ with Lebesgue times Haar measure giving the integer subgroup volume one. For the sublists $`T_i`$ use the window

```math
U_T=\bigcup_i\bigcup_{h\in T_i}
\{(s,c): |Nhs|\le1,\ h(c-u_i)\in\widehat{\mathbb Z}\}. \tag{9}
```

Membership in a shifted finite gate is constant on each coset of $`\widehat{\mathbb Z}`$. The eligible cosets correspond exactly to the shifted centers at $`\kappa=1`$, so $`\nu(U_T)`$ is their merged mean. With $`D_Q(s,c)=(Qs,Qc)`$ use the window $`D_Q^{-1} U_T`$ for the observation at $`Qt`$.

Conditional on $`\kappa`$, the law of the observed bit vector differs from that of Poisson voids in these windows by $`o(1)`$ in mean total variation over $`\kappa`$, even taking the supremum over sublists inside the expectation. Indeed every product of bits uses the labels $`Qh`$ translated by $`[\kappa u_i/Q]`$. Multiplication by $`Q`$ sends this shift to $`[\kappa u_i]`$ modulo one. This is again a finite family at the same primes and the list condition persists on finite unions of fixed multiples. Its merged mean is the volume of the corresponding union by the same coset calculation and simultaneous unit invariance. Apply (8) and finite inclusion-exclusion. This proves in particular the first assertion of (4).

Second take a fixed prime $`p_0`$ outside $`P`$ and an arbitrary sequence of exponents $`a\ge1`$. Use one deterministic family of sublists with $`\nu_{p_0}(h)<a`$ throughout. Take $`p_0`$ copies of the joint miss in this family, at $`t+j_r/p_0^a`$, with the $`j_r`$ independent and uniform in distinct classes modulo $`p_0`$. Given $`\kappa`$ the law of these bits over time and shifts has mean total variation error $`o(1)`$ over $`\kappa`$ from the product of Bernoulli laws of parameter $`e^{-m}`$. Here $`m`$ is the merged mean of the family. This follows from (8) on the selected labels and [the additional translations](election.md#2-different-centers), since the means add exactly across these copies. Use every subset of copies and then average over their random shifts. We do not take a supremum over $`a`$ inside the expectation.
