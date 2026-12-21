# The joint limit and its candidate times

[Main results and proof index](README.md)

We use the [principal-scale decomposition](../principal-sparse/bands.md#1-the-scale-in-theorem-a) for lists satisfying [the two hypotheses](README.md#1-the-lists). We retain the original election of centers.

## 1. Parts and processes

Take $`B,L,H`$ as in [Theorem A of Principal scale](../principal-sparse/README.md#2-locating-the-remainder), using its median construction and further subsequences. Thus

```math
\frac BN\to\infty,\quad \frac{\max(L\cup\{0\})}B\to0,\qquad
  \lim_{C\to\infty}\limsup_N |H\setminus[B/C,CB]|/N=0.
```

The selected hits in $`L\cup H`$ cover all but measure $`o(1)`$. We have $`|H|/N\to h>1/2`$, $`|L|/N\to l`$, and

```math
\#\{(v,w)\in H^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad\text{for each fixed }J>0. \tag{5}
```

Multiply $`B`$ by a fixed constant in $`[1,2]`$ so the limiting speed measure of $`H`$ in the variable $`x=v/B`$ has no atoms at positive rationals. Take this weak limit on $`[0,\infty]`$ first, then exclude the countably many forbidden constants. The stated properties persist.

Partition $`L,H`$ into parts tight in progressions and remainders $`R_L,R_H`$ sparse in progressions as in [Principal scale, Theorem B](../principal-sparse/README.md#3-a-more-general-inequality). Take limits $`r_L,r_H`$ of remainder label counts divided by $`N`$ and $`m_L,m_H`$ of their original winning masses. We have

```math
r_L+r_H>0,\qquad m_L\le 2r_L,\qquad m_H>0. \tag{6}
```

Fix such a partition. Each tight part is accounted for up to arbitrarily small label density by countably many disjoint structured pieces, ordered so that a finite prefix suffices at each tolerance. Use the [lattice presentations](../principal-sparse/bands.md#3-lattice-presentations-and-sizes-of-coefficients) there. Each fixed piece of $`H`$ has $`x`$ in a compact subinterval of $`(0,\infty)`$.

Write $`R`$ for the limiting cluster process from $`R_H`$ alone and $`S_i`$ for that of each fixed high structured piece. We may first take the limit of $`R`$ on its own, before choosing any presentations of the other pieces. Use [Return history §3](../return-history/README.md#3-a-limit-with-all-the-simultaneous-returns). Equivalently at finite $`N`$ let $`T`$ be uniform on $`[0,N!)`$, with actual center $`u\in\mathbb Q`$ and roots

```math
(s,x,a)=(NB(T-u),v/B,-vu)
```

using diagonal rational $`a`$ in the finite adeles. On each finite denominator window $`d^{-1}\widehat{\mathbb Z}`$ with residues read modulo $`d\widehat{\mathbb Z}`$, this is the same law as in that construction for $`d\mid N!`$. Indeed it has period $`d`$ and the real observation reduced modulo $`d`$ gives the stated finite experiment.

Take joint subsequential limits. By (5), [Cluster pairs, Theorem 2](../cluster-pairs/README.md#1-the-theorems) gives the exact off-diagonal second moments required in [Lemma 2](crossing.md#1-assumptions-and-result) for every pair $`R,S_i`$. To see this, retain a finite tag identifying the two sublists in the combined process and project each cluster to the roots with the desired tag, dropping empty projections. The exact law at distinct times gives every indicated product after projection. This works for each fixed pair and the individual processes. Raw intensities have the required domination by the return construction.

## 2. Initial observations

Let $`f_N(T)`$ indicate no selected hit in $`L`$. Its circle boundary has $`o(NB)`$ points. For each positive rational $`q`$ retain $`f_N(qT)`$ and all uncolored observations of the structured parts of both lists at $`qT`$, including offsets in dimension one. Take joint limits and call the resulting entire observation $`Z`$. Use $`f`$ for the limiting flag at $`q=1`$. Also retain the fixed-piece raw counts and the slow remainder selected count at $`T`$ required in [the pressure argument](cover.md). Countable joint extraction follows by coordinate tightness and diagonal selection.

The law of the processes with $`Z`$ is invariant under positive rational dilation $`D_p`$, which sends the $`q`$-coordinate of the new observation to the old $`pq`$-coordinate. Indeed replacing $`T`$ by $`pT`$ and reindexing $`u`$ by $`pu`$ acts this way. For each finite system of levels, flags, residue windows and rational arguments, all relevant real functions have a common fixed integer period. Both $`N!`$ and $`pN!`$ are eventually multiples of it. Thus the two laws on this system agree before passage to the limit. On the return side one can take the limit using continuous compact tests on raw configurations, then group roots at equal times. The validity of joint grouping on finite windows follows from [Return history §3.3](../return-history/README.md#33-passing-to-a-limit), or from its proof with finite tags.

Subtraction of $`t`$ from the scaled times comes from replacing $`T`$ by $`T-t/(NB)`$. It leaves every limiting flag fixed by the boundary bound and acts on each lattice at argument $`q`$ by [the local flow (10)](../principal-sparse/flow.md#4-proof-of-the-conditional-haar-law) with parameter $`-qt`$. Thus there is joint stationarity, with the shift and dilation actions required in Lemma 2. The time-one action on $`Z`$ has zero entropy by [History §2](history.md#2-entropy-of-the-lattice-observations).

## 3. A countable support visible from the lattice

For each fixed high structured piece $`i`$, there is a countable set $`G_i(Z)`$ such that

```math
S_i\text{ is carried by }G_i(Z),\qquad R(G_i(Z)\times\mathcal C)=0
  \quad\text{almost surely}. \tag{7}
```

Here $`\mathcal C`$ is the mark space of $`R`$. We prove both assertions.

Use the piece's lattice presentation at argument one. Write $`A_N`$ for its shrinking horizontal basis, $`a_N`$ for the row and $`b_N`$ for the offset vector, so the speed is

```math
v=a_N A_N j+b_N^T k,\qquad
a_N/B\to\lambda,\quad b_N/B\to\kappa.
```

The row $`a_N A_N`$ and vector $`b_N`$ are integral. The coordinates $`j,k`$ have a fixed bounded denominator on this piece and $`|A_Nj|+|k|`$ is bounded. Let $`M`$ be an extended real basis matrix for its limiting uncolored observation. For each rational column $`c`$, write $`M c=(y,z,k)`$ and $`x=\lambda y+\kappa^T k`$. Put in $`G_i(Z)`$ all values

```math
z/x\quad\text{for }x>0.
```

This is a countable union of measurable graphs independent of the frame choice. A measurable frame can be selected in countably many local charts.

In a coupling with almost sure convergence of observations and raw configurations use converging local frames $`M_N(T)\gamma_N\to M`$ with $`\gamma_N`$ integral unimodular in the extended group. At a finite root with $`dvu\in\mathbb Z`$ the vector

```math
(A_Nj,\ N(vT-vu),\ k)=M_N(T)(j,-vu,k)
```

has vertical coordinate $`xs`$. In bounded time and compact speed windows the vector is bounded. Its coefficients in the converging frames have a common bounded denominator for fixed $`d`$ and piece, so there are finitely many possibilities there along a convergent sample. Thus every limit root in this window supplies a column $`c`$ of the required type. Exhaust the windows to obtain the support assertion.

## 4. Avoidance by the sparse list

Conversely, every fixed rational column $`c`$ as above produces an approximating row. Indeed $`(j_N,n_N,k_N)=\gamma_N c`$ has fixed denominator dividing some $`D`$, and

```math
\begin{aligned}
  &w_N=D(a_N A_N j_N+b_N^T k_N)\in\mathbb Z,\qquad
    \frac{w_N}{DB}\to x,\\
  &NB\left(T+\frac{D n_N}{w_N}\right)\to z/x
    \qquad(x>0).
\end{aligned}
```

For bounded $`|A_N j_N|+|k_N|`$ and fixed $`D`$, all possible nonzero $`w_N`$ lie in a bounded union of fixed-rank progressions of volume $`O(N)`$ by [the lattice window bound](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges). This is a deterministic family, regardless of the frame choices.

Fix positive lower and upper bounds on $`w_N/B`$ and on the sparse speed $`v/B`$, a time bound and a denominator $`d`$ for the sparse roots. A coincidence in the limit forces, for every $`\delta>0`$ and eventually, centers of $`w_N`$ and $`dv`$ at scaled separation at most $`\delta`$ in a fixed bounded time interval. We can enlarge all the fixed bounds slightly and use a countable exhaustion.

For nonzero center displacement the probability is $`O(\delta)`$ after summation. For a fixed pair of integers $`w,dv`$ the center displacement mesh has spacing $`1/\mathrm{lcm}(w,dv)`$ and multiplicity $`\gcd(w,dv)`$ per period. The number of pairs per period with nonzero absolute displacement at most $`\delta/(NB)`$ is thus at most $`2\delta wdv/(NB)`$. For each pair the allowed real length is $`O(1/(NB))`$. The product is $`O(\delta/N^2)`$ per pair of labels, and there are $`O(N^2)`$ such pairs.

For identical centers the probability is $`o(1)`$ by [the sparse coincidence lemma](../progressions/coincidence.md). Here $`d R_H`$ remains sparse by scaling of additive energy. The comparable-speed and time bounds imply that both centers are tested at radii at most $`K/(Nw)`$ and $`K/(Ndv)`$ for a fixed $`K\ge1`$. To use the lemma with unit numerator in its first radius, replace its size parameter by $`\lfloor N/K\rfloor`$ and split the sparse list into a bounded number of pieces of size at most that parameter. The progression volume remains of the allowed order. Keep the longest sparse interval at each common center. The identical-center term of the lemma bounds the probability by the sum of the relevant common lengths. This also handles repeated representations of a row. All these estimates use the real circle since both kinds of centers have integer speeds.

Let $`\delta`$ decrease to zero. The coupling and the preceding bounds show that no sparse point can occur at a limiting candidate time in the fixed ranges, almost surely. Taking the countable union proves (7). In particular there is no simultaneous mass even when all finite residue windows are retained.
