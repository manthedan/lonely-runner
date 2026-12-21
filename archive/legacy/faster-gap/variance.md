# The equality case and the variance of window counts

[Main results and proof index](README.md)

## 1. Concentration in speed

Suppose the equality case of [Spans §3](spans.md#3-the-cost-of-the-overlap-test) occurs. Write $`d_v=2z_v`$ for the shortened lengths. Under the conditional law on $`F`$ the count $`X`$ has mean tending to $`1/2`$ and

```math
\mathbb E_F(X-1)_+\to0. \tag{8}
```

The masses $`v\alpha_v d_v`$ sum to $`1/2+o(1)`$.

Up to choice of a varying scale $`A`$, these masses are tight in $`v/A\in(0,\infty)`$. Otherwise take a weighted median and pass to a subsequence with two parts of mass bounded below, separated by a speed ratio tending to infinity. Indeed failure of tightness gives positive mass arbitrarily far either above or below the median on such a sequence, and the opposite half gives the other part. Let $`X_1,X_2`$ refer to the lower and upper parts. By the first moment and (8), the event $`F\cap\{X_1>0\}`$ has measure bounded below. Its number of boundary points is $`o(N\min Y_2)`$ since the lower part adds at most $`2N\max Y_1`$. Small-boundary averaging on the upper part gives

```math
\liminf\mathbb E_F 1_{\{X_1>0\}} X_2>0.
```

The product is bounded by $`(X-1)_+`$, contradicting (8).

## 2. A process on one real scale

Take $`A`$ to be the median. For each label with $`d_v>0`$ use the mark

```math
x=v/A,\qquad r=NA d_v\le 2/x.
```

Use marks in $`(0,\infty)^2`$. At time $`t`$ sampled on $`F`$, put a point at $`y=NA(n/v-t)`$ with this mark for each retained center, using all periodic lifts.

Pass to a vague limit $`\lambda`$ of the mark measures

```math
\sum_{v:d_v>0}\frac{v\alpha_v}{NA}
\delta_{(x,r)}.
```

They have bounded mass on each compact set. Moreover

```math
\int r\,d\lambda=1/2. \tag{9}
```

Indeed the $`r`$-weighted measures are tight in $`x`$ by §1, and for $`x\le K`$ the unweighted mass is at most $`K`$. Thus little $`r`$-weighted mass is lost at $`r=0`$, and $`r`$ is bounded above when $`x`$ is bounded below.

Along a further subsequence the point processes converge in law on compact windows to a stationary locally finite point process, with intensity $`dy\,d\lambda`$. Its ordered factorial pair measure is at most the square of this intensity measure. Here are the details.

* On compact mark sets, counting in a fixed bounded time window uses a fixed bounded range of the scaled errors, since $`N(vt-n)=-xy`$. The first-moment formula gives convergence of mean counts on boxes with null boundaries, including convergence on compactly supported continuous tests by approximation. Second moments on each such box are bounded by (4) and the first moment. Thus the laws are tight for vague convergence by exhaustion and Markov's inequality, and the first moments pass to the limit by uniform integrability. Explicitly, counts bounded on each member of a compact exhaustion give relative compactness by diagonal extraction of finite point lists on successively larger windows. The probability of satisfying such bounds can be made arbitrarily close to one.
* The conditional time law changes in total variation by $`o(1)`$ under any fixed translation in $`y`$, since $`\#\partial F=o(NA)`$ and $`|F|\ge p_0`$. This proves stationarity.

* For the pair bound use (4) on the two time intervals, with mark restrictions included via the labels. The change of variables gives the product of the asserted intensities. Two periodic lifts of a single center cannot both be in a fixed time window for large $`N`$. Pass to the limit with bounded truncations of the nonnegative pair counts, then exhaust. This proves domination on product boxes and hence as measures. There are no coincident times by this domination, exhausting also the marks.

In the limit the open intervals of lengths $`r`$ centered at the points are disjoint almost surely. In fact the count covering zero is at most one by (8), first on compact windows by convergence, then on the full space by exhaustion. The event of two such strictly covering points is open under vague convergence. Use stationarity and countably many rational locations. Consequently the pair measure vanishes on

```math
|y-y'|<(r+r')/2. \tag{10}
```

## 3. Variance forces equal lengths

For any bounded nonnegative weight $`f`$ on a compact mark set, consider the sum of its values on points in $`[0,T]`$. Its variance is nonnegative. Use the product upper bound for pairs, subtracting the entire region (10) where there are none. For $`T`$ above the largest length in use this gives

```math
0\le T\int f^2\,d\lambda
  -\iint f f'\left(T(r+r')-\frac{(r+r')^2}{4}\right)
d\lambda\,d\lambda'.
```

Divide by $`T`$ and let it tend to infinity. Thus

```math
2\int f\,d\lambda\int rf\,d\lambda\le\int f^2\,d\lambda. \tag{11}
```

On any such compact mark set write $`a,b,c`$ for the integrals there of $`1,r,r^2`$. For $`a>0`$ apply (11) with $`f=1/\sqrt a+r/\sqrt c`$ on that set and zero elsewhere, obtaining

```math
b+\sqrt{ac}\le1.
```

Exhaust the marks. By (9) we have $`b\to1/2`$. Both other integrals therefore have finite positive limits, and Cauchy–Schwarz forces equality on the full mark space. Hence $`r`$ is a single positive constant almost everywhere. Project the process to the time axis and rescale locations by its total mark intensity. The new process has intensity one, minimum spacing at least $`1/2`$, and pair measure bounded above by Lebesgue measure on the plane.

## 4. Half-integer windows

No stationary point process can have these three properties. For a window of length $`T\ge1/2`$ write $`C_T`$ for its count. By the forbidden diagonal strip its second factorial moment is at most $`(T-1/2)^2`$, so

```math
\operatorname{Var}(C_T)\le1/4.
```

At $`T=j+1/2`$ the mean is $`j+1/2`$. Every integer-valued count of that mean has variance at least $`1/4`$, with equality only on $`\{j,j+1\}`$ by taking the expectation of $`(C_T-j)(C_T-j-1)`$. Apply this simultaneously for all nonnegative integers $`j`$ and rational window starts. Almost surely the points are unbounded in both directions, already by the lower bound on counts at length $`3/2`$.

Write the locations in increasing order as $`y_i`$, indexed by the integers. For each $`m\ge1`$,

```math
m-1/2\le y_{i+m}-y_i\le m+1/2.
```

If the lower bound fails, a rational-start window of length $`m-1/2`$ contains $`m+1`$ points. If the upper bound fails, a rational-start window of length $`m+1/2`$ strictly between the two points contains at most $`m-1`$ points. Thus all $`y_i-i`$ lie in a single interval of length $`1/2`$, and all locations modulo one lie on a single closed arc of length $`1/2`$.

Partition the unit circle into eight equal half-open arcs. For each arc count the points in $`[0,80)`$ whose residues belong to it. The mean is ten and the variance at most ten by the pair upper bound, so the probability of zero is at most $`1/10`$. With positive probability all eight arcs occur, contradicting confinement to a semicircle. This rules out (8) and finishes the proof.
