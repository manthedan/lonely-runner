# Removing the valuation separation

[Main results and proof index](README.md)

## 1. Distinct centers on one speed scale

Work on period one with the compact ranges of [Amplification §1](amplification.md#1-the-separated-case), initially without any valuation assumptions. For a fixed bounded interval $`I`$ let $`X(I)`$ count all distinct centers $`z`$ of $`Y`$ with $`NA(t-z)\in I`$.

**Lemma 3.** For bounded intervals $`I_1,I_2`$ with positive separation,

```math
\mathbb E[F_H X(I_1)X(I_2)]
  =p_N(H)\mathbb E[X(I_1)X(I_2)]+o(1). \tag{13}
```

Fix a prime $`p`$. Multiply all speeds and both real scales by $`p^{K_N}`$ with $`K_N\to\infty`$ and $`p^{K_N}=N^{o(1)}`$. This does not change either integral in (13), by uniformity of the multiplied time. The new defects divide the old ones and the old ones divide the new ones times $`p^{K_N}`$, so (1) persists. The heights in (2) are unchanged. We now have the valuation normalization of Lemma 2.

Use only centers eligible at some $`b`$ as in (4). An omitted center had a witness with $`vz`$ divisible by $`p`$. The expected count of such witnesses on the bounded real window is $`O(1/p)`$, since all labels are divisible by $`p`$ and the window in phase at each label is bounded. The loss in either integral of (13) tends uniformly to zero as $`p\to\infty`$ by [uniform integrability of squared distinct-center counts](../cluster-pairs/README.md#1-the-theorems). More generally, for an error on an event of probability at most $`\eta+o(1)`$ and bounded by the square of a fixed fast window count, its upper limit tends to zero as $`\eta\downarrow0`$, uniformly over the labels.

We prove (13) for the eligible counts at fixed $`p`$. The restriction will then be removed by taking arbitrarily large fixed primes.

## 2. A finite partition with gaps

Fix $`\delta>0`$. On any subsequence pass to a further one on which the valuations of all but at most $`\delta N`$ labels of $`H,Y`$ together lie in a fixed finite number of ordered integer intervals. Their gaps tend to infinity. Each interval has either bounded length or at most $`2\delta N`$ labels, with multiplicities.

Sort the combined multiset and take cutting values at indices spaced by $`\lceil\delta N\rceil`$, including both extremes. Pass to a fixed number of values and to differences each constant or tending to infinity. Group cutting values a bounded distance apart and take one representative per group. For each representative take limits of the normalized counts at each fixed integer displacement. Choose $`K`$ large enough to cover all the bounded differences within each group and make the total limiting mass outside distance $`K`$ in these displacement laws less than $`\delta/2`$. By diagonal selection there is $`L_N\to\infty`$ so slow that the intervals of radius $`L_N`$ about different representatives have gaps tending to infinity and the number of labels at distances between $`K+1`$ and $`L_N`$ from their representatives totals at most $`\delta N`$. Delete these labels. Use the intervals of radius $`K`$ and the remaining gaps outside the intervals of radius $`L_N`$. Each such gap has no cutting value, so contains at most $`\lceil\delta N\rceil`$ entries. The same partition argument works with $`\lfloor\log_2 v\rfloor`$ as the integer coordinate.

The deleted labels cost $`O(\delta)`$ in probability, for the slow event and for the presence of any fast center in the windows. Again use uniform integrability. Deleting labels cannot create an eligible center, since eligibility means the existence of a witness with unit numerator.

Write $`H_j,Y_j`$ for the parts in the remaining intervals, in increasing order. For a fixed $`j`$ denote by $`A_j`$ the ordered pair count in the two windows of (13) on eligible centers whose **lower** valuation lies in interval $`j`$. All witnesses used by this count lie in $`Y_j`$ or higher. An eligible center has a unique valuation, so this is a disjoint partition. Write $`H_{<j},H_{>j}`$ for the unions of earlier and later parts respectively, and similarly for $`Y`$. From now on $`H,Y`$ refer to the lists after these deletions.

## 3. Averaging over the lower labels

Let $`a_j`$ be the least valuation in interval $`j`$ among the remaining labels, omitting empty parts. For $`Q=p^{a_j-1}`$ the counts $`A_j`$ and both miss indicators on $`H_j,H_{>j}`$ are invariant under translations by $`1/Q`$. Indeed, numerators at the relevant labels change by multiples of $`p`$, preserving unit status as well as integrality.

The average of $`F_{H_{<j}}`$ over these translations differs from $`p_N(H_{<j})`$ in $`L^2`$ by $`o(1)`$. Its second moment is the joint miss at two times differing by a uniform multiple of $`1/Q`$. Use the [shifted Poisson law](../poisson-rows/shifts.md#2-a-criterion-for-two-shifted-observations). The orders $`Q/\gcd(Q,h)`$ for the lower labels are powers of $`p`$ with minimum tending to infinity by the gaps. Thus the union probability in that criterion is bounded by the reciprocal of the minimum. Empty lower lists need no argument.

Averaging and truncating the uniformly integrable $`A_j`$ gives

```math
\mathbb E[F_H A_j]
  =p_N(H_{<j})\,\mathbb E[F_{H_j}F_{H_{>j}} A_j]+o(1). \tag{14}
```

The same holds with $`1`$ replacing $`A_j`$.

## 4. A compact interval of valuations

If interval $`j`$ has bounded length, then

```math
\mathbb E[F_{H_j} F_{H_{>j}} A_j]
  =p_N(H_j)\,\mathbb E[F_{H_{>j}} A_j]+o(1). \tag{15}
```

Again this holds also with $`1`$ replacing $`A_j`$.

We spell out the use of [prime-time independence](../prime-time/README.md#2-a-process-with-prime-time). Its [construction on the speed lists](../prime-time/arithmetic.md#1-compact-cuts-and-joint-observations) applies with reference valuation $`a_j`$, one slow list $`H_j`$, one faster list $`Y_j`$, and the higher lists $`H_{>j},Y_{>j}`$. There is no extra lower observation. Use the compact quotient sample with real component $`t`$ and finite component $`\beta\in\widehat{\mathbb Z}`$. For the slow and fast scales $`B'=B,A`$ the observations at a label $`v`$ and rational $`z`$ have coordinates

```math
s=NB'(t-z),\qquad a=v(\beta-z).
```

The limiting slow process is Poisson by (1). At the two compact valuation ranges the prime-time coordinate is $`a_p/(p^{-a_j}v)`$, with tags bounded away from zero and infinity. Real translations of the faster process alone preserve its joint law with the slow process, since $`B/A\to0`$.

For the observation called $`J`$ in that theorem use the **full marked processes** on $`H_{>j},Y_{>j}`$ at their respective real scales. Indeed the joint root limits exist along further subsequences by [the joint construction](../shared-shear/enrichment.md#2-joint-root-limits). Rational dilation acts on all the processes, and a fixed prime-time shift changes $`a_p`$ on the higher lists by a fixed multiple of $`p^{-a_j}v`$ tending uniformly to zero in $`\mathbb Q_p`$. Thus on every fixed compact open test the shift eventually acts trivially on these two lists. The observation $`J`$ is fixed by the shifts in the limiting law. There is no requirement of separate real translations in the presence of $`J`$.

Consequently the entire process on $`H_j`$ is independent of the other three processes in the limit. The eligible centers are read by requiring integral $`a`$ and a unit $`a_p`$, since $`p`$ divides every speed. Count once at each real time with such a root. Eligibility in different intervals cannot hold at the same center, so $`A_j`$ uses just counts on the two fast lists in the disjoint windows, with at least one center from $`Y_j`$. The slow misses also use fixed finite windows, with boundaries of intensity zero. Grouped counts converge by the same joint construction and products by uniform integrability. This proves (15).

## 5. The small parts and the higher labels

For every remaining interval $`j`$, called small here, we may replace $`F_{H_j}`$ in (14) by one at a cost tending to zero **in the sum over $`j`$**, as $`\delta\downarrow0`$ after $`N\to\infty`$. For the terms with $`A_j`$, an error requires a witness from $`Y_j`$ in a fixed fast window and a hit on $`H_j`$. Write $`Z_j`$ for the count of all distinct centers of $`Y_j`$ in an interval enclosing both windows. The first moment comparison gives

```math
\Pr(Z_j>0,\ F_{H_j}=0)\le
  \mathbb E[Z_j(1-F_{H_j})]
  \ll |Y_j||H_j|/N^2+o(1).
```

Indeed $`\mathbb E Z_j\ll |Y_j|/N`$ and $`1-p_N(H_j)\le2|H_j|/N`$. Summing over the fixed partition gives $`O(\delta)+o(1)`$, and $`\sum_j A_j`$ is uniformly integrable. For the version of (14) with $`1`$ instead of $`A_j`$, used to compute $`p_N(H)`$, the error at each small $`j`$ is at most $`4\delta`$. It will be multiplied by $`\mathbb E A_j`$, whose sum is bounded.

Finally, for every interval the [separated case](amplification.md#1-the-separated-case) gives

```math
\mathbb E[F_{H_{>j}} A_j]
  =p_N(H_{>j})\mathbb E A_j+o(1).
```

Split by which window has the lower valuation, assigning ties to the first window. The lower valuation belongs to interval $`j`$ and the other may lie in $`j`$ or any higher interval. This is exactly the allowed choice in (4), using the strict version after interchanging the windows. The gaps give (5) for $`H_{>j}`$.

Combining with (14), (15) and their versions with $`1`$ in place of the count proves (13) on summing, letting $`\delta\downarrow0`$ and finally letting $`p`$ tend to infinity through fixed primes. This proves Lemma 3.
