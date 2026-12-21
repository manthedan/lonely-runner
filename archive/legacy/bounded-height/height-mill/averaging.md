# Both orientations of the upper row

[Main results and proof index](README.md)

Assume the [strip assertion (3)](README.md#3-limiting-inputs), now proved, and both separation bounds. We derive a contradiction. Write $`U=U_{210}`$ and $`\alpha=24/35`$. The letter $`D`$ in this section denotes the upper price as in [Below Two](../below-two/averaging.md), independent of the earlier column overlap.

## 1. Laws and widths

Take two copies $`T,S`$ of the random set of primes $`p\ge11`$ with independent inclusion probabilities $`1/p`$. They are the denominator and speed divisibility masks under their respective Haar laws. Write $`K_T`$ for the speed law conditioned on $`S\cap T=\varnothing`$. This event has positive probability for almost every $`T`$, by finiteness of $`\mathbb E\sum_{p\in T}1/p`$. Use the corresponding conditioned Haar digits throughout.

Use denominator labels in $`U`$ with mask $`T`$. At an ordinary gap of mean occupancy below one, the law $`K_T`$ is available. At upper gaps of mean occupancy below a level $`a`$ use also the [ordinary and tagged tilts at that level](../reflection/tail.md#1-prices-and-levels). These alter the speed law at one active $`p\notin T`$ by a mixture with the law conditioned on $`p`$ dividing the speed. For a tagged tilt the change is made only on speeds divisible by a designated earlier prime $`\ell\notin T`$, $`11\le\ell\le61`$. These laws are denoted by $`\eta`$. Their averages of functions of the speed mask are written $`K_\eta`$. The ordinary law will also be indexed by $`T`$.

With Lebesgue measure in real position set

```math
D_\eta=3\left(1-\int F\,d\eta\right)
  +3\int_{v>2,\ v\in U_6} F(v)\,d\eta(v),\qquad D=D_\varnothing
```

where the empty mask denotes the original speed law. Then $`D_\eta`$ is the $`\eta`$-average of one bounded function of $`S`$. We have $`0<D\le c`$. The upper bound follows from [the above-cap test](columns.md#1-speed-mass-on-primitive-labels) retaining the unspent upper $`U_6`$ mass as in [the published calculation](../below-two/averaging.md#2-the-endpoint-comes-from-above-two). For positivity, $`D=0`$ requires total mass one and no upper $`U_6`$ mass. The retained lists can then be adjusted to $`N-1`$ elements in the height at cost $`o(N)`$. By [the branching theorem, Theorem 2](../branching.md), on a further subsequence some fixed $`\xi>0`$ has all but $`o(N)`$ denominators in

```math
2<q/N<2+\xi,\qquad 1-\varphi(q)/q<\xi
```

present. Indeed the lists stay away from both templates and no higher multiple is possible. There are $`\gg_\xi N`$ such denominators in $`U_6`$ by excluding all primes to a fixed large cutoff and applying Markov to the remaining reciprocal prime divisor sum, as in [the end of the reflection argument](../reflection/README.md). This contradicts zero upper $`U_6`$ mass.

For each mask $`S`$ let $`b(S)`$ be the essential first gap below two among labels in $`U`$ with that mask, capped at $`D`$. Explicitly, take the essential infimum of depths $`s`$ in $`(0,D)`$ with conditional mean occupancy at $`2-s`$ below one. Use $`D`$ if no such set of positive measure exists. Thus $`F=1`$ to depth $`b(S)`$ in the class. Write $`f_T(d)`$ for mean occupancy in $`U`$ at $`2+d`$ conditional on mask $`T`$. All widths use these actual conditional means. All gap statements apply almost everywhere in depth and mask.

## 2. The lower inequality

For ordinary gaps below two at depth $`0<s<c`$ we have

```math
1.19s\ \ge\ D_T+\alpha K_T\min(s,b). \tag{1}
```

In fact, with a typical missing denominator label $`q`$ of size $`Q=2-s`$, use the [lower count](../reflection/rows.md#2-below-two) directly on the profile with all inactive coordinates fixed at the denominator and with speed law $`K_T`$. On $`0<h<Q/2`$ the ordinary positions are $`h,q-h`$. A vacancy is possible only for $`h\le c+s`$ since $`q+h`$ must be within height. In that range $`h<1/3`$, so the second row test forces $`2h,q-2h`$. At fixed labels the vacancy product $`(1-F(h))(1-F(q-h))`$ is thus at most the product of the two successor densities, by conditional independence within each pair. Doubling preserves measure onto its image in this law. Summing the ordinary pair costs at least $`Q/2`$ with no extra speed needed. The denominator is a unit through seven, so primitive rows here are exactly the conditional speed rows of $`K_T`$.

For $`1-s<h<Q/2`$ there is no incoming vacancy and the row is occupied. These ordinary positions cover $`(1-s,1)`$ once. Keep their full surplus, the unused even mass between $`Q`$ and two, the unused guaranteed $`U`$ mass there, and the unused upper $`U_6`$ mass. The even mass in $`(Q,2)`$ together with the mass on $`(1-s/2,1)`$ pays at least $`s/2`$ by the pure pair. This cancels the row length subtracted in retaining the surplus. We obtain

```math
1.5s\ge D_T+\alpha K_T\min(s,b)
  +3\int_{1-s<v<1-s/2} F(v)\,dK_T(v).
```

By the strip the last term is at least $`(\alpha/2)(1-.081)s>.31s`$. Here the conditional probability of $`\rho(v)<.90`$ on $`U`$ is below $`.081`$ by §4, and avoiding $`T`$ only decreases that probability. This proves (1).

## 3. The upper inequality

We prove for every permitted law $`\eta`$ at an upper gap of depth $`d`$,

```math
.856d\ \ge\ D_\eta+.27 K_\eta\min(d,b). \tag{2}
```

This also holds at $`d=c`$ for every law.

Use the published [upper fold](../application.md#3-summing-without-loss-at-the-fold) with the [measured tables](../reflection/tail.md#2-local-integer-tests) directly on all compact coordinates as in [the unrestricted argument](../below-two/averaging.md#2-the-endpoint-comes-from-above-two). Work in the ambient height $`7/3`$ with $`F`$ supported through $`2+c`$. For ordinary gaps one fixes a typical missing label $`q`$ in $`U`$ with mask $`T`$. For a tilt fix the inactive denominator coordinates on a typical slice with mean across the active units below the required level. Such slices have positive measure by the gap assumption. Use all active unit sums with denominator density below one on the slice. There are no restrictions on the dependence of $`F`$ on any prime.

Here are the precise properties used from the fold.

* For $`d<h<(2+d)/2`$ the cost is at least $`1-d/2`$ in total from the rows including the separate terminal charges. The upper $`U_6`$ mass and the low even mass on $`(0,d)`$ are unused. Work before adding any low even pairing in the cited calculation.
* At $`1<h<(2+d)/2`$ the terminal payment uses the density at $`u=q-2h`$ to pay for the terminal potential. That potential is also bounded above by the individual deficit at **either** ordinary position $`h,q-h`$. Indeed each potential is bounded by each input price at every threshold and tag mode. Averaging the threshold gives the individual deficit in its own speed law, at most one minus the ordinary density there. The basic untilted vacancy product obeys the same bound.
* At even $`j`$ in $`(d,2d)`$ the only possible predecessor would be $`j/2<d`$, outside the fold. Thus the amount still spare at this row is nonnegative and at least the sum of the two ordinary densities less one. Indeed the unused amount is the row mass less one plus its nonnegative potential. The densities here and in the terminal payment are separately averaged in their corresponding active speed laws with the correct tags.

The same statements hold for the actual active $`p`$-adic law. For clarity, in the cylinder transfer of the cited unrestricted argument also approximate the set of available active unit sums when that set is partial. Approximate each set by the union of residue cylinders where its relative density exceeds $`3/4`$. In a proposed violation at a common finite level, lift the two input residues independently. Their sum, each input and the offending output are individually uniform on the required cylinders. The four tests, for the available sum, the two holes and the forbidden child entry, have failure probabilities strictly below $`1/4`$ each. A simultaneous lift would contradict the measured avoidance relation. Use the same argument with the complement of the occupied terminal set for the terminal ceiling. The complement of the available set stays below the strict table threshold at sufficiently fine levels, since the approximations converge in measure. The averaged potentials are continuous in the ordinary and flag masses as in the cited proof. Tags and inactive coordinates are kept exact. Inactive laws under doubling and reflection have the required marginals because the speed restrictions there are precisely unit conditions at the primes dividing the denominator.

For odd $`0<u<d`$ choose the unique integer $`k\ge1`$ with $`j=2^k u`$ in $`(d,2d)`$, ignoring endpoints. In the inactive coordinates set

* $`z_i`$ equal to the density at $`2^iu`$ for $`0\le i\le k`$, averaged at the active prime if present, with the appropriate speed law.
* $`G`$ equal to the indicator that the odd member of $`(q-u)/2,(q+u)/2`$ belongs to $`U`$ and has $`\rho\ge.90`$, averaged at the active prime in that member's own speed law. Both real sizes are in $`(1,1+c)`$.
* $`Y`$ equal to the active average of the indicator that $`q-j`$ belongs to $`U`$ with $`j-d<b(S(q-j))`$. With no active prime use the indicator itself.

Here the deliberately separate active averages refer to speed positions. For example $`q-j`$ denotes a reflected speed with the specified inactive coordinates and its own active speed coordinate. No joint choice of active values is needed. Without an active prime the two averages $`G,Y`$ are the indicators themselves. By the strip, the ordinary density at the specified member in $`G`$ is at least $`G`$. Hence the terminal potential is at most $`1-G`$, and at least $`(z_0+G-1)_+`$ of the corresponding low odd density is unused. The guarantee defining $`Y`$ gives a lower bound for the ordinary reflected density at $`j`$. Under doubling the active law at $`u`$ does not change because tags and divisibility are preserved. Hence $`z_i+z_{i+1}\ge1`$ by the pure test.

The three kinds of unused mass are disjoint. Integrating over odd $`u`$ counts each even position below $`d`$ exactly once via the intermediate $`2^i u`$, $`1\le i<k`$. It also counts the unreserved even rows in $`(d,2d)`$ exactly once. The integral of $`\lfloor(k-1)/2\rfloor`$ over the odd $`u`$ is $`d/6`$ by the geometric series. After deducting this amount, the chain contributes at least

```math
\begin{aligned}
  &(z_0+G-1)_++\sum_{i=1}^{k-1}z_i+(z_k+Y-1)_+
    -\lfloor(k-1)/2\rfloor\\
  &\hspace{30mm}\ge
  \begin{cases}
    (G+Y-1)_+ & k\text{ odd},\\
    \max(G,Y) & k\text{ even}.
  \end{cases}
\end{aligned} \tag{3}
```

For odd $`k`$ pair the intermediate positions to get zero. Alternatively lower bound both positive parts by their arguments and pair starting at zero, giving $`G+Y-1`$. For even $`k`$ drop the final positive part and pair from zero to get $`G`$, or drop the initial one and pair from one to get $`Y`$.

Put $`L=K_\eta\min(d,b)/d`$. For fixed $`k`$ the real variable $`j-d`$ is uniform in $`(0,d)`$ and the inactive compact $`u`$ is uniform on the odds subject to avoiding $`T`$. Condition on the digits at $`2,3,5,7`$, called the early primes here. For the tail of $`Y`$, the inactive reflected speed has the same mask law as an ordinary speed avoiding $`T`$. The remaining active coordinate uses its own tilt, including a tag determined by the inactive reflected speed. Thus the tail part of $`Y`$ has mean $`L`$, regardless of the early digits. For the tail of $`G`$, either sign gives the same ordinary inactive mask law, again avoiding $`T`$. The active law uses exactly the weight at that sign, according to its own tag. Thus the mean of the tail part of $`G`$ is at least $`1-.19`$ by §4. The two tail quantities may depend on each other. On the intersection of the early tests their joint lower bound for the odd line of (3) is $`L-.19`$ by subtraction.

The early probabilities are as follows for every inactive denominator label.

1. The early test for $`G`$ alone succeeds with probability $`(2/3)\alpha`$. The sign giving the odd half is uniform since $`u`$ is odd and otherwise Haar at two.
2. For odd $`k`$ the early tests for both $`G,Y`$ have probability at least

```math
\tfrac12(1/3+2/3)(3/5)(5/7)=3/14.
```

At three the residue $`q-2^ku`$ agrees with $`q+u`$ and conflicts with the other sign, giving $`2/3`$ or $`1/3`$ respectively. At five and seven at most two residues are excluded. When $`L<.19`$ one may simply use zero.
3. For even $`k`$ the early test for $`Y`$ succeeds while that for $`G`$ fails with probability at least $`\alpha/6=4/35`$. Use the plus sign for the odd half and $`u\equiv-q\bmod3`$. The reflected speed is a unit at three and needs just the tests at five and seven.

After multiplying by three, the measures of the $`k`$ ranges divided by $`d`$ are $`3\cdot2^{-k-1}`$, summing to one on odd $`k`$ and $`1/2`$ on even $`k`$. Thus (3) supplies, in these units, at least

```math
\frac3{14}(L-.19)
  +\frac12\left(\frac{2\alpha}3(1-.19)+\frac4{35}L\right)
  \ge .144+.27 L.
```

The base cost $`1-d/2`$ plus the subtracted $`d/6`$ is $`1-d/3`$. Keeping also the upper $`U_6`$ mass and rearranging proves (2). At $`d=c`$ approach from above, still below the ambient $`1/3`$. All unit sums are available. A real length $`O(d-c)`$ of the terminal low labels may fail the strip size requirement and can simply be assigned $`G=0`$ at a cost tending to zero. All remaining bounds pass by continuity.

## 4. The tail probabilities for the strip

At primes from eleven up take independent divisibility probabilities $`1/p`$. The probability of $`\rho<.90`$ on these primes is below $`.081`$ in the ordinary law. It is below $`.561`$ if eleven is forced to divide, and below $`.37`$ if a different prime is forced. For the latter check thirteen separately, then bound all larger ones by multiplying the original random product by $`16/17`$ while retaining all original factors.

Here is the rational computation in [check_mill.py](check_mill.py). Treat primes through 61 by enumeration. For larger primes let $`Z`$ be the sum of reciprocal prime divisors. Upper bounds $`B_k`$ on $`\mathbb E Z^k`$ through $`k=10`$ are given recursively by

```math
B_0=1,\qquad B_k=\sum_{i=1}^k {k-1\choose i-1}B_{k-i}
  \left(\sum_{61<p\le10000}p^{-i-1}
  +\frac{1}{i\,10000^i}\right).
```

Group a moment expansion by the number $`i`$ of occurrences of its first index and drop the distinctness condition between that index and the remaining ones. All terms are nonnegative. For partial product $`a_0>.90`$ including any forced factor, bound the risk by the minimum of one and $`B_k/(1-.90/a_0)^k`$ over the ten powers. For smaller partial product or equality use one. The program rounds upward when using integer fixed precision.

Avoiding the primes of $`T`$ only decreases each failure probability. The [ordinary rates](../reflection/ordinary.txt) give mixture parameters at most $`.213`$ at eleven and $`.30`$ elsewhere. Thus the failure probability under an ordinary tilt is at most

```math
\max\{.787(.081)+.213(.561),\ .70(.081)+.30(.37)\}<.19.
```

For a tagged tilt it is at most $`.081+1/11<.19`$ since the designated tag can occur with probability at most $`1/11`$ in the law avoiding $`T`$. This proves the bound uniformly in the labels fixed on the denominator slice and in the early coordinates.

## 5. Averaging over the masks

Normalize all widths and prices by $`D`$, so $`D=1`$ and the normalized cap $`c_0=c/D\ge1`$ uses the original $`D`$. Still write $`d,s`$ for the normalized depths and $`f_T(d)`$ for the corresponding mean. We have $`0\le b\le1`$. Write

```math
\begin{aligned}
  A_T&=\int_0^{c_0} f_T(d)\,dd,\qquad A=\mathbb E A_T\le1/\alpha,\\
  t&=1-b,\qquad w=\mathbb E t,\qquad z_T=K_Tt.
\end{aligned}
```

The bound on $`A`$ follows from $`D\ge3\int_{v>2,\ v\in U}F(v)\,dv`$ in the original units. Let $`l_T`$ be one minus the first essential upper gap depth in this class, clipping the depth at one. Thus $`\int_0^1 f_T\ge1-l_T`$.

We use [the published mask allocation](../below-two/averaging.md#3-a-family-of-shifts) with two increasing functions $`\phi`$. Recall the input and conclusion. Let $`P_\eta`$ be the average of one bounded function of the speed mask in each law. Suppose

```math
\phi(d)\ge P_\eta
```

at the permitted upper gaps and at $`c_0`$. Write $`P=P_\varnothing`$ for its Haar price. Then

```math
\mathbb E\left[\phi(0)+\int_0^{c_0}\phi'(d) f_T(d)\,dd\right]
  \ge P+\gamma\mathbb E(P-P_T)_+,
  \qquad\gamma=7/13. \tag{4}
```

Indeed transform $`y=\phi(d)`$ and extend the occupancy by one below $`\phi(0)`$ and zero above $`\phi(c_0)`$. The ordinary test gives full occupancy below $`P_T`$. The two tilted prices give exactly the level inequalities of [Reflection §1](../reflection/tail.md#1-prices-and-levels) by conditioning on the active prime and any tag. Thus the allocated excess above $`P_T`$ is at least $`(20/13)\mathbb E(P-P_T)_+`$ by [the tail argument](../below-two/averaging.md#3-a-family-of-shifts), including for infinite masks. This proves (4) since $`\mathbb E P_T\ge P-\mathbb E(P-P_T)_+`$. In this use $`P_\eta`$ is a price on all speed masks, including masks for which $`b`$ was defined from a conditional $`U`$ profile. The speed law on the early primes stays uniform.

First use $`\phi(d)=.856d`$ and $`P_\eta=D_\eta`$. By (2) and (4),

```math
1+\gamma J_D\le.856A,\qquad J_D=\mathbb E(1-D_T)_+<.462.
```

For $`b(T)<1`$, taking a limit in (1) gives $`1.19 b(T)\ge D_T`$. Hence

```math
w\le1-(1-J_D)/1.19<.55. \tag{5}
```

Now put

```math
\phi(d)=.856d+.27(1-d)_+,\qquad
P_\eta=D_\eta+.27K_\eta b,\qquad P=1+.27(1-w).
```

The input follows from (2) since $`\min(d,b)\ge b-(1-d)_+`$. Put $`\Delta_T=(P-P_T)_+`$ and $`J'=\mathbb E\min(\Delta_T,1)`$. By (4),

```math
.856A+.27\mathbb E l_T\ge
  1+.27(1-w)+\gamma J'. \tag{6}
```

Indeed the left side of (4) is at most the left side above.

Suppress the subscript $`T`$ on $`l,z,\Delta`$. The definition gives $`D_T\ge1-\Delta+.27(z-w)`$. For $`l>0`$ and $`t(T)>0`$ respectively, (2) and (1) at first gaps give

```math
\begin{aligned}
  (.586+.27 z)(1-l)&\ge D_T,\\
  (k+\alpha z)(1-t(T))&\ge D_T,\qquad k=1.19-\alpha.
\end{aligned}
```

Here $`\min(s,b)\ge sb`$ for $`s\in[0,1]`$. The conclusions, also valid when the left deficit is zero, are

```math
\begin{aligned}
  l &\le \min(1,\Delta)+.27(w-z)_+/.586,\\
  t(T)&\le \min(1,\Delta)
    +\big((\alpha-.27)(z-w)_++ .27(w-z)_+\big)/k.
\end{aligned} \tag{7}
```

If $`\Delta\ge1`$ these are immediate. Otherwise subtract $`\Delta`$ from each upper bound obtained by solving the preceding inequalities. The numerators of the remainders are

```math
(-.414+.27w)(1-\Delta)-.27\Delta(z-w),\qquad
(k-1+\alpha w)(1-\Delta)
  +(\alpha(1-\Delta)-.27)(z-w).
```

Both coefficients of $`1-\Delta`$ in the first terms are negative by (5), giving (7).

Since $`0\le t\le1`$, the difference $`|z-w|`$ is at most the total variation distance from Haar under avoidance of $`T`$. Its mean is bounded by $`\sum_{p\ge11}p^{-2}<.033`$. Consequently

```math
w+\mathbb E l_T
  \le 2J'+.033\left(\frac{.27}{.586}+
  \frac{\alpha-.27}k\right)
  <2J'+.044.
```

Finally (6) with $`J'\le1`$ yields

```math
1.249>.856/\alpha\ge.856A>
  1+.27-.27(.044)-(.54-\gamma)>1.256.
```

This is impossible and proves the theorem.
