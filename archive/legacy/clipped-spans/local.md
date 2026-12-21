# Conditioning on a covered segment

[Main results and proof index](README.md)

We prove the [local span inequality](README.md#2-a-local-span-inequality) with $`(1+\lambda)\sigma<1`$. We use the means, hypotheses and subsequence there.

## 1. A common event

Let $`J`$ be any fixed finite set of positive integers. There is an absolutely continuous test of the ordinary unmarked progression observations under which, with probability at least a constant $`\gamma>0`$ independent of $`J`$, all structural speeds miss throughout

```math
j\theta+[-\lambda,\lambda]/(NB)
  \qquad (j\in J). \tag{1}
```

We use joint limiting laws. More precisely we require absence at $`j\theta`$ in the enlarged scaled error windows $`[-1-\lambda,1+\lambda]`$. This suffices since $`v/B\le1`$ for all structural speeds. Every fixed shift of a time in (1) has the original uniform time law before the change of density, so almost coverage by the full list holds at every rational displacement in (1) simultaneously in the joint limit.

Here are the changes to [the common absence argument](../dilation-mean/mean.md#3-a-common-absence-event-in-the-structural-list). Take the same partition and choose a finite prefix, leaving total density less than $`\epsilon/|J|`$, with $`\epsilon`$ sufficiently small depending on $`\lambda,\sigma`$. On that prefix require integral indices in each comparability class. Pair condition (1) of the main text excludes positive density in a grid $`g[1,O(N)]`$, and polynomial bounds for the full fixed windows follow as there. In dimension one use the short-vector exclusion on the finitely many windows multiplied by the elements of $`J`$ at enlarged radius $`1+\lambda`$. It makes the probability of any such prefix hit arbitrarily small.

In each higher-dimensional class use the [horizontal law](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2), now with vertical spacing $`h`$ in the range

```math
1+\lambda+\delta<h<1+\lambda+2\delta
```

for small fixed $`\delta>0`$. In the horizontal formula $`z=\beta^T x+h n+\vartheta^T k`$ use shears so small that $`|\beta^T x+\vartheta^T k|<\delta/(2\max J)`$ on the original prefix windows. Require $`(\gamma_0^{-1})_{d+1,d+1}`$ to be a unit at all primes through $`P\ge\max J`$, where $`\gamma_0`$ is the finite orientation. Use separate tests on separate classes.

At a hit at $`j\theta`$, divide the column by $`j`$. Its original horizontal and layer indices are integral and its original vertical index has denominator dividing $`j`$. In the local frame $`n\in j^{-1}\mathbb Z`$. Since $`|z|\le(1+\lambda)/j`$, the shear and spacing force $`n=0`$. The unit restriction at **all primes dividing $`j`$** now forces the original vertical index to be integral, also for composite $`j`$. Thus the column is an original hit at $`\theta`$ in the enlarged window. This reasoning passes to joint limits for arbitrary selections by the same compact chart argument as in the common absence proof. The shear inequality can be imposed with a strict extra margin.

The expected unsigned number of the enlarged integral prefix hits at $`\theta`$ in these classes is at most

```math
(1+\lambda+2\delta)\sigma+o_{P\to\infty}(1)
```

by [the unfolding and finite-prime estimate](../progressions/horizontal.md#4-the-finite-prime-calculation). Indeed (9) there introduces the factor $`h`$ and in (13) only the zero term occurs when $`q=1`$. The error on each fixed prefix tends to zero by (12). The signed estimate there counts both signs and is divided by two here.

For the tail apply [the tail argument](../progressions/horizontal.md#5-bounding-all-tails-with-one-test) at each $`j`$ separately to the labels multiplied by $`j`$, with the same enlarged window. In (13) for $`D'=1`$ a window of length $`2(1+\lambda)q/h<2q`$ contains at most $`2q`$ integers. For $`D'>1`$ the length in the integral term changes from $`2`$ to $`2(1+\lambda)`$ and the variation estimate is unchanged. After unfolding, the expected unsigned count is bounded by a constant depending only on $`\lambda`$ times the omitted density, plus an error tending to zero as $`P\to\infty`$ for the fixed prefix, shears and multipliers. This uses $`h\le2+\lambda`$. Multiplying the indices by a fixed $`j`$ preserves disjointness and the summed density bound used there. The extra offsets and one-dimensional tails have the same estimate by uniform translation, and omitted classes use the ordinary law. The countable exhaustion in the original law persists under each of these absolutely continuous tests.

The sum of the error terms and the tail bound over the finitely many multipliers can thus be made arbitrarily small, by taking $`\epsilon,\delta`$ small before fixing the prefix and then $`P`$ large. This proves the claim with $`\gamma=(1-(1+\lambda)\sigma)/2`$.

## 2. A limiting collection of intervals

Use $`J=J_l`$ consisting of all products of the first $`l`$ primes with each exponent from zero through $`l`$. For each fixed positive integer $`q`$, multiplication by $`q`$ loses a proportion tending to zero from these sets, as only fixed widths at the ends of finitely many exponent ranges need be discarded.

Put $`R=2+C\lambda`$. At each $`j\theta`$ record the sparse winners $`v`$ with scaled errors $`e=N(vj\theta-n)\in[-R,R]`$, as a finite point measure on the compact rectangle

```math
(u,e)\in[0,C]\times[-R,R],
  \qquad u=v/B.
```

Here $`n`$ is a numerator and the election is within $`W`$. The closed interval of scaled displacements covered by a point is given by

```math
|e+u s|\le1. \tag{2}
```

At finite $`N`$ the collection includes all winners that can contribute on $`|s|\le\lambda`$. At each fixed $`l`$ and all $`j\in J_l`$, take limits in $`N`$ jointly with the structural hit indicators and observations of §1. The first moment bound gives tightness of the finite point measures. At each rational $`s`$ in the segment, the event that some point covers $`s`$ is closed under weak convergence of finite point measures by compactness. The union of this event with the event of an enlarged structural hit at $`j\theta`$ has limiting probability one, by (1) and almost coverage. Thus on the common absence event, (2) covers the entire segment, by density and closedness. This remains true in the test probability.

Condition the test probability on the common event, choose $`j`$ uniformly in $`J_l`$ independently, and retain its point measure. As $`l\to\infty`$ these laws have a further weak limit on finite point measures. In this limit the segment is still covered, and the first moment measure and the ordered second factorial moment measure are bounded above respectively by

```math
\rho=\nu(du)\,de/2,\qquad \rho\otimes\rho. \tag{3}
```

Here ordered pairs of different points use separate copies if there is multiplicity.

To prove this, first use half-open rectangles with speed cuts at continuity points of $`\nu`$, always allowing the boundary of the full space. Their counts are interval tests with empty intervals off the indicated speed band. The unconditional mean in the $`N`$ limit equals $`\rho`$ of the rectangle. Boundary points of an error cut, or speed cut of zero limiting mass, have zero limiting probability of a hit by the ordinary one-point estimate and then absolute continuity. One can include all the rectangle counts in the extractions using countably many dense cuts. For a product of two such rectangles use distinct ordered pairs. The [dilation averages](../dilation-groups/README.md#1-theorem) give convergence of the two expectations under the conditioned laws to the values displayed in (3). Indeed the averages converge in $`L^1`$ in the test probabilities, and the common conditioning events have probability at least $`\gamma`$. The tests and ordinary observations there are allowed to depend on $`l`$. This gives tightness from the total first moments. By uniform approximation with simple functions and the total expectation bounds, it gives convergence of the corresponding integrals in expectation for continuous functions of one and two points.

For nonnegative continuous functions these estimates give the asserted upper bounds in the further limit, by lower semicontinuity or truncation. For pairs use continuity of the distinct-pair sum, which is the product-measure integral minus the diagonal integral. The bounds extend to Borel sets by finite measure comparison. Coverage persists as in the first limit.

## 3. Cost of an overlapping pair

For $`u=0`$, (2) gives the whole line if $`|e|\le1`$, and otherwise nothing. Charge a whole-line interval as a core. Its cost in (3) integrates to $`\nu(\{0\})`$. At positive $`u`$ write $`a=1/u`$. The center is $`-e/u`$ and the radius is $`a`$. The expected number of cores covering zero, including the whole-line intervals, is at most

```math
\int (1-\lambda u)_+\,d\nu(u)=m-b(\lambda).
```

Null equalities involving a single center or endpoint at a specified position can be ignored by (3).

Suppose zero lies in no core. Discard contained intervals, keeping one of any repetitions. There is a remaining interval covering zero. If one has negative center, take the largest right endpoint among all remaining intervals with negative centers. This endpoint is at least zero and strictly below $`\lambda`$, since reaching $`\lambda`$ would put zero in its core. Some remaining interval with positive center must cover the endpoint and extend farther, since we have a finite closed cover of the segment. If the interval covering zero had positive center, use the reflected argument. We have proved the existence of an ordered pair with centers $`-x,y`$ and radii $`a,c`$ in this order, with $`x,y\ge0`$ and

```math
x\ge(a-\lambda)_+,\qquad y\ge(c-\lambda)_+,\qquad
|a-c|\le x+y\le a+c. \tag{4}
```

Here the last two bounds come from noncontainment and overlap.

For fixed $`a,c`$, put $`a'=\min(a,\lambda)`$ and $`c'=\min(c,\lambda)`$. The area in $`(x,y)`$ in (4) is

```math
\tfrac12\big((a'+c')^2-|a'-c'|^2\big)=2a'c'.
```

Indeed translate each variable by its lower bound. The upper sum cutoff becomes $`a'+c'`$ and the positive part of the lower cutoff is $`|a'-c'|`$, as can be checked with $`a\ge c`$ by separating $`\lambda\le c`$, $`c<\lambda\le a`$ and $`a<\lambda`$.

With $`u=1/a`$ and $`v=1/c`$, changing from errors to centers in the product bound (3) gives density $`uv/4`$ relative to $`dx\,dy\,d\nu(u)\,d\nu(v)`$. Extending the integration to the entire region (4) gives expected cost at most

```math
\tfrac12 \iint \min(1,\lambda u)\min(1,\lambda v)
\,d\nu(u)\,d\nu(v)=b(\lambda)^2/2.
```

Every configuration has either a core or such a pair, so adding the bounds proves the local span inequality.
