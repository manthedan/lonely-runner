# Marked finite lists

[Main theorem](README.md) · [Use of the rule](links.md) · [Transport of a pair](../panel-four/transport.md)

Use the countable matroid $`W`$ of [Observation cells](../panel-four/windows.md), after the same large-pair reduction. No assumption about the existence of a particular circuit is needed to construct it. We give the order from [Levels](../panel-four/levels.md) a few extra marks.

**Marked finite-list rule.** Almost surely every tied level is frequent and every circuit has a tied minimum. Consider a fixed measurable assignment to each ordered pair $`x,y`$ of different points of $`W`$ of a finite list of points $`z`$ independent with $`x,y`$. The assignment must respect isomorphisms of the matroid with its order and frequency flags. Almost surely the following hold for every pair.

* If the smaller level of $`x,y`$ is frequent, the list is empty.
* At any levels the list has no point strictly below both $`x,y`$.

We may use any fixed countable collection of these rules at once.

## 1. Extra thresholds

In addition to the population levels $`e_{p,r}`$, at each prime $`p`$ take the block partitions in [Levels §1](../panel-four/levels.md#1-ties-and-circuits), using the tolerances $`\epsilon=1/j`$ for positive integers $`j`$. For clarity these are deterministic functions of the list and $`p`$. Partition the nonnegative levels in order into $`O(j)`$ consecutive blocks, each a singleton or containing levels of total population at most $`2N/j`$. For instance leave levels of mass greater than $`N/j`$ as singletons and group the other levels greedily up to the stated bound. Apart from a final block in each such run, every grouped block contains mass greater than $`N/j`$. Include empty levels and use one terminal infinite block as needed.

Use the first level of each block as a threshold $`h`$, padding the lists of thresholds with zeros to a fixed length for each $`j`$. For every such index include a separate independent offset of exponent $`h`$ in the [observation cells](../panel-four/windows.md#1-the-observation-cells), with all the same primary-component conventions. Record the comparisons to these thresholds and the corresponding offset residues as there. Each fixed finite calculation uses offsets on the same kinds of finite subgroups as before. The proofs of the joint rank law and of the [transport estimates](../panel-four/transport.md) apply unchanged with these additional offsets, which transform by the same rule as the others at their respective primes.

Write $`C`$ for the full countable observation record, including the matroid and all the individual prime data. For each prime $`p`$, write $`\theta_p(C)`$ for the array of comparisons of the $`\nu_p`$ levels of point representatives, membership in the first $`r`$ population levels for each $`r`$, and comparisons with all the extra thresholds at $`p`$. Use the first cell representative as in [Levels](../panel-four/levels.md). Average these arrays with the harmonic prime weights $`\pi_p=1/(pH)`$ there and take a joint subsequential limit

```math
(C,\Theta).
```

The law of $`C`$ stays fixed throughout. Frequency still refers only to the population flags. The assertions on ties and circuits follow from that argument. Furthermore any strict inequality of levels in this limit is separated by a recorded threshold. For a pair in two fixed cells the probability of distinct levels within one nonsingleton block at tolerance $`1/j`$ is $`O(1/j)`$ by the distinct-center bound. Apply the same bound in the limit and send $`j`$ to infinity. The thresholds are ordered as cuts, so a threshold separating one lower point from the lower of two others separates it from both.

## 2. Carrying a copy of the order

Let $`\sigma_C`$ be the conditional distribution of $`\Theta`$ given $`C`$. In particular the array is indexed by the points of $`W`$, which are recoverable from countable slots of $`C`$. We claim that this conditional law is equivariant under the following fixed changes of variables.

1. Use [change (T4)](../panel-four/transport.md#2-moving-the-record) and its inverse with any fixed primes, indices and integer parameters there.
2. Translate $`t`$ by any one of the extra offsets $`B`$ with a fixed prime and index, keeping all offsets unchanged.

In each case couple the two records $`C,C'`$ and the induced matroid isomorphism $`\phi`$ by the indicated fixed change of variables. Both marginals have the original law. For a translation, send a cell with offset $`b`$ to the cell with offset $`b-B`$, sending $`z`$ to $`z+B`$ and keeping the labels, multipliers and radii. We assert that almost surely

```math
\sigma_{C'}=\phi_*\sigma_C. \tag{O1}
```

Here are the details concerning representatives and conditioning. The map between corresponding cells preserves the speed at each corresponding occurrence. Reading first representatives at the two ends can change the speed, but a fixed cell at one end maps to a fixed cell at the other. Thus for any fixed finite collection of slots only finitely many possible first **cells** need to be checked, by taking the initial segments up to the corresponding cells. For an auxiliary prime $`m`$ tending to infinity, the probability that two occurrences of a shared center in these cells differ in their $`\nu_m`$ levels is $`O(1/m)`$. Indeed all the fixed offset denominators and multipliers avoid $`m`$. The numerator at the higher level must be divisible by $`m`$, an event of the asserted cost by raw counting. Consequently

```math
\theta_m(C')=\phi_*\theta_m(C)
```

on the fixed tests with probability tending to one. This works for the extra threshold and population flags too, since their defining levels are deterministic.

In the harmonic averages of $`m`$, the law of $`\theta_m(C)`$ conditional in the limit on the **coupled** record $`(C,C',\phi)`$ is still $`\sigma_C`$. To see this, test a fixed array cylinder against any bounded Borel function of the coupled record. Condition that function on $`C`$ before averaging, since $`\theta_m(C)`$ is determined by $`C`$. The defining limit against this bounded Borel function of $`C`$ holds by $`L^1`$ approximation in the fixed marginal as in [Levels §2](../panel-four/levels.md#2-averaging-the-order). The argument applies to $`C'`$ as well. A cylinder pulled back by $`\phi`$ can use varying slot indices. Partition by the countably many choices of indices and truncate this partition to arbitrarily small discarded probability. This proves (O1) by the preceding agreement and uniqueness of conditional laws, on a countable generating family.

All these fixed couplings can therefore carry a decoration sampled from $`\sigma_C`$ to its image under $`\phi`$, and the decorated output has the original decorated law. This remains available when doing weighted calculations, by first using the law-preserving coupling for each fixed choice of parameters, then applying the selection and weights.

We will use a fresh prime $`p`$ for the actual move while the lists use the carried decoration $`\Theta`$. In the harmonic prime limit, $`(C,\Theta,\theta_p(C))`$ has the law of $`(C,\Theta,\widetilde\Theta)`$, with the last two arrays conditionally independent and identically distributed given $`C`$. Here $`p`$ is sampled independently of $`(C,\Theta)`$ before the limit. This assertion holds against any bounded Borel test of $`(C,\Theta)`$ and cylinder test on the last array, by the same conditioning argument. In particular, if a list event and a level condition occur together with positive probability on fixed slots for one decoration, there is positive probability for the list event with $`\Theta`$ and the level condition with $`\widetilde\Theta`$. Both conditional probabilities are positive wherever the original conditional joint probability is positive.

## 3. Pairs of frequent minimum

Suppose the first assertion of the rule fails with positive probability. Choose fixed first occurrence slots and a fixed $`r`$ witnessing this for the two anchors, so the smaller level is among the first $`r`$ population levels. Apply the last observation of §2 to the event of a nonempty assigned list and the level condition on these slots. Thus [bound (T1)](../panel-four/transport.md#1-two-primes-and-a-pair-weight) holds with the list prescribed by the carried decoration and with $`G_p`$ tested at the fresh prime. As there, enlarging the radii for these two cells preserves their representatives.

Now the [two-prime proof](../panel-four/transport.md) applies. More explicitly, the nonempty-list event is a fixed test on decorated records independent of the fresh prime choices. Jensen and Cauchy–Schwarz give positive mass with both $`G_p,G_k`$. The averaged weight replacement works against the extra decoration since its absolute error before testing is already small. All the election and [comparison bounds](../panel-four/middle.md) are unchanged, since they bound unrestricted counts. For each fixed change of variables (O1) carries the lists to the lists at the image pair. The domination on both ends holds on decorated records by that same weight replacement and the law-preserving coupling in reverse. Consequently the finite list can be required to lie in a fixed finite collection of cells at both ends with arbitrarily small loss, as in [the last step](../panel-four/transport.md#4-the-reverse-bound-and-conclusion). Survival of an independent third point there has negligible weighted mass by the comparison bound, a contradiction.

## 4. A lower third point

Suppose an assigned $`z`$ is strictly lower than both $`x,y`$ with positive probability. Fix first occurrence slots for the three points and one extra threshold index witnessing the separation with positive probability. By §2, for the list with the carried decoration and the fresh prime $`p`$ we have positive mass bounded away from zero in the harmonic averages on which $`z`$ is assigned and

```math
\nu_p(v_z)<h\le\min(\nu_p(v_x),\nu_p(v_y)).
\tag{O2}
```

Translate by the extra offset $`B`$ of exponent $`h`$ at this prime. Require $`p^h B`$ to be a unit at $`p`$, at unweighted cost at most $`1/p`$. We may take $`p`$ outside all fixed primes in the chosen cells. Each anchor then gives a raw occurrence at the translated center in its **same** cell as well. Indeed $`dvB`$ is integral at the anchor, by (O2) and the primary lift for the fixed rational multiplier $`d`$. The election may change but the center is preserved, since the smaller speed also hits there.

The translated $`z`$ is on the list of this image pair by (O1). In the output record there are only finitely many pairs of occurrences from the two fixed anchor cells and every assigned list is finite. With arbitrarily small loss, a fixed finite collection of cells therefore contains occurrences of every listed point for all such pairs. This uses only the unweighted law of the decorated output at each prime. Fix the collection, so again $`p`$ will avoid all its fixed primes.

At finite $`N`$, let $`c`$ be the input center of $`z`$. In the original fixed cell its valuation satisfies $`\nu_p(c)\ge-\nu_p(v_z)>-h`$, since the offset is $`p`$-integral. Therefore $`\nu_p(c+B)=-h`$. Any output occurrence of this point in the fixed collection, with speed $`w`$ and data $`b,d`$, requires $`\nu_p(w)\ge h`$. It then also gives a raw hit of the same speed at $`c`$ in the corresponding input cell, because $`dwB`$ is integral. Its input numerator $`dw(c+b)`$ is divisible by $`p`$, since $`h>0`$ and $`\nu_p(c+b)>-h`$. The probability of any raw hit with such a numerator in the fixed collection is $`O(1/p)`$ by counting. These implications pass to the coupled limit at each fixed prime, involving only the comparisons, center identities and fixed residues. Sending the prime blocks to infinity contradicts the positive lower bound. This proves the second assertion.
