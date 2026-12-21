# Two roles near one rational scale

[Main results and proof index](README.md)

## 1. A product estimate

Use the [count convention](README.md#1-the-law), with a fixed bound on the scaled errors and on the number of interval pieces. For roles 1 and 2 use lists of $`O(N)`$ labels each satisfying (1) there for the same $`G\le N^C`$. Thus $`d_v=G/\gcd(G,v)\le N^{o(1)}`$ and no $`L=N^{o(1)}`$ is a multiple of the denominators of a positive fraction. Each role has at most one permitted label per center. Their masks and lists need not coincide. Use an **arbitrary** third list of $`O(N)`$ distinct positive integers with masks and intervals as above, now allowing even raw hits with all numerators permitted. All three roles use the same uniform time. Write $`X_i`$ for their counts and $`m_i`$ for their means.

**Theorem.** Give each ordered triple a measurable score in $`[0,1]`$, zero unless all three hit at pairwise distinct centers. Require that at every time and on fixing any two labels the sum over completions by the third is at most a fixed constant. Then

```math
\mathbb E\sum S\le m_1m_2m_3+o(1). \tag{1}
```

The third list needs no height, energy or separation condition. Even the labels of the first two lists can be arbitrarily large. The bound on $`G`$ concerns only the denominator used to define the first two lists.

The proof also works with different fixed absolute bounds on the number of labels divided by $`N`$. For the single-list results use $`N'=\lceil C' N\rceil`$ with fixed $`C'`$ large enough and rescale all the error intervals by $`N'/N`$.

## 2. Colors at a common center

First suppose a fixed number of roles obey the hypotheses of roles 1 and 2 at the same $`G`$. Their union obeys the same denominator hypotheses. A center receives the set of all colors whose hit at this center occurs at the given time. For every nonempty subset of colors let $`T_c`$ count centers receiving exactly that set $`c`$. The joint law of the $`T_c`$ is within $`o(1)`$ in total variation of the product Poisson law with the corresponding means.

To see this, at a center $`z`$ choose the least permitted label $`v`$ in any role, before imposing intervals. The allowed label $`w`$ of another role, if present, is at least $`v`$. In the coordinate $`s=Nv(t-z)`$ its interval condition asks that $`(w/v)s`$ belong to its specified union of intervals. Thus each nonempty color pattern is tested on a bounded number of intervals in $`[-R,R]`$, after forming intersections and complements. For large $`N`$ use the common closest lift at a hit. The data at $`z`$ depend only on its reduced denominator, since at every contributing label $`w`$ the gcd of its numerator with $`w`$ equals $`w`$ divided by that denominator. In particular the reference label and all tests at it depend only on its gcd mark. This gives the allowed single-list observations at the chosen reference labels.

Use [the colored law](shifts.md#1-a-shifted-law) with all shifts zero. A hit of two different colors $`c`$ in one prime group must come from distinct centers by construction. The sum of these probabilities tends to zero by the distinct-center bound and $`\sum b_i^2=o(1)`$. This proves the assertion.

In a product Poisson law for the center types, the expected number of ordered choices of distinct centers for specified roles equals the product of the role means. Indeed selecting $`j`$ centers of one type uses its $`j`$th factorial moment. For two roles the same asymptotic identity holds for actual expectations, since the squares of the two role counts are uniformly integrable by [the second moment](README.md#2-choosing-the-divisor). For three roles we will use only the upper bound for scores. Truncate to the event on which all counts are bounded by $`K`$. On this event use the joint law for the number of eligible triples and then drop the truncation in the model. The error outside the event is uniformly small as $`K`$ grows, since the score sum is bounded by a constant times $`X_1X_2`$, uniformly integrable by the square bounds. This proves (1) when all three roles are of this kind.

## 3. Independent observations of the first two roles

Let $`Y`$ count the ordered choices of hits in the first two roles at distinct centers. In particular $`\mathbb E Y=m_1m_2+o(1)`$ and $`Y`$ is uniformly integrable by §2. First suppose the third role has at most one permitted label per center. Its second moment is bounded by the distinct-center estimate. It suffices to prove

```math
\mathbb E[(Y\wedge K)X_3]
  =\mathbb E[Y\wedge K]\,m_3+o(1) \tag{2}
```

at each fixed $`K`$. Indeed the score on $`Y>K`$ is bounded by the pair cap times $`Y`$, and on the complement we can use $`(Y\wedge K)X_3`$.

**Large denominators.** Suppose $`d_w\ge N^\epsilon`$ throughout the third role with some fixed $`\epsilon>0`$. Use [the sampling lemma](shifts.md#3-a-sampling-lemma) with the union of the first two roles in $`A`$ and the third in $`B`$. Deleting the $`o(N)`$ exceptions changes the bounded first factor in (2) by $`o(1)`$ in $`L^2`$ and the third count by $`o(1)`$ in $`L^1`$. The factor $`Y\wedge K`$ now differs in $`L^2`$ by $`o(1)`$ from its average given $`Qt`$, since it is a bounded function of the three center-type counts in §2 and (6) of that lemma applies also to the reference labels. The [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) gives

```math
\|\mathbb E[X_3\mid Qt]-m_3\|_2=o(1)
```

by the bound on $`\omega_Q`$. For unions of intervals use the theorem on each of a bounded number of disjoint pieces, putting weight zero when absent. This proves (2).

**A common divisor of the third role.** Suppose $`d_w\mid L`$ throughout that role, with $`L=N^{o(1)}`$. Thus all third labels are multiples of $`G'=G/\gcd(G,L)`$. We can take a divisor $`J\mid G'`$ with $`G'/J=N^{o(1)}`$ such that $`X_3`$ differs by $`o(1)`$ in $`L^1`$ from its average given $`Jt`$. Here are details to account for the masks.

Take $`T=\log N`$, $`z=T^{1-1/\sqrt{\log T}}`$. At each $`p\le z`$ remove from $`G'`$ up to $`\lceil 2\log T/\log p\rceil`$ prime factors $`p`$, as many as are present up to this bound. The logarithmic cost is $`O(z\log T)=o(T)`$. Thus for every $`w`$ in the third list

```math
\sum_{p\mid J}p^{-(\nu_p(w)-\nu_p(J)+1)}
  \le z T^{-2}+\sum_{p\mid G,\ p>z}1/p=o(1),
```

as in [the divisor choice](README.md#2-choosing-the-divisor). Use the inactive-prime bound (6) of [the martingale argument](README.md#4-the-martingale-calculation), changing one prime at a time. This gives the claimed approximation.

With $`J`$ in place of $`G`$, the denominator hypotheses of the other two roles persist, since $`d_v`$ divides $`(G/J)(J/\gcd(J,v))`$. The conditional version of §2 follows from the same colored law. It gives $`\mathbb E[Y\wedge K\mid Jt]=\mathbb E[Y\wedge K]+o_{L^2}(1)`$ by boundedness. Pairing against the projected third count proves (2).

## 4. Completing the reduction

Still taking the third role with unit cap on the number of labels permitted at each center, pass on any sequence to one where the normalized counts of third labels with $`d_w\le N^{1/j}`$ have limits for all positive integers $`j`$. Let $`\alpha`$ be the limit of these limits as $`j\to\infty`$. Taking $`j=j_N\to\infty`$ sufficiently slowly gives a near list of $`(\alpha+o(1))N`$ labels with $`d_w\le N^{1/j_N}`$. Outside this list apply the large-denominator estimate first at each fixed threshold $`N^{1/j}`$. The intervening labels are negligible as $`j\to\infty`$, by the pair cap using a pair involving one such label and the distinct-center bound.

On the near list maximize the upper limiting proportion satisfying $`d_w\mid L`$ over sequences $`L=N^{o(1)}`$ and further subsequences. A diagonal choice attains the supremum, with that proportion converging. Apply the common-divisor case of §3 to these labels. The remaining near list meets the hypotheses of §2, since otherwise the lcm of two subpower choices of $`L`$ would increase the selected proportion on a further subsequence. All products of means add as required, since this partition concerns only the third role.

Finally allow arbitrary third multiplicity. At each center order all permitted third labels by size, before testing the error windows. A fixed rank defines an allowed single-label mask, since the ordering at the center again depends only on its reduced denominator. Apply what we proved to the first $`L_0`$ ranks separately. If any later rank hits, all the first $`L_0`$ labels there are within the enclosing error window $`[-R,R]`$, since they are no larger. Their raw first moment bounds this event by $`O_R(1/L_0)`$. The sum of the scores on it is at most a constant times $`X_1X_2`$ by the pair cap on the **whole** system. Uniform integrability as in §2 allows $`L_0\to\infty`$, completing (1).
