# The density bound on a ray with nilmanifold marks

[Main results and proof index](README.md)

## 1. Profile theorem

Use the polynomial-height reduction and the hypotheses of [Central layers, §2](../central-layers/README.md#2-the-structural-assertion). Take the speed prefix and the split $`V=W\sqcup S`$ used in [the proof there](../central-layers/offsets.md#1-choosing-the-speed-scale). The proof below uses this setup also when there are layers through the origin. We use the disjoint positive-density parts in $`S`$ after diagonal extraction, and the [common bases](../progressions/horizontal.md#1-classes-and-rational-layers) within comparability classes.

For such a class let $`P=P_N`$ denote the shrinking horizontal basis of determinant $`1/N`$, of fixed dimension $`d`$. Let $`\Phi_N(j)`$ be the integer speed of an integral horizontal index $`j`$ at offset zero. After any fixed initial merging, each later part has bounded rational indices in the common presentation, with bounds allowed to depend on the part. We can take $`P`$ to be [reduced](../level-pairs/collapse.md#1-statement) when fixing the initial merging. Thus its column lengths $`l_i`$ tend to zero, $`\prod l_i\asymp 1/N`$, and

```math
\|Pj\|\asymp_d \max_i l_i|j_i|.
```

The linear form $`\Phi_N`$ is injective on each fixed window of $`Pj`$ for all sufficiently large $`N`$.

**Theorem.** Along a subsequence some class of dimension $`d\ge2`$ and fixed initial merging have constants $`\alpha,\kappa>0`$ and $`T\in\mathbb N`$ with the following property. Put

```math
A_N(j)=\sum_{1\le |n|\le T}
1_{\{n\Phi_N(j)\in S\}}. \tag{1}
```

For every test $`D_N(j)`$ specified below,

```math
\liminf_{N\to\infty}
  \frac1N\sum_{j\in\mathbb Z^d} D_N(j)(A_N(j)-\kappa)\ \ge\ 0. \tag{2}
```

The same holds on every further subsequence, with new tests permitted.

Here $`0\le D_N\le1`$ is supported on $`\|Pj\|<\alpha`$. It may be a continuous function of $`Pj`$, of fixed congruences on $`j`$, and of finitely many bounded-degree polynomial nilmanifold marks of $`j`$ as in [the marked pair theorem](../marked-pairs/README.md#1-the-result). Use compact real support inside that ball. The test function and the dimensions, levels and degree bounds are fixed. The coefficients in the polynomials may vary arbitrarily with $`N`$. In particular one can use arbitrary linear phases, including phases changing with $`N`$.

In the proof one can equally use weights read from the corresponding enlarged coefficient observations **on the marked line** of [the incidence theorem with nilmanifold marks](../nil-incidence/README.md), at any fixed levels. These are bounded continuous tests of the finite and real horizontal position and the restrictions of the coefficients to that line. In the original frame the weights are deterministic functions of the horizontal index. We spell out the density interpretation in §6.

## 2. The common obstruction

Use time $`\theta`$ uniform modulo $`N!`$. Write $`B`$ for the speed scale in the [minimal prefix](../central-layers/offsets.md#1-choosing-the-speed-scale). The normalized velocities $`v/B`$ are tight at the upper end. In any retained layer they are affine functions of the horizontal position whose coefficients are bounded, by [the slab argument](../central-layers/offsets.md#2-the-two-lists). Extract convergent coefficients. On the zero layer of a class write $`\lambda(x)`$ for the resulting linear function. The sparse winner measure $`\nu`$ defined there has

```math
m=\nu([0,\infty))<13/9,\qquad \nu(\{0\})\le47/50.
```

There are $`R>0`$ and $`\gamma>0`$ such that after every admissible weighting,

```math
\sup_{|s|\le R}\limsup_N
\Pr_*\big(\text{some label of }S\text{ hits at }\theta+s/(NB)\big)
  >\gamma. \tag{3}
```

Here we allow further subsequences and weighting by bounded nonnegative functions of finitely many linear lattice observations, with levels and nilmanifold marks, converging jointly in law with the observations to functions of these data and having positive limiting mean. Normalize by the actual mean. In particular bounded continuous tests and the bounded truncations used below are allowed.

Indeed otherwise we have arbitrarily small hole probabilities for the sparse intervals on every fixed segment in the sense of [Offsets §4](../central-layers/offsets.md#4-the-consequence-on-bounded-velocities). The argument there applies verbatim after replacing the moment inputs by the [conditional first moment](../nil-marks/README.md#2-a-conditional-expectation-theorem) and [conditional second moment](../marked-pairs/README.md#1-the-result), with the [five-prime substitution](../three-omissions/applications.md#1-at-the-endpoint). The compact bounded-velocity limits are unchanged. In particular their uniform integrability allows the bounded weightings in each joint limit. The [line argument](../central-layers/line.md) would give $`m\ge3/2`$. This contradiction proves (3).

Fix a finite prefix of the parts leaving total density less than $`\gamma/100`$ in the tail. Use integral merged bases there and fix them from now on. Let $`b`$ count the represented classes with $`d\ge2`$. Zero layers of dimension one have density zero by the height hypothesis. Take

```math
\kappa=\frac{\gamma}{500(1+b)}.
```

## 3. Weighting one primitive point in each class

We use the [short marked vector construction](../central-rays/profile.md). We give details of the extra conditioning needed here. Work in the joint limiting law of all observations and the selected counts under consideration. Use a full linear frame $`L`$ of real dimension $`d+1`$ and its finite orientation $`\Gamma`$. A primitive marker is a column $`a\in\mathbb Z^{d+1}_{\mathrm{prim}}`$ with real position $`La=(x,z)`$ and finite-prime coordinates $`\Gamma a=(u,l)`$. Thus $`x,u`$ are the horizontal coordinates and $`z,l`$ the vertical ones. The notation $`l`$ here is unrelated to the column lengths.

For each represented class with $`d\ge2`$ use the density

```math
\sum_{a\in\mathbb Z^{d+1}_{\mathrm{prim}}}
\psi(z)\,1_{\{l\ {\mathrm{unit\ at\ every}}\ p\le P_0\}}
\,D(a), \tag{4}
```

normalized by its mean. Here $`P_0`$ is a large fixed prime cutoff. The nonnegative continuous function $`\psi`$ has positive integral and compact support in $`(\delta/2,\delta)`$. The factor $`D(a)`$ is the limiting value of the chosen horizontal weight $`D_N(j)`$ on that marker in the marked observation. We take $`\delta`$ small and then $`0<\alpha<\delta`$ so that

```math
R\|\lambda\|\alpha <\delta/4
```

in every represented class. At any factor where (4) is used we require

```math
M=\lim_N\frac1N\sum_j D_N(j)>0.
```

The weights will be selected after fixing $`\delta,\alpha`$. The normalized sum also defines a probability with a choice of marker by giving each term its indicated mass.

The following properties justify this weighting.

* By [ordinary marked incidence](../progressions/incidence.md#5-identification-of-the-density), after averaging out coefficient marks, the mean of (4) at a designated column in the ordinary observation uses its horizontal index density $`d_D(x,u)`$ in place of $`D(a)`$. Here $`d_D\,dx\,du`$ is the weak limit of $`N^{-1}\sum_jD_N(j)\delta_{(Pj,j)}`$, using further subsequences as necessary. This is supported on integral $`u`$, has mass $`M`$, and $`0\le d_D\le1`$. The result for weights follows by step approximation from the indicator result, or by the same incidence argument. Thus with the marker specified, the unmarked observation still has the ordinary primitive incidence law conditional on the real and finite position of this marker. In particular the conditional intensity of independent rational columns is exactly the product of real and finite Lebesgue and Haar measures, by [the independent-column calculation](../central-rays/profile.md).
* The normalizing mean $`Z_D`$ is given by

```math
Z_D=\left(\int\psi\right)
\int d_D(x,u)\,
1_{\{l\ {\mathrm{unit\ through}}\ P_0\}}
1_{\{(u,l)\ {\mathrm{primitive}}\}}\,dx\,du\,dl
  =\left(\int\psi\right)\prod_{p\le P_0}(1-1/p)
\big(M+o_{P_0\to\infty}(1)\big). \tag{5}
```

Here $`l\in\widehat{\mathbb Z}`$ and the horizontal variables are real and finite. The primitive restriction loses at most a fixed constant times $`\sum_{p>P_0}p^{-d-1}`$ inside the parentheses, by integrating the unrestricted density bound. We used that primitive real intensity $`1/\zeta(d+1)`$ cancels the normalization of finite primitive Haar measure.

* Use the product of the normalized weights in the represented classes, with a bounded ordinary linear weight forcing a short vector of length $`<2\delta`$ for each represented one-dimensional class. Unrepresented classes have the original law. On ordinary observations the marked law is a product across classes by the joint coefficient law and the first property above. The weights only use the linear observations with their marks. Offsets keep the ordinary conditional translation law.
* For a structural selection at a column independent of the marker in the same factor, or in any unrepresented factor, its conditional mean at that column is still the ordinary index density, given the ordinary observations, designated markers and their line marks. This is exactly the [independence assertion with nilmanifold marks](../nil-incidence/README.md) applied to the primitive representative of the column. Rational multiples use one horizontal bit there and a vertical congruence, as in [ordinary incidence](../progressions/incidence.md#5-identification-of-the-density). A nonzero layer is always independent of a linear marker. If the selection lies on the marked line itself, we will instead use its product with $`D_N(j)`$ as a single horizontal weight on the marker. The independence assertion then applies to the markers in the **other** factors. These uses are at fixed columns in local frames, followed by nonnegative summation and compact exhaustion. Choices of the markers in (4) introduce no assumption of independence among selected bits.

The weights (4) can be unbounded on the limiting observation space. Their product with the dimension-one weights, after the normalization just described, is nonnegative of mean one. Clip it at a fixed height so the mean stays above $`1/2`$, then normalize again. This costs at most a factor two in all probability upper bounds. The result is an admissible weighting in (3). In fact the sums defining (4) involve only boundedly many columns on each compact frame chart, with position support away from the origin. Hence the clipped weights converge in law with the joint observations, and their means converge by boundedness. No finite-sample unbounded product needs to converge in mean.

## 4. Reducing the cost to bounded integer multiples

We bound the probability of structural hits at each fixed $`|s|\le R`$ under the normalized law before clipping. A hit has error $`e`$ at the initial time with $`|e+s v/B|\le1`$. On each fixed part the normalized velocities converge uniformly to a bounded affine function on its window. The limiting vertical boundary is null by the Lebesgue error coordinate. Thus the limiting selected counts and incidence expressions may use this translated error test, exactly as in [the unmarked version](../central-rays/profile.md).

For a prefix part all possible hits lie in a fixed compact window, uniformly over the displacements. On a nonzero layer, even a single full-window point gives $`\gg1/\delta`$ points in a fixed larger window by adding multiples of the short vector. The comparison is in the full unselected integral layer of the merged presentation. The mean count in the larger window is bounded independently of the weighting by conditional translation. On the zero layer in dimension at least two the same argument applies to points independent of the marker, since all their translates by the marker are still independent of it. Their mean in the enlarged window is uniformly bounded by the independent intensity from §3. The probability of any such prefix event therefore costs $`O(\delta)`$, with a constant depending on the prefix and $`R`$ only. Choose $`\delta`$ so the sum costs at most $`\gamma/100`$. The lattice events may use closed windows with an extra fixed margin to dominate all finite-sample occurrences by compact exhaustion.

The independent part of each subsequent selected zero layer has mean twice the label density, by §3 and unfolding its conditional density with vertical finite integrality and vertical real interval of length two. The same mean holds on each nonzero layer by conditional translation, and in every unrepresented class. Thus these costs total at most $`2\gamma/100`$. Use first finitely many parts. For each $`s`$ the countable exhaustion loses no limiting event under the original law by the vanishing density of omitted parts. Absolute continuity gives the same conclusion after weighting.

In each represented class of dimension at least two there remain the possible zero-layer contributions at rational multiples $`t a`$ of its marker. Necessarily

```math
t l\in\widehat{\mathbb Z},\qquad
1\ge |t|\cdot|z+s\lambda(x)|>|t|\,\delta/4,
  \qquad 0<|t|\le T:=\lceil4/\delta\rceil. \tag{6}
```

This applies throughout the class, including all tail parts.

Write $`f_0`$ for the sum of the ordinary horizontal densities of positive labels in those zero-layer parts. By disjointness it is bounded by one and its integral is at most one. For nonintegral $`t`$ we can drop the designated factor $`D(a)\le1`$ in the numerator of the marked law, keeping its normalization (5). The other markers still integrate independently for this selected bit. The [denominator estimate](../central-rays/profile.md) then shows that all nonintegral terms together cost $`o_{P_0\to\infty}(1)`$. Indeed for $`t=a'/b'`$ in lowest terms, $`b'>1`$, the vertical coordinate $`l`$ must be divisible by $`b'`$. All primes of $`b'`$ exceed $`P_0`$. By primitivity $`tu`$ has exact finite denominator $`b'`$. Keep this last restriction and drop the remaining primitivity conditions. The vertical integral divided by the unit probabilities contributes $`1/b'`$. Changing $`(x,u)`$ to $`(tx,tu)`$ cancels the real and finite Jacobians. Equation (5) now bounds the cost by

```math
\frac{2}{M b'}\int_{\operatorname{den}(u')=b'}
f_0(x',u')\,dx'\,du'
```

for large $`P_0`$. Sum over the at most $`2Tb'`$ numerators and then over disjoint shells $`b'>P_0`$.

For the integer terms use the single horizontal weight

```math
D_N(j) A_N(j)
```

at the marker, dropping the translated window restriction and summing all signs and multipliers from (1). This dominates the possible selected hits. Indeed for each fixed finite set of parts, a point indexed by the multiple $`na`$ has speed $`n\Phi_N(j)`$ and belongs to at most one part. This is an inequality of actual marks, so it persists on taking joint limits in compact charts and then exhausting. Equivalently one can use inclusion in this weight on each fixed collection of proportional terms before taking the limit. The enlarged observation keeps the original vertical congruences, which have no further restriction for integer $`n`$.

Apply the last property in §3 at the marker with this new bounded horizontal weight and the other classes' markers. The analogue of (5) has $`M`$ replaced by

```math
M'=\lim_N \frac1N\sum_j D_N(j)A_N(j)
```

after further extraction. Thus all integer terms of this class together cost at most $`M'/M+o_{P_0\to\infty}(1)`$, uniformly in $`s`$.

## 5. Choosing a class

We have now fixed $`\delta,\alpha,T,\kappa`$ before any of the horizontal tests. Consider the $`b`$ classes in turn. If (2) fails on the current subsequence, pass to a further subsequence with a test witnessing strict failure, so $`M>0`$ and $`M'<\kappa M`$. Keep this test for the remaining extractions. If no such failure exists, the class satisfies the theorem.

If every class fails, we have weights in all of them at once. We can refine all extractions to use the joint nilmanifold coefficient laws and the incidence limits. Choose one sufficiently large fixed $`P_0`$ so that the entire proportional cost per class is below $`2\kappa`$. By §4, with the clipping factor included, the left side of (3) is at most

```math
2(3\gamma/100+2b\kappa)<\gamma.
```

The same argument applies when $`b=0`$. The bounds on limiting laws apply to upper limits at each fixed $`s`$, by further extraction, with a common weighting for all the displacements. The contradiction proves (2).

## 6. The conditional densities

Here is a precise version at all fixed levels on the marked ray. Keep the class and subsequence from §1. Take any countable system of horizontal marks and congruences as there and retain the marks at all fixed nonzero integer multiples, using a further subsequence for all limiting measures. For a coefficient system one retains its restrictions to the line in the horizontal direction $`j`$. Scalar multiplication by $`n`$ corresponds to the substitution $`t\mapsto nt`$ on the line coefficients. Equivalently, retain explicitly every required scaled mark in the compact product. Write $`\xi_N(j)`$ for these data together with the horizontal finite column $`j\in\widehat{\mathbb Z}^d`$, and write $`S_n`$ for substitution by $`n`$. Thus $`\xi_N(nj)=S_n\xi_N(j)`$. One can use the closure in a countable product of the compact level spaces, with $`S_n`$ given by reindexing and multiplication on the finite column.

For the next identity include also the marks composed with all fixed nonzero **rational** dilations, obtained by the same polynomial substitutions. In particular $`S_n`$ has a continuous inverse on its image, since one can read the original mark from the coordinate for $`1/n`$ and divide the finite column on $`n\widehat{\mathbb Z}^d`$. This convention avoids assuming that a single nilmanifold value at $`nj`$ determines the value at $`j`$.

Take the locally weak limits

```math
\begin{aligned}
  \rho &=\lim_N\frac1N\sum_j\delta_{(Pj,\xi_N(j))},\\
  F\rho&=\lim_N\frac1N\sum_j1_{\{\Phi_N(j)\in S\}}
    \delta_{(Pj,\xi_N(j))}.
\end{aligned}
```

They exist after further extraction since the horizontal marginal of $`\rho`$ is Lebesgue by the shrinking mesh. Its joint marginal on real and finite horizontal coordinates is Lebesgue times normalized Haar measure. We have $`0\le F\le1`$. The pushforward under $`H_n(x,\xi)=(nx,S_n\xi)`$ satisfies

```math
(H_n)_*\rho=1_{\{u\in n\widehat{\mathbb Z}^d\}}\rho.
```

Indeed at finite $`N`$ this is just reindexing by the multiples of $`n`$ and the restricting congruence is clopen. It follows that the limiting density of the horizontal test $`1_{\{n\Phi_N(j)\in S\}}`$ relative to $`\rho`$ is $`F\circ H_n`$. To see this, push forward by $`H_n`$ as above to obtain the restriction of $`F\rho`$, then use the inverse on its image.

Apply (2) to nonnegative continuous cylinder tests. By density on compact subsets and regularity of the limiting measures this yields

```math
\boxed{\sum_{1\le |n|\le T} F(nx,S_n\xi)\ \ge\ \kappa}
  \quad\text{for }\rho\text{-almost every }(x,\xi)
  \text{ with }\|x\|<\alpha. \tag{7}
```

All parameters are independent of the chosen countable system. In particular this statement uses the joint limiting horizontal law of the marks, with no requirement that individual phase values be independent or uniformly distributed.

For the smaller statement on primitive horizontal indices, one can also restrict (2) to them. In the reduced coordinates put $`L_i=C_d/l_i`$ so that every index in the tested window has $`|j_i|\le L_i`$. For $`P_1<p\le\min_i L_i`$ the number of these indices in $`p\mathbb Z^d`$ is $`O_d(N/p^d)`$ with a fixed window constant. All larger primes divide a nonzero index coordinatewise only if the coordinate on a shortest side is zero. That single coordinate hyperplane contains $`O_d(N/\min_i L_i)=o(N)`$ indices. Thus the tail after imposing primitivity through $`P_1`$ costs $`o_{P_1\to\infty}(N)`$ in the successive limits, since $`d\ge2`$. In every fixed ball $`\Omega`$ inside $`\|x\|<\alpha`$ there are consequently at least

```math
\left(\frac{\kappa|\Omega|}{2T\zeta(d)}-o(1)\right)N
```

primitive $`j`$ with $`Pj\in\Omega`$ and $`n\Phi_N(j)\in S`$ for some $`1\le |n|\le T`$. Approximate the ball by continuous tests, using its null boundary. The same conclusion holds after a fixed level restriction with the primitive finite volume $`1/\zeta(d)`$ replaced by the volume of the restricted primitive subset.
