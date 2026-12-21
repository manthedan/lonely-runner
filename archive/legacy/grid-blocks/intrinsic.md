# Using only pair heights of the original speeds

[Theorems](README.md) · [Verifying the large-pair test](steps.md) · [Passing to the cover](cover.md)

We prove Theorem 2 of the main article. We work in its limit case with $`\xi`$ tending to zero and with any almost-covering sublist. The two conditions on degrees and triangles are tested on the original list $`V`$ with its original parameter $`N`$.

## 1. From neighbors to grids

Join two labels when their reduced pair height $`H`$ is at most $`N^{1+\xi}`$. Discard the $`o(N)`$ labels violating the degree condition from the sublist. We can choose $`N^{o(1)}`$ anchors in the **original** list so that every remaining label has some anchor as a neighbor. Indeed sample $`\lceil3N^\xi\log N\rceil`$ times independently with replacement. The chance of missing the neighborhood of one such label is at most $`N^{-3}`$.

Use [the fixed-height theorem](../fixed-height/README.md) to pass to a sublist still almost covering in $`G[N^C]`$, with $`C`$ absolute. Divide this sublist by $`G`$. The anchors need not be multiples of $`G`$, and may originally have arbitrarily large height. For an anchor $`v`$ with a surviving neighbor $`Gy`$, write $`v/G=u/d`$ in lowest terms. Then

```math
H(v,Gy)=\frac{\max(u,d y)}{\gcd(u,y)}
  \le N^{1+\xi},
```

so $`u\le N^{C+1+\xi}`$. Each normalized neighbor $`y`$ lies on the grid of step $`\gcd(u,y)`$ and length $`N^{1+\xi}`$. There are only $`N^{o(1)}`$ possible steps per anchor by the divisor bound. Assign each normalized label to one of these grids, combining equal steps.

## 2. The exceptional range of steps

Use [the same presentations](cover.md#2-fixed-presentations-in-the-many-grid-problem) on this polynomially bounded family. Their construction did not require (12). Every raw box in the mixed test has step $`a_*`$ within subpower ratio height of **all** the steps carrying the $`\gg N`$ retained labels in the proof of that construction, after its small deletion. Keep these retained labels for comparison, at their original assignments on the normalized list.

Use the calculation of [Steps](steps.md) on the two score tests from [the reduction](cover.md#1-what-is-needed-at-arbitrary-heights). That calculation goes through without (12) except where the two mixing ranges are used. Take $`0<\tau<\min(.01,\eta/20)`$, where $`\eta`$ is the band parameter of Theorem 2. The remaining products to handle have steps, after division by the triple gcd and sorting, satisfying

```math
N^{1-\tau}<x<N^{1+\tau},\qquad x/y<D,\qquad
\max(\gcd(x,y),\gcd(x,z),\gcd(y,z))<D
\tag{17}
```

with $`D=N^{o(1)}`$ from [Steps §2](steps.md#2-the-two-mixing-ranges). Above or below the indicated interval for $`x`$ the same arguments apply with $`\tau`$ as the fixed margin. In (17) every pair of steps has ratio height in $`[N^{1-2\tau},N^{1+2\tau}]`$ eventually.

Write $`v=a u`$, $`w=b u'`$ at the original normalized assignments. Condition (14) of [Steps](steps.md#1-step-condition) holds after deletion of $`o(N)`$ labels, also on the retained labels for comparison. We may impose it for the original indices before any fixed dilation and include all original steps when bounding cross gcds. Outside $`o(N^2)`$ ordered pairs we have $`\gcd(u,u')\le N^{o(1)}`$, by summing $`(N^{1+o(1)}/d)^2`$ over large divisors $`d`$ for each pair of grids.

In fact the exceptional count in the second position is $`o(N)`$ uniformly for each fixed first label. For any fixed $`\epsilon>0`$ use at most $`\tau(u)`$ divisors $`d>N^\epsilon`$ of $`u`$, with at most $`N^{1-\epsilon+o(1)}`$ multiples in each other grid's indices. Then take $`\epsilon`$ to zero sufficiently slowly. Here $`\tau(u)`$ denotes the divisor count.

On the remaining pairs we have

```math
H(v,w)=N^{1+o(1)} H(a,b).
\tag{18}
```

Indeed $`\gcd(v,w)`$ lies between $`\gcd(a,b)`$ and $`\gcd(a,b)\gcd(a,u')\gcd(b,u)\gcd(u,u')`$. The larger speed is $`N^{1+o(1)}`$ times the larger step. These assertions concern the speeds before any fixed dilation used in a test.

## 3. Eliminating the exceptional products

On the original list form the graph joining distinct labels when

```math
N^{2-\eta}\le H(v,w)\le N^{2+\eta}.
```

The normalized sublist inherits this graph because the height is unchanged by common scaling. The graph has $`o(N^3)`$ triangles by hypothesis. By the [triangle removal lemma of Ruzsa and Szemerédi](https://www.its.caltech.edu/~dconlon/RemSurvey.pdf#page=1), deleting $`o(N^2)`$ edges makes it triangle-free, padding with isolated vertices to size $`N`$ as necessary.

In the sparse test every triple from (17) away from the exceptional pairs of (18) gives a triangle. Each such triple therefore uses a deleted edge. All these contributions cost $`o(1)`$ by the pair cap and distinct-center bound on each of the three pairs.

In the mixed test take just the two actual sparse labels of a product from (17). Ignore exceptional pairs of (18) at cost $`o(1)`$. The corresponding labels in the original graph are joined. Each such edge lies in $`\gg N`$ triangles. Indeed take a third vertex among the retained labels of Section 2. Its assigned step has ratio height $`N^{o(1)}`$ with $`a_*`$, so its ratio height with either sparse step is in $`[N^{1-3\tau},N^{1+3\tau}]`$ for large $`N`$ by submultiplicativity in both directions. By the uniform exception estimate for (18), all but $`o(N)`$ of the retained labels therefore give a triangle. There are only $`o(N^2)`$ such sparse edges by the total triangle count. Their contribution is again $`o(1)`$ by the pair cap. This use of the actual selected labels does not presume that an arbitrary raw test column belongs to the original list.

We have verified the large-pair test. The [covering reduction](cover.md#1-what-is-needed-at-arbitrary-heights) gives the single-grid conclusion for the normalized sublist. Scale the grid back. This proves the limit case, and [the absolute-constant argument](cover.md#4-absolute-constants-and-simultaneous-sublists) proves Theorem 2.
