# Recognizing returns from a finite history

**AI-assisted preprint for independent review, 17 December 2026.** Consider a list of integer speeds whose bad intervals at radius $`1/N`$ cover almost the entire circle. Either many speeds lie on one short grid, or there is a finite statistical distinction between the history seen at a return and an independently sampled history. Given the speed and residue bins at a candidate return, the rule checks the recent history. It can recognize over half the return weight in a context of probability at least $`1/12`$, with arbitrarily small weight accepted in the independent control.

Whether this statistical distinction forces a short grid remains open. The proof uses a [speed-scale estimate](../scale-mass/) and a [point process theorem](clusters.md) proved here. The point process theorem allows infinitely many labels at the same return time. Its main estimate uses prime ratios and conditional independence on disjoint time intervals.

## 1. A finite experiment

Let $`V`$ consist of at most $`N`$ distinct positive integers. Put

```math
p_N(V)=\big|\{t\in\mathbb R/\mathbb Z:\|vt\|>1/N\text{ for all }v\in V\}\big|.
```

Length is normalized to one. An experiment uses a real speed scale $`B>0`$, an integer $`d\ge1`$ and a compact interval $`J\subset(0,\infty)`$ with rational endpoints. Draw $`T`$ uniformly from $`[0,d)`$.

**Points.** For each rational $`u`$ having at least one $`v\in V`$ with $`x=v/B\in J`$ and $`dvu\in\mathbb Z`$, record a point at time $`s=NB(T-u)`$. Its mark $`C`$ is the multiset of

```math
(x,-dvu\bmod d^2)
```

for **all** these speeds. Only finitely many points occur in any bounded interval. The orientation of time is a convention.

**Weights.** An ordinary return has at least one entry with residue divisible by $`d`$. Give the mark the weight

```math
w(C)=\max\big(\{2/x:(x,r)\in C,\ d\mid r\}\cup\{0\}\big).
```

This is exactly the longest bad interval at this center in the rescaled time coordinate. Simultaneous returns count once.

**Binning.** Bin the speeds using a finite partition of $`J`$ with rational cut points, keeping residues separate. At a point, the observable mark consists of the counts in these cells, capped at a fixed integer. For the history at time $`s`$, record capped counts of points of each observable mark in finitely many bounded intervals strictly before $`s`$, specified relative to $`s`$ by rational endpoints. Use half-open time intervals. Put any speed on an internal cut into the bin to its right. Write $`H_T(s)`$ for this record.

**Scoring.** Choose a context event $`A`$ determined by $`H_T(0)`$, and a Boolean rule $`f`$ of the observable mark and the history at the point. Evaluate the rule on ordinary returns with $`0\le s<1`$. Let $`W_T`$ be the sum of their weights and define

```math
Z(T,T')=\sum_{(s,C)\text{ from }T,\ 0\le s<1}
w(C) f(C,H_{T'}(s)).
```

In $`Z(T,T)`$ the history is the actual one. In the control $`T'`$ is independent uniform on $`[0,d)`$. The rule has access to the binned mark only, even though the score uses the exact weight.

The expected $`W_T`$ is at most two. A single speed contributes $`v/(NB)`$ ordinary centers on average in the time interval and each has weight $`2B/v`$. The score measures how recognizable the points are when supplied with a candidate mark. It does not require a point estimate of a future return time.

**Theorem 1.** There is an absolute $`c>0`$ such that for every $`\epsilon>0`$ and every fixed $`H>0`$ there is an integer $`K\ge2`$ with the following property. If $`N\ge K`$ and $`p_N(V)<1/K`$, at least one of the following holds.

**Short grid.** Some $`g\{1,\ldots,KN\}`$, $`g`$ a positive integer, contains at least $`N/K`$ speeds.

**Predictable returns.** There is an experiment with $`B\ge HN`$ such that

```math
\Pr(A)\ge 1/12,\qquad
\mathbb E[W_T\mid A]\le 2+c,\qquad
\mathbb E[Z(T,T)\mid A]\ge 1+c,\qquad
\mathbb E Z(T,T')\le\epsilon.
```

Here $`d`$, all count caps, the numbers of speed bins and history intervals, and the absolute numerators and positive denominators of all rational cut points and endpoints are at most $`K`$.

The constants are ineffective. In particular, the allowed finite complexity can depend on the desired control error and the prescribed lower scale factor, but is independent of $`N`$ and of the largest speed. Both alternatives can be tested on the original speed list. There is no pruning step in the experiment.

## 2. Two inputs

Here is the geometric input from the [scale theorem](../scale-mass/). At each distinct center $`j/v`$ modulo one keep only the longest interval, with length $`2/(Nv)`$ and label $`v`$. Write $`M_V(U)`$ for the sum of lengths assigned to labels in $`U\subset V`$.

Suppose $`N\to\infty`$, $`p_N(V)\to0`$ and for every fixed $`L`$ the largest intersection with $`g\{1,\ldots,\lfloor LN\rfloor\}`$ has size $`o_L(N)`$. There is a sublist $`U`$ satisfying

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
  \quad\text{for each fixed }L. \tag{A}
```

The deleted list $`D=V\setminus U`$ has $`M_D(D)=o(1)`$, even with assignment made only inside $`D`$. Indeed Section 2 of the scale theorem bounds the length **per distinct center** in each deleted family by the largest possible length there. That proof applies with the family alone. Summing these bounds also works for their union. Thus $`U`$ still almost covers, and its total retained mass is at least $`3/2-o(1)`$. We use (6)–(11) of that theorem for this sublist.

We state the probabilistic input in the form we will need. Write

```math
\widehat{\mathbb Z}=\prod_p\mathbb Z_p,\qquad
\mathbb A_f=\bigcup_{d\ge1}d^{-1}\widehat{\mathbb Z}
```

for the profinite integers and finite adeles, with Haar measure $`da`$ normalized by $`|\widehat{\mathbb Z}|=1`$. Residues of $`a`$ modulo $`e\widehat{\mathbb Z}`$ in $`d^{-1}\widehat{\mathbb Z}`$ correspond to $`d\cdot a\bmod de`$ in ordinary integer notation. Multiplication by a positive rational $`q`$ on the finite adeles scales measure by $`1/q`$.

A cluster process $`X`$ consists of points $`(s,C)`$ with distinct times in $`\mathbb R`$. A mark $`C`$ is a nonempty locally finite multiset of roots $`(x,a)\in(0,\infty)\times\mathbb A_f`$. Its raw process $`Y`$ records each $`(s,x,a)`$ separately. Let $`\theta_h`$ subtract $`h`$ from times, and let $`D_q`$ multiply time and all finite coordinates by $`q`$, leaving $`x`$ fixed. Write $`\mathcal I`$ for the real-translation invariant sigma field.

**Theorem 2 ([cluster theorem](clusters.md)).** Suppose the law of $`X`$ is invariant under all these maps for real $`h`$ and rational $`q>0`$. Assume

* the intensity of $`Y`$ is bounded by $`\mu_0=ds\,\sigma(dx)\,da`$ with $`\sigma`$ locally finite, and its ordered pair measure restricted to different times is bounded by $`\mu_0^{\otimes2}`$,
* the intensity of $`X`$ is $`\eta=ds\,\tau(dC)`$, and its ordered pair measure on different points is bounded by $`\eta^{\otimes2}`$.

There is a measurable set $`\mathcal N`$ of pairs (mark, strict past) with

```math
(\tau\otimes{\mathrm{Law}}(X^-))(\mathcal N)=0.
```

Here $`X^-`$ is the restriction to times below zero. Color a point $`(s,C)`$ singular if $`(C,(\theta_sX)^-)\in\mathcal N`$, and write $`S`$ for the singular points. Suppose

```math
B_R=\{(s,C):|s|\le R(C),\ R(C)>0\},\qquad \eta(B_R)\le2,
```

for a measurable nonnegative radius. If $`X(B_R)\ge1`$ almost surely on an event $`E\in\mathcal I`$ with probability at least $`b>0`$, then

```math
\mathbb E[S(B_R)\mid E]\ge 1+c_0(b),\qquad
\mathbb E[X(B_R)\mid E]=\eta(B_R) \tag{B}
```

with $`c_0(b)>0`$ independent of the model. In fact the other color is conditionally Poisson given $`\mathcal I`$, and conditioning additionally on all points of that color does not change the conditional intensity of $`S`$.

The uniformity in (B) matters. It permits a single positive gain for all limiting distributions of speed ratios. The proof below constructs the requisite process, including the bound for pairs of **clusters**.

## 3. A limit with all the simultaneous returns

Let $`B=B_N\ge1`$ be a sequence of scales. Work first with $`U`$ from (A). Pass to a subsequence with

```math
\frac1N\sum_{v\in U}\delta_{v/B}\ \longrightarrow\ \xi
  \quad\text{on }[0,\infty].
```

We will choose the scales so that $`\xi`$ has no atoms at positive rational numbers. Put $`\sigma(dx)=x\,\xi(dx)`$ on $`0<x<\infty`$.

Take $`t`$ uniform in $`[0,1)`$ and $`\beta`$ independently Haar in $`\widehat{\mathbb Z}`$. Define the random measure of roots

```math
Y_N=\sum_{u\in\mathbb Q}\sum_{v\in U}
\delta_{(NB(t-u),\ v/B,\ v(\beta-u))}. \tag{C}
```

Group by equal times to get $`X_N`$. This is a countable family of clusters. Even though their times are dense, on any compact time interval only finitely many meet a compact root window.

The law is stationary and invariant under all positive rational dilations. Indeed $`[0,1)\times\widehat{\mathbb Z}`$ is a fundamental domain for the diagonal additive action of $`\mathbb Q`$ on $`\mathbb R\times\mathbb A_f`$. To reduce a point, subtract a rational to make the finite component integral (clear a common denominator and choose a residue modulo it), then adjust by an integer. The representative is unique. Simultaneous translation of $`t,\beta`$ by a rational reindexes $`u`$. Translation of just $`t`$, and multiplication of both coordinates by a positive rational, preserve normalized Haar measure on the quotient. In the latter case the two measure factors cancel. Formula (C) intertwines these operations with $`\theta_h,D_q`$, using the real translation $`-h/(NB)`$ for $`\theta_h`$.

### 3.1. Reading a finite window

Observe marks in $`J\times d^{-1}\widehat{\mathbb Z}`$, reading $`d\cdot a\bmod d^2`$ there, where $`a`$ denotes a finite coordinate. Write $`b\in\{0,\ldots,d-1\}`$ for the residue of $`\beta`$ modulo $`d`$. Subtract $`b`$ from both $`t`$ and $`\beta`$ and identify the real coordinate modulo $`d`$. We can do the reduction by a common multiple of $`d`$ so the finite component is still zero modulo $`d`$. The new real coordinate $`T`$ is uniform on $`[0,d)`$, and the resulting observation is precisely the experiment of Section 1 on $`U`$. In particular the intensity of $`Y_N`$ is

```math
ds\,\frac1N\sum_{v\in U}(v/B)\,\delta_{v/B}(dx)\,da.
```

For example each of the $`d^2`$ residues at speed $`v`$ gives $`v/(NBd)`$ centers on average per unit of time. Increasing $`d`$ by divisibility gives all compact open residue tests.

We need two sorts of counts on the same finite window. We can count individual roots with a specified speed and residue test, or count each time once if its observed cluster passes a specified test. In the latter case a cluster empty in the window is ignored. To count the second sort, assign the time to the least speed present in the window. Tests may use the entire observed mark, including multiplicities.

Write $`\theta=T/d`$. For label $`v`$ a candidate center in the $`\theta`$ coordinate has the form $`n/(d^2v)`$, with $`n`$ an integer, and the time coordinate is

```math
s=NBd\big(\theta-n/(d^2v)\big).
```

A second label $`w`$ in the speed window is present there exactly when $`v\mid wn`$, and its residue is then $`-wn/v\bmod d^2`$. Consequently the assignment and the entire finite test at this center are functions of

* $`v`$ and $`\gcd(n,v)`$,
* the residue of $`n`$ modulo $`p^{v_p(v)+v_p(d^2)}`$ for each prime $`p\mid d`$.

Indeed the first data determine presence. At a fixed prime of $`d`$, one divides out the power in $`v`$ and inverts its unit part to read the residue. This remains true with arbitrarily many simultaneous labels.

### 3.2. Pair estimates with cluster marks

For either sort of count, take a bounded time interval $`I`$ and an indicator test as above. Denote the expected count by $`m_N(I)`$, leaving the mark test implicit. Use a second interval $`I'`$ and test with mean $`m_N'(I')`$. The expected number of ordered pairs counted by these two tests **at different times** is

```math
m_N(I)m_N'(I')+o(1). \tag{D}
```

All tests use fixed compact speed windows and a fixed $`d`$. Several windows may be combined by enlarging $`J`$ and using a common multiple of the moduli.

Here are details of the arithmetic estimate. Apply (6) and its appendix in the [scale theorem](../scale-mass/) to speeds $`d^2v`$. Condition (A) is unchanged. Away from primes of $`d`$ the required data are gcd marks. At $`p\mid d`$, primes with large $`v_p(v)`$ do not require an estimate uniform in an unbounded congruence modulus. Fix $`k\ge1`$. Ignore centers for which $`v_p(v)\ge k`$ and $`p^k\mid n`$. At the others, if $`v_p(v)\ge k`$, presence requires $`v_p(w)\ge v_p(v)-v_p(n)`$, so reading $`-wn/v`$ at this prime takes at most $`k+v_p(d^2)`$ digits of $`n`$. If $`v_p(v)<k`$, the same precision suffices immediately. In both cases the available precision is capped at $`v_p(d^2v)`$. The ignored fraction is at most $`\sum_{p\mid d}p^{-k}`$ for uniform numerators. For pair counts, apply (6) with the indicator of this exceptional gcd condition on one side and no test on the other to bound the loss by $`O(\sum_{p\mid d}p^{-k})+o_k(1)`$. Let $`k\to\infty`$ last.

To see the normalization in (D), the test intervals in $`\theta`$ are translated copies of $`I/(NBd)`$ and $`I'/(NBd)`$. Their overlap kernel as a function of signed center displacement has support in a fixed multiple of $`1/(NBd)`$ about zero, sup norm and variation $`O(1/(NBd))`$, and integral $`|I||I'|/(NBd)^2`$. Since $`v/B,w/B`$ are bounded above and away from zero, each half of this kernel has the form allowed in (6), exchanging labels for negative displacements. For each speed pair the main term is the product of the two accepted numerator counts times the kernel integral. Summing gives (D), since the corresponding first moment uses $`|I|/(NBd)`$ per accepted numerator modulo $`d^2v`$. The excluded determinant zero is precisely equality of times on these bounded windows for large $`N`$, since the real period is $`NBd\to\infty`$.

### 3.3. Passing to a limit

On the locally compact second countable space $`\mathbb R\times(0,\infty)\times\mathbb A_f`$ take a subsequential limit $`Y`$ in distribution for the vague topology on locally finite counting measures. Tightness follows by bounding counts on a compact exhaustion with summable exceptional probabilities via the first moment. Indeed imposing such count bounds gives relative compactness by diagonal extraction. The limit is still a counting measure, allowing multiplicities. We use the usual weak compactness and representation theorems for probability measures on Polish spaces. Equivalently we may work on a coupling with almost sure vague convergence. The first moment of $`Y`$ is bounded by $`ds\,\sigma(dx)\,da`$ by truncation. All time translations and fixed rational dilations act continuously, so their law invariances pass to the limit.

Group roots of $`Y`$ by equal times to obtain $`X`$. For raw pairs at different times the upper bound in Theorem 2 follows from (D) by truncation on disjoint time intervals, then exhaustion of the off-diagonal. Interval endpoints and rational speed cuts carry no intensity, and finite residue classes are open and closed. To justify the claim for clusters, we detail why nearby but different times do not merge in this limit.

Fix a compact time interval and a compact root window as in Section 3.1. Cover the time interval by $`O(1/\delta)`$ intervals of length $`3\delta`$ so that any two times within $`\delta`$ occur together in one of them. Formula (D) applied to all raw roots in the window bounds the limsup of the probability of any such pair at **distinct** times by $`O(\delta)`$. In the coupling, roots on the compact window converge as finite multisets with multiplicity, because the limit gives its boundary no points. Thus the grouping into times also converges in probability. A group split between several approximating times would require a pair as above. Distinct limit times in this window have positive separation almost surely whenever there are at least two. The same reasoning applies jointly on any fixed finite family of windows.

Counts of clusters meeting a fixed compact window have uniformly bounded second moments, by (D) for assigned centers and the raw first-moment bound. In particular their means converge, including after any bounded test on binned marks. Applying (D) for two such cluster counts on disjoint time intervals and using truncation for the product gives the desired inequality

```math
\rho_{2,X}\le\eta^{\otimes2},\qquad \eta=\mathbb E X=ds\,\tau(dC). \tag{E}
```

Up to the common null event of a root on a positive rational speed cut, the finite binned tests generate the sigma field on the cluster marks by refining speed cuts and residue digits and increasing the windows. The inequality extends from rectangles to all measurable sets by additivity on the generating algebra and monotone limits on finite windows. Distinct clusters have distinct times by definition. This completes all moment assertions. Equality in (E) is not required.

The same convergence for finite binned observations, and convergence of expectations of bounded per-cluster scores on compact windows continuous almost surely under the grouped convergence, hold for the original list $`V`$. To check this, fix $`x\le L`$ in the speed window. Among deleted speeds $`v\le LB`$, the number of different ordinary centers modulo one is at most $`NLB\, M_D(D)/2`$, since the longest interval in $`D`$ there has length at least $`2/(NLB)`$. Allowing $`dvu\in\mathbb Z`$ multiplies the count per unit length by $`d`$, by taking preimages under multiplication by $`d`$. Thus on any fixed compact time interval the expected number of affected clusters is $`O_{d,L}(M_D(D))=o(1)`$, with the interval length understood in the constant. An observation changes with probability $`o(1)`$, and the expected contribution of the added times is $`o(1)`$. For the old times use uniform integrability of their number. No moment bound on the number of roots at a single time is used.

## 4. Why this process has to cover on an invariant event

Use $`U`$ and its retained centers, assigning within $`U`$. Take a weighted median speed with weights given by the total retained lengths. Thus the speeds strictly on either side have mass at most one, since the total is at most two. The median divided by $`N`$ tends to infinity, by the absence of a short progression with $`g=1`$ and the lower bound $`3/2-o(1)`$ for retained mass. Use the median as a provisional $`B_N`$ and pass to weak limits on $`[0,\infty]`$ for both the speed measure in Section 3 and the retained mass measure at $`v/B_N`$. Multiply $`B_N`$ by a single fixed constant in $`[1,2]`$ to ensure that neither limit has a positive rational atom, which excludes only countably many choices. The masses at zero and infinity are unchanged. Both are at most one for the retained measure. Denote the resulting limits by $`\xi,\zeta`$ respectively.

Along a further subsequence choose integers $`r_N\to\infty`$ sufficiently slowly. Divide the labels $`x=v/B_N`$ into

```math
x<r_N^{-2},\qquad r_N^{-1}\le x\le r_N,\qquad x>r_N^2,
```

called slow, middle and fast. Discard both intervening bands. By diagonal selection using the two weak limits we may and do arrange that the outer retained masses tend to $`\zeta(\{0\}),\zeta(\{\infty\})`$, and the middle mass to $`\zeta((0,\infty))`$. We have the same convergence for the speed measure. The discarded bands have $`o(1)`$ retained mass and $`o(N)`$ labels. This step keeps the assignment of centers in $`U`$ fixed.

Let $`F_N`$ be the times left uncovered by the retained slow intervals, and pass to a limit $`p`$ of their measures. From (11) of the scale theorem,

```math
p\ge\tfrac12-\log(3/2)>1/12.
```

The uncovered length after the slow and middle lists tends to zero. Indeed if a subsequential limit were $`p'>0`$, the fast list would need mass at least $`1+p'/2`$ by Theorem 3 there. Its limiting mass is at most one. The boundary condition for that application holds because there are at most $`2NB_N r_N`$ boundary points after the middle list and every fast interval has length at most $`2/(NB_N r_N^2)`$.

In (C) use these $`B_N`$. Along with $`Y_N`$ take a joint limit of the flag $`\mathbf1_{t\in F_N}`$, called $`L`$. Its probability of being one is $`p`$. The joint law is stationary with the flag fixed. A translation by a fixed $`h`$ in the process changes the original time by $`-h/(NB_N)`$, and the boundary of $`F_N`$ has at most $`2NB_N/r_N^2`$ points. The probability of changing the flag is $`o(1)`$. We require no dilation invariance of the flag.

For $`X`$ set

```math
R(C)=\sup\big(\{1/x:(x,a)\in C,\ a\in\widehat{\mathbb Z}\}\cup\{0\}\big).
```

Then $`\eta(B_R)\le 2`$ by the raw intensity upper bound, integrating $`2/x`$ against $`\sigma`$ on the positive finite speeds. In particular $`R`$ is finite almost everywhere. We claim $`X(B_R)\ge1`$ almost surely on $`L=1`$.

Indeed on $`t\in F_N`$ the middle list covers, outside an event of probability $`o(1)`$. Keep only its speeds with $`x\in[1/M,M]`$ for a fixed integer $`M>1`$. The limsup of the error from this truncation is bounded by twice

```math
\xi((0,\infty))-\xi([1/M,M]).
```

For these speeds any ordinary hit at $`t`$ is recorded by a root with $`a\in\widehat{\mathbb Z}`$ and $`|s|\le1/x`$. The test for at least one such root is a continuity event in the limit. Time boundaries depending on $`x`$ have zero intensity by the product upper bound. Pass to the limit and then send $`M\to\infty`$, proving the claim.

To work on the canonical space of $`X`$ alone, let $`E`$ be the event that $`(\theta_h X)(B_R)\ge1`$ for Lebesgue almost every $`h\in\mathbb R`$. This event is invariant, and the joint stationarity and Fubini's theorem give $`\Pr(E)\ge p`$. Stationarity again gives $`X(B_R)\ge1`$ almost surely on $`E`$. This last passage retains a stationary coverage event without imposing an additional symmetry on the slower speeds.

## 5. From a singular component to a finite rule

Take $`b=1/12`$, and write $`c=c_0(b)/4>0`$ from Theorem 2. A point at time $`s`$ is tested using its own mark and the strict past relative to $`s`$. Write $`W`$ for the sum of weights $`2R(C)`$ in $`0\le s<1`$, and $`W_S`$ for the same sum over singular points. Conditional on $`E`$, both processes are stationary. Integrating the interval fibers in (B) gives

```math
\mathbb E[W\mid E]\le2,\qquad
\mathbb E[W_S\mid E]\ge1+4c.
```

In the control the expected weight selected by $`\mathbf1_{\mathcal N}`$ is zero. Indeed sampling the history from an independent copy replaces the joint measure of the mark and the recentered past by $`\tau\otimes{\mathrm{Law}}(X^-)`$, which gives $`\mathcal N`$ measure zero.

Here are the approximation details, including the information available in Section 1.

1. Restrict the payoff to a finite speed interval $`[1/M,M]`$ by using the maximum there, with value zero if there is no eligible ordinary root. These weights increase to $`2R`$. Choose $`M`$ sufficiently large that the singular expected weight conditional on $`E`$ still exceeds $`1+3c`$. Any further enlargement works too.
2. Approximate $`\mathbf1_{\mathcal N}`$ by a Boolean function of finite mark and history data. Use the two finite measures on (mark, past) obtained by weighting by $`2R`$ the expected sum over points in $`0\le s<1`$, once with the actual recentered past and once with an independent past. Both measures have total mass at most two. The finite data generate the sigma field for these measures. For marks, take bounded speed windows increasing to $`(0,\infty)`$, refine rational speed cuts, increase $`d`$ by divisibility and let count caps increase. For histories do the same and use bounded rational time intervals below zero. Ignoring the common null event of a root on a positive rational speed cut, a smaller window projection deletes points with empty projected mark and counts the other projected marks, so all finitely many tests can be implemented at a single refinement with a sufficiently large cap. Approximation in the sum of the two measures therefore gives arbitrarily small absolute error in both weighted experiments.
3. The event $`E`$ can be approximated in probability by an event $`A`$ of finite history at zero. Indeed any invariant event is approximable by a finite bounded-window event, which may then be shifted entirely into the past without changing the approximation error. Since $`W`$ is integrable, $`\mathbb E[W\mathbf1_{A\triangle E}]`$ can also be made arbitrarily small. The history windows can be chosen a positive distance from zero.

Use one common refinement of the finite data including $`[1/M,M]`$, and evaluate the weight on its entire speed window $`J`$. The errors in Step 2 are still bounded by the same absolute errors since this weight is at most $`2R`$. We have $`\Pr(E)>1/12`$, so the approximations can be chosen with **strict** slack in all the claimed inequalities using $`c`$ and the given $`\epsilon`$.

These fixed finite tests pass to the finite systems. On each compact window, Section 3 gives convergence of the grouped observations. A test using a recentered history can have a time-boundary ambiguity only at a prescribed nonzero difference of two point times, a null event by (E). The same holds in the control by independence and stationarity. Speed cuts carry no intensity. The exact weights on the compact speed window are bounded and converge with the finite multisets. Uniform integrability of the counts for $`U`$, and the deletion estimate at the end of Section 3, give convergence of all the weighted expectations on $`V`$. The joint law for the two independent inputs is the product of their laws. Thus the finite experiment meets all inequalities for sufficiently large indices.

If the theorem were false for some $`\epsilon,H`$, take failures with $`K\to\infty`$. Failure of the first alternative gives precisely the short-progression exclusions used above. Every parameter of the resulting experiment except $`B_N`$ is fixed along the extracted subsequence, so it is allowed for all sufficiently large $`K`$, and $`B_N/N\to\infty`$. This contradicts failure of the second alternative and proves Theorem 1.

## 6. What remains

The finite test can detect structure involving several simultaneous labels, past points at nonintegral rational centers, and residues of numerators. It need not detect a single short additive relation. A further step toward Lonely Runner would explain which integer speed lists can produce this much predictable return weight when their short grids are sparse. We have no such classification.

Run `python3 -IB check.py` for [finite checks](check.py) of the arithmetic encoding, grouping and prime overlap identities. The proof is analytic and probabilistic. No numerical size for $`K`$ is asserted.
