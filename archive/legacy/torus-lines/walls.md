# The stationary limit and its line arrangement

[Main results and proof index](README.md)

## 10. A locally finite limiting arrangement

Take fixed $`\epsilon_j\downarrow0`$ and for each $`j`$ choose a sufficiently large index $`N_j`$ of the sequence so that the conclusion (24) holds. Use a uniform base point on the torus as origin and lift to the plane. Record each retained strip by the following data, with $`k`$ the group count on its direction,

```math
(b,p,l,k),\qquad |b|=1,\quad p\in\mathbb R,\quad l>0,
  \qquad (b,p,l,k)\sim(-b,-p,l,k).
```

Its center line, called its **wall**, is $`b\cdot y=p`$ and the strip has half-width $`1/l`$. We use all lifted copies. These random counting measures are stationary under translations of the plane.

**Limit and moments.** On any compact mark range the expected counts are bounded, by (8). We may extract a subsequence converging in distribution for the vague topology on locally finite counting measures. To recall the compactness argument, exhaust the mark space by compact sets in the interiors of the next sets. Markov's inequality bounds all their counts at once outside arbitrarily small probability, with a different bound on each set. The resulting family is relatively compact by diagonal extraction of the finitely many points on each compact range, allowing multiplicities. Tightness therefore gives the asserted subsequence. The limiting configuration $`\omega`$ is stationary since translation acts continuously.

Its intensity measure, writing the formula in either orientation, is

```math
d\mathcal I=l\,dp\,d\mu([b],l,k). \tag{25}
```

Indeed a raw row has center density $`l_i/N`$ in the normal variable. On compact mark ranges (3) costs $`o(1)`$ in the first moment. The counts are bounded in second moment by (8), so compactly supported continuous test integrals are uniformly integrable. This proves (25) by weak convergence. The expected number of strips containing a given point is two, by integration in $`p`$. The expected number of **distinct directions** of walls meeting an open unit disk is finite. Indeed first restrict to $`1/m<l<m`$ and $`k\le m`$. The number of distinct directions in this open range is lower semicontinuous, since finitely many distinct directions can be separated by disjoint open windows. By weak convergence the limiting expectation is at most $`\xi_m(\mathrm{all})`$. Use monotone convergence over $`m`$. A strip meeting the unit disk either contains its center point (the center of the disk), has its wall in the disk, or has one of its two boundary lines at distance at most one from the point. Counting the last possibility directly by (25) could cost an infinite length moment. Instead split at $`l=1`$. When $`l\ge1`$, the wall meets the disk of radius two, covered by finitely many open unit disks after slightly enlarging the radius. When $`l<1`$, (25) gives expected strip count at most four in a unit disk by integrating over $`|p|\le1+1/l`$. Thus the expected number of distinct directions of **strips** meeting a unit disk is finite too.

Almost surely the following properties hold.

* There are infinitely many walls. Use a compact length range of positive mass with endpoints of zero mass and $`k\le M`$ fixed sufficiently large. Its count in $`[-R,R]`$ has mean a positive constant times $`R`$, and variance at most $`M`$ times this mean by (8) and lower semicontinuity of the second moment. Indeed the window boundaries have zero intensity, the first moments converge, and the limiting second moment is bounded above by the lower limit of the finite second moments. Chebyshev's inequality as $`R\to\infty`$ proves the claim.
* No two normals are perpendicular. On each direction all strips have the same mark $`k`$ and there are at most $`k`$ of them in the entire plane.
* Parallel strips have disjoint interiors.

For the last two claims restrict to a compact mark range and first consider pairs from **different** exact directions at finite $`N`$. Product phase laws bound the probability of any such pair with $`|\det(b,b')|<\alpha`$ or $`|b\cdot b'|<\alpha`$ by a constant times the mass of those angular conditions under the product of the finite direction laws. In the upper limit one can use the closed conditions under the limiting product law. This bound tends to zero as $`\alpha\downarrow0`$ by nonatomicity. In a single aligned group two different retained centers occur on this range with total probability $`o(1)`$ summed over groups, by the pair estimate of Section 4. A second lifted copy from the same row cannot occur for large $`N`$. The remaining pairs on the same exact direction have equal marks $`k`$, with at most $`k`$ centers on the range except for that $`o(1)`$ event. A parallel pair with interiors overlapping on a disk of rational center and positive rational radius would give positive excess there. At finite $`N`$ the expected integral on any fixed disk of the sum of within-direction excesses tends to zero by (2).

To pass these assertions to the limit, use slightly smaller open ranges. Existence of a finite tuple in such a range with the indicated discrete marks and strict angular conditions is open in the counting measure topology, including multiplicities. For overlap require containment of a fixed closed rational disk strictly in both strip interiors, another open condition. In the finite configurations such a tuple violating the assertions either uses two different exact directions at angular distance $`O(\alpha)`$, uses a perpendicular pair up to $`O(\alpha)`$, uses a repeated aligned group, or forces excess on the test disk. Apply the open-set inequality for weak convergence, let $`\alpha\downarrow0`$ and exhaust the ranges and disks. This proves the claims.

Since each direction occurs only finitely often, both walls and strips are almost surely locally finite in physical space, and there are infinitely many directions.

**Covering.** Almost surely the closed strips of $`\omega`$ cover the plane. For a fixed rational point, the probability in the finite arrangements of missing all retained rows in a compact length and group range is at most $`|D|+2\#\{\text{rows outside the range}\}/N`$. The full retained union agrees with the original one. Hitting by a closed strip in the range is a closed event on a compact set of marks, so the probability of a hit in the limit is at least the upper limit of these hit probabilities. Increase the range using tightness. This handles all rational points, and the union of the closed strips is closed by local finiteness.

**A supporting plane survives.** For a configuration $`\omega`$ write

```math
C_\omega(y,z)=
  \sum_{(b,p,l,k)\in\omega}(b\cdot z)^2
\int_0^1(1-t)\mathbf1_{\{|b\cdot(y+tz)-p|<1/l\}}\,dt.
```

For $`y,z`$ in bounded sets only finitely many strips contribute in the limiting arrangement. The existence of some $`y`$ in a fixed closed disk with

```math
(1-\epsilon_*) C_\omega(y,z)\le |z|^2/2\quad\text{for all }z \tag{26}
```

is a closed condition under vague convergence for fixed $`0\le\epsilon_*<1`$. Indeed, retain first a continuous cutoff between zero and one of compact mark support. Each summand is jointly continuous in its parameters. When $`b\cdot z=0`$ use the vanishing prefactor, and elsewhere use the fact that the boundary times have length zero. Pass to a convergent subsequence of the points $`y`$, test the truncated sums and exhaust the mark space by cutoffs, using nonnegativity.

At any contact of Section 5 the supporting inequality for $`f`$ implies (26) on the retained system with $`\epsilon_*=\epsilon_j`$. This follows by integrating (12) along each segment, lowering all coefficients to $`1-\epsilon_j`$ and dropping the deleted copies. Thus for every fixed $`\epsilon_*>0`$ the probability in the limit of such a point $`y`$ in the disk of (24) is at least $`\delta`$. Decrease $`\epsilon_*`$ to zero and use compactness of the disk. With positive probability we obtain (26) with $`\epsilon_*=0`$.

On a locally finite arrangement there is a $`C^{1,1}_{\mathrm{loc}}`$ function $`f_\omega`$ with

```math
f_\omega(y+z)-f_\omega(y)-\nabla f_\omega(y)\cdot z
  = |z|^2/2-C_\omega(y,z).
```

Take the quadratic $`|y|^2/2`$ minus the sum of second primitives of the strip indicators in their normal variables. Normalize each summand to have zero value and gradient at zero, so only strips meeting a compact ball contribute there. Condition (26) with $`\epsilon_*=0`$ means precisely that $`f_\omega`$ has a global supporting affine function at $`y`$.

Condition henceforth on the event that some such point exists **somewhere**. This event is translation invariant and has positive probability. We still have a stationary law, local finiteness, full coverage by closed strips, infinitely many directions, no perpendicular pair, finitely many strips in each direction and finite expected number of distinct directions meeting the unit disk. The last property follows by dividing the previous bound by the positive probability of conditioning.

Merge each chain of touching parallel strips into one closed strip, now using its new midline as wall. Chains are finite. Parallel strips had disjoint interiors, and the indicator of a merged strip agrees with their sum except at internal boundaries. Thus the potential and all its support inequalities are unchanged, also on lines along those boundaries by the vanishing prefactor in the normal coordinate. The merged strips are still locally finite, with the same bound on the expected number of directions of strips meeting a unit disk. Different parallel strips now have disjoint closures. Any merged wall meeting a unit disk has its direction represented by an original strip meeting the closed disk, since the merged strip is the union of its constituents. This gives the integrable bound used in Section 12.

All these operations can be taken Borel on the locally finite event. Enumerate strips on successive compact ranges of their parameters, ordering each finite list lexicographically. Testing a common direction or touching endpoints uses Borel comparisons. Finite chains and counts exceeding a given integer are detected on a countable exhaustion. Graph vertices below come from boundary intersections and can likewise be enumerated. Open faces can be indexed by their first interior rational point in a fixed enumeration, since connectivity off a locally finite closed graph can be tested by rational polygonal paths. Unboundedness is detected by rational points outside arbitrarily large disks. Incidence with corners follows by taking closures, and maximal corner turns by comparison with the countably many turns on the face. These descriptions give measurable events and do not enter the translation-equivariant choice of the full set of largest turns.

## 11. The graph forced by a contact

In this section all constructions take place in one realization of the limiting arrangement. A contact is any point at which there is a global affine minorant of $`f_\omega`$ attaining equality. Under translation the formula for $`f_\omega`$ changes by an affine term, so the contact condition is equivariant.

Suppose a contact lies in a closed strip of normal $`b`$. Consider the full normal chord through the contact, between the two boundaries of the strip. Along this chord $`f_\omega`$ is concave, because its own strip cancels the quadratic second derivative and every other strip contributes nonpositive curvature. Subtracting the supporting affine function gives a nonnegative concave function with value and derivative zero at the contact. It vanishes on the whole chord, including when the original point is an endpoint. Consequently the chord consists of contacts. No other strip interior can meet the chord, since it would give strictly negative curvature on a subinterval by the absence of perpendicular normals. No other boundary meets its open part either, since such a boundary would cross the chord transversely.

Call a contact outside every open strip a vertex. There is at least one, by full coverage and the preceding argument. At a vertex join it to the opposite endpoint of the normal chord of each incident closed strip. This endpoint is again a vertex. The inward normals at the vertex cannot have positive scalar product in pairs, since either chord would enter the other strip. By absence of perpendicularity all the pairwise scalar products are strictly negative. There must be at least three incident strips to cover a neighborhood, by local finiteness and the disjointness of parallel strips. The pairwise obtuse angles force exactly three. The cyclic gaps between the three outgoing edges are all strictly between $`\pi/2`$ and $`\pi`$.

This gives an embedded locally finite straight-line graph. To justify these properties, the open part of each edge is inside just its own strip, and different normal chords of one strip are parallel. A wall meets the graph only at midpoints of edges from that wall. Every vertex lies inside a chamber of the wall arrangement, a component of the complement of all the center lines. Each chamber contains at most one point avoiding the open strips. Two would give a whole segment of such points, since the side of each wall is fixed and the resulting inequalities are linear. But each such point must lie on boundaries of at least two strips to cover a neighborhood, and boundary intersections are locally finite. Each half-edge up to the midpoint lies in its endpoint's chamber. A compact disk meets finitely many chambers because it meets finitely many walls, so the graph is locally finite.

All vertices and edges are defined from the configuration without a preferred root. The construction is measurable. One can enumerate boundary intersections in bounded windows, check the support inequality on rational displacements by continuity and join the designated pairs. Local finiteness then allows faces to be determined by taking connected components in the open complement, for instance by using rational polygonal paths.

### Faces of the graph

Every edge is contained in a proper simple path extending infinitely in both directions. Use the projection along the edge and extend forwards by strictly increasing that projection and backwards by strictly decreasing it. Both choices are always possible because all cyclic gaps are less than $`\pi`$. Strict monotonicity gives simplicity, and local finiteness gives properness even if the projection were bounded on a tail. A proper embedded line separates the plane, by adjoining infinity and applying the Jordan curve theorem on the sphere. In particular the two sides of an edge lie in different faces.

At a vertex any two of the three local sectors share an edge. Thus a face occupies at most one sector there, and the closure of a face is locally convex at each boundary point. It is convex globally. To see this, join two points of the closure by a finite-length path in it, using the open face and short local segments at the endpoints. Among such paths there is a shortest one by compactness in a bounded disk and uniform parametrization. It must be locally straight by local convexity, hence straight.

Almost surely every face is bounded. We give a stationarity argument that needs no expected bound for the number of edges. Every face has a corner, since its boundary is nonempty and the graph is locally finite with finite edges and three edges at each vertex. Every corner turn is positive. A convex face has total exterior angle at its corners at most $`2\pi`$, even when unbounded, by disjointness of the interiors of the arcs of outward supporting normals. Thus an unbounded face would have a nonempty finite set of largest turns. Let each point of that face send one unit of mass divided equally among these distinguished corners. This rule is equivariant under translation. The expected mass received in a fixed half-open unit square equals the expected mass sent from it, at most one. Indeed sum over the integer translates of the square and translate each summand back, using nonnegativity. Every unbounded open convex face has infinite area, by taking convex hulls of an interior disk with points arbitrarily far away. Its distinguished corners would receive infinite mass, impossible almost surely by a countable covering. This proves boundedness.

Consider a bounded face, a convex polygon. The wall through the midpoint of an edge enters its interior and leaves by another edge, a parallel edge of the same length, twice that strip's half-width. This follows since walls contain no vertices and only cross edges of their own label. Thus all edges occur in equal opposite parallel pairs. In cyclic order the pairing shifts by half a cycle, so the polygon is centrally symmetric. Each traversing wall joins the midpoints of an opposite pair and passes through the center. Conversely every wall meeting the interior must enter and leave this way.

In particular an intersection of two walls, which cannot lie on the graph, is the center of its face. If just two walls met there, the face would be a parallelogram. Each wall would be perpendicular to the edges it crosses and parallel to the other pair of edges. The two walls would be perpendicular, which is excluded. Hence **every intersection of walls has multiplicity at least three**.

## 12. The obstruction for stationary line arrangements

Every chamber of the wall arrangement is almost surely bounded by the same mass transport argument as for graph faces. A chamber without corners would have an entire line as a boundary component, impossible since every line intersects a nonparallel one transversely. The chamber angles are strictly below $`\pi`$.

### A subquadratic count without a finite first moment for walls

We claim that the number of walls meeting a disk of radius $`R`$, divided by $`R^2`$, tends to zero in probability. Each direction has only finitely many walls, but their number in a unit disk may a priori have infinite expectation. We control their multiplicities geometrically.

Every graph face is cyclic. Indeed its center lies on every edge's perpendicular bisector, so all its vertices are equidistant from that center. In a face of circumradius $`r`$, the wall of a strip of half-width $`w`$ has its two exit points at distance $`\sqrt{r^2-w^2}`$ from the center. The two arcs of the circumcircle cut off by the corresponding opposite edges, on the sides away from the center, each have angular length $`2\arcsin(w/r)`$. The directions to the midpoints of edges of any other label must be outside the interiors of these arcs. Thus if $`b`$ is the first normal and $`b'`$ a second normal at the crossing then the smaller unoriented angular difference $`\phi`$ satisfies

```math
\phi\ge\arcsin(w/r),\qquad
\sqrt{r^2-w^2}\ge r|\cos\phi|\ge w|b\cdot b'|.
```

Choose any three walls of distinct directions in a realization. There is a constant $`c>0`$, possibly depending on these choices, such that every unit $`b'`$ has at least one of their normals $`b`$ with both $`|\det(b,b')|`$ and $`|b\cdot b'|`$ at least $`c`$. This follows by compactness, since at most two directions can be parallel or perpendicular to $`b'`$. All walls of normal $`b'`$ meeting $`B(0,R)`$ intersect this chosen reference wall within a segment of length $`O_\omega(1+R)`$, by solving the two linear equations. The intersections are distinct, and each is a graph face center with an open segment of length at least $`2cw`$ on the reference wall in its own face. These segments have disjoint interiors. Their central subsegments of length $`2cw`$ give a bound $`C_\omega(1+R)`$ on the number of walls of **any one** direction meeting the disk. A measurable finite $`C_\omega`$ can be obtained by enumerating the first three distinct directions in bounded windows.

The expected number of directions with more than $`H`$ walls in the whole plane and some wall meeting a unit disk tends to zero as $`H\to\infty`$. This follows by dominated convergence from finiteness on each direction and integrability of the distinct direction count. Write this expectation as $`\eta_H`$. For radius $`R\ge1`$ the corresponding expectation is $`O(R\eta_H)`$, since each such wall meets the boundary circle and $`O(R)`$ unit disks cover that circle. Similarly the expected total number of directions meeting the disk is $`O(R)`$. Directions with at most $`H`$ walls contribute $`O(HR)`$ in expectation to the wall count. For the others first restrict to $`C_\omega\le C_*`$, losing arbitrarily small probability by taking $`C_*`$ large, and bound the truncated expectation by $`O(C_* R^2\eta_H)`$. Take $`C_*`$ large, then $`H`$ large, then $`R\to\infty`$ and use Markov's inequality. This proves the claim.

### Euler's formula

For each positive integer $`R`$, the square $`[0,R]^2`$ is almost surely generic. The nonatomic direction law excludes axis-parallel walls. Merging preserves directions. For any locally finite arrangement, almost every translation avoids wall incidences at the four corners and intersection points on the square boundary. This follows from countability and planar measure zero for each excluded translation set. Fubini and stationarity give the assertion for the fixed square, simultaneously for all such $`R`$.

Cut the arrangement by this square, including the boundary edges and all four corners as boundary vertices. Every interior face is a polygon of positive area with at least three sides. Let $`v,e,f`$ be the numbers of vertices, edges and interior faces of this subdivision of the square. Then $`v-e+f=1`$ and $`3f\le2e`$. With $`B`$ boundary vertices we obtain

```math
e\le3v-3,\qquad
\sum_{x\ \mathrm{interior}}(m_x-3)\le 3B,\qquad
\sum_{\mathrm{faces}}(\deg F-3)\le3B,
```

where $`m_x`$ is the number of lines through $`x`$. Indeed the interior degrees are $`2m_x\ge6`$, so $`e\ge3(v-B)`$ and the last sum is at most $`2e-3f=3v-e-3`$. By the subquadratic bound we have $`B/R^2\to0`$ in probability. This forces every intersection to be triple almost surely. In detail, for large integer squares count the unit grid squares strictly inside that contain an intersection of larger multiplicity. Their number divided by $`R^2`$ tends to zero in probability by the excess bound, and is bounded by one. Its expectation tends to zero. By stationarity this expectation tends to the probability of such an intersection in one unit square. A countable covering finishes the claim.

Likewise all chambers must be triangles. Mark one interior point in each nontriangular chamber of diameter at most a fixed $`H`$, for instance its vertex average. Marks in the square inset by $`H`$ correspond to full chambers counted in the last sum. Count the unit squares in that inset containing at least one mark as above, and then exhaust the diameters.

Pick a wall. It has a bi-infinite sequence of consecutive vertices $`v_j`$ in order, since every chamber is bounded. Choose one side and write $`a_j`$ for the third vertex of the triangle based on $`v_jv_{j+1}`$ there. At $`v_j`$ there are six rays, three sectors on the chosen side. The two triangles on the neighboring bases leave exactly the middle sector, a triangle $`v_j a_{j-1}a_j`$. In particular the consecutive third vertices are different. At $`a_j`$ the rays to

```math
a_{j-1},\quad v_j,\quad v_{j+1},\quad a_{j+1}
```

are consecutive in one cyclic order. Three straight lines give six rays with the fourth opposite the first. Thus the sequence of $`a_j`$ continues straight along a single wall with no reversal. Local finiteness makes it unbounded in both directions. It stays strictly on the chosen side of the first wall, so the two walls are parallel. Applying this conclusion to an outermost wall of this finite parallel class on its outside gives a further parallel wall, a contradiction. This proves the theorem. $`\square`$
