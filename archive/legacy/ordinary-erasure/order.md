# Removing all earlier timestamps and the target time

[Statement and proof index](README.md)

Fix $`D,H>0`$. In [the reduced observation](README.md#2-reduced-observations-and-singularity) assume the rate $`m>0`$. We give a single classification test for all candidates $`|s|\le D`$ that reads their multiset marks and the earlier **sequence of marks alone**, ordered backwards from the fixed cutoff $`-D-H`$. Its independent control uses the mark law alone, without a time factor.

## 1. A smaller record

Even the following diminished record suffices. For $`k=1,2,\ldots`$ group earlier points of $`Y`$ with backwards indices

```math
k^2\le n<(k+1)^2,
```

starting with $`n=1`$ at the latest point before the cutoff. In group $`k`$ use

```math
J_k=J\cap[k^2/\log(k+2),\ k^2\log(k+2)].
```

For each point keep only entries with some positive valuation in $`J_k`$. In a kept entry read just the bits of positivity for primes in $`J_k`$ and the valuations capped at $`k`$ for primes of $`J`$ at most $`k`$. Keep the resulting nonempty multisets of entries, with multiplicities, **without order within the group**. Empty groups are allowed. Call the record $`O`$. One may omit any fixed finite number of initial groups. If the original rate is zero the assertions about candidates are vacuous.

**Claim.** There is a measurable set $`F_*`$ of pairs $`(c,O)`$, null under $`\tau\otimes\mathcal L(O)`$, that selects all and only the announced points of $`X`$ observed in $`Y`$ with $`|s|\le D`$, almost surely. The test at a point uses its mark and the common record. It receives no candidate time.

## 2. Reconstructing divided observations

Use $`M=K+R`$, $`f=dK/dM`$ as in [the lead-time proof](leadtime.md). On $`[-D,D]\times\{(c,y)\}`$, where $`y`$ is the strict earlier history recentered at a candidate, put

```math
\overline M=\frac{ds}{2D}\,M(dc,dy).
```

The common record $`O`$ can be formed on this space by using the points of $`y`$ before $`-D-H-s`$ in reverse time order. Indeed in absolute time these points lie before $`-D-H`$.

Under $`M`$ the earlier count obeys

```math
y([-t,0))=mt+o(t)
  \qquad(t\to\infty) \tag{19}
```

almost surely. For the ordinary law this follows from the variance equal to the mean at $`t=l^2`$, Chebyshev, summability and monotonicity. It then holds simultaneously after every fixed finite change of time origin on each such realization, by squeezing the counts using fixed integer shifts of the endpoints and local finiteness. Thus it holds in the recentered candidate integral defining $`K`$ as well. The earlier sequence is infinite, and for a point at relative time $`-t`$ its backwards index satisfies $`n=mt+o(t)`$, since the additional cutoff removes only a finite prefix.

Consider any indicator test $`h(c,y)`$ using finitely many valuations capped at fixed levels in the candidate and past multiset marks, with finitely many counts of earlier points on bounded intervals strictly below zero. Take $`\mathcal Q`$ and $`T`$ as in [ordinary division](division.md#1-the-division-map). We show that for each $`q\in\mathcal Q`$ one can compute a test $`\widetilde h_q(c,O)`$ in $`[0,1]`$ such that

```math
\frac1T\sum_{q\in\mathcal Q}\int_{U_q}
|\widetilde h_q(c,O)-h(T_qc,\Phi_q y)|^2\,d\overline M\to0. \tag{20}
```

In the record assign the approximate relative time $`-k^2/(mq)`$ to every earlier point of group $`k`$ after division. If $`q\in J_k`$, keep just the entries positive at $`q`$ and drop empty points. Evaluate the desired counts at these approximate times and use the exact candidate $`T_q c`$. Take arbitrary defaults for missing finite residue data and for $`q`$ among the fixed primes of the test.

To verify (20), let all the tested intervals lie inside $`[-b,-a]`$ with $`0<a<b`$. For points with either true or approximate divided time in this range, (19) gives $`k^2/(mt)\to1`$ and

```math
k^2\asymp q,\qquad
|t/q-k^2/(mq)|\to0.
```

These assertions are uniform over the relevant points for each history satisfying (19), since $`t`$ tends uniformly to infinity in that range, and so does $`k`$ in the approximate range. In particular $`q\in J_k`$ for all sufficiently large such $`q`$ and the fixed low-prime data are available. Decrementing the $`q`$-valuation makes no change on those fixed low-prime cuts. Every relevant survivor is therefore recorded.

More explicitly, for any $`0<e<a/2`$ the possible discrepancies at large $`q`$ are a failure of these eventual bounds at accuracy $`e`$, or a point of the divided observation within $`e`$ of a fixed endpoint. For the first error, the set where any such failure occurs at some prime $`q\ge Q`$ has $`\overline M`$-measure tending to zero as $`Q\to\infty`$. The normalized weight $`\sum_{q\in\mathcal Q} A_q/T`$ tends to one in $`L^1(\overline M)`$ by (4), so this error contributes zero in the limit. For the second error, (3) bounds the normalized integral by the $`M`$-mass of having a point near an endpoint. This tends to zero with $`e`$ by the pair law for $`K`$ and the ordinary intensity for $`R`$. This proves (20). The same proof works for bounded finite linear combinations of these tests.

## 3. Equality of likelihoods

Let $`f_*=\mathbb E_{\overline M}[f\mid c,O]`$. For a bounded test $`h`$ as in §2, use

```math
\int_{U_q}f_*^2\,d\overline M
\ \ge\ \int_{U_q} (2f\widetilde h_q-\widetilde h_q^2)
\,d\overline M.
```

This is the squared norm inequality for conditional expectations, since $`U_q`$ is a function of $`c`$. Sum and divide by $`T`$. The left tends to $`\int f_*^2\,d\overline M`$ by (4). Use (20) on the right, then (3) for $`K`$ and $`M`$, obtaining

```math
\int f_*^2\,d\overline M
  \ge 2\int h\,dK-\int h^2\,dM.
```

The tests approximate $`f`$ in $`L^2(M)`$ since they generate the full past and mark information. Thus the right side can approach $`\int f^2\,dM`$. Conditional expectation cannot increase the norm, so $`f_*=f`$ almost everywhere under $`\overline M`$.

Take $`F_*=\{f_*=1\}`$. Under the product part $`ds\,R/(2D)`$ the pair $`(c,O)`$ has law $`\tau\otimes\mathcal L(O)`$ by stationarity. Under $`ds\,K/(2D)`$ its integrals count the candidates on $`[-D,D]`$ with the common record, divided by $`2D`$. The identification in [the lead-time proof, §1](leadtime.md#1-the-two-selections-at-lead-zero) gives the claim. One may again take the limit superior of the tests with increasing initial groups omitted, obtaining a version insensitive to arbitrary finite changes of the grouped record.

## 4. How many marks are retained

For the record in §1 the expected number of nonempty recorded points among the first $`n`$ backwards indices is $`o(n)`$. Group the indices by $`2^l\le n<2^{l+1}`$. Except on an event of probability $`O(2^{-l})`$, they lie in the first $`4\cdot 2^l/m`$ units before the cutoff, by Chebyshev and the pair variance bound. Their possible testing primes are all between $`c 2^l/l`$ and $`C 2^l l`$ for fixed positive $`c,C`$ and $`l`$ large. The sum of reciprocals of primes there is $`O((\log l)/l)`$ by the usual upper bound on primes in dyadic intervals. The expected number of points in that time window with a positive entry at any such prime is at most the window length times $`m`$ times this reciprocal sum, by (3). On the exceptional event use the deterministic bound $`2^l`$ on the number of indices. This is $`o(2^l)`$ in expectation altogether, giving the result after summation. The original indexing still uses the unfiltered ordinary returns.
