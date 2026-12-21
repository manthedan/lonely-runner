# Combining the valuation bands

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-statement). We use only one prime, which can be $`2`$.

## 1. Reductions and decomposition

Deleting $`r`$ labels changes $`p_N`$ and $`m_N`$ by at most $`2r/N`$ each. The same bound holds for the change in $`p_N^{\mathrm{old}}(L)`$ if we delete from $`V`$ and $`L`$ consistently and recompute which intervals are retained in the smaller full list. Indeed a change of coverage status requires an interval of a deleted label to hit. If a winner was removed at a center, every interval at that center is contained in the removed one. We can consequently work up to deletions of at most $`\epsilon N`$ labels for each fixed $`\epsilon>0`$, provided the final errors from those deletions are $`O(\epsilon)`$ with an absolute constant.

Pass to subsequences as needed. By [condition (1)](README.md#1-statement) we may restrict to a fixed compact speed range $`1/K\le v/B\le K`$, together with an additional list $`S\subseteq L`$ satisfying $`\max S=o(B)`$, using zero for the empty maximum. In detail take a weak limit of the counting measures on $`v/B`$ divided by $`N`$ on the compactified half-line, separately for $`H,L`$. No mass occurs at infinity or at zero on $`H`$, or at infinity on $`L`$. A lower cutoff tending to zero sufficiently slowly isolates the atom at zero on $`L`$ as $`S`$. Take $`K`$ large with continuity endpoints, losing less than $`\epsilon N`$ labels outside the stated ranges and $`S`$. Work with the remaining lists. All subsequent valuation decompositions are on the compact speed range, excluding $`S`$.

Write $`h(v)=\nu_p(v)`$ at the fixed prime. Order the distinct levels of $`h`$ by decreasing population, resolving ties arbitrarily. Pass to a subsequence on which each level's population in this order divided by $`N`$ has a limit $`\alpha_j`$, using zeros if needed. The sum is at most one.

Keep the first $`J`$ positive-limit levels with $`\sum_{j>J}\alpha_j<\epsilon`$, or all positive-limit levels if fewer. By diagonalization choose $`J_N\to\infty`$ so slowly that deleting levels of ranks $`J<j\le J_N`$ loses at most $`2\epsilon N`$ labels, interpreting $`J`$ as the actual number kept. Each remaining level outside the first $`J`$ has population at most $`N/(J_N+1)`$. We may delete the labels of these remaining levels within distance $`\lfloor\sqrt{J_N}\rfloor`$ of any of the $`J`$ kept ones at cost $`o(N)`$.

After further extraction the differences between each pair among the first $`J`$ levels are fixed integers or tend to positive or negative infinity. Group levels at fixed differences into bands, and partition all remaining labels by the gaps between these bands, including the two exterior gaps. If there are no kept levels use just one gap. We have obtained a finite ordered collection of parts, separated by gaps in valuation tending to infinity, each of one of two kinds.

* In a band $`h(v)-a_N`$ belongs to a fixed finite set for some $`a_N`$.
* In a dispersed part each valuation level contains $`o(N)`$ speeds, uniformly.

Empty parts may be dropped. We retain the colors identifying the original lists $`H,L`$.

## 2. A downward induction

Take joint limits of the [root processes](../poisson-separation/arithmetic.md#1-joint-limits) of all the parts, with their colors and the finite-prime speed tag $`u_v=p^{-a_N}v`$ in $`\mathbb Q_p^\times`$ on each band, using that band's own $`a_N`$. Use the corresponding tag-free observations on the dispersed parts. There are joint real shifts and positive rational dilations on the limit. For any band, the process on this band together with all **higher** parts admits the shear

```math
a_p\longmapsto a_p+c u_v,\qquad c\in\mathbb Q_p
```

on the finite coordinate of its own roots, fixing the higher observations. Indeed it comes from translation by $`c p^{-a_N}`$ at this prime on the common quotient, and the coefficients on the higher parts tend to zero uniformly in $`\mathbb Q_p`$. The tags do not change. All roots in a band at one time have the same coordinate $`\lambda=a_p/u_v`$ there.

Distinct parts have no common times almost surely. To see this on finite windows, take a common level $`d`$, with the numerator reading modulo $`M=d^2`$ of [Dispersed valuations §4](dispersed.md#4-marked-processes). At equal times the numerator at an upper label $`w`$ is divisible by $`p^b`$ if every lower label has valuation at least $`b`$ below $`h(w)`$. This follows by reducing the common fraction. In a bounded window the expected number of upper roots with this divisibility is $`O_{K,d}(p^{-b})`$, with the time-window length fixed, by the raw first moment. The grouping convergence in the joint limit excludes coalescence of distinct centers. Exhausting the windows proves the assertion.


In each part put every time carrying at least one $`H`$ root into $`Z`$ with **all** its marks, and put all the other times into $`Y`$, again keeping their full marks. This splitting commutes with shifts and dilations. We claim that in the union of the parts, $`Z`$ is a Poisson process of clusters independent of $`Y`$.

Add the parts in order of decreasing valuation. Write $`Z_+,Y_+`$ for the pair accumulated so far, with $`Z_+`$ Poisson and independent of $`Y_+`$, initially empty. Keep the part names among the marks, so that a pair or a finite family of processes with no common times may equivalently be observed as one process. Write $`Z_0,Y_0`$ for the next part.

* For a dispersed part its entire process is Poisson independent of $`(Z_+,Y_+)`$ by [the process consequence](dispersed.md#4-marked-processes). The two restrictions by mark type are independent Poisson processes. This proves the induction step in this case.
* In a band, [Proposition 3 on shared centers](../shared-shear/enrichment.md#1-the-statement-for-a-joint-limit) gives $`Z_0`$ Poisson and independent of $`(Y_0,Z_+,Y_+)`$. Indeed (2) holds on the sublist of $`H`$, and the extra observations at higher levels are fixed by this band's shear. If the sublist has vanishing size divided by $`N`$, $`Z_0`$ is empty in the limit by the raw first moment.
* Still in the band case, $`Z_+`$ is independent of $`(Y_0,Y_+)`$. Apply [Theorem 3 on ordered ranges](../poisson-separation/layers.md#1-the-process-statement) with Poisson process $`Z_+`$, one lower process $`Y_0`$ and the further process $`Y_+`$. Independence from $`Y_+`$ is the induction hypothesis. The shear acts on $`Y_0`$ alone in this tuple. Its common-coordinate rule holds since $`Y_0`$ consists of entire times of the band. We can take $`a_N`$ to be the smallest valuation in this band, so the tag is integral at $`p`$.


These two independence assertions for a band give the product of the separate laws of $`Z_0,Z_+`$ and the joint law of $`(Y_0,Y_+)`$. In all cases the new $`Z`$ is the superposition of independent Poisson processes on disjoint mark types. This proves the claim after finitely many steps, regardless of how many steps were needed at the chosen $`\epsilon`$.

## 3. Miss probabilities

Include the indicator $`J`$ of missing $`S`$ in the joint limit. It is unchanged by every real shift of the limiting process, since a translation by $`r/(NB)`$ on the circle changes this indicator on a set of measure at most $`2|r|\max S/B`$. We still have $`Z`$ independent of $`(Y,J)`$. Here are details avoiding any requirement on the behavior of $`J`$ under the finite shears.

The conditional probability of $`J=1`$ given $`Z,Y`$ is invariant under the simultaneous time-one shift. On the product law of $`Z,Y`$ every invariant function in $`L^2`$ is measurable in $`Y`$ alone. In fact for a centered bounded cylinder function $`f`$ of $`Z`$ on a bounded interval and any bounded $`g`$ of $`Y`$, the averages of the first $`n`$ translates of $`f g`$ tend to zero in mean square. Their squared norm is $`O_{f,g}(1/n)`$ by independence on disjoint time intervals for $`Z`$ and product structure. By invariance and density this proves the assertion. Thus the conditional probability depends only on $`Y`$, proving the required independence.

Use the ordinary hit test $`a\in\widehat{\mathbb Z}`$ and $`|s x|\le1`$ on roots, where $`s`$ is the real time and $`x=v/B`$. Let $`z`$ be the mean number of points of $`Z`$ with a hit of either color and $`z_L`$ the mean with a hit of color $`L`$. Then $`0\le z_L\le z\le2`$ by the raw intensity bound. Let $`b`$ be the probability that $`J=1`$ and no point of $`Y`$ gives a hit. Hence

```math
p_N(V)\to b e^{-z},\qquad p_N(L)\to b e^{-z_L}. \tag{4}
```


Indeed the two tests on the full processes use only a fixed root window since all their normalized speeds are bounded above and below. They have null boundaries by the raw intensity bound. In computing the means on $`Z`$ one uses its intensity measure on full marks, even when the hit itself needs only a small mark window. Formula (4) requires convergence of the ordinary tests on the unsplit processes, which follows from the joint limits above.

For the compact-speed labels alone, the difference of the two internal means tends to $`z-z_L`$. Count the distinct times with ordinary hits on the full process and with $`L`$ hits on that process. These counts converge in mean by the finite-window grouping and second moment bounds, and the $`Y`$ contributions cancel. Adding back $`S`$ affects the difference by $`o(1)`$. Indeed a compact label $`v`$ sharing the center $`n/v`$ with a slow label has $`v/\gcd(n,v)\le\max S`$. The raw cost of such coincidences may involve many possible divisors. Instead use the following pointwise interval argument. At a center shared with $`S`$, the contribution of all compact labels to either mean before adjoining $`S`$ is bounded by

```math
(K\max S/B)
```

times the length of the widest slow interval at that center. The latter lengths sum to at most two. At every unshared center the added slow terms cancel. This proves $`m_N(V)-m_N(L)\to z-z_L`$.

Finally a hit of $`S`$ is covered by a winner from $`L`$, since the speeds in $`S`$ are smaller than those of $`H`$. At a center carrying an $`L`$ hit in the compact range with no $`H`$ root at that center at ordinary level, the winner is again in $`L`$. The joint grouping convergence therefore gives

```math
\limsup p_N^{\mathrm{old}}(L)\le b.
```

For this upper bound it suffices to use the finite-window test that some $`L`$ root passes the ordinary hit test and that there is no ordinary-level $`H`$ root at the same time. Look for that root only in the bounded time window $`[-K,K]`$. Whenever $`Y`$ has a hit the test succeeds. No convergence of a negative test over an unbounded mark space is needed.

Combining these observations with (4) proves both formulas (3) on the reduced lists along the extraction, even if $`b=0`$. The comparisons use $`e^z\le e^2`$, with no factor depending on the number of bands or on $`K`$. By §1 the errors on the original lists have upper limits $`O(\epsilon)`$ along a further subsequence of every subsequence. Letting $`\epsilon`$ decrease proves [Theorem 1](README.md#1-statement).
