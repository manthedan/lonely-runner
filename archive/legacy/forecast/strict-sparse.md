# Forecasts from a sparse sublist in the strict past

[Main results and proof index](README.md)

This uses [Mixed compensation](mixed.md) and [Certain hits](forced.md). Observation runs in real time. The part on recovering a compensator works without the disclosure-order argument.

## 1. Statement for processes

Let $`X`$ satisfy [Predictable](predictable.md) §1. Write $`Y`$ for its raw root measure and $`A_X`$ for the predictable compensator of the cluster process $`X`$ in its own real-time filtration. Given $`X`$, keep each root occurrence independently with probability $`u`$, where $`0<u<1`$. At each time group the kept roots as one mark and omit empty marks. Denote this cluster process by $`W`$, its raw process by $`W^r`$, and its predictable compensator in its own real-time filtration by $`A_W`$. Let $`R=Y-W^r`$ be the hidden roots. Repeated roots are sampled independently. All the filtrations below have the usual augmentation unless specified as raw.

For a mark $`C`$, let $`K_u(C,dD)`$ be the subprobability kernel giving the law of its sampled mark on the event that it is nonempty. We claim that

```math
A_W(ds,dD)=\int A_X(ds,dC)K_u(C,dD) \quad\text{almost surely}. \tag{1}
```

In particular $`A_X`$ itself is predictable in the filtration of $`W`$, as we show by inversion in §5.

The intensity $`\eta_W`$ is $`\eta_XK_u`$. The shifts and dilations preserve the joint law, and the mixed second moment off equal times is $`\eta_X\otimes\eta_W`$, since sampling is independent given $`X`$. Likewise $`W`$ has the exact factorial pair measure. In particular [Mixed compensation](mixed.md) applies, with $`X`$ as candidate and $`W`$ as the process supplying the compensated counts.

## 2. Deleting one observed root

Fix a bounded interval $`I=(a,b]`$ and a mark window $`U`$ of the form used in [Splitting](splitting.md) §1. Let $`D`$ be a bounded raw root window at times at most $`a`$. Write $`W_s^-`$ for the raw observed history strictly before $`s`$ in absolute coordinates. It determines the history of observed clusters, and conversely.

For all nonnegative measurable $`H(s,C,W_s^-,y)`$ with $`s\in I`$, $`C\in U`$, $`y`$ a raw root with its time in the earlier window $`D`$, we have

```math
\mathbb E\int_{I\times U} W(ds,dC)\int_D H(s,C,W_s^-,y)R(dy)
  =
  \mathbb E\int_{I\times U} A_W(ds,dC)\int_D H(s,C,W_s^-,y)R(dy).
\tag{2}
```

First take bounded tests. With $`Y`$ in place of $`R`$ this follows from (1) of [Mixed compensation](mixed.md) by summing over the roots of the earlier candidate. The sums are integrable by the mixed pair identity off equal times and monotone convergence. With $`W^r`$ in place of $`R`$ the identity holds by predictability of the inner integral. Subtract and then use monotone convergence.

We use the exchange formula

```math
\mathbb E\sum_{y\in W^r|_D} F(W-y,X,y)
  =\frac{u}{1-u}\,\mathbb E\int_D F(W,X,y)R(dy), \tag{3}
```

where $`W-y`$ denotes deletion of that one observed root and regrouping. Indeed, given $`X`$, change only the coin of the designated occurrence. This works for every nonnegative measurable $`F`$. With ordered tuples of $`m`$ distinct occurrences on both sides, the factor becomes $`(u/(1-u))^m`$.

Take a version of $`A_W`$ as a measurable map of the whole observed path, denoting its evaluation on a modified path by $`A_{W-y}`$. Such a version exists by the standard Borel measure spaces and completion, using restrictions to a countable exhaustion. Outside one null set the compensator can be evaluated on every path obtained by any finite number of root deletions, with the same almost sure identities as on the original path. More precisely, for any specified conull set apply (3) and its tuple versions to its complement, then take a countable exhaustion of the possible root windows.

Apply (3) to each side of (2). On the left the outer $`W`$ is unchanged by deletion at a strictly earlier time. The resulting test summed over earlier observed roots is predictable, so we can replace the outer $`W`$ by $`A_W`$. Thus, for bounded nonnegative tests,

```math
\mathbb E\sum_{y\in W^r|_D}\int_{I\times U}
H(s,C,W_s^--\delta_y,y)(A_W-A_{W-y})(ds,dC)=0. \tag{4}
```

The arguments of $`H`$ recover $`W_s^-`$ by adding back $`y`$. In particular the tests can use the full observed strict past.

We detail why (4) yields a pathwise identity. Enumerate the observed occurrences in $`D`$ by a measurable ordering at time $`a`$, counting multiplicities. For the $`i`$-th such occurrence $`y_i`$, on the event it exists, both

```math
A_W((a,s]\times U'),\qquad A_{W-y_i}((a,s]\times U')\qquad(a<s\le b)
```

are predictable in the filtration of $`W`$, for any fixed Borel $`U'\subset U`$. Indeed the first has a representation as a measurable function of $`(s,W_s^-)`$ outside an evanescent set, as in [Predictable](predictable.md) §6. The same function with $`\delta_{y_i}`$ removed from the history represents the second, by (3). Such evaluations are predictable since the time and strict raw history are predictable and $`y_i`$ is already known at $`a`$. Extend both by zero if $`y_i`$ is absent. These increasing processes have integrable terminal values by (2)–(4), using the constant test there. Equation (4) allows selecting this $`i`$ by the history and $`y`$, dividing the selector by the multiplicity of that same $`y`$ in $`D`$ when necessary.

Their difference integrates to zero in expectation against every bounded predictable test, so it is identically zero. For instance it is a predictable finite variation martingale starting at zero, and testing with the sign of its jump process gives zero expected sum of absolute jumps. The continuous finite variation martingale left over is constant, as follows also by stopping at bounded variation and using the square identity. Exhausting by rational intervals, a countable generating ring of $`U'`$ and the earlier windows proves that almost surely

```math
A_W=A_{W-y}\quad\text{at all times strictly later than the time of }y,
  \qquad y\in W^r. \tag{5}
```

By (3) this holds simultaneously after any finite number of deletions. Thus all finite sets of earlier observed occurrences can be removed without altering the later compensator.

## 3. Enlarging the past

Let $`R^{[m]}`$ be the measure of ordered tuples of $`m`$ distinct root occurrences, still allowing coincident coordinates. For $`I,U,D`$ as before, the identity

```math
\begin{aligned}
  &\mathbb E\int_{I\times U} W(ds,dC)\int_{D^m}
    H(s,C,W_s^-,\mathbf y)R^{[m]}(d\mathbf y)\\
  &\qquad=\mathbb E\int_{I\times U} A_W(ds,dC)\int_{D^m}
    H(s,C,W_s^-,\mathbf y)R^{[m]}(d\mathbf y)
\end{aligned} \tag{6}
```

holds for every nonnegative test. Exchange the hidden tuple to an observed tuple by (3). The later $`W`$ is unchanged, and the compensator on the path with the tuple deleted is $`A_W`$ by (5). The remaining tests, summed over earlier observed tuples, are predictable. Apply compensation and undo the exchange. This proves (6), including infinite nonnegative integrals.

To pass from factorial moments to arbitrary tests, multiply by a bounded nonnegative weight measurable in the raw observed history through $`a`$ and restrict to $`W^r(D)\le L`$ for a fixed integer $`L`$. For any finite partition of $`D`$ take the two measures on hidden count vectors weighted respectively by $`W(I\times U')`$ and $`A_W(I\times U')`$ with that multiplier and restriction. They have equal factorial moments by (6). The first has a finite exponential moment of the total count at any $`c>0`$ with $`(1-u)e^c<1`$. Indeed $`W(I\times U')\le X(I\times U)`$ because $`U`$ is a mark window defined by the presence of a root in a specified set. Given $`X`$, for $`n=Y(D)`$ the binomial probability of seeing at most $`L`$ roots in $`D`$ is at most

```math
C_{u,L}(1+n)^L(1-u)^n.
```

This bound times $`e^{cn}`$ is bounded, and the dominating $`X`$ count has finite expectation. The second measure has the same exponential moment by expanding $`e^{cR(D)}`$ in nonnegative falling factorials. Analytic uniqueness of the probability generating functions now gives equal measures. In detail their Taylor series coincide near the vector of ones and their domains include the polydisc of radii $`e^c`$, so their coefficients at zero coincide as well.

Let $`L\to\infty`$ and exhaust the earlier raw windows. A monotone class argument on the joint earlier observations gives

```math
\mathbb E[\mathbf1_F W((a,b]\times U')]
  =\mathbb E[\mathbf1_F A_W((a,b]\times U')]
```

for every event $`F`$ in the joint raw history of $`X,W`$ through $`a`$, since $`W^r`$ and $`R`$ together determine $`X`$. The same identity for the augmented history follows by using versions through $`a+1/n`$ on the intervals $`(a+1/n,b]`$ and passing to the limit. Thus $`A_W`$ is the compensator of $`W`$ also in the joint filtration of $`X,W`$.

## 4. Compensating after independent sampling

In that joint filtration $`A_X K_u`$ is predictable and also compensates $`W`$. Indeed for a joint raw event $`F`$ through $`a`$, its conditional probability given $`X`$ uses only $`X`$ through $`a`$. The later sampling coins are independent of this event given $`X`$. Thus

```math
\mathbb E[\mathbf1_F W((a,b]\times U')]
  =\mathbb E[\Pr(F\mid X)(XK_u)((a,b]\times U')]
  =\mathbb E[\mathbf1_F(A_XK_u)((a,b]\times U')],
```

where the last equality is compensation for $`X`$ followed by conditioning. Again one may augment the filtration. Uniqueness of predictable compensators gives (1).

## 5. Predictable inversion

Fix disjoint measurable root cells $`V_1,\ldots,V_l`$ inside a finite root window $`V`$ of [Splitting](splitting.md) §1. Let $`n_i=C(V_i)`$ for full marks and $`k_i=D(V_i)`$ for sampled marks. Consider the cumulative measure $`\nu(dC)=A_X((a,s],dC)`$ on a bounded time interval, restricted when needed to marks with vector $`n\ne0`$, which have finite total mass there almost surely.

For $`1-u<z_i<1`$ put $`w_i=(z_i-1+u)/u`$. Then (1) gives

```math
\int \left(\prod_i z_i^{n_i}-(1-u)^{\sum_i n_i}\right)\nu(dC)
  =
  \int \left(\prod_i w_i^{k_i}-\mathbf1_{\{k=0\}}\right)A_W((a,s],dD).
\tag{7}
```

Both tests vanish on the respective zero vectors. The formula is the binomial generating function conditional on the full mark, also valid when there are other roots outside the cells.

The span of the tests on the left is dense in $`c_0(\mathbb N_0^l\setminus\{0\})`$ with the uniform norm. Otherwise a nonzero summable signed measure would annihilate all these tests by Hahn–Banach. Its generating function would be constant on the open real box of $`z`$ in (7), hence constant throughout the open unit polydisc. Its constant coefficient is zero, which rules this out.

The right-hand processes in (7) are predictable in the $`W`$ filtration. A fixed sequence of uniform approximations to each indicator $`\mathbf1_{\{n=m\}}`$ for $`m\ne0`$ therefore proves predictability of the left-hand cumulative counts for those vectors. The convergence holds simultaneously in $`s`$ on each bounded interval by finiteness of the restricted mass. Apply a monotone class argument on count vectors in a countable generating family of cells, including the exhausting root windows, to conclude that $`A_X`$ is a predictable random measure in the $`W`$ filtration. In particular for any deterministic hit set $`B`$ with finite intensity,

```math
a_s(B)=A_X(\{s\}\times B_s)
```

is predictable there, being a jump of the cumulative restriction to $`B`$.

## 6. A finite forecast using only a sparse sublist

Use the experiment of [Finite forecasts](forecast.md) §1 and its bound on complexity. Change the observation list to a sublist $`U_0\subset V`$ throughout every history and score the forecast only on $`V\setminus U_0`$. All centers, bins and offsets use the same $`B,d,J`$. Histories are strictly before the decision offset.

**Theorem.** Given $`0<t\le1`$, $`0<\epsilon<1`$, $`\delta>0`$ and $`H_0>0`$, there exists $`K\ge2`$ such that if $`N\ge K`$, $`|V|\le N`$ and $`p_N(V)<1/K`$, then at least one of the following holds.

* Some $`g\{1,\ldots,KN\}`$, $`g`$ a positive integer, contains at least $`N/K`$ members of $`V`$.
* There is a deterministic sublist $`U_0\subset V`$ of size at most $`tN`$ and a forecast experiment of complexity at most $`K`$ with $`B\ge H_0N`$. Its probability of issue is greater than $`1/2000`$ and its conditional success probability given issue is greater than $`1-\epsilon`$.

The conditional success probability using an independent copy of the scoring list is at most $`\delta`$ as in [Finite forecasts](forecast.md) §1.

Suppose the theorem fails along a sequence with $`K\to\infty`$ and form the limiting process of [Finite forecasts](forecast.md) §3 on the indicated retained sublists. The ordinary hit set $`B_*`$ there has intensity at most two. By [Certain hits](forced.md) §3, with probability greater than $`1/600`$ there is a time $`s`$ with $`a_s(B_*)=1`$. Choose an integer $`D`$ so that such a time in $`[-D,D]`$ still occurs with probability greater than $`1/1000`$. Let $`S`$ be the first such time there, with fallback $`D+1`$. It is predictable in the $`W`$ filtration by §5 and the counting argument of [Finite forecasts](forecast.md) §3. On $`\{S\le D\}`$ there is almost surely an actual ordinary hit at $`S`$, by compensation in the original $`X`$ filtration.

Choose $`u<t/2`$ so small that $`2u<\epsilon/20000`$. The probability of any sampled ordinary root giving a hit is at most $`2u`$ by the raw intensity bound. Thus with loss at most $`2u`$ the witnessing root at $`S`$ is hidden. As in [Finite forecasts](forecast.md) §4, restrict the witnessing speed to a sufficiently large rational compact interval $`J_0`$, announce $`S`$ in the $`W`$ filtration and round strictly upward to a sufficiently fine rational mesh. Approximate the resulting finitely many decisions by finite histories of $`W`$, still strictly before their offsets. The total additional error, both in issuing on $`\{S\le D\}`$ and in scoring the indicated hidden witness by (1) of [Finite forecasts](forecast.md), can be made less than $`\epsilon/20000`$. In particular if $`p`$ is the issue probability and $`e`$ is the probability of issue and failure, then

```math
p-e/\epsilon>1/1500. \tag{8}
```

Transfer this fixed experiment with independent sampling to the original lists as follows. Use one coin per speed, independently with the same probability $`u`$. On the bounded interval containing all observed and scored times, for all sufficiently large $`N`$ a given speed with $`x=v/B_N\in J`$ can contribute at most one entry. Its successive eligible centers have spacing $`N/(dx)`$ in the $`s`$ coordinate. Thus given the uncolored configuration, the entries on the whole experiment receive independent Bernoulli colors, including entries in a common cluster. This is exactly the sampling law of the limit on this window. The convergence of the grouped configurations and the continuity sets in [Finite forecasts](forecast.md) §4 apply also with these colors. For example, first restrict the total number of entries to a fixed large bound using their bounded expectations, then use the finite independent coloring probabilities for each configuration. The deletion estimate for the retained sublists is unchanged. Consequently (8) holds for large $`N`$ with $`p,e`$ averaged over the choice of sampled sublist.

For deterministic choices $`U_0`$ write these probabilities as $`p(U_0),e(U_0)`$. The probability that $`|U_0|>tN`$ tends to zero by the binomial variance bound. The score $`p(U_0)-e(U_0)/\epsilon`$ is bounded above by one. Hence some $`U_0`$ of size at most $`tN`$ has score greater than $`1/2000`$. It satisfies both required bounds, contradicting the choice of sequence.
