# Reading shifted windows over products of primes

[Main results and proof index](README.md)

## 1. A cut on the effective shifts

We prove the rectangle estimate used in the [pair comparison](pair.md). We may make the following reduction first, along further subsequences and with a total deletion cost at most $`\epsilon N`$ rows for any fixed $`\epsilon>0`$. A row means a copy and a label $`(i,h)`$ with $`h\in L_i`$ as in [Theorem 2](README.md#3-the-finite-comparison). Put

```math
r_p(i,h)=(-\nu_p(h u_{i,p}))_+
  \qquad(p\in P),
```

taking zero at the zero coordinate. We can have an integer $`K`$ fixed on this subsequence and $`K_N\to\infty`$ such that each number $`r_p(i,h)`$ is at most $`K`$ or greater than $`K_N`$. Indeed pass to limits of the row frequencies divided by $`N`$ at every fixed integer value and at each of the finitely many primes. The total limiting positive-integer tail after $`K`$ can be made arbitrarily small. Then a slowly growing $`K_N`$ allows deletion of every row with any value in $`(K,K_N]`$ within the stated tolerance.

Use the resulting rows and restrict to sublists only of these. Write $`U`$ for (9) on all remaining rows. For the rows with $`r_p(i,h)\le K`$ everywhere use the envelope

```math
U_0=\bigcup_{(i,h)\text{ in these rows}}
\{(s,c): |Nhs|\le1,\ Mhc\in\widehat{\mathbb Z}\},
  \qquad M=\prod_{p\in P}p^K.
```

This contains their gates and has volume $`u\le2MCb`$. Assign each remaining row to a pair $`(i,p)`$ with $`r_p(i,h)>K_N`$, using a fixed ordering. Write $`U_{i,p}`$ for the union of these rows' actual shifted gates.

**Disjointness.** For a fixed finite set of distinct integer multipliers $`Q`$ prime to $`P`$, the windows $`D_Q^{-1}U_{i,p}`$ for one fixed $`(i,p)`$ are pairwise disjoint for all large $`N`$. In fact if the same point is read at $`Q,Q'`$ through $`h,h'`$, then

```math
h(c_p-u_{i,p}/Q)\in\mathbb Z_p,\qquad
h'(c_p-u_{i,p}/Q')\in\mathbb Z_p.
```

Subtracting gives

```math
\nu_p(u_{i,p})+\nu_p(Q-Q')\ge
  -\max(\nu_p(h),\nu_p(h')).
```

But the first term plus that maximum is less than $`-K_N`$, impossible for $`Q\ne Q'`$ fixed. This proof allows arbitrarily many labels in each union.

## 2. Deleting from the envelope

Use the [prime blocks](../prime-exchange/influence.md#2-choices-from-separated-bands) and a schedule of at least $`ck`$ blocks as in [the rectangle estimate](../prime-exchange/rectangles.md#1-statement). The primes can avoid any fixed finite set. Split the blocks into two nearly equal halves. Each product $`Q=Q_1Q_2`$ uses independent uniform choices within full blocks, or within given subblocks of relative size at least $`1/8`$. Take the limits in $`N`$ before $`k`$.

For the envelope apply [the moving-window argument](../diffuse-exchange/model.md#2-the-influence-estimate-with-a-moving-window), which we justify here for these gates. The map $`A_n(s,c)=(s,nc)`$ for positive integral $`n`$ gives $`A_n U_0\subseteq U_0`$ and scales volume by $`1/n`$ on images. A selected witness has coordinate $`Mhc`$ in the integer subgroup. Under volume on $`U_0`$ its law is dominated by $`2MCb`$ times Haar probability, since a single row contributes volume $`2M/N`$. Divisibility by $`r`$ implies membership in $`A_r U_0`$ via that same witness. Also the real sections are centered intervals at zero.

Take a subsequence either with $`u\to0`$ or with $`u`$ bounded away from zero. In the first case delete the entire envelope at each product. In the second case use exactly the [three influence tests](../diffuse-exchange/model.md#3-the-rectangular-estimate) for $`U_0`$, deleting in $`D_Q^{-1}U_0`$ for product $`Q`$ at threshold $`\theta=e^{-Ak}`$ with $`A`$ a sufficiently large fixed constant. The volume, divisibility and monotonicity checks above verify all hypotheses. Thus the subblock average $`b_*`$ of the volume removed is bounded by $`2MCb`$ and has vanishing average over schedules whose probability of using a given block is at most a fixed constant times its prime reciprocal weight. This includes subblocks depending on the schedule as in the cited estimate. This conclusion is also immediate in the first case.

For product $`Q`$ apply its deletion to the observation in $`D_Q^{-1}U`$. Before deletion the latter volume is at most $`2Cb`$. After deletion the proportion of products from full blocks reading a given point through the retained envelope is at most $`\theta`$. If the point is read there at one product, the same bound holds for resampling either half with the other fixed. To apply this last estimate to the whole observation we give the following slight additional detail.

## 3. Reading through two different kinds of gates

For a fixed point write $`B_Q`$ for the indicator of being read in the surviving part of the envelope and $`C_Q`$ for the indicator of being read in $`\bigcup_{i,p} D_Q^{-1}U_{i,p}`$. The total reading indicator for any of our sublist observations after deletion is at most $`B_Q+C_Q`$. For all sufficiently large $`N`$ depending on $`k`$, at most $`b|P|`$ products have $`C_Q=1`$ by §1. Hence the fraction with $`C_Q=1`$ is at most $`\theta`$, even after fixing either half of the product arbitrarily, for all sufficiently large $`k`$. Indeed the number of full products in either half is larger than any fixed exponential in $`k`$, by the block size cutoff. The total full reading proportion is at most $`2\theta`$ and its integral at most $`2Cb`$.

For the rectangle moment consider the averaged intersection of the reading windows for two products $`Q,Q'`$ obtained by resampling either half or both halves. The contribution from $`B_QB_{Q'}`$ integrates to at most $`\theta u`$, by fixing the first product and using the retained half bounds. The terms $`B_QC_{Q'}`$ and $`C_QC_{Q'}`$ integrate to at most $`\theta u`$ and $`2Cb\,\theta`$, respectively, by the uniform bound for $`C_{Q'}`$. The remaining term $`C_Q B_{Q'}`$ has the same integral as $`B_Q C_{Q'}`$ by symmetry of this pair of random products. In particular there is no need for a half bound on the envelope conditional on reading **only** through a large-denominator gate.

Consequently the [fourth-power estimate and concentration](../prime-exchange/rectangles.md#3-a-rectangle-estimate-in-the-poisson-law) hold here. To detail the constants, the centered variables there use the appropriate sublist means, bounded by $`2Cb`$. Their absolute values are at most a constant depending only on $`C,b`$. The averaged overlaps are $`O_{M,C,b}(\theta)`$ as just proved. In the Poisson concentration estimate the cost of a point is at most a constant times the actual reading proportion, now bounded by $`2\theta`$ with bounded integral. This gives the same conclusion (5) there by increasing $`A`$ if needed. All the estimates here are in the Poisson model (9), which does not require passage to a limiting speed distribution.
