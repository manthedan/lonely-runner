# Exact supply under a complementary mass bound

[Main results and proof index](README.md)

Here the radius and the finite multiplier list are fixed and the number of failures is $`o(N)`$. We obtain this conclusion for each class separately whose complement has winning mass at most $`3/2+10^{-9}`$. We allow arbitrary shared centers. No hypothesis about the number of progression classes is needed.

## 1. Statement

Use the decomposition in [Integer multiples](../affine-rays/README.md#1-the-result), with the [four-omission threshold](../four-omissions/README.md#1-weighted-triples), or [the planar setup](planar.md#1-a-centered-class-in-the-plane). Thus $`V`$ is the minimized prefix with scale $`B`$, $`W`$ its sparse list and $`S_i`$ the successive classes of the positive-density structural parts after diagonal extraction. Within every class keep the integral base and common rational coordinates for later parts. Elect winners in $`W`$ and in each $`S_i`$ separately. Denote their limiting winning masses by $`m_0,t_i`$ respectively, where mass is the mean count at radius $`1/N`$ for uniform time. Set

```math
M=m_0+\sum_i t_i.
```

This sum converges since $`t_i\le2\lim |S_i|/N`$ and the omitted structural density tends to zero along finite prefixes. All conclusions use a common further subsequence.

**Theorem.** In each class $`i`$ such that

```math
M-t_i\le3/2+10^{-9}, \tag{1}
```

we have $`d_i\ge2`$ and there exist $`\alpha>0`$ and a fixed $`T\ge1`$ for which

```math
\#\{j\in\mathbb Z^{d_i}:\|P_i j\|<\alpha,\
a b_i j\notin S_i^0\text{ for all }1\le|a|\le T\}
  =o(N). \tag{2}
```

Here $`S_i^0`$ consists of the centered parts of $`S_i`$, $`P_i`$ is the horizontal basis of determinant $`1/N`$, and $`b_i j`$ is its central speed form. The class and its parameters are fixed independently of $`N`$.

For example, $`t_i\ge1/2-10^{-9}`$ suffices since $`M\le2`$. If there is only one represented class, (1) holds by $`m_0<13/9`$. Conversely if every class fails (2) then $`t_i<M-3/2-10^{-9}`$ for every $`i`$.

## 2. The marker

Fix $`i`$ and omit its subscript when there is no ambiguity. Test the count in (2) on every positive rational radius and every positive integer $`T`$, extracting limiting densities simultaneously for the countably many tests and classes. If (2) fails, this gives a positive limit for each of them. For $`d=1`$ use the same alternative, since no centered part then has positive density, and put the missing bit identically one. For $`d\ge2`$ let $`r_N(j)`$ be the actual failure indicator for the chosen bound $`T`$, depending only on the horizontal index. It has a limiting mark on each rational column by [the single-line law](../pair-incidence/README.md#3-an-arbitrary-joint-weight).

In the homogeneous lattice of this class take a primitive column with position $`(x,z)`$ and finite coordinates $`(u,l)`$, using $`z=N(bj\,t-l)`$ in original coordinates. Require

```math
\|x\|<\alpha,\qquad \delta/2<z<\delta,\qquad
l\text{ a unit at every prime }p\le P_0. \tag{3}
```

Here $`\alpha,\delta`$ are fixed small positive numbers and $`P_0`$ is a fixed finite cutoff. Give each such column weight $`r`$, the limiting failure bit on its line, and normalize by the expected sum of these weights. This defines a probability law with a distinguished column. Its underlying joint law records all the ordinary observations and line marks and all the required sparse tests in the limiting process. We denote expectation after weighting by $`\mathbb E_*`$.

The normalizer is positive and finite. For $`d\ge2`$, if $`f(x,u)`$ is the limiting horizontal density of the bit, the primitive incidence formula gives

```math
\frac{\delta}{2}\prod_{p\le P_0}(1-1/p)
\int_{\|x\|<\alpha,\ u\in\widehat{\mathbb Z}^d}
f(x,u)
\prod_{\substack{p>P_0\\u=0\bmod p}}(1-1/p)\,dx\,du. \tag{4}
```

Here $`du`$ is integral Haar probability. The product over $`u`$ stays positive almost everywhere even when the threshold is removed, by $`\sum_p p^{-d}<\infty`$. The integral thus has a fixed positive lower bound independent of $`P_0`$. In dimension one the unmarked primitive formula gives a positive normalizer directly, since the product for simultaneous divisibility of both coordinates converges. Every change of law is made after taking the original joint limit at fixed parameters. Null events in that law remain null after weighting.

## 3. Moments of the complement

For the complement keep separate elections in $`W`$ and each $`S_k`$ with $`k\ne i`$. With $`u_v=v/B`$, put

```math
\nu_N=\frac2N\sum_{v\notin S_i}\omega_v\delta_{u_v}
  \longrightarrow\nu,
```

where $`\omega_v`$ is the winning fraction in its own list. This measure has mass $`M-t_i`$ and $`\nu(\{0\})\le47/50`$ by [the scale choice](../central-layers/offsets.md#1-choosing-the-speed-scale). We claim that in the weighted law the point measure of winning hits

```math
(u_v,N(vt-l))
```

has intensity $`\rho(du,de)=\nu(du)\,de/2`$ and ordered second factorial measure bounded above by $`\rho\otimes\rho`$ on compact sets.

Work first with finitely many parts of each of finitely many other classes, re-electing within these truncations. Use arbitrary fixed bounded error intervals and sublists for the counts. This permits velocity restrictions and the separate translated-time tests below.

**Sparse singles and pairs.** For a pair count $`Y`$, the [mixed third moment with a raw structural count](../level-pairs/README.md#1-statements) gives

```math
\mathbb E\left[Y\sum_c r(c)\right]
  =\mu_1\mu_2\,\mathbb E\sum_c r(c), \tag{5}
```

where the sum uses (3) and $`\mu_1,\mu_2`$ are the ordinary means of the two sparse tests. Here is why all marker restrictions are allowed. First use only the real restrictions, splitting the sign of $`b j`$ and reflecting windows and indices as necessary. The marks $`r_N(j)`$ specify an arbitrary selection of labels on this layer. For the additional condition $`a\mid l`$ with any fixed $`a\ge1`$, multiply the sparse labels and their election by $`a`$ and replace time by $`t/a`$. Keep the structural label $`bj`$ and divide its error window by $`a`$. The raw structural numerator is now $`l/a`$, and the sparse errors, masks and means are unchanged. Uniform time on the shortened interval still gives the original law modulo each fixed period for all large $`N`$. Thus the same mixed moment holds also with the divisibility test. Inclusion-exclusion gives the unit conditions and primitivity at any finite set of primes, using only extra horizontal restrictions on $`j`$. The unmarked real-window count times $`Y`$ is integrable by the same mixed formula in the joint limit. Hence increasing the set of primes exhausts primitivity and proves (5) by domination.

In the planar setting the [planar mixed identity](../planar-moments/mixed.md#1-hypotheses) proves (5) with exactly these changes. The fixed dilates still have bounded shifted rows and sparse energy. All the structural windows lift after a common fixed scaling. One can also use directly [the marked planar theorem](../marked-planar/README.md#2-result) for (5), with no restriction on the primary coefficient columns.
For the sparse single use a widening argument in either setting, as in [the residue calculation](../pair-sparse/residues.md#2-conditioning). Let $`X_R`$ count all sparse winners on $`[-R,R]`$ and $`X_I`$ count any fixed sparse test in that range. Write $`Z`$ for the ordinary lattice observations including all levels. By the [ordinary conditional moments](../joint-moments/README.md#1-statement) or [their planar version](../pair-sparse/planar.md#2-conditional-moments-before-imposing-the-joint-mark),

```math
\mathbb E[X_R\mid Z]=R m_0,\qquad
\mathbb E[(X_R-Rm_0)^2\mid Z]=R m_0.
```

The sum of the marker bits is bounded by the ordinary count of eligible columns, which is $`Z`$-measurable with finite expectation. Thus $`X_R/R\to m_0`$ in weighted $`L^2`$ as $`R\to\infty`$ and $`X_I`$ has finite weighted second moment. Use (5) with these two counts, divide by $`R`$ and let $`R\to\infty`$. The diagonal term divided by $`R`$ vanishes by integrability. If $`m_0>0`$ this proves that the weighted mean of $`X_I`$ equals its ordinary mean. When $`m_0=0`$ the same conclusion follows by absolute continuity.

**Other classes.** The first and second factorial measures of winners in the other classes are unchanged by the weighting. To justify this, in each of the finite classes merge the parts, clearing fixed denominators. In bounded windows all candidates are visible in the ordinary data, together with their horizontal marks. At a given center a winning decision uses only the bits on that single rational line, apart from null events. Indeed any slower rival at that center is itself in the same centered bounding window. Distinct columns meeting at the same center are proportional almost surely there, by [the independent-pair argument](../level-pairs/two.md#3-independent-structural-pairs). On a line the speed order is given by the rational ratios themselves. A limiting count of winners can therefore be read by summing single-line decisions.

Thus a single counted term is independent of the marker bit given all ordinary data by [pair incidence](../pair-incidence/README.md#2-conditional-independence). A term in an ordered distinct pair uses two independent columns within one class, or one column in each of two classes. Its product of decisions is also independent of the marker bit by [the line outside a plane](../three-marks/README.md#1-conditional-independence). The two counted terms are themselves conditionally independent. Their individual conditional means depend only on the ordinary data of their own classes. In dimension one no zero layer occurs among these counted terms. For a dummy marker in dimension one there is no extra conditioning on a bit. Integrating over the independent ordinary systems now proves the invariance of both moments, first on compact charts and then by exhaustion. Sign and velocity tests and fixed sublists are included as horizontal marks.

Before weighting these means are the usual single means and products of the single means for distinct hits. One can use [the independent winner intensities](../three-marks/moments.md) for the structural pairs. Alternatively apply the two-speed calculation to the elected labels. The masks are ordinary gcd tests with divisor expansions of subpower cost by polynomial height. Outside $`o(N^2)`$ pairs the heights exceed $`N^{1+c}`$ for some fixed $`c>0`$ in either setting. Exceptional pairs at distinct centers cost $`O(N^{-2})`$ each. Uniform integrability of distinct pairs follows from [the full independent-pair bound](../level-pairs/two.md#3-independent-structural-pairs). Two different classes have no coincidences in the limiting law by that same argument.

**One of each.** Given two marked lines in different factors, one the marker and one a counted term from another class, the sparse count has its ordinary conditional mean by [Pair sparse](../pair-sparse/README.md#1-statement) or [its planar version](../pair-sparse/planar.md). The two lines can include all decisions used above. This gives the mixed product of means by summing, exactly as for the preceding pairs.

**Exhaustion.** The means in the finite truncations converge to the stated means for the complement. At the original time every discrepancy in a bounded error window on changing an election back to the full list is witnessed by a discarded winner in the centered bounding window. A changed hit has such a slower winner at the same center. At each center there is at most one winner before and one after re-election within that class. Thus both the probability of any discrepancy and the expected number of discrepancies are bounded by a constant times the omitted density. This holds also for arbitrary sublists. Take joint limits including all finite truncations and the full counts. Probability convergence along the truncations in the original limiting law persists in the weighted law by absolute continuity at these fixed parameters. The finite weighted second moments are uniformly bounded on each bounded error window by the preceding identities. Hence first moments pass by uniform integrability, and second factorial moments pass as upper bounds by truncation. Tests on products of rectangles with velocity endpoints avoiding atoms, followed by approximation on compact windows, give

```math
\rho_1=\rho,\qquad \rho_2\le\rho\otimes\rho. \tag{6}
```

Here $`\rho_1,\rho_2`$ are the first and ordered second factorial measures. We only assert (6) for the full countable system.

## 4. Suppressing the chosen class

Fix a segment $`|s|\le R`$ of displacements in time units $`1/(NB)`$ and a desired error $`\varepsilon>0`$. Choose finitely many parts of the chosen class leaving limiting density less than $`\varepsilon`$. Write $`\lambda(x)`$ for the limiting normalized speed on the central layer in physical coordinates. This is a bounded linear form by the scale choice. Choose small $`\delta>0`$ and a rational $`0<\alpha<\delta`$ with $`R|\lambda(x)|<\delta/4`$ on the $`\alpha`$-ball. Use $`T=\lceil4/\delta\rceil`$. The normalizer in §2 may be arbitrarily small.

For each fixed $`s`$ the probability of any hit from the chosen class at the displaced time is at most $`4\varepsilon`$ for suitable $`\delta`$ and then $`P_0`$. Here are details.

* In the finitely many parts the cost of a hit off the marker line is $`O_R(\delta)`$ with a constant depending on those parts. Use the bounded positions, layers, denominators and normalized velocities. A candidate hit gives $`\gg 1/\delta`$ further candidates by repeatedly adding the short marker, all in one fixed enlarged window with the same layer. Here each resulting column is independent of the marker, with no requirement of independence among the resulting columns. The expected number in this window is bounded independently of the marker law by [the rational-column intensity](../central-rays/profile.md#2-independent-columns-at-a-marked-primitive-vector). On nonzero layers use the uniform offset law. The weighting by the actual bit leaves these ordinary intensities unchanged after conditioning on the position and finite coordinates of the marker, by the single-line formula. Choose $`\delta`$ to make this cost below $`\varepsilon`$.
* Off the marker line in all later parts, integrate the actual selection densities by [pair incidence](../pair-incidence/README.md#2-conditional-independence). Given the ordinary observations the two bits on independent lines are independent, and the selected column's conditional law uses its own horizontal data alone. The same intensities thus give twice the omitted density after integration in error, at most $`2\varepsilon`$. Countably many parts follow by monotone convergence. No escaping hits affect the statement for a fixed displacement, since in the original law the hit probability in an omitted tail is bounded by twice the tail density, and any limiting null event remains null after weighting.
* On the marker line a hit is a nonzero rational multiple $`t'`$ with $`|t'|\,|z+s\lambda(x)|\le1`$, so $`|t'|\le T`$. Every integral such multiple is excluded by the actual bit, first on each fixed part and then on exhaustion. Dimension one has no further terms. For $`d\ge2`$, the [denominator argument](../central-rays/profile.md#4-removing-the-nonintegral-proportional-terms) applies with the possibly small normalization (4). Explicitly a reduced $`t'=a'/b'`$ with $`b'>1`$ requires $`b'\mid l`$, so $`b'>P_0`$ and the finite denominator of $`t'u`$ is exactly $`b'`$ by primitivity. For the upper bound drop the failure bit from the numerator. Cancel the imposed vertical unit factors against (4) and pay at most $`1/b'`$ for the remaining divisibility in the ordinary incidence integral. The denominator of the normalization after cancellation is bounded below independently of $`P_0`$. Use the selection density on the proportional column with variables $`(t'x,t'u)`$, and then change variables, whose real and finite Jacobians cancel. There are at most $`2Tb'`$ numerators. Thus the sum is at most a constant independent of $`P_0`$ times the integral of the total centered selection density on the disjoint denominator shells above $`P_0`$. This tends to zero by integrability. Choose $`P_0`$ last to make the cost below $`\varepsilon`$.

## 5. The contradiction

At each fixed $`|s|\le R`$ the probability of any hit from $`v/B>U`$ at the displaced time tends to zero as $`U\to\infty`$, by upper tightness of the scale in the original law and then absolute continuity at our fixed marker parameters. This is uniform as a bound for individual $`s`$, since the original union bound does not depend on $`s`$ and the weighting is fixed. One can adjoin each such test to the joint law separately. Almost coverage at the displaced time is also preserved. Consequently the limiting complementary point process satisfies

```math
\Pr_*(\text{no point }(u,e)\text{ with }u\le U,\
|e+s u|\le1)
  \le 4\varepsilon+o_{U\to\infty}(1)
```

at velocity continuity points $`U`$. The boundary on the left is null by (6), and the bound can be integrated on the segment.

Apply [the strict line theorem](../core-gaps/line.md) with (6) and the last estimate, using $`\varepsilon`$ arbitrarily small for each fixed $`R`$. The measure $`\nu`$ is unchanged throughout. We obtain $`M-t_i>3/2+10^{-9}`$, contrary to (1), proving the theorem.

If one assumes $`M-t_i<3/2`$, the [integrated line argument](../central-layers/line.md) alone gives the contradiction. Its variance and pair charges use only the upper bound on the second factorial measure, as in [the limiting process proof](../affine-rays/line.md#4-coverage-and-contradiction).
