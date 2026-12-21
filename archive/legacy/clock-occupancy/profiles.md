# Several valuation classes at every prime

[Main results and proof index](README.md)

Theorem 1 permits arbitrary choices of the arrays in (1). We give a choice making the [triangular shear actions](../profile-clocks/clocks.md#2-actions-on-the-observations) available on the supported law, even on the residual process.

## 1. Choosing a sublist of the observed speeds

**Proposition 3.** In [the setting of Theorem 1](README.md#1-the-clocks), on a subsequence one can select a sublist $`Y'\subseteq Y`$ so that $`H\cup Y'`$ still almost covers and the following hold.

* At each prime $`p`$ there are a nonempty finite or countable set $`J_p`$ of indices, integer levels $`m_{p,j,N}\ge0`$ for its indices and an assignment $`j_p(v)\in J_p`$ on $`Y'`$. For $`i\ne j`$ the difference $`m_{p,i,N}-m_{p,j,N}`$ converges to $`+\infty`$ or $`-\infty`$. The pairs

```math
(j_p(v),\nu_p(v)-m_{p,j_p(v),N})
```

  are tight in $`J_p\times\mathbb Z`$ at each fixed prime, in units of $`N`$.
* With probability $`1-o(1)`$ there are no ordinary hits from $`Y'`$ and $`Y\setminus Y'`$ at a common center. At any fixed finite set of primes, with probability $`1-o(1)`$ every two ordinary hits from $`Y'`$ at a common center have identical indices at those primes.

In particular $`M_{H\cup Y'}(Y')\le M_V(Y)`$, already by deleting only labels of $`Y`$ and using the widest interval rule at each center. There are still $`\gg_C N`$ labels in $`Y'`$ by the lower bound for the miss probability of $`H`$.

To prove the proposition first consider deletion of any $`D\subseteq Y`$ satisfying

```math
\max_j\#\{v\in D:\nu_p(v)=j\}=o(N) \tag{15}
```

at one prime. It preserves almost coverage of the entire list. We detail the adaptation of [the dispersed deletion argument](../profile-clocks/classes.md#1-removing-a-dispersed-part).

Work on a further subsequence from any subsequence and take the [scale decomposition](../residual-occupancy/scale.md#1-three-parts-of-the-other-list). Omit $`H^+`$ first. On the event that $`H^-`$ misses, there is an ordinary hit of $`Y\cup H^0`$ except for probability $`o(1)`$. The latter list is tight at $`A`$ and satisfies the pair-height bound. On it take exactly the finite partition of the cited dispersed deletion, with errors $`O_C(\epsilon N)+o(N)`$ in the number of labels. Its selected bands contain no remaining $`D`$ labels by (15). The intervening dispersed parts give Poisson processes with the stated independence. The size bound $`CN`$ is harmless here, as detailed in [the finite-window calculation](../residual-occupancy/scale.md#2-a-finite-window-of-other-roots).

Consequently the process of times carrying $`D`$ on the reduced compact list, with their entire marks, is Poisson and independent of the remaining times. Include the bit $`E`$ for the limiting $`H^-`$ miss. This bit is invariant under real shifts of the root process by $`\max H^-=o(A)`$, so the [invariant-event argument](../poisson-deletion/bands.md#3-miss-probabilities) gives independence from the remaining times and $`E`$ jointly. The Poisson part has probability at least $`e^{-2C}`$ of no ordinary hit. Hence the probability that $`E`$ holds and the remaining times have no hit is $`O_C(\epsilon)`$. The hit test on the compact labels outside $`D`$ converges, and its limit includes every ordinary hit by those remaining times. Restore discarded labels outside $`D`$ and $`H^+`$, and let $`\epsilon`$ decrease to zero. This proves the deletion claim.

Use [the simultaneous ranking construction](../profile-clocks/classes.md#2-simultaneous-selection) on $`Y`$, with the population bounds in units of $`N`$ now summing to at most $`C`$. There is at least one positive limiting rank at every prime, since otherwise all of $`Y`$ could be removed while $`H`$ misses with probability bounded away from zero. For each prime this gives a set $`D_{p,N}`$ satisfying (15), leaving tight indices and offsets at this prime. For each fixed $`k`$ remove the union $`R_{k,N}`$ of the first $`k`$ such sets by the deletion claim successively. On a subsequence take limits $`\alpha_k`$ of $`|R_{k,N}|/N`$ and put $`\alpha=\lim_k\alpha_k\le C`$. Choose $`k_N\to\infty`$ slowly enough to preserve almost coverage after these removals and to have $`|R_{k_N,N}|/N\to\alpha`$. This gives $`Y'=Y\setminus R_{k_N,N}`$ and the first conclusion.

## 2. Shared ordinary hits

For any fixed $`p`$ and $`J>0`$ integral, if two labels differing in valuation by at least $`J`$ hit at the same center $`z`$, the numerator $`vz`$ of the higher label $`v`$ is divisible by $`p^J`$, which divides $`v`$. Summing over the higher labels, this event has probability at most $`2Cp^{-J}`$ by the lengths of the ordinary intervals. This estimate has no factor for the number of lower labels.

At a fixed $`p`$, keep a finite set of the typical indices and offsets of $`Y'`$, omitting at most $`\epsilon N`$ labels. For a shared hit with $`D_{p,N}`$ outside the preceding event, the other label must be within $`J`$ levels of one of these finitely many levels, except with probability at most $`2\epsilon`$. Such labels in $`D_{p,N}`$ number $`o(N)`$ by (15). First increase $`J`$ and then decrease $`\epsilon`$, giving $`o(1)`$ overall at each fixed $`p`$. Thus a co-hit with $`R_{k,N}`$ has probability $`o(1)`$ for each fixed $`k`$, and the remaining cost in the upper limit is at most $`2(\alpha-\alpha_k)`$. This tends to zero. For two different indices of $`Y'`$ in the finite typical ranges the difference of levels eventually exceeds $`J`$ by separation. The same probability bound and exhaustion apply, proving Proposition 3.

## 3. A supported law with the shear identities

Apply Theorem 1 with $`Y'`$ of Proposition 3 as the observed list, keeping $`H`$. Set

```math
\rho_{p,j,N}=p^{-m_{p,j,N}},\qquad
u_{v,p}=\kappa_{p,N}v p^{-m_{p,j_p(v),N}}.
```

Use the indices and these tags as auxiliary labels, compactifying the discrete index spaces and the fields $`\mathbb Q_p`$ by one point where needed. The coefficients in (1) are chosen before the units. The tags for the label tests may be chosen after them by [the unit selection](construction.md#4-selecting-the-units).

**Corollary 4.** In the supported law, at every clock all the indices are ordinary indices and all the tags are nonzero and finite, almost surely at every root. At each time all the roots there in that clock have the same $`j_p`$ and the same

```math
\lambda_p=a_p/u_p
```

for every prime $`p`$. Fix $`p,j`$ and a rational $`c`$. In the tuple, changing a clock $`\gamma`$ to $`\gamma+\xi`$ where $`\xi`$ has the one entry $`\xi_{p,j}=c`$ has the following effects.

* On class $`j`$, the finite coordinate changes by $`a_p\mapsto a_p+c u_p`$ and all other coordinates, labels, times and the residual bit stay fixed.
* Every higher class $`i`$ at $`p`$, meaning $`m_{p,i,N}-m_{p,j,N}\to+\infty`$, stays fixed including the bit.

The conclusions hold jointly for all these choices. There is no assertion on lower classes.

Indeed tightness of the index and offset pairs, together with the raw bound, gives the first assertion under the original joint limit. Within each cluster the common index and coordinate follow from [the common-class argument](../profile-clocks/clocks.md#1-joint-limits). The same calculation holds with our units. The ratio $`a_p/u_p`$ at a shared center within one class is multiplied by the common factor $`\kappa_{p,N}^{-1}`$ compared to using unrotated tags on that sample. A higher-class root sharing the center with a lower-class root would have limiting coordinate $`a_p=0`$ on bounded annuli, an event of zero intensity. The supported law inherits these single-cluster properties by its unchanged cluster intensity.

We verify the identity between clocks in the original limit. The class-$`i`$ tag $`u_{v,p}`$ for an observed label gives the exact change

```math
c p^{m_{p,i,N}-m_{p,j,N}}u_{v,p}.
```

For $`i=j`$ this gives the shear, and on each fixed higher class it tends uniformly to zero on bounded tags. This proves the identity for the $`Y'`$ observations by taking the limit on compact tag annuli and exhausting. To include the bit, for this fixed $`i`$ retain also the auxiliary tag $`\kappa_{p,N}h p^{-m_{p,i,N}}`$ on all $`H^0`$ labels. Such labels have the same change formula with that tag, whether or not the tag is tight. We may add all these labels in countably many coordinates before extraction, or pass to a joint extension if needed. By [the shared-time estimate](../residual-occupancy/shifts.md#2-no-infinite-tag-at-a-shared-time) no infinite such tag can occur at a time of a $`Y'`$ root of class $`i`$ at either clock. The estimate there applies on restricting the $`Y'`$ test to this class, and the unit does not affect any valuation. On compact balls of the other tags the same transformation identity therefore passes to the limit and then exhausts every relevant $`H^0`$ root. This proves equality of the bits in the original joint coupling.

Finally the required equalities between the two marked $`Y'`$ clocks on fixed index cuts and compact open tag annuli are closed conditions in the product of vague topologies. They are equalities of counting measures under a fixed continuous transformation with compact inverse images on those cuts. Thus they hold on the support of the original law, even though determining a bit anew from the full $`H`$ configuration would not have this continuity property. Exhaust the annuli in the supported law and take countable intersections to prove Corollary 4.

In particular all the hypotheses of [profile detection](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations) are available for the supported law. One may project to the residual process in each clock, keeping its enlarged time filtration from the tuple. It still has exact pairs by first taking a deterministic restriction of the cluster marks. Support alone gives no uniform confidence for finite statistical predictions on the original samples.
