# Growing primitive relations with only a grid exclusion

[Main results and proof index](README.md)

We strengthen [freeze-short](../filtered-winners/freeze-short.md) using [the shorter count](shorter.md) and [exact vector recovery](../dense-boxes/vector-recovery.md). All choices of parameters are as in freeze-short, with the structural parameter now controlling grids.

## 1. Statement and preparation

The weighted theorem of freeze-short §1 still holds with its rank-two progression exclusion replaced by the grid exclusion of [geometry §1](geometry.md#1-boxes-grids-and-maps) in every role. Thus for distinct positive labels within each of the three lists of size at most N and height at most $`N^{4/3+\xi}`$ we have

```math
\sum_{x,y,z} w(x,y,z)=o(N^2)
```

under the following hypotheses.

* Each triple with positive weight is assigned a primitive relation $`ax+by+cz=0`$ with $`abc\ne0`$, height $`h=\max(|a|,|b|,|c|)`$ satisfying $`(\log N)^{1/2000}\le\log h=o(\log N)`$ uniformly. Each pair in it has reduced ratio height at least $`N^{1+\kappa/30}`$.
* The weights obey $`0\le w\le1/h`$ and the opposite-divisor conditions (2) of freeze-short, including their permutations. In particular each pair load is at most one.
* The exponent $`\xi`$ satisfies (1) there for the shorter-count parameters.

Suppose the claim fails. Use §§2–3 of freeze-short. It suffices to prove its recovery assertion (3) separately in each ordered pair of roles. Fix one order, say x,y. Under failure of that assertion at some $`\zeta>0`$, the prepared triples with own-coefficient loads $`L(x,y;b')<H^{-\zeta}`$ have weight at least $`N^2 H^{-o(1)}`$ along a subsequence, where $`H=\exp T=N^{o(1)}`$ is the band scale there. Form the graph of copies and retain all its edges as in §3 of that note, each with its original weight.

The total weight W is still at least $`N^2H^{-o(1)}`$, and all original low loads remain low after restriction. Regard each original pair $`(x,y)`$ as a possible start, with its weight the sum of retained weights over all its copies and incident edges. This is at most one. We first show that most of this weight lies on starts whose two labels belong to compatible boxes.

## 2. A consequence for restricted sets of starts

For **any** collection of $`N^{2-o(1)}`$ distinct occupied starts in this graph, choose one occupied copy at each and apply freeze-short §§3–6 through equation (7) and the ensuing gcd and band selection. Restrict the starting pairs only. All later moves use the full graph of copies, so every path lower bound, residual gcd condition and record upper bound there is unaffected. More explicitly the steps are these.

* Select a dyadic band for $`M_y=x/(x,y)=N^{1+\alpha+o(1)}`$ retaining $`N^{2-o(1)}`$ starts. The exponent satisfies $`\kappa/30\le\alpha\le1/3+\xi`$. Use the path length (4) there with $`\delta=\alpha/(1+\tau_0)`$.
* The total path weight is at least $`N^{2-o(1)}`$, including after deleting $`C=0`$ in the notation there. Each start has weight at most one in this count. Each record $`(x,v_0,v_m; A_1,A_2,A_3)`$ has weight at most $`N^{-\delta+o(1)}`$, where $`v_0=y`$ and $`v_m`$ is back in that role. All coefficients are nonzero of magnitude $`\le N^{\delta+o(1)}`$, with $`(A_2,A_3)\le N^{o(1)}`$.
* Fix a common $`g=(x,v_0,v_m)`$ and dyadic bands for the three divided labels retaining path weight at least $`N^{2-o(1)}`$. This is possible by the summable divisor count and per-start bound in freeze-short §6, unchanged by the start restriction.

The result is at least $`N^{2+\delta-o(1)}`$ distinct records after division by the fixed g, satisfying the shorter equation conditions with $`X=N^{\delta+o(1)}`$. Each list consists of the divided labels used by these records, with grid exclusion inherited by multiplication back by g. Moreover the **first two** lists each contain $`N^{1-o(1)}`$ labels by the bound of one per start for path weight. No restriction on the third list beyond the shorter hypotheses is needed.

By shorter §1 case 1, neither starting role could have been restricted to a sublist avoiding centered rank-two progressions at a fixed exponent, since this gap too passes to the divided labels. By case 2, if each starting role had been restricted to its own box of volume at most $`N^{1+o(1)}`$, those boxes must be compatible. Indeed each box contains $`N^{1-o(1)}`$ labels divisible by g in one dyadic band, so [division by a common factor](geometry.md#4-dividing-out-a-common-factor) gives integral boxes of volume at most $`N^{1+o(1)}`$ for the divided lists. Failure of compatibility before division with a fixed exponent gap would give failure after division with a smaller fixed gap, impossible by shorter §1 case 2.

## 3. Concentrating starts on compatible pairs

For fixed $`\epsilon>0`$ split both starting roles greedily into disjoint pieces, each of size at least $`N^{1-\epsilon}`$ in its own centered progression of rank at most two and volume at most $`N^{1+\epsilon}`$, until the remainder admits no further piece. There are at most $`N^\epsilon`$ pieces per role. Take $`\epsilon<\kappa/2`$ so every such progression has rank two with both lengths and steps nonzero.

The fraction of W on starts with either label in a remainder tends to zero. Otherwise at least $`N^{2-o(1)}`$ distinct starts have that restriction along a subsequence, since their original pair weights are at most one. This contradicts §2 with the gap $`\epsilon`$.

For fixed $`\rho>0`$ and sufficiently small fixed $`\epsilon>0`$ the fraction of W on starts in pieces whose boxes are incompatible at distortion $`N^\rho`$ is less than $`1/4`$ eventually. Otherwise we could take $`\epsilon\downarrow0`$ on a subsequence with at least $`W/4`$ such weight. Pigeonholing one pair of pieces costs at most $`N^{2\epsilon}=N^{o(1)}`$ then, still leaving $`N^{2-o(1)}`$ distinct starts. This contradicts §2 with failure of compatibility at tolerance $`\rho`$.

By a slow diagonal choice of $`\rho,\epsilon\downarrow0`$ we can therefore keep triples of weight at least $`W/2`$, every start having both labels assigned to boxes compatible at subpower distortion. Every assigned box is occupied in the sense needed for geometry (1). Indeed among its assigned labels some dyadic band has at least $`N^{1-o(1)}`$ labels, with upper endpoint at least N by grid exclusion. All conclusions of geometry §1 are uniform by subsequence contradiction.

## 4. Recovery at a single anchor

Keep just the triples selected in §3. Fix any anchor x in the first role. Its assigned box G is uniquely specified by the greedy partition. It gives x a rational lift $`X`$ of subpower norm in its length coordinates, and all neighboring y have rational lifts $`Y`$ in G with subpower norm and individual denominator, by compatibility. For each neighboring z in a retained triple define

```math
Z=-(aX+bY)/c.
```

This represents z in G and has subpower norm and denominator since $`h\le H`$. Thus it is independent of which retained triple at this x was used, by uniqueness in geometry §1. The high reduced pair heights imply $`\det(X,Y)`$ and $`\det(X,Z)`$ are nonzero, as there. Consequently

```math
t_y=\det(X,Y),\qquad t_z=\det(X,Z)
```

give nonzero rational values consistent at this anchor with $`bt_y+ct_z=0`$ on every retained edge at x. Consistency between different anchors is unnecessary.

Now repeat **only the recovery argument** in [exact vector recovery §2](../dense-boxes/vector-recovery.md#2-proof) on this retained subfamily for the one order x,y. Its starting assumptions for this step are the prepared band with its smooth-part and gcd bounds, the opposite-divisor estimates, weight $`\ge N^2H^{-o(1)}`$ at low own-coefficient loads, and the local rational property at x. All hold here. In particular after any new pruning the rational property remains valid, and the load at each retained coefficient is at most its load before the restrictions. Rebuild the local copies as in that argument, omitting freezing.

For clarity the resulting contradiction uses paths of even length $`(1+\xi'+o(1))\log N/(E'T)`$, $`0<\xi'<1/10`$, with the positive limiting mean residual exponent $`E'`$ for these new copies. With $`n_v=t_v/(x,v)`$ the rational identity gives an exact ratio of the two path products from the endpoint copies. From a selected start the total path weight is at least $`N^{-o(1)}`$, but the ratio and small gcd of products leave only $`N^{o(1)}`$ arriving lists per endpoint. Each has total product weight at most $`N^{-1-\xi'+o(1)}`$ by the opposite-divisor condition. There are at most $`N^{1+o(1)}`$ endpoint copies. This contradicts the path lower bound. Thus freeze-short (3) holds.

The same proof applies separately to all six ordered pairs. The last counting step of freeze-short §7 now applies without change. This proves the weighted theorem under grid exclusion.
