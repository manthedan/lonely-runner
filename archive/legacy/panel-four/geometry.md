# From a quadrangle to many new points

[Main result](README.md) · [Adding intersections](../panel-completion/stars.md) · [Levels and finite lists](levels.md)

## 1. Incidence hypotheses

Start with a countable simple matroid $`W_0`$ with a probability space and one event $`A_x`$ per point, such that for $`q>1`$,

```math
\Pr\Big(\bigcap_{x\in S} A_x\Big)=q^{-r(S)}
  \qquad(S\text{ finite}). \tag{G1}
```

Use a total preorder on its points, writing $`\le`$ for the comparison of levels. Some of these levels are designated **frequent**. We use two hypotheses on the order.

* Every tied level is frequent, meaning any level occupied by at least two points.
* The minimum in any circuit is tied.

In particular these assertions concern the old points only. The other hypothesis below concerns extensions. A line is the closure of a pair of distinct points, and two different lines are coplanar when their union has rank three. A line is **rich** when it contains at least three points.

Use the six successive extensions $`W_1,\ldots,W_6`$ in §2. Each contains the preceding matroid as a restriction. The third hypothesis is as follows.

* At every step $`j<6`$, let $`x,y\in W_0`$ be distinct with the smaller of their levels frequent. If $`z\in W_0`$ gives an independent triple, every line of $`W_j`$ in the plane of $`x,y,z`$ meets the line $`xy`$ in $`W_{j+1}`$.

The phrase "in $`W_{j+1}`$" allows a new point on both lines. We shall deduce the third hypothesis by ruling out finite lists of independent third points.

**Proposition.** If two disjoint lines in $`W_0`$ are coplanar, then for arbitrarily large $`n`$ the matroid $`W_6`$ has a finite restriction of rank $`n`$ and size $`\gg n^3`$. Consequently $`q`$ is a prime power, by the [growth bound (10)](../divisibility-panels/growth.md#1-a-minor-closed-class).

## 2. The extension procedure

Each step preserves (G1) and adds at most countably many points. The following properties suffice.

1. For each line $`L`$ of $`W_j`$, only finitely many lines of $`W_j`$ coplanar with $`L`$ still miss $`L`$ in $`W_{j+1}`$.
2. An intersection added for disjoint coplanar lines $`L,M`$ is on infinitely many lines of $`W_j`$ that include $`L,M`$ and are pairwise disjoint and pairwise coplanar in $`W_j`$.
3. The procedure is measurable and commutes with isomorphisms, counting equivalent added points just once.

Here is a proof in the countable setting. By [the closure bound](../panel-completion/stars.md) a rank-$`k`$ flat has at most $`[k]_q=(q^k-1)/(q-1)`$ points. In applying this bound to the countable family just use it on finite restrictions. If $`q<2`$ no coplanar disjoint lines are possible. Indeed by [the line residual identities](../panel-completion/stars.md#1-residuals-on-the-lines), normalized residuals are orthogonal unless the lines are disjoint coplanar, when their inner product is one. Their squared norms are $`q+1-|L|\le q-1`$. Thus we can assume $`q\ge2`$.

Join disjoint coplanar lines in a graph. Inside the neighborhood of any one line an independent family has bounded size by Bessel applied to the residuals. Only finitely many edges from that line have finitely many common neighbors. Otherwise among the corresponding neighbors we could successively choose infinitely many pairwise nonadjacent ones, each choice excluding only finitely many.

For each edge $`L,M`$ with infinitely many common neighbors take an infinite family $`\mathcal H`$ as in property 2 by [the rank-four flat argument](../panel-completion/stars.md#2-a-large-family-through-the-same-missing-intersection). Namely, retain the two given lines, omit the common neighbors in their plane, group the rest by the rank-four flat they span with the plane and take one from each group. Use increasing finite prefixes of this family in that same proof. The averages of the centered line residuals are Cauchy in $`L^2`$, by the constant inner products off the diagonal. Their limit plus $`1/q`$ is an indicator by (6) there. It contains the event of every line of $`\mathcal H`$ up to null sets.

The [simultaneous extension proof](../panel-completion/stars.md#3-simultaneous-extension) applies without change to each fixed finite collection of the limits, by adjoining them one at a time. For a fixed previous finite tuple the increments over the lines of $`\mathcal H`$ are constant outside finitely many exceptions, as shown there. This gives (G1) exactly, identifying equal events modulo null sets. Thus the new point lies in the closure of each line in the family. In particular it is independent of all choices in the construction since two alternative additions can be tested together, and the two original lines can have only one intersection. There is just one candidate per qualifying ordered pair of lines. Enumerations, rank comparisons and the limiting intersection probabilities are measurable on countable records. Those probabilities can be computed using finite averages and (G1), with no need to select a probability space measurably. Identifying equal points and taking the resulting incidence structure therefore commutes with every isomorphism. This proves all three properties. In this procedure extend exactly for the qualifying pairs, so property 2 also holds for any two disjoint old lines that meet after this step. Indeed each generating line is then coplanar with both old lines and only finitely many of the disjoint generating lines can meet the finite old lines.

## 3. Rich edges among the original points

Two coplanar disjoint lines in $`W_0`$ meet in $`W_1`$. In fact take two points on each. Any three are independent since the lines are disjoint, so the four form a circuit. Its minimum level is tied, hence frequent. Put a point at this minimum first and apply the third hypothesis to the line containing it, using any point of the other line to specify the plane.

A further observation is a transitivity rule. If $`x,y,z`$ are old points, $`xy`$ and $`yz`$ are rich in $`W_j`$, and the smaller level of $`x,z`$ is frequent, then $`xz`$ is rich in $`W_{j+1}`$, assuming $`x\ne z`$ and $`j<6`$. Distinct collinear points already suffice. Otherwise choose interior points $`u,v`$ of the two lines, meaning points other than the indicated endpoints. The line $`uv`$ meets $`xz`$ by the third hypothesis. Its intersection is neither $`x`$ nor $`z`$ by independence of $`x,y,z`$.

By property 2 the assumed coplanar disjoint lines now give infinitely many pairwise disjoint, pairwise coplanar lines of $`W_0`$. On each line take a pair of points. Every two such pairs form a circuit, so all but at most one pair have a frequent minimum. Indeed if the minima of two pairs were both infrequent then the four points would have a unique minimum. Take one point of frequent level from each eligible pair. All lines joining any two selected points are rich in $`W_1`$. To see this, the line joining the other two points of the same circuit is coplanar, and the two lines meet either in $`W_0`$ or in $`W_1`$ by the previous paragraph. No three points of the circuit are collinear.

By the finite closure bound take $`n`$ independent selected points $`x_1,\ldots,x_n`$, ordered by increasing level, breaking ties arbitrarily. For each pair $`i,j`$ choose a third point $`v_{ij}`$ on $`x_ix_j`$ in $`W_1`$, preferring old points when available. If the point is new, the argument just given and property 2 supply infinitely many disjoint old pairs giving lines through $`v_{ij}`$. Each may be taken to be disjoint from $`x_ix_j`$ and coplanar with it. Any such pair together with $`x_i,x_j`$ forms a circuit of old points.

## 4. Joining opposite edges

We claim that if two disjoint index pairs give **new** points $`v,w`$, then $`vw`$ is rich in $`W_6`$. Take the pair giving $`v`$ to be $`a,b`$ with $`a\le b`$, and the level of $`a`$ no larger than either of the two original levels giving $`w`$. Vary the pair $`c,d`$ representing $`w`$ over the infinite family from §3, ordering it by $`c\le d`$. Omit finitely many choices so that the four old points $`a,b,c,d`$ are independent. Indeed $`w`$ lies outside $`ab`$ by independence of the original four, and only finitely many pairs can lie in the closure of $`a,b,w`$. The two points $`c,d`$ with the original pair giving $`w`$ form a circuit. We can also require that the level of $`c`$ is frequent, by the same pair-of-pairs argument. The minimum of $`a,d`$ is frequent as well. If $`d<a`$ then $`c,d`$ are both strictly below the two original levels giving $`w`$, forcing them to be tied.

In this paragraph the letters denote points and their level comparisons, not scalar coordinates. The line $`bc`$ is rich in $`W_2`$. In fact join $`b`$ to either original point giving $`w`$, then to $`c`$. Both edges are rich in $`W_1`$ by §3, the latter using the circuit just noted. The transitivity rule applies since $`b,c`$ both have frequent levels.

Take a third point $`r`$ on $`bc`$ in $`W_2`$. The line $`vr`$ meets $`ac`$ at a point $`y`$ in $`W_3`$, by the third hypothesis in the plane of $`a,b,c`$. Both $`a,c`$ have frequent levels. The point $`y`$ is neither $`a`$ nor $`c`$, because $`v`$ is interior on $`ab`$ and $`r`$ interior on $`bc`$. Next $`wy`$ meets $`ad`$ at a point $`s`$ in $`W_4`$, using the plane of $`a,c,d`$ and the frequency condition for $`a,d`$. Again $`s`$ is interior. The lines $`vr`$ and $`ws`$ meet at $`y`$, so $`v,w,r,s`$ have rank at most three. The line $`rs`$ contains neither $`v`$ nor $`w`$. Indeed if it contains $`v`$, then $`s`$ belongs to the plane of $`a,b,c`$, impossible since $`s`$ is interior on $`ad`$. If it contains $`w`$, then $`r`$ belongs to the plane of $`a,c,d`$, equally impossible.

The lines $`rs`$ give infinitely many different lines in $`W_4`$, since $`r`$ ranges over infinitely many points. Otherwise the lines $`br`$ and hence their points $`c`$ would form a finite set. If $`vw`$ is not already rich in $`W_4`$, each $`rs`$ misses it there. Property 1 supplies a meeting in $`W_5`$ and the meeting point gives the claim.

## 5. Growth

A point interior to $`v_{ij}v_{kl}`$ for four different indices is in the closure of those four original basis points, and in the closure of no proper subset. Indeed if one original point is omitted, the opposite edge point is still spanned. It would then span the other edge point with our interior point, recovering the omitted basis point. Similarly an interior point of $`x_k v_{ij}`$ has the three indicated indices as its minimal support. The minimal support inside a fixed independent set is unique by the fundamental circuit property, or directly by submodularity on subsets of the independent set with the new point adjoined.

If at least $`n^2/10`$ pairs $`i<j`$ give old $`v_{ij}`$, then $`\gg n^2`$ do so with $`i> n/30`$. For each such pair and every $`k<i`$, the line $`x_k v_{ij}`$ is rich in $`W_2`$. Indeed $`v_{ij}`$ has level at least that of $`x_i`$ by the old triangle $`x_i,x_j,v_{ij}`$. Apply transitivity through $`x_i`$, since the smaller level is that of $`x_k`$. These triples give $`\gg n^3`$ different supports. Otherwise $`\gg n^2`$ pairs give new points, and $`\gg n^4`$ disjoint pairs of these edges supply four-point supports by §4, counting each support at most three times. All the resulting points are in the same rank-$`n`$ closure in $`W_6`$. This proves the proposition.
