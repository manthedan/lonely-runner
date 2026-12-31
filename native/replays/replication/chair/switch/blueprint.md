# One arithmetic contact per choice gives an exact graph cut

Research draft, 31 December 2026. [Even gaps](even.md) gives an asymptotic solution. [Checks and sources](sources.md) describe the comparison with the existing grid formula and the classical graph construction.

## X1. Statement

Let $`\mathcal D`$ be a nonempty set of positive depths $`d\le L`$. Start with the speeds $`1,\ldots,N-1`$, omit $`q_d=N-d`$ for every $`d\in\mathcal D`$, and for each d insert **either** $`a q_d`$ **or** $`b q_d`$, where $`2\le a<b=T`$ are common integers. Require $`3TL<N-L`$. There is no bound on T besides this one. All lists have $`N-1`$ distinct positive speeds since a speed $`t q_d`$ lies strictly between $`(t-1)N`$ and $`tN`$. Multiplying the whole list by any common positive integer leaves its length unchanged.

For the subset S receiving multiplier b let $`p(S)`$ be the length of times with $`\|v x\|>1/N`$ for every resulting speed. We claim the following.

1. When the omitted indices share a divisor $`G>1`$, there is a directed graph on $`\mathcal D`$ and two extra vertices s and t with **nonnegative rational capacities** such that $`p(S)`$ equals the cut capacity from $`\{s\}\cup S`$ to its complement for *every* S. Thus a single minimum cut minimizes the actual length. All assignments have a strict time iff there is a positive-capacity path from s to t.
2. Without any common factor, the exact length is still a sum of weighted conditions each involving at most four choices. Degree four and failure of the directed-cut formula both occur on infinite families with just $`a=2,b=3`$.

Before scaling, every list has a closed time at $`1/N`$ because $`0<td<N`$. After multiplying by Q, use $`1/(QN)`$. Zero strict length is compatible with this fact. The result concerns optimizing length and cannot disprove ordinary loneliness.

## X2. A cell decomposition independent of the final choices

Discard finitely many endpoints. Write $`\mathcal H=\{q_d:d\in\mathcal D\}`$. On the part of the circle clearing all unchanged speeds, some speed q in $`\mathcal H`$ has $`\|qx\|<1/N`$ by spacing of the N points $`0,x,\ldots,(N-1)x`$. Its nearest fraction is reduced, since every smaller denominator obtained by reducing is below $`N/2`$ and retained. For a positive error put $`x=(h+y/N)/q,\ q=N-d,\ 0<y<1`$. Let $`F\in[d,N)`$ be the unique integer with $`hF=-1\bmod q`$. Thus F runs once over all units in that interval.

A different original speed $`v<N`$ can fail only with the integer residual $`vh-qj'=-1`$, as $`vy<N`$, and $`q>N/2`$. It must satisfy $`v\equiv F\bmod q,\ vy\ge d`$. Only F can do this, since $`F-q<d`$. If F hits, its error is negative. There can never be two original hits of the same sign on the surviving domain.

* In the interval $`0<y<d/F`$ only q fails among the original speeds. Use weight $`2/(Nq)`$ in y by reflection.
* For $`d/F<y<1`$, keep the interval only if $`F\in\mathcal H`$. There are now two original hits. Use weight $`1/(Nq)`$, since the hit with positive error specifies the unique orientation. The reflected interval occurs when the ordered roles are reversed.

These intervals cover the entire unchanged-speed success set up to boundaries, with the stated multiplicities. In either case discard $`y\le1/T`$ because both choices at d fail there. In the first case only $`F<Td`$ remains, in the second only the indicated other omitted indices occur.

## X3. Why each multiplier can have at most two active labels

At a surviving parameter y define $`\Delta=F`$ on the first type of interval, and $`\Delta=F-q`$ on the second. Thus $`\Delta\ne0`$ is coprime to q, and

```math
B(y)=(N-\Delta y)/q>1.
```

For the second type this follows from $`\Delta=d-d'<d`$ when $`F=N-d'`$.

Fix a multiplier $`u\in\{a,b\}`$. A hit by $`u(N-e)`$, $`e\in\mathcal D`$, requires an integer j satisfying

```math
|u(N-e)y-Nj|\le q,\qquad j\Delta\equiv u(d-e)\pmod q.
```

The congruence follows by multiplying $`u(N-e)h\equiv-j\bmod q`$ by F. The interval condition gives $`0\le j\le u`$. In fact the congruence is an **equality**. On the single-hit interval $`jF\le u y F+F<2TL`$, and on the two-hit interval $`j|\Delta|\le TL`$. Since $`3TL<q`$, the claim follows in both cases.

Conversely these two conditions suffice. Substitution gives the exact test

```math
j\Delta=u(d-e),\qquad |uy-j B(y)|\le1. \tag{X}
```

For a fixed multiplier and a fixed j there is at most one e. Since $`B(y)>1`$, at most two consecutive integer j can occur. With a common divisor G of the omitted indices, $`\Delta`$ is prime to G and $`G\mid d-e`$, so $`G\mid j`$. In this case at most **one** j can occur. Also the two-hit intervals of X2 are then empty since distinct holes cannot be coprime.

## X4. Construct the capacities

Subdivide at the finitely many exact endpoints of (X). An interval has rational weight $`\lambda`$ given by its y-length times the factor in X2. Write A for the depths hit under multiplier a and B for those hit under b, calculated using (X) whether or not that choice is finally made. Its contribution is exactly

```math
\lambda\,\mathbf1_{A\subseteq S,\ B\cap S=\varnothing}.
```

It is zero when $`A\cap B\ne\varnothing`$. In the general case this gives the four-choice formula. In the common-divisor case make an arc of capacity $`\lambda`$ from the sole element of A (or s when empty) to the sole element of B (or t when empty). Sum parallel capacities. The arc contributes precisely when it crosses the directed cut. Every such cut arises from a choice S. If there is no positive path, take the set reachable from s via positive arcs for capacity zero. If a path exists every cut crosses one of its positive arcs, proving X1.

This construction uses at most $`\sum_d(Td+|\mathcal D|)`$ intervals before the final subdivisions. For each of those and each candidate $`(u,e)`$, division by $`\Delta`$ gives at most one j and then at most two additional breakpoints. It is polynomial in the displayed size parameters. No claim about polynomial bit complexity for succinct input with exponentially large T or L is needed.

## X5. Boundaries on actual races

For $`a=2,b=3,\ \mathcal D=\{1,2\},\ N>20`$, let $`\partial_{12}p=p(\{1,2\})+p(\varnothing)-p(\{1\})-p(\{2\})`$. Then

```math
\partial_{12}p=
  \frac{\mathbf1_{2\nmid N-2}-\mathbf1_{3\nmid N-2}}{3N(N-2)}.
```

The two-hit intervals contribute no mixed term. There is no intermediate depth, and in the interval starting at q the surviving range is from $`1/u_d`$ to $`(N-q/u_{d'})/q_{d'}`$, where $`u_e`$ is the chosen multiplier. Its length is positive and additively separated. On the single-hit intervals of depth two the change at depth two opens $`1/3<y<1/2`$ wherever $`d/F\ge1/2`$, possibly a shorter interval otherwise. Depth one can affect this only at $`F=2`$ with multiplier 2, or $`F=3`$ with multiplier 3, by (X). It blocks the full new interval in each case, when coprime. The reverse interaction cannot occur on a single-hit interval. This gives the formula. At $`N\equiv5\bmod6`$ the sign is positive. Ordinary directed-cut functions in these membership variables have nonpositive mixed differences, as is immediate from an individual arc. This is an obstruction to that exact representation.

For degree four take $`6\mid N,\ N\ge60,\ \mathcal D=\{1,2,3,5\}`$. In the single-hit interval at $`d=5,F=6`$, take y near $`5/12`$. Formula (X) hits $`5,2`$ under doubling and $`3,1`$ under tripling. All four choices occur in one nonzero contribution. Every degree-four coefficient from X4 is positive, because a contribution involving four distinct variables has two positive and two complemented indicators. Hence the multilinear expansion really has degree four.

## X6. Connection to the original copy question

The relevant cost is how many labels can obstruct *the same time* under a common operation. Congruence and separation allow at most one per operation in the common-divisor case. This is why a probability of avoiding the whole list becomes a directed edge of a graph. No averaging or independence assumption is involved. With more than two allowed operations, (X) still gives at most one active label per common operation under the same bound with T the largest choice. X4 does not then imply a binary minimum-cut solution.
