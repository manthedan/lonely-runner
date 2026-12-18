# Moving a segment between structural hits

[Main results and proof index](README.md)

Use the [notation and reduction](README.md#2-reduction-and-shifted-inequality). Fix $`\lambda>0`$, $`a>1/x`$ and $`\delta>0`$. Put $`R=1+a+2\lambda`$. In scaled time consider the segment

```math
\theta+\frac{s}{NB},\qquad a\le s\le a+2\lambda. \tag{1}
```

We use uniform $`\theta`$ modulo $`N!`$ before passage to the limit, so that all fixed congruence levels are eventually retained. Its reduction modulo one is uniform. Our changes of probability are made in joint limiting laws with densities depending only on ordinary unmarked progression observations.

## 1. Structural absence

For any $`\zeta>0`$ there is such a test under which the limiting probability of at least one structural hit anywhere in (1) is at most

```math
(R+2\delta)\sigma_x+\zeta. \tag{2}
```

Here include the indicator of this event in the joint extraction.

Use the [progression partition and fixed systems](../dilation-mean/mean.md#3-a-common-absence-event-in-the-structural-list). We recall the relevant features. Take a countable exhaustion by disjoint positive-density parts of $`S`$ on progressions and group comparable bases into classes. Fix a finite prefix leaving total density less than $`\epsilon`$, chosen small depending on $`R,\delta,\zeta`$. In each selected class the prefix has a merged presentation with integral horizontal and layer indices. Later parts may use rational indices and additional offsets. All fixed systems satisfy the polynomial bounds required for [conditional moments](../joint-moments/README.md#1-statement), by the fixed-window argument in the cited partition. The same observation may include counts of arbitrary subsets, here the slow prefix speeds $`v<xB`$, in the joint limit as additional random variables. Only unmarked lattice data enter the test density.

Any structural hit in (1) has $`|N(v\theta-n)|\le R`$. In dimension one the prefix probability of a hit in this enlarged window can be made arbitrarily small by the [short-vector test](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). The exclusion of positive density on $`g[1,O(N)]`$ guarantees nonzero layers. Integrate over the offsets in these classes.

In each selected higher-dimensional class take the [horizontal law](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2) with vertical spacing $`h`$ uniform in

```math
R+\delta<h<R+2\delta.
```

This is still an absolutely continuous law in the same coordinates. In the formula for scaled vertical error $`z`$ at time $`\theta`$,

```math
z=\beta^T y+h n_0+\vartheta^T k,
```

$`y`$ is the horizontal position, $`k`$ the layer and $`n_0`$ the local vertical index. Use small real shears so that on every prefix window

```math
|\beta^T y+\vartheta^T k|
  <\tfrac12\min(\delta,ax-1,1).
```

Use the same finite orientation condition (8) of the horizontal law at primes through $`P`$. This condition will enter the expectation bounds.

A prefix hit anywhere in (1) has $`n_0\in\mathbb Z`$ by integrality. Since $`|z|\le R`$, spacing and shear force $`n_0=0`$. Hence $`|z|<1`$, giving a hit at $`\theta`$ itself. Moreover the shifted error is $`z+s v/B`$. For $`v\ge xB`$ this is at least $`ax-|z|>1`$. Thus **only prefix speeds below $`xB`$ can hit the segment** in these classes. The argument holds in the joint limit for arbitrary selections. In a compact frame chart only finitely many columns can occur in the bounded window. A violation would pass to a column with $`|z|\le R`$ and either $`|z|\ge1`$ or $`|z|\ge ax-1`$. Both are ruled out with strict margins. Exhaust the compact charts.

By [horizontal unfolding and the finite-prime calculation](../progressions/horizontal.md#4-the-finite-prime-calculation), the expected unsigned count at $`\theta`$ of these slow prefix speeds at radius $`1/N`$ is at most

```math
(R+2\delta)\sigma_x+o_{P\to\infty}(1).
```

Indeed the horizontal factor in (9) there is $`h`$. With integral indices $`q=1`$ only the zero term is possible in (13), and the error tends to zero by (12). Signed counts include both signs and the bound is divided by two. We may take further subsequences for all selected prefix densities.

For the remainder use the [tail estimate](../progressions/horizontal.md#5-bounding-all-tails-with-one-test) in the enlarged window of radius $`R`$. In (13) there the term for $`D'=1`$ is at most two because $`2Rq/h<2q`$. For $`D'>1`$ the averaged indicator has integral $`2R`$ and the same variation bound with constant depending also on $`R`$. Thus (14) holds with this dependence in its error. The error integrates to $`o_{P\to\infty}(1)`$ for the fixed systems and shears by the same Hölder estimate. The main terms after unfolding are bounded by $`2(R+2\delta)`$ times the omitted density in the unsigned count. Extra offsets, the one-dimensional tails and omitted classes cost at most $`2R`$ times their density by uniform translation and the original law on omitted classes. The exhaustion persists under the absolutely continuous test since the original probability of any hit in an unexhausted remainder is bounded by $`2R`$ times its density in the limit. Thus first take $`\epsilon`$ small, then take the indicated tests on the selected classes, and finally take $`P`$ sufficiently large. This proves (2).

## 2. Sparse intervals in the same test

Record all sparse winners with

```math
u=v/B,\qquad e=N(v\theta-n)+(a+\lambda)u,\qquad |e|\le1+\lambda
```

as a finite point measure on $`[0,1]\times[-1-\lambda,1+\lambda]`$. These points cover scaled displacements $`r=s-a-\lambda`$ according to

```math
|e+ur|\le1. \tag{3}
```

All sparse hits on (1) are covered by these winner intervals since at a common center the least speed gives the widest interval. The expected total count before testing is bounded, so a joint limiting law exists after further extraction.

In the law of Section 1 the first moment measure and ordered factorial second moment measure of these points are respectively

```math
\rho=\nu(du)\,de/2,\qquad \rho\otimes\rho. \tag{4}
```

To see this use [conditional second moments](../joint-moments/README.md#1-statement) with the [five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint). Rectangles give interval tests on the original errors, translated by $`-(a+\lambda)v/B`$ and empty off the specified speed band. These intervals all lie in a fixed bounded range. Their means converge to the $`\rho`$ masses when the interior speed cuts are continuity points of $`\nu`$. One can work with a countable dense family of such cuts and error cuts, including the outer edges of the whole space. The interior boundaries have no limiting points almost surely by the ordinary one-point estimate on shrinking neighborhoods, and this property persists under absolute continuity. Thus the count laws used by the theorem agree with the counts of the limiting point measure. Ordered pairs distinguish the separate copies at a point of multiplicity greater than one.

For clarity the conditional first moment on this algebra also follows from the pair theorem alone. For one rectangle count $`X`$ of limiting mean $`c`$, include counts $`Y_L`$ on all labels in an error interval of length $`L`$ disjoint from the original error ranges, for each positive integer $`L`$. Under the original limiting law the pair theorem and ordinary means give

```math
\mathbb E[Y_L]=Lm/2,\quad \operatorname{Var}(Y_L)=Lm/2,
  \qquad \mathbb E[X Y_L\mid Z]=cLm/2,
```

where $`Z`$ denotes the unmarked observations. First moments pass to the limit since the second moments at each fixed $`L`$ are bounded. Also $`\mathbb E X^2=c+c^2`$. Consequently $`X Y_L/(Lm/2)\to X`$ in $`L^1`$ by Cauchy–Schwarz, giving $`\mathbb E[X\mid Z]=c`$. Together with the conditional pair identities this gives (4) on the rectangle algebra after any change of density measurable in $`Z`$. Finite measure uniqueness extends (4) to Borel sets.

Except on the structural hit event of (2), (3) covers $`[-\lambda,\lambda]`$ almost surely in this test. Indeed at any fixed rational $`r`$ in the segment the union of the structural hit event and the event of coverage by a sparse point has probability tending to one before the change of law. This follows by (1) of the [main text](README.md#1-the-theorem) and uniform translation. The union is closed in the product of the discrete indicator space and the weak topology on finite point measures, since it asks for mass at least one on a closed set when the indicator is zero. It therefore has probability one in the joint limit. Intersect over the countably many displacements and use closedness of a finite union of intervals. The assertion persists under absolute continuity.

## 3. Charging the segment

Here is the [local span calculation](../clipped-spans/local.md#3-cost-of-an-overlapping-pair). Charge any interval containing the segment as a core. By (4) the expected number of such cores is

```math
\int (1-\lambda u)_+\,d\nu(u)
  =m-b(\lambda).
```

This includes the case $`u=0`$, when (3) either holds everywhere or nowhere. Fixed center and endpoint equalities at positive speeds have probability zero by (4).

If the segment is covered without a core, discard contained intervals, retaining one copy in a tie. A remaining interval covers zero. If one such interval has negative center, take the largest right endpoint among intervals of negative center. This endpoint belongs to $`[0,\lambda)`$, since reaching $`\lambda`$ would give a core. Finiteness forces an interval with positive center to meet the endpoint and extend farther. Reflect if the interval at zero has positive center. Thus there is a pair in left-to-right order with centers $`-y,z`$ and positive radii $`p=1/u,q=1/v`$, where

```math
y\ge(p-\lambda)_+,\qquad z\ge(q-\lambda)_+,
  \qquad |p-q|\le y+z\le p+q.
```

The sum bounds express noncontainment and overlap. For fixed radii the area in $`(y,z)`$ is $`2\min(p,\lambda)\min(q,\lambda)`$. Indeed subtract the two lower bounds. With $`p'=\min(p,\lambda)`$ and $`q'=\min(q,\lambda)`$ the upper sum cutoff becomes $`p'+q'`$ and the positive part of the lower cutoff is $`|p'-q'|`$. Subtract the two triangle areas.

The density from (4) is $`uv/4`$ in these center coordinates relative to $`dy\,dz\,d\nu(u)\,d\nu(v)`$. Integrating over the whole indicated region bounds the expected pair cost by $`b(\lambda)^2/2`$. Adding (2) and the two costs gives

```math
1\le (1+a+2\lambda+2\delta)\sigma_x+\zeta
  +m-b(\lambda)+b(\lambda)^2/2.
```

The quantities $`\sigma_x,m,b(\lambda)`$ are fixed before the test and all further extractions. Send $`\zeta,\delta`$ to zero and $`a`$ down to $`1/x`$ to obtain the [shifted inequality](README.md#2-reduction-and-shifted-inequality).
