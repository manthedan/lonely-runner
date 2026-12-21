# Repeated sampling of line-closed sets

[Results](README.md) · [Ternary charts](charts.md) · [Arithmetic application](samples.md)

We isolate the combinatorial step, which works with any one fixed finite field. On a finite set $`E`$ take a symmetric family of ordered triples of different elements, called triangles. Assume at most $`B`$ completions per ordered pair for a fixed $`B\ge1`$. Write $`\Theta(U)`$ for the number of ordered triangles in $`U\subseteq E`$. A chart is a subset $`C\subseteq E`$ such that

* any two members of a triangle in $`C`$ force its third member into $`C`$,
* there is an assignment of distinct projective points over the fixed field $`\mathbb F_q`$ to $`C`$ giving exactly its triangles as ordered collinear triples.

A prime $`p`$ below always belongs to the set $`\mathcal P`$ for the characteristic of $`\mathbb F_q`$ in [the index obstruction](../panel-fourier/primes.md). Write $`[b_p]_Y`$ for the normalized average with weights $`1/p`$ through $`Y`$, as in [the sampling theorem](../panel-fourier/fourier.md#1-a-sampling-theorem).

## 1. Assumptions and conclusion

Consider random finite systems as above, indexed by a sequence $`R\to\infty`$. Suppose every point $`x\in E`$ belongs to some chart $`C(x)`$ containing every other point in a triangle with $`x`$. Suppose there are sampled sets $`Z_p\subseteq E`$. For a finite product $`m`$ of distinct primes in $`\mathcal P`$ put

```math
S_m=\bigcap_{p\mid m} Z_p,\qquad S_1=E.
```

For every fixed $`m`$ assume, with $`\mu>0`$ fixed,

```math
\frac{|S_m|}{R/m}\longrightarrow\mu
  \quad\text{in }L^2. \tag{3}
```

There need be no independence conditional on the system.

**Sampling lemma.** The following two conditions cannot hold together for any $`\tau>0`$ and finite $`D\ge0`$.

```math
\begin{aligned}
  \liminf_{R\to\infty} (m/R)^2\mathbb E\Theta(S_m)
  &\ge \tau-D\delta_m,\\
  \delta_1&=0,\quad \delta_m\ge0,\quad
    \delta_{mp}\le\delta_m+m\delta_p\quad(p\nmid m),\quad
    [\delta_p]_Y\longrightarrow0.
\end{aligned} \tag{4}
```

All $`\delta_m`$ are deterministic. The statement concerns each fixed product before increasing the primes or the number of steps.

## 2. A chart with many triangles

First consider a deterministic subset $`S`$ of size $`n`$ with at least $`\lambda n^2`$ ordered triangles, for a fixed $`\lambda>0`$. In $`S`$ form the graph joining the pairs belonging to these triangles. Each undirected edge is in at most $`B`$ of the original unordered triangles. Thus at least $`\lambda n^2/(6B)`$ edges must be deleted to make the graph triangle-free. The [triangle removal lemma](https://www.its.caltech.edu/~dconlon/RemSurvey.pdf#page=1) gives at least $`\gamma n^3`$ ordered graph triangles for some $`\gamma=\gamma(\lambda,B)>0`$ and all large $`n`$.

For one point $`x`$ there are at least $`\gamma n^2`$ ordered graph triangles $`x,y,z`$. Both $`y,z`$ belong to $`C(x)`$, and the edge $`yz`$ lies on an original triangle with a third member in $`S`$. This member must also belong to $`C(x)`$. Using the pair $`y,z`$ in its given order shows that $`\Theta(S\cap C(x))\ge\gamma n^2`$.

It follows that whenever $`\tau-D\delta_m\ge\tau/2`$, one can choose a chart $`C`$ on the full system so that

```math
\liminf_{R\to\infty} (m/R)^2\mathbb E\Theta(S_m\cap C)
  \ge b>0, \tag{5}
```

with $`b`$ independent of $`m`$. Indeed take a maximizing chart, using the empty chart if the system is empty. The scaled sizes in (3) concentrate, and their squares are uniformly integrable. Restrict $`|S_m|/(R/m)`$ to $`[\mu/2,2\mu]`$ at negligible cost to the scaled triangle expectation by $`\Theta(S_m)\le B|S_m|^2`$. The lower bound $`\tau/2`$ gives probability bounded below uniformly in the limit of $`\Theta(S_m)\ge(\tau/4)(R/m)^2`$ on this size event. Apply the deterministic argument there with $`\lambda=\tau/(16\mu^2)`$. Choices of charts can be made measurably by finite enumeration.

## 3. Keeping old charts

At a current product $`m`$ keep a fixed finite list $`C_1,\ldots,C_j`$ of charts, possibly random and chosen using earlier samples. Define

```math
\begin{aligned}
  F_m&=(m/R)^2\sum_{i\le j}\Theta(S_m\cap C_i),\\
  U_m&=(m/R)^2\left|\bigcup_{i\le j}(S_m\cap C_i)^2\right|.
\end{aligned}
```

Both expressions depend on $`R`$. Take a further subsequence so their means converge for $`m`$ and for every $`mp`$ with $`p\nmid m`$, denoting these limits by $`f_m,u_m`$ and $`f_{mp},u_{mp}`$. In averages omitting $`p\mid m`$ does not affect the limit. Then

```math
\limsup_{Y\to\infty}[f_{mp}]_Y\le(1-\epsilon)f_m,
  \qquad [|u_{mp}-u_m|]_Y\longrightarrow0, \tag{6}
```

with $`\epsilon>0`$ from the sampling theorem.

Here are details justifying the use of the deterministic estimates with random charts. At each $`R`$ keep all the cardinalities and triangle counts involved, divided by $`R/m`$ for sizes and by $`(R/m)^2`$ for triangle counts, including the data of $`S_m`$ and all $`S_{mp},S_{mpr}`$ for distinct new primes. Include sizes of intersections with any of the finitely many intersections of old charts. On further extraction these countably many coordinates have a joint distributional limit by tightness. At each fixed index expectations, including the squared sizes, pass to the limit by (3). Almost every point of this limit law is realized by a deterministic sequence of configurations with converging displayed coordinates. Indeed at any point in its support one can use successive finite-coordinate neighborhoods of positive probability and weak convergence, as in [the sampling application](../panel-fourier/samples.md#3-applying-the-sampling-theorem). The size limits in (3) hold simultaneously there.

For each chart $`C_i`$ represent $`S_m\cap C_i`$ by projective points, and assign every point of $`S_m\setminus C_i`$ a separate new basis vector outside that representation. The collinear triples on $`S_m`$ are then exactly the triangles in $`S_m\cap C_i`$. This device keeps the samples on all of $`S_m`$ when invoking the Fourier theorem. Replace every projective point by its $`q-1`$ nonzero scalar representatives, and use all representatives of the sampled points in $`S_{mp}`$. The size conditions (2) of [the sampling theorem](../panel-fourier/fourier.md#1-a-sampling-theorem) hold with scale $`R/m`$ and $`d=(q-1)\mu`$ by (3), including the pair intersections. The conversion to additive triples contributes a factor $`q-1`$ and negligible diagonal as in [the projective count](../panel-fourier/samples.md#3-applying-the-sampling-theorem). Thus the first assertion of (6) follows pointwise for the limiting coordinates, then in expectation by upper Fatou and the bound $`jB\mu^2`$ on each normalized limiting sum.

For the second assertion of (6), use inclusion-exclusion on the union of squares. The intersection of such squares is the square of the corresponding intersection. For each intersection $`C'`$ of old charts use the Bessel estimate (4) of [the sampling theorem](../panel-fourier/fourier.md#1-a-sampling-theorem), on the original points of $`S_m`$ with test $`1_{C'}`$. It gives convergence in prime average of the absolute difference between the limiting normalized size of $`S_m\cap C'`$ and $`p`$ times the limiting size of $`S_{mp}\cap C'`$ in the same units. Both are bounded by $`\mu`$, so the assertion holds also for their squares. Sum over the finitely many intersections and pass to expectations to obtain (6).

## 4. Accumulation of covered area

Whenever $`f_m>b/2`$ use (6) to choose a prime $`p\nmid m`$ with

```math
f_{mp}\le(1-\epsilon)f_m+\epsilon b/8.
```

At the same time one can make $`|u_{mp}-u_m|`$ and $`m\delta_p`$ smaller than any prescribed positive bounds, since their means tend to zero and the first estimate allows fixed slack. In detail, deleting a prime set of relative weight tending to zero does not affect the upper bound for the average of the bounded $`f_{mp}`$. Replace $`m`$ by $`mp`$, keeping all old charts. Each such step decreases $`f_m`$ by at least $`3\epsilon b/8`$. Thus after finitely many steps we have $`f_m\le b/2`$.

Start with $`m=1`$ and no charts. Throughout all the steps take the error bounds for $`m\delta_p`$ summable with sum below $`\tau/(2(D+1))`$, and for the absolute area changes summable with sum below one. Thus (4) continues to give the hypothesis of (5). Whenever $`f_m\le b/2`$, add a chart $`C`$ given by (5), passing to a further subsequence for the new means. The gain in $`u_m`$ is at least $`b/(2B)`$. Indeed every triangle in $`S_m\cap C`$ whose first two points are in the old union of squares lies entirely in some old chart by line closure. All other triangles there cost at most $`B`$ per newly covered ordered pair. Hence the gain is at least the lower bound (5) less $`f_m`$, divided by $`B`$.

Repeat the procedure. The area $`u_m`$ never exceeds $`\mu^2`$ by (3), but finitely many additions already force it above that bound, even after allowing total area error one. All choices and further subsequences are finite at this contradiction. This proves the sampling lemma.
