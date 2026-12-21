# Recovering one slope through four primes

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-weighted-triples). Use the [weighted reduction](../branches/main.md#1-weighted-reduction), with $`b,c_6,c_7,c_8`$ from the statement here and $`\mu=[D]\ge b-2^{-13}`$. This reduction uses only $`\mu>5/2`$, as in [the general weighted estimate](../height-frontier/frontier.md#1-varying-the-number-of-rows). Call a family large if it has weight at least $`N^{2-o(1)}`$. We take joint dyadic bands and subsequences, using brackets for limiting logarithms to base $`N`$ and writing $`\alpha=[h]`$.

Recall that for $`x,G`$ fixed, $`G=\gcd(x,y,z)`$, the rows are labeled by $`y`$, the columns by $`z`$, and a positive entry with $`AX+BY=CZ`$ has slope $`R=B/C`$. Here $`X=x/G,Y=y/G,Z=z/G`$, and $`(A,B,C)`$ denotes the original signed triple of coefficients with its last sign reversed. The product labels $`B C/\gcd(B,C)`$ and the scaled weights $`g(x,G,y,z)`$ obey all the estimates in that reduction.

## 1. Two omitted positions on six rows

The local conclusion of [the branch argument](../branches/branches.md#4-the-bound-on-orders) still holds for $`k=6`$ and $`d=4`$, assuming $`x_*=\mu+[P]>c_6\alpha`$. Here $`P`$ denotes the earlier product of auxiliary primes, initially one. On a sufficiently long homogeneous block at a common column there is an active equation on at most four slots, using just six or seven labels and the earlier projective class on those labels. A projective class specifies the slopes up to a common unit modulo $`P`$. An active equation is homogeneous, has bounded degree and polynomially bounded integer coefficients, and has nonzero partial derivatives in all positions it uses.

Use the same proof, including the initial exceptional tuples and the lists prepared before each prime. The only new inequalities are as follows. In [the preliminary bound](../branches/prior.md#1-equations-on-all-projections) take

```math
b_5=115/192,\qquad b_6=11/20,\qquad
M_0=b_5/(5b_6),\qquad W_0=3-1/(2b_6).
```

Then $`(6-(2+1/5)M_0)/(W_0-M_0)<2.948<c_6`$. In [the good-column bound](../branches/branches.md#1-threshold) take the same even width $`D=160`$, distinct from the triple height. The [integer recurrence](check_stages.py) gives

```math
n=59497632593,\quad w=19880475308456,\quad M_6=4428487292708.
```

Thus $`(6Dn-5M_6/2)/(w-M_6)=c_6`$, with $`M_k`$ denoting the clipping maximum for $`k`$ rows. Choose the cutoff $`\delta<\alpha/2`$ sufficiently close to $`\alpha/2`$ in that proof. The removed-column packing uses rank four and subsets of size six. The sign argument takes four free positions, three extras in each gap and a word of length five. The conjugacy and simultaneous sign arguments require only the two omitted slots. All the local operations on $`k,k+1`$ slots apply in these dimensions.

The same conclusion with $`d=k-2`$ holds at $`c_8,c_7`$ by the cited proof. For each $`k=6,7,8`$, if no success on $`k`$ labels is available throughout the block, the preliminary argument gives active equations on **every** set of $`k-1`$ positions with full support there. Each such equation may use a completing label from the block.

## 2. The record and the missing position

Use the [preparation of incidence lists](../branches/main.md#3-incidences-and-lists) on a sufficiently long fixed block. Include the packing and short-label exclusions for all the indicated proofs on every required subtuple before the primes are chosen. At each stage form the local lists on each subtuple using the actual earlier projective class at the incidence. Include all choices of supports, pivot positions and the local gradient rules of [the gradient criterion](../branches/extra.md#1-recovering-by-a-gradient). Impose the usual unit tests for slopes, anchor and nonzero derivative values at the new prime, keeping a fixed positive fraction of the incidence weight. As in [the preceding construction](../branches/extra.md#3-cases-on-a-homogeneous-block), thin to a block homogeneous for all the finite patterns by Ramsey after all prime choices. This includes the ranks and support patterns used below. All tests, list sizes and numbers of colors are bounded independently of the block length for each fixed subtuple size. Fixing the retained positions and colors costs only a constant.

The [column comparison](../branches/main.md#5-comparison) requires one missing label. Every recorded residue uses only the other labels and the common column. After the missing label is supplied, its normalized slope must have only boundedly many possibilities given the record and all labels. This distinction allows the following convention.

On an active support of size $`s`$, take a reference on it and record $`s-2`$ other slopes normalized by it. If the desired missing position is on this support, solve for that slot. If the missing position is external, solve instead for any one slot of this support, taking the reference elsewhere on the support. In either case no recorded residue involves the missing label. After recovering the first support, recover any others by [sliding](../tangent-rank/sliding.md#4-recording-and-recovering-residues). In fact a fixed support pattern on all $`k`$-subsets of $`n_0`$ slots gives supports connected by changing one slot at a time. Each occupied slot $`j`$ ranges over $`j,\ldots,j+n_0-k`$. Their union has at least $`s+n_0-k`$ positions, with at least one more for a nonconsecutive pattern when $`n_0>k`$. This entire union is recovered by the same record. Subsequent recoveries from this union can thus have their missing slot outside the first support.

We use the following rule for a consecutive support of size $`s`$ of **short vectors** selected on every $`k`$-subset. Let the vectors come from [the removal systems](../branches/normals.md#2-good-columns-and-short-vectors), with entries bounded by $`N^\delta`$ for fixed $`0<\delta<\alpha`$. On $`k+1`$ slots fix the $`k-s`$ exterior fillers and take the $`s+1`$ central slots. They carry vectors on every $`s`$-subset. The rank on them is at least three by [the initial rank argument](../branches/initial.md#2-three-independent-vectors-on-consecutive-slots), after a packing exclusion. Indeed a homogeneous rank at most two would allow those same exterior fillers around a long block, giving a kernel of rank $`s-1`$ with any $`s-1`$ coordinates independent, containing the product labels. The vectors on every $`s`$-subset then contradict [packing](../branches/packing.md) with one omitted position. The proof only needs $`\delta<\alpha`$.

Choose three independent pivot columns including the desired missing position in the central set. This is possible since every central position is used. The gradient criterion recovers each pivot slope from the other $`s-2`$ known positions by taking a combination canceling the other two pivots. Thus $`s-3`$ residues recover the $`s+1`$ central slots at this prime. We use this rule only for $`s\ge5`$. In all the rules the exterior labels are available for the local lists.

## 3. The four stages

Write $`t=1-\alpha`$, $`L=2\alpha+1-\mu`$. By the reduction $`0\le 2t\le3-\mu`$. For $`\mu\le c_8\alpha`$ take **nine** ordered positions in the homogeneous block and the following schedule.

| Stage | Cumulative exponent before margins | Residues |
| --- | --- | --- |
| 1 | $`c_8\alpha-\mu`$ | 5 |
| 2 | $`c_7\alpha-\mu`$ | 4 |
| 3 | $`c_6\alpha-\mu`$ | 3 |
| 4 | $`L`$ | 2 |

Add $`j\zeta`$ to each cumulative exponent at stage $`j`$ with $`\zeta>0`$ sufficiently small and fixed. Use one prime per stage with the corresponding increment as exponent. Every adjusted increment is positive since $`c_8<c_7<c_6<3`$ and $`\mu+L=1+2\alpha\ge3\alpha`$. A rule can be repeated unchanged at later primes until a new rule takes over. Repetition uses only the local labels and the earlier classes required at the first use of the rule. Every fresh rule will use only positions recovered at all preceding primes.

### First prime

We have $`\mu\ge b-2^{-13}>\rho_8=2416/893`$. Use [the initial short-vector argument](../branches/initial.md) on every eight-subset, taking $`\mu-2\alpha<\delta<\alpha`$. There are no good columns in this range. Let $`s`$ be the common short support size. On a consecutive support with $`s\ge5`$ use the rank-three rule of §2. Otherwise use an active equation supported within the short support from [the projection criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation), or use the short vector directly via the gradient criterion to solve for any one of its $`s`$ positions. The latter rule slides across all the supports.

* For $`s=8`$ or nonconsecutive $`s=7`$, all nine positions are recovered for at most five residues.
* For consecutive $`s=7`$ or nonconsecutive $`s=6`$, recover at least eight positions for four residues. Repeat at the second prime and proceed directly to stage 3.
* For consecutive $`s=6`$ or nonconsecutive $`s=5`$, recover at least seven positions for three residues. Repeat through stage 3 and proceed directly to stage 4.
* For any smaller support, or consecutive $`s=5`$, use at most two residues at every prime.

### Last three primes

For $`k=8,7,6`$ take the corresponding two-omission argument on $`k+1`$ slots at stages 2, 3, 4 respectively. By the margins $`x_*>c_k\alpha`$ in each case. At stage 4 any success from §1 on at most four slots suffices. At stage 2 we need one of these three outcomes.

* At most four residues recover at least eight positions, allowing stage 3.
* At most three residues recover at least seven positions. Repeat through stage 3 and proceed directly to stage 4.
* At most two residues suffice at all subsequent primes.

At stage 3 we need one of the last two outcomes. We show that in each outcome any one of the recovered positions can be missing.

On each $`k`$-subset use a success of smallest support size $`s\le k-2`$ among the local lists, recording failure if there is none. Include the supplementary equations of §4 below and the projection to any short support with size at most $`k-2`$. Use common patterns as in §2. A success with $`s\le4`$ can simply be repeated at every later prime.

If no $`k`$-subset succeeds, use the success from §1 on $`k+1`$ slots. Record enough to recover $`k-2`$ slopes, using the equation to solve for one of its slots and directly adding any further positions needed to reach $`k-2`$. This costs $`k-4`$ residues. There are three spare positions, so the directly added slots can always avoid the missing position. The full-support equations on each $`k-1`$ slots from §1 recover all remaining positions.

Otherwise take $`5\le s\le k-2`$ on the $`k`$-subsets and slide to recover their union for $`s-2`$ residues. If the support is not consecutive the union has at least $`s+2`$ slots, enough for the desired outcome. For a consecutive support use the next section.

## 4. The consecutive supports

We have $`k=7,8`$, $`s\ge5`$ and $`a=k-s\in\{2,3\}`$. The consecutive support $`S`$ on $`k`$ slots gives a recovered interval $`W=S\cup(S+1)`$ of $`s+1`$ slots on $`k+1`$ positions.

### Finding another gradient

On a good $`k`$-tuple the derivative equations from [the normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) have no common irreducible factor depending on at least five positions. Indeed the clipping inequality gives $`J>M_k`$ for the good columns. A common factor $`F`$ of that support would force divisibility by $`F^j`$ in each $`V_j`$ as in [the preliminary argument](../branches/prior.md#1-equations-on-all-projections). After division at least five widths shrink by $`j`$. Bound five exponents by the reduced widths, one further exponent by the total-sum constraint, and all others by the original width. At $`D=160`$ this gives

```math
J\le(D+1)^{k-6}\sum_{j=1}^D j^5<M_k
```

for both $`k=7,8`$. The same inequality rules out an empty derivative list. As in the preliminary argument, factorization and elimination give an active equation on at most four slots or active equations on every $`k-1`$ slots. For clarity, choose a vanishing irreducible factor. If its support has at least five positions, eliminate any one active coordinate against a derivative-list member coprime to that factor. To omit a coordinate absent in the factor just use the factor itself. Apply active reduction to all results.

In the present case of minimal support size $`s`$, one gets a gradient nonzero outside $`S`$ by taking a $`k-1`$ projection omitting an element of $`S`$. Its support has size at least $`s`$ since a smaller active support would have been included in the list of successes. On a removed tuple use the selected short vector as gradient combination if it has a nonzero position outside $`S`$. Otherwise its support is exactly $`S`$, by the projection criterion and minimality. In that case the rank-three rule recovers $`s+1`$ slots for $`s-3`$ residues. For $`s=6`$ this gives seven slots for three residues and for $`s=5`$ it gives the two-residue outcome.

### Using exterior slots

It remains to use a gradient or gradient combination with nonempty exterior support $`T\subseteq[1,k]\setminus S`$, of fixed pattern. Choose a $`k`$-subset of the $`k+1`$ positions on which the resulting gradient has between one and $`a-1`$ nonzero positions outside $`W`$. In fact if $`|T|<a`$, omit a position in $`W`$ so the slots to the left of $`S`$ stay fixed and those to the right shift by one. This leaves $`|T|`$ nonzero exterior entries. If $`|T|=a`$, omit an exterior position. The nearest slot on that side then enters $`W`$ and the other $`a-1`$ exterior slots remain outside.

Write $`h_0`$ for this number of exterior entries. Record any $`h_0-1`$ of their normalized residues and solve for the last by the gradient criterion, choosing the missing position as the one to solve for if it occurs there. For a missing position in $`W`$ use the rule of §2 for the first support. The total record costs $`s+h_0-3`$ residues and recovers $`s+1+h_0`$ positions. This is eight positions for four residues or seven for three residues, exactly as needed.

Choose the missing and reference positions in the last recovered set, taking them on the last support if using a single equation. At every preceding prime both are recoverable, with the missing position absent from the record. After each recovery one can change the normalization to the chosen reference. The Chinese remainder theorem gives the required bounded list modulo the product of primes.

## 5. The shorter schedules

Write

```math
\rho_7=82418/29689,\qquad \rho_6=66/23,\qquad \sigma_6=374/127.
```

For $`\mu>c_8\alpha`$ use the following schedules, with the same margins as before.

| Range of $`\mu/\alpha`$ | Cumulative exponents | Residues | $`m`$ |
| --- | --- | --- | --- |
| $`(c_8,\rho_7]`$ | $`c_7\alpha-\mu,\ L`$ | $`4,3`$ | 9 |
| $`(\rho_7,c_7]`$ | $`c_7\alpha-\mu,\ L`$ | $`4,3`$ | 8 |
| $`(c_7,\rho_6]`$ | $`L`$ | 3 | 8 |
| $`(\rho_6,\sigma_6]`$ | $`L`$ | 3 | 7 |
| $`(\sigma_6,\infty)`$ | $`L`$ | 3 | 6 |

Only the second row is new relative to [the earlier schedules](../branches/main.md#2-parameters). For it take the initial short-vector argument on seven rather than eight labels. Its proof requires only that $`\rho_7\alpha<\mu<3\alpha`$, using seven-label determinants and packing on the support size. Work on eight labels. For a full seven-slot support the rank-three rule recovers all eight slots at cost four. The same is true for a nonconsecutive six-slot support by sliding. For a consecutive six-slot support the rank-three rule costs three residues and may be reused at the final prime. For a support of at most five positions the one-equation rule likewise costs at most three. Thus whenever four residues are used all eight labels are available for the final two-omission argument with $`k=7`$. For the other rows keep the original proof, using the convention of §2 in the first row to avoid any extra residue even if successive supports are disjoint.

## 6. Score

With $`S`$ the sum of residues times prime increments and the margins taken to zero, the comparison requires $`mt+S\ge1`$. For the shorter schedules these costs are all strictly below one. In the first two, respectively, the bounds are

```math
\begin{aligned}
  9t+3L+c_7\alpha-\mu
  &\le 9+c_7-4\mu+(3-c_7)(1-\mu/\rho_7)<.998,\\
  8t+3L+c_7\alpha-\mu
  &\le 9+c_7-4\mu+(2-c_7)(1-\mu/\rho_7)<.978.
\end{aligned}
```

The second bound uses $`t>1-\mu/\rho_7`$ and $`2-c_7<0`$. In the remaining three rows the bounds are

```math
3(3-\mu)+2(1-\mu/\rho_6)<.982,\qquad
3(3-\mu)+(1-\mu/\sigma_6)<.951,\qquad
3(3-\mu)<.871.
```

Each displayed upper bound decreases with $`\mu`$, so it suffices to test at $`b-2^{-13}`$.

The four-prime schedule gives

```math
\begin{aligned}
  1\le 9t+2L+(c_6+c_7+c_8)\alpha-3\mu
  &=1+5(b-\mu)-(c_6+c_7+c_8-5)t.
\end{aligned}
```

This proves the claim. The exact power-saving conclusion follows as in Compatible branches by joint dyadic bands and a subsequence of any putative failure.
