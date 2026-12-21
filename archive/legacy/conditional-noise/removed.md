# The process of removed labels

[Main results and proof index](README.md)

With the notation of [the coupling](coupling.md), we prove that $`Z_D`$ is Poisson on real time and cluster marks and is independent of the entire tuple $`((X^\gamma)_{\gamma\in\Gamma},\Xi)`$.

## 1. Marginal Poisson law

Use the first prime of removal of a $`D`$ label. For every fixed first prime $`p`$, those labels are dispersed at $`p`$ by (4), and all labels with later first prime are outside $`D_{p,N}`$. In the limit these two groups have no common times by [the shared-center argument](separation.md#2-shared-centers), using the unshifted case of the small-displacement bound of §3 there. We show that the first group gives a marked Poisson process independent of the later groups.

Here and below use a partition at a fixed prime as follows. The labels outside its dispersion set are in countably many tight classes, and the normalized count outside a growing finite selection of those classes tends to zero in the iterated upper limit. Retain any fixed finite selection. At the labels **inside** the dispersion set, distances in valuation from any of the selected levels tend to infinity in measure in units of $`N`$, by (4). Thus we can split these labels into dispersed parts in the gaps of the selected classes, including the two outer gaps. Up to $`o(N)`$ deletions, successive parts have valuation differences tending uniformly to infinity. In detail choose $`R_N\to\infty`$ slowly enough to have the following three properties.

* The selected classes have center gaps greater than $`4R_N`$.
* In a selected class, offsets exceeding $`R_N`$ in absolute value cost $`o(N)`$ labels by tightness.
* Among dispersed labels, having distance at most $`2R_N`$ to one of these centers costs $`o(N)`$ by (4).

The gap tests are visible in the limiting labels by the signs of the recorded infinite endpoints, and at a fixed tight class one uses its index. The limit of each such process is the corresponding restriction of the full marked limit. Indeed the cuts at bounded offsets can be exhausted, and $`o(N)`$ deletions have negligible expected counts in each fixed compact window. Distinct parts have no common times, by the valuation and displacement argument just used. All extra deterministic marks pass to the restrictions.

Apply this partition to the first-prime group at $`p`$ and its later groups on any fixed selection of their tight classes at $`p`$. Induct from higher valuations to lower. Each dispersed part is Poisson and independent of all higher observations by [the dispersed process comparison](../poisson-deletion/dispersed.md#4-marked-processes). Each tight class belongs to the later groups. Adding it leaves the Poisson union above it independent of all current later-group observations, by [the ordered ranges theorem](families.md#2-lower-classes-moving-together) with one lower step. The shear on this class fixes the higher parts by the valuation gaps. All these arguments allow size $`CN`$ with fixed $`C`$ by changing the constant in the count estimates, or by the fixed rescaling in [the finite-window argument](../residual-occupancy/scale.md#2-a-finite-window-of-other-roots).

Thus the whole first-prime group is Poisson and independent of the selected later observations. Exhausting their tight classes gives the assertion for this first prime. Successive application for the first finitely many primes, then exhaustion by tightness of the first prime of removal, gives the marginal Poisson law of $`Z_D`$. All clusters in it have one first prime, since the different groups have no shared times.

## 2. A fixed family of clocks

Fix finitely many clock names, let $`E`$ contain their prime supports and choose a further prime $`q\notin E`$. Use permitted dilations and the action of [the coupling](coupling.md#3-dilations-that-keep-a-finite-set-of-clock-names). At $`q`$ split $`D`$ into its dispersed part $`D_{q,N}`$ and the tight classes outside it. At this fixed prime $`W`$ has only tight classes. Use the partition of §1 for a fixed finite set of classes of both lists, grouping the corresponding classes at all clocks together. Within a clock, the limits of the restrictions are read by the corresponding class labels, with the no-common-time statement as before for different parts. We retain all dispersed $`D`$ labels up to the $`o(N)`$ deletions of §1.

For a dispersed part, its process at clock zero is independent of all the higher processes in the partition, **including the translated clocks**, and of $`\Xi`$ jointly. To verify the extension of [the dispersed process comparison](../poisson-deletion/dispersed.md#4-marked-processes), take fixed level $`d`$ for finite root windows with $`a\in d^{-1}\widehat{\mathbb Z}`$ and $`da`$ read modulo $`M=d^2`$. Use a common $`d`$ sufficiently divisible for the tests. With $`b`$ representing $`\beta\bmod d`$ in $`[0,d)`$ set $`T=d(t-b)`$, uniform modulo $`M`$. This variable is independent of the units. Subtract $`b`$ also from the other quotient component and the centers. For a higher label $`v`$ at any clock the finite test depends, given the units, only on

```math
T,\quad z-b,\quad dv(c^\gamma-(z-b))\bmod M\widehat{\mathbb Z}
```

with the last expression required to be integral for the indicated gate. Indeed $`dv(\beta-b)`$ vanishes modulo $`M`$. The real times are determined by $`T`$ and $`z-b`$.

Take $`a`$ the minimum $`q`$ valuation of the higher labels, or any exponent at least the largest valuation of this dispersed part if the higher list is empty. Replacing $`T`$ by $`T+M/q^a`$ and $`z-b`$ by $`z-b+d/q^a`$ changes the last expression by $`-Mv/q^a`$, zero modulo $`M`$, and leaves all real times unchanged. Thus the higher observations at this level are measurable in $`q^aT\bmod M`$ and the units. On the unshifted dispersed part use the [conditional count estimate](../poisson-deletion/dispersed.md#1-a-calculation-on-a-circle-of-fixed-length). Its error still tends to zero with the units supplied, since they are independent and the tested part has no translations. The rest of the marked process proof by cell unions and time refinement gives the stated independence, even including $`\Xi_N`$ in tests of the units. In particular this proves the assertion with $`\Xi`$ in the limit.

## 3. Combining the observations

Induct downwards on the partition of §2. The assertion at each step is that the union of the removed processes so far is Poisson and independent of the current clock observations and $`\Xi`$ jointly. For a dispersed part use §2 directly.

For a tight class let $`Z_j`$ be the removed process in that class and let $`Y_j`$ be the tuple on $`W`$ in the class at all selected clocks. Write $`Z_+,Y_+`$ for the higher processes already included. The marginal $`Z_j`$ is Poisson by §1. By [separation at a further prime](separation.md#3-no-common-normalized-coordinate-at-a-further-prime), almost surely it shares no $`\lambda_q`$ with any process of $`Y_j`$. Use the two [process tools](families.md).

1. The common shear of the current class fixes the higher processes. Thus $`Z_j`$ is independent jointly of $`Y_j,Z_+,Y_+,\Xi`$, with $`(Z_+,Y_+)`$ as the further observation and $`\Xi`$ as $`J`$ there.
2. The induction hypothesis gives independence of $`Z_+`$ from $`Y_+`$. A shear on $`Y_j`$ fixes both after omitting $`Z_j`$. Thus ordered separation with one lower step gives $`Z_+`$ independent jointly of $`Y_j,Y_+,\Xi`$.

These two assertions give the induction claim. The permitted dilations at all steps act on $`\Xi`$ and preserve the clock names. The real translations fix $`\Xi`$. The marginal shear laws hold by [the triangular actions](coupling.md#4-shears-at-a-further-prime), since the dispersed gaps are separated from the relevant classes.

Finally exhaust the tight class selections. The removed process kept in each calculation consists of the whole dispersed process and the selected tight classes. No further loss accrues in the gap cuts of §1. Hence $`Z_D`$ is independent of the specified clock tuple and $`\Xi`$. Exhaustion over the finite families of clocks proves the claim for the full tuple.
