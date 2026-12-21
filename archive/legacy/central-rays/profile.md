# One centered layer and its bounded dilations

[Main results and proof index](README.md)

## 1. A required structural probability

Work on a sequence at polynomial height with the pair hypothesis and almost coverage of [Central layers §2](../central-layers/README.md#2-the-structural-assertion). Take its [minimal speed prefix, band and split](../central-layers/offsets.md#1-choosing-the-speed-scale), on a further subsequence, writing $`[B,C_0B]`$ and $`V=W\sqcup S`$ for the band and split. The normalized velocities $`v/B`$ are tight, the measure $`\nu`$ of sparse winners has mass $`m<13/9`$, and $`\nu(\{0\})\le47/50`$. This uses no assumption on the zero layers. Retain all the consistency and polynomial bounds on the presentations in that proof.

There exist fixed $`R>0`$, $`\gamma>0`$ such that every change of probability by a bounded continuous nonnegative weight of positive limiting mean in finitely many ordinary linear lattice observations, normalized by its mean, has

```math
\sup_{|s|\le R}\limsup_N\Pr_*
(\text{a label of }S\text{ hits at }\theta+s/(NB))
  >\gamma. \tag{2}
```

Here it suffices to allow the observations of any finite prefix of the progression classes with fixed principal levels. The assertion also holds for tests applied on further subsequences. In fact if this failed for every $`R,\gamma`$, then for every $`R,\epsilon`$ the weighted law of [Offsets §4](../central-layers/offsets.md#4-the-consequence-on-bounded-velocities) would hold for the same $`\nu`$, possibly on different further subsequences. Its bounded-velocity moment statements use only the conditional sparse estimates for these ordinary weights with [the five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint), and its hole estimate follows from hypothetical failure of (2), upper tightness and almost coverage. The [integrated line proof](../central-layers/line.md) would give $`m\ge3/2`$. Neither estimate on the line needs a common sample sequence across different weights.

Use disjoint positive-density parts of $`S`$, with their bases grouped into comparability classes as in [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers). Fix a finite prefix leaving total unsigned density less than $`\gamma/100`$. Merge the prefix integrally inside each class, and use that common horizontal lattice with later bounded-denominator parts and new offsets as needed. In an individual class write $`d`$ for the horizontal dimension and $`D=d+1`$. The ordinary linear observation is a Haar unimodular lattice in $`\mathbb R^D`$ together with all its principal levels. Write a real frame $`L`$ and orientation $`\Gamma\in\mathrm{SL}_D(\widehat{\mathbb Z})`$ in the convention of [Bases](../progressions/bases.md#observations). For a rational column $`b`$ the real position $`L b`$ records the horizontal vector $`x`$ and the error $`z`$, and $`\Gamma b`$ the original horizontal and vertical coefficients at finite primes.

Use **positive labels only** in the limiting index densities of [Incidence §1](../progressions/incidence.md#1-conditional-counts). Write $`f_0(x,u)`$ for the sum, within the class, over its zero-layer parts, with $`x\in\mathbb R^d`$ and $`u\in\mathbb A_f^d`$. Then $`0\le f_0\le1`$ by disjointness, and its integral is the corresponding label density, at most one. The class may include infinitely many such parts and unbounded denominators and supports, subject only to these bounds and the fixed bounds for each part. On a zero layer the normalized velocity is given by a real linear form $`\lambda_N(x)`$, converging after extraction to a linear form $`\lambda`$. Its boundedness follows from tightness and the slab argument of [Offsets §2](../central-layers/offsets.md#2-the-two-lists) on any retained prefix layer, including a translated one. Extract the analogous limits in every class and all the stated densities. In horizontal dimension one zero layers have zero density by the linear grid exclusion.

**Profile assertion.** Some represented class with $`d\ge2`$ has constants $`T\in\mathbb N`$, $`\alpha,\kappa>0`$ such that

```math
\sum_{1\le |n|\le T} f_0(nx,nu)\ \ge\ \kappa
  \quad\text{for almost every }
(x,u)\in\{x:|x|<\alpha\}\times\widehat{\mathbb Z}^{\,d}. \tag{3}
```

Lebesgue and additive Haar measure are understood. No individual class was specified before choosing the prefix.

## 2. Independent columns at a marked primitive vector

Here $`d\ge2`$. Weight the linear observation by

```math
\sum_{b\in\mathbb Z^D_{\mathrm{prim}}}
F(Lb,\Gamma b), \tag{4}
```

where $`F`$ is nonnegative continuous, has compact real support away from zero, uses fixed finite levels and has positive mean in this sum. This is continuous on the finite-level observation, by local finiteness on frame charts. It may be unbounded. For now normalize it to a probability on the limiting law, marking the chosen primitive column. Its mean is finite by the primitive Siegel formula. Denote the marked position by $`w\in\mathbb R^D`$ and residue vector by $`\xi\in\widehat{\mathbb Z}^D`$. Their law is proportional to $`F(w,\xi)`$ times Lebesgue measure and uniform probability on primitive finite vectors, meaning at least one unit at every prime.

Conditionally on $`w,\xi`$, the intensity of **all independent rational columns** is

```math
\mathbb E\left[\sum_{\substack{q\in\mathbb Q^D\\q\notin\mathbb Q b}}
  G(Lq,\Gamma q)\ \middle|\ w,\xi\right]
  =\int_{\mathbb R^D\times\mathbb A_f^D}G(y,v)\,dy\,dv \tag{5}
```

for every nonnegative measurable $`G`$. Here $`b`$ denotes the chosen primitive index. Congruence conditions on the marker do not amplify the independent part.

To prove (5) choose a frame making $`b`$ the first unit vector. By [the primitive incidence fiber](../level-pairs/two.md#3-independent-structural-pairs), the projected lattice in $`w^\perp`$ is Haar of covolume $`1/|w|`$, with basis matrix $`M`$, and the lift shears $`s`$ are uniform in $`[0,1)^d`$. Independently the finite orientation with first column $`\xi`$ has the form

```math
\Gamma_\xi\begin{pmatrix}1&t\\0&S\end{pmatrix},
```

where $`\Gamma_\xi`$ is any fixed completion of $`\xi`$ to determinant one, $`S`$ is uniform in $`\mathrm{SL}_d(\widehat{\mathbb Z})`$ and $`t`$ uniform in $`\widehat{\mathbb Z}^{\,d}`$, independently. This follows by Haar measure in the stabilizer. It is legitimate to choose the real frame first because before weighting the finite orientation is Haar in every chosen frame, and the weight depends only on $`w,\xi`$.

For each fixed $`b'\in\mathbb Q^d\setminus\{0\}`$ sum over the first coordinate $`a\in\mathbb Q`$ of $`q=(a,b')`$. The two positions are

```math
w(a+s b')+M b',\qquad
\Gamma_\xi(a+t b',S b').
```

Averaging the shears and summing $`a`$ unfolds their first coordinates to Lebesgue times finite Haar measure, because the shear pair modulo diagonal rational vectors is Haar on the compact additive quotient and the nonzero rational row $`b'`$ maps it onto the corresponding one-dimensional quotient. See [Horizontal §2](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). Real line length in direction $`w`$ introduces a factor $`1/|w|`$.

Now write $`b'=c b''`$ with $`c>0`$ rational and $`b''`$ primitive integral. The primitive Siegel formula in the quotient of dimension $`d\ge2`$ gives horizontal intensity $`|w|c^{-d}/\zeta(d)`$. The finite position $`Sb'`$ is uniform on the orbit of $`c`$ times a primitive integral finite vector, of volume $`c^{-d}/\zeta(d)`$. These orbits partition the finite space up to null sets since almost surely only finitely many primes divide an integral Haar tuple jointly. Thus summing over $`c`$ gives ordinary real and finite measure with factor $`|w|`$, cancelling the line factor. The completion $`\Gamma_\xi`$ preserves finite measure. This proves (5) by nonnegative integration. In particular for integral columns (5) gives ordinary Lebesgue intensity by imposing finite integrality.

## 3. Consequences of the test for arbitrary structural selections

In each represented class with $`d\ge2`$ put the marked $`w=(x,z)`$ in a region

```math
|x|<\alpha,\qquad \delta/2<z<\delta,
```

where $`\delta>0`$ will be small, and then $`0<\alpha<\delta`$ is chosen so that $`R\|\lambda\|\alpha<\delta/4`$. We can prescribe any continuous weight supported there, and any fixed finite levels. In dimension one use a bounded continuous linear law forcing some nonzero vector shorter than $`2\delta`$ as in [Offsets §3](../central-layers/offsets.md#3-making-the-structural-hits-rare). Use independent laws on the finitely many represented classes and the original law on the others. These are laws on the limiting observations. We explain the passage to admissible bounded weights below.

Any hit in a prefix part for any $`|s|\le R`$ has its original point in a fixed compact window by the velocity bounds per part. A point in a nonzero layer gives $`\gg1/\delta`$ points in a fixed enlarged window by adding the short vector, with expected full count in the enlarged window bounded by uniform translation of that layer, irrespective of the linear law. Thus the probability of any such point is $`O(\delta)`$. In a zero layer take only integral columns independent of the marker. Again a point gives $`\gg1/\delta`$ independent columns in a fixed enlarged window. The expected count there is uniformly bounded by (5). These estimates use the full unselected windows and are uniform in the real and finite-coordinate restrictions on the marker. Pick $`\delta`$ small enough that all such prefix probabilities sum to less than $`\gamma/100`$.

For every fixed $`s`$ and a fixed part of any represented class, a hit requires

```math
|e+s v/B|\le1,\qquad e=N(v\theta-n).
```

The conditional incidence formula, including [additional independent observations](../progressions/incidence.md#6-other-independent-observation-factors), applies also to this window with the limiting affine velocity in place of $`v/B`$. Indeed the horizontal supports are bounded, the velocity functions converge uniformly there, and the ordinary limiting intensity has a Lebesgue error factor. One may approximate by fixed error and position rectangles, using arbitrary deterministic sublists, or use the same boundary-null approximation on the marked incidences. This reasoning applies before the absolutely continuous test. For a zero layer the resulting conditional mean is

```math
\sum_{q\in\mathbb Q^D\setminus\{0\}}
f_{\mathrm{part}}(y,u)\,1_{\{l\in\widehat{\mathbb Z}\}}
1_{\{|e+s\lambda(y)|\le1\}},
  \quad (y,e)=Lq,\quad(u,l)=\Gamma q. \tag{6}
```

The independent portion of (6) therefore has mean twice the label density of this part under the marked law, by (5). For a nonzero layer the entire count has this ordinary mean by translation after integrating out all offsets, as in the cited argument. These facts apply also to bounded-denominator layers, with no dependence on their particular denominators.

For clarity, in the prefix use the full-window probability bounds first. Outside those events every prefix zero-layer point in the required window is on the marked line, so the conditional expected count there is bounded by the proportional terms of (6). One may take the full windows with a strict extra margin, including the velocity cut, so that every finite-sample prefix occurrence forces a limiting point in the full window by compact chart exhaustion. This uses no inference of selected columns from the unmarked data. The marker may be added by choosing it conditionally on the observation, independently of the selections. For the remainder, sum all independent and nonzero-layer contributions directly at cost twice the omitted density. The unrepresented classes give their ordinary bound by the same incidence formula and independence of the unmarked factors. These assertions use finite collections of parts first. In a joint limiting law, the event of a hit not accounted for by the countable exhaustion has original probability zero, since the remaining density tends to zero at each fixed $`s`$. This persists by absolute continuity. All arguments can be made at each $`s`$ separately along further subsequences realizing the upper limit.

It remains only to control the proportional terms of (6), summed over **all** zero-layer parts of each represented class, including the tail. Write $`\xi=(u,l)`$ for the primitive finite vector of the marker. For a column $`t b`$, $`t\in\mathbb Q\setminus\{0\}`$, its shifted error is $`t(z+s\lambda(x))`$, so a hit implies $`|t|\le T`$ with $`T=\lceil4/\delta\rceil`$. Thus for this class, uniformly in $`|s|\le R`$, the remaining charge is at most the expectation under (4) of

```math
\sum_{\substack{t\in\mathbb Q\setminus\{0\}\\ |t|\le T}}
f_0(t x,t u)\,1_{\{t l\in\widehat{\mathbb Z}\}}. \tag{7}
```

One can transfer these upper bounds to the tests allowed in (2), with a factor at most two. The product of the normalized weights (4) and the bounded dimension-one weights is a nonnegative continuous function of finitely many linear observations at fixed levels, with integral one under their limiting joint law. Clip it at a large finite constant so the integral remains above $`1/2`$, and normalize. This gives a bounded continuous test, dominated by twice the original density on every joint limit. Before taking $`N\to\infty`$ use this clipped weight divided by its finite-sample mean, converging to the prescribed normalization by joint Haar convergence. This proves the required transfer without any interchange involving unbounded finite-sample weights.

## 4. Removing the nonintegral proportional terms

Fix one class with $`d\ge2`$ and any nonnegative continuous $`\psi(x,u)`$ supported on a compact subset of $`|x|<\alpha`$ times $`\widehat{\mathbb Z}^d`$, depending on finitely many residue classes and with positive integral. In (4) require $`l`$ to be a unit at all primes $`p\le P`$, tilt by $`\psi(x,u)`$ and multiply by any nonzero continuous nonnegative function of $`z`$ supported inside the stated interval. Take $`P`$ above the primes of the specified residues.

Before the $`\psi`$ tilt, imposing these units leaves $`u`$ Haar integral at the primes through $`P`$. At larger primes the local pairs $`(u,l)`$ are Haar integral conditioned on primitivity. In particular the marginal law of $`u`$ tends to integral Haar measure in total variation, since at the larger primes the cost of conditioning is bounded by a product of $`(1-p^{-D})^{-1}`$ tending to one. Thus the contribution of integer $`t`$ to the expectation of (7) tends to

```math
\frac{\int\psi(x,u)\sum_{1\le |n|\le T}f_0(nx,nu)\,dx\,du}
{\int\psi(x,u)\,dx\,du}. \tag{8}
```

Write a noninteger $`t=a/b`$ in lowest terms, $`b>1`$. The vertical condition forces all prime factors of $`b`$ to be larger than $`P`$. At each $`p\mid b`$ it forces $`l`$ to be divisible by the full $`p`$-part of $`b`$, so $`u`$ has some unit coordinate there by primitivity. Consequently $`tu`$ has **exact finite denominator $`b`$**, meaning the least positive integer $`D'`$ with $`D'tu\in\widehat{\mathbb Z}^d`$ is $`b`$. After retaining this restriction we can drop primitivity at all primes above $`P`$ at cost at most $`\zeta(D)`$. Integrating $`l`$ then costs $`1/b`$. These are normalized local laws after imposing the unit conditions, so there is no inverse product of unit probabilities through $`P`$.

Use the supremum norm of $`\psi`$ and change $`x,u`$ to $`t x,t u`$. The simultaneous real and finite Jacobians cancel. The contribution at this $`t`$ is at most

```math
\frac{C_\psi}{b}
\int_{\operatorname{den}(u')=b} f_0(x',u')\,dx'\,du',
```

where $`C_\psi`$ is fixed independently of $`P,a,b`$. There are at most $`2Tb`$ possible numerators. The resulting sum for $`b>1`$ tends to zero, since the denominator shells are disjoint, all have $`b>P`$, and $`f_0`$ is integrable. This proves convergence of the full expectation to (8).

Let $`m_0`$ be the number of represented classes of dimension at least two, and set $`\kappa=\gamma/(100(1+m_0))`$. If none satisfies (3), then for each one a test $`\psi`$ can be chosen so (8) is less than $`2\kappa`$. Indeed the failure set of (3) has positive measure and the sum is bounded above by $`2T`$. Approximate the normalized indicator of a bounded positive-measure subset by such continuous tests on the product of the open ball and the profinite group. For large enough fixed $`P`$ all (7) have mean below $`3\kappa`$. Adding the prefix cost and twice the omitted density, then allowing the factor two for clipping, gives a bound strictly less than $`\gamma`$ for the left side of (2). This also excludes $`m_0=0`$. Thus (3) holds in at least one represented class.
