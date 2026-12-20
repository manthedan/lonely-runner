# THM_CONIC_OWNERS

[THM_CONIC_OWNERS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_CONIC_OWNERS, THM_APEX_MOMENTS].** For every prime $`p\ge11`$, a list of $`p+1`$ integral rows on $`\mathbb T^2`$ giving every projective direction modulo $`p`$ has clearance at least $`1/p`$. Suppose otherwise. By [Apex Moments](THM_APEX_MOMENTS.md) Steps 1–10, $`p<127`$, the apex count $`m`$ satisfies

```math
3m\ge p+1,\qquad m+\lfloor(m-1)/4\rfloor^2\le p+1,
```

and $`Q`$ has rank two. Divide $`Q`$ by $`R^2`$ and the determinant by $`R`$. Use coordinates in which the resulting determinant is ordinary and the quadratic is $`X^2+DY^2`$ with $`D\ne0`$. Indeed take an apex as first basis vector and its orthogonal complement scaled for the second.

Write $`[a]`$ for a scalar modulo sign, represented in $`[0,(p-1)/2]`$. A row is owned by an apex if their determinant class is $`[1]`$. Every row has an owner. For each apex each nonzero determinant class occurs among the other rows twice, except $`[1]`$ three times. In particular the $`m`$ apices form a set $`H`$ inside the $`b`$ signed pairs $`B`$ on the unit conic. This is a set of projective directions since each such direction has exactly two unit representatives.

**Step 2 [uses 1].** Every unit point has a unit neighbor with determinant class $`[1]`$. Indeed some apex pair supplies one, and unit points are transitive under rotations

```math
(X,Y)\mapsto (uX-DvY,vX+uY),\qquad u^2+Dv^2=1.
```

Thus $`(1,0)`$ has neighbor $`(t,1)`$, so $`D=1-t^2`$. The graph on $`B`$ at determinant class $`[1]`$ has degree one for $`t=0`$ and two otherwise. Also $`2b\le p+1`$ by Apex Moments Step 4.

**Step 3 [uses 2].** For $`t=0`$, $`H`$ and its complement $`O=B\setminus H`$ are unions of matched pairs because each apex needs a neighbor in $`H`$. Otherwise the number of directed owner incidences inside $`H`$ is at least $`2m-2(b-m)`$, so

```math
3m\ \ge\ 2m-2(b-m)+(p+1-m)\ \ge\ 3m.
```

Hence $`2b=p+1`$, $`O`$ contains no adjacent points, and every nonapex has exactly one owner. No two elements of $`O`$ can have a common neighbor either, as that neighbor would have no neighbor in $`H`$. In both cases the actual row on an omitted direction cannot be its unit representative. That representative would have no owners in the matching case and two in the other.

**Step 4 [uses 3].** The following is an exhaustive integer certificate, implemented in [verify_apex_closure](../oracle.py). Take all $`p`$ and $`[t]`$ allowed so far, and index the $`p+1`$ directions starting with $`B`$. Use the unit representative there and any nonzero representatives elsewhere. On a nonapex direction try every nonzero scalar class $`a`$, except $`[1]`$ on $`O`$ by Step 3. For this proposed row $`z`$ compute
* the mask of potential owners in $`B`$,
* each forbidden triple $`j,u,v\in B`$ of distinct elements such that $`[\det(j,z)]=[\det(j,u)]=[\det(j,v)]`$ is nonzero and different from $`[1]`$.

Every triple must meet $`O`$ by Step 1. For fixed $`j`$ and nonzero determinant class there are at most two such unit partners by intersection with a line. Thus the mask of all partners gives precisely the test when it has size two.

**Step 5 [uses 2–4].** Test $`H=B`$ separately. Otherwise by rotation take direction zero, the first indexed member of $`B`$, in $`O`$ and prescribe one of its Step 4 options. Require the first potential owner in $`H`$. This loses nothing because reflection across the fixed unit row preserves all determinant classes, interchanging the two potential owners if there are two. In the degree-two case require the other potential owner, if present, in $`O`$.

**Step 6 [uses 3–5].** Recursively fill partial disjoint masks $`H,O`$. In the matching case assign partners together. Otherwise each assignment to $`O`$ forces all points at graph distance one or two into $`H`$. Discard clashes and impossible sizes by Step 1. While a forbidden triple for the prescribed option has no assigned omission, branch on its first unassigned member to be omitted, placing preceding members in $`H`$. If the triple has no unassigned member this branch dies. When no such triple remains, try putting all remaining points in $`H`$, then branch likewise on the first remaining omission. These branches exhaust every admissible partition.

**Step 7 [uses 4–6].** For each resulting $`H`$ just once per $`(p,D)`$ recompute *all* options on each nonapex direction, including direction zero if omitted. Keep those with an owner in $`H`$ (exactly one if $`t\ne0`$) and no forbidden triple inside $`H`$. If all lists are nonempty, fill one row per direction shortest list first. At each $`j\in H`$ start with the Step 1 capacities and subtract contributions of $`H\setminus\{j\}`$. Each added row spends one unit at its determinant class for each $`j`$. Reject if unavailable. The certificate visits 24 primes, 1,621,278 recursion nodes, and 161,088 sets after Step 6. Only seven sets have all lists nonempty, with counts $`1,2,3,1`$ at $`p=11,13,23,47`$ respectively. The 115 filling nodes give zero completions. This proves Step 1.

**Step 8 [uses 1–7, THM_PRIME_PLANE, THM_SEVEN_TEST, THM_VOLUME_ANCHOR].** For any prime $`p\ge7`$, a connected positive-dimensional torus with no coordinate identically zero, codimension at most $`p-1`$ and clearance $`L<1/p`$ has a sublist of at most $`p`$ parallel rows carrying exactly $`L`$. Use [Apex Moments Steps 11–12](THM_APEX_MOMENTS.md) verbatim, replacing its large-prime exclusion by Step 1 here for $`p\ge11`$ and [Prime Plane Steps 9–10](THM_PRIME_PLANE.md) for seven. In detail maximize $`|F|-a\operatorname{rank}(F)`$ at $`p/2<a<1/(2L)`$. The anchored fiber argument gives $`F`$ of equal clearance, either parallel or $`p+1`$ rows of rank two. In the latter case, in a basis of their row lattice, a projective direction must account for at least $`(p+3)/2`$ and at most $`p`$ rows including zeros. This class has equal clearance since each of the at most $`(p-1)/2`$ outside rows spoils at most two of the $`p`$ digit lifts fixing the class. Applying the maximization within the class now forces rank one. No smaller-size Lonely Runner hypothesis is used.

**Step 9 [uses 8, THM_SIX_FORMS, INPUT_CODIM_TWO].** Hence for every prime $`p`$ and $`k\ge1`$, in clearance convention for connected subtori with no zero coordinate,

```math
S_k(k+p-1)=\operatorname{acc} S_k(k+p)=S_1(p)\qquad\text{on }(0,1/p].
```

For $`p\ge7`$ apply [Apex Moments Step 13](THM_APEX_MOMENTS.md), using Step 8 below the endpoint and the speeds $`1,\ldots,p-1`$ with a repeat at the endpoint. For five this is [Six Forms Step 11](THM_SIX_FORMS.md). For three use [Yi, Gill, Kim and Bu, Theorem 12.1 and Corollary 12.3](https://arxiv.org/pdf/2610.40694v3#page=49), together with the same accumulation argument (a smaller codimension can be padded by repeated coordinates).

For two, a torus of codimension one has primitive normal $`a`$ with $`s=\sum|a_i|\ge2`$. The clearance is $`1/2`$ for $`s`$ even and $`1/2-1/(2s)`$ for $`s`$ odd. Indeed displacement from the all-half point must correct a phase of zero or half, respectively, and the optimal sup norm follows by moving proportionally to the signs of $`a`$. Take $`a=(s-1,-1)`$ to realize it on two speeds. Apply the same accumulation argument, using repeated speeds for the endpoint.
