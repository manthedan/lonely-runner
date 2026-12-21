# THM_AFFINE_EQUALITY

[THM_AFFINE_EQUALITY](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_MAXIMAL_WALL_GRID].** Let $`n\ge3`$ nonzero integral characters $`v_i`$ on a torus have **fewer than $`n/2`$ rows on each rational line**. Allow arbitrary real starting phases $`\theta_i\bmod1`$. Put

```math
L=\max_z\min_i\|v_i z+\theta_i\|,\qquad D=2n^{n-3}.
```

Then $`L\ge1/n`$. If $`L=1/n`$, all of the following hold.

1. The row rank is two. In coordinates generating the row lattice, every pair determinant has modulus at most $`D`$.
2. Translate any two nonparallel phases to zero. All remaining phases have common denominator at most $`n(3D)^{n-2}`$. Thus even with varying speeds and real phases there is an effective finite list for each $`n`$, up to pullbacks, torus translation, signs and permutations.
3. With pairwise nonparallel rows, equality occurs exactly for $`A_2,B_2,G_2`$ of [Root Equality](THM_ROOT_EQUALITY.md) with a simultaneous zero of all shifted rows.

**Step 2 [THM_VOLUME_ANCHOR, 1].** The [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) gives the lower bound by a limit, and strictness in rank above two as every nonzero subspace then has total width strictly below its dimension. Assume equality. Work in coordinates for which all rows generate $`\mathbb Z^2`$, possible by surjectivity. On direction $`i`$ choose a primitive character $`u_i`$ and orient its rows as $`a_{ij}u_i`$, $`a_{ij}>0`$. In the phase $`u_i z`$, row $`j`$ forbids $`a_{ij}`$ closed intervals each of length $`2/(n a_{ij})`$ for purposes of **strict** avoidance. Merge touching and overlapping intervals. Merged components have positive gaps, since the length sum on the direction is below one. There are no interior overlaps, since then merged total length would be below two and the volume lemma applied after slight enlargement would give strict avoidance.

**Step 3 [2, THM_ROOT_EQUALITY].** Write each merged interval as $`\|u z-\beta\|\le c/2`$. Its $`c`$ is the sum of its constituent lengths. The proof of Root Equality Steps 3–8 through the radius formula works with these rows as follows. Balance with weights $`w`$ such that $`\sum w u u^t=I,\ w|u|^2=c`$ in transformed coordinates. This is [the determinant argument](../../archive/legacy/torus-lines/volume.md#a4-balance-at-equality) with coefficients $`c`$, since every proper nonempty sublist has total length less than its rank. Minimize the weighted quadratic using residuals $`u^t z-\beta-k-1/2`$ for integral $`k`$. At each minimum all phases avoid the open strips. A tight strip toggles to a minimum displaced by $`\pm w u`$ across its center wall. Edges thus have length $`2h=c/|u|`$. Parallel strips are disjoint, so no two incident edges are opposite. As in Root Equality, each vertex has three edges and each face is a bounded cyclic polygon. Every intersection of walls is the center of its polygon, with exactly the incident walls passing through it.

**Step 4 [3].** Choose a face of **maximum radius** $`R`$, possible by periodicity. For any two nonparallel walls of half-widths $`h,h'`$ their smaller unoriented angle is at least

```math
\arcsin(h/R)+\arcsin(h'/R).
```

Indeed they intersect. At their crossing of radius $`r\le R`$, wall rays bisect the central angles of the edges of their own labels. Consecutive rays therefore have angular separation $`\arcsin(h/r)+\arcsin(h'/r)`$ on the incident circle. A larger sector adds positive contributions.

**Step 5 [4].** At a maximum face any two consecutive rays realize equality. No global direction can be missing between them, since splitting the angle by such a direction would increase the lower bound strictly. Nor can either of the two incident walls have a wider parallel, by substituting the wider wall into the bound. Thus all directions are represented and each wall is widest on its direction. Conversely **any** crossing of widest walls of globally consecutive directions has radius $`R`$ by the same angle equality, and is therefore full. With no parallels among the original rows every wall is centered on a zero of its row. This proves the simultaneous-zero assertion, and translation followed by Root Equality proves part 3.

**Step 6 [5].** Return to lattice coordinates. Translate a full maximum crossing to zero. Order the $`m`$ primitive directions with $`u_{i+m}=-u_i`$, using consecutive angles below $`\pi`$. Write $`C_i\subset\mathbb R`$ for the lifted centers in phase $`u_i z`$ of the widest components. This discrete periodic set contains zero. Its period group is $`g_i^{-1}\mathbb Z`$ for a positive integer $`g_i`$. Put $`b_i=g_i u_i,\ F_i=g_i C_i`$, so $`F_i`$ has period group $`\mathbb Z`$. For each consecutive pair the joint conditions $`b_{i-1} z\in F_{i-1},\, b_i z\in F_i`$ give exactly the same full maximum crossings.

**Step 7 [6].** Write $`b_{i+1}=k b_i-d b_{i-1}`$ with $`k,d>0`$ by cyclic orientation ($`m\ge3`$). For every $`y\in F_i`$,

```math
F_{i+1}=k y-d F_{i-1},
```

by Step 6 with $`b_i z=y`$ and the other coordinate free on the plane. Period groups imply $`d=1`$. Comparing $`y=0,1`$ implies $`k\in\mathbb Z`$. Thus consecutive pairs generate the same lattice $`G`$ and have determinant one there. As in Root Equality Step 11, delete a longest direction by expressing it as the sum of its two neighbors. Reinserting doubles the largest absolute determinant at most, so $`|\det_G(b_i,b_j)|\le2^{m-2}`$.

**Step 8 [2,6–7].** Write $`s_i`$ for the number of original rows on direction $`i`$ and $`c_i=\gcd_j a_{ij}`$. Then $`c_i\mid g_i`$ by translation by $`1/c_i`$, and $`g_i\le\sum_j a_{ij}`$ by counting components. For two frequencies $`a,b`$ on the same direction some centers approach within $`1/(2\operatorname{lcm}(a,b))`$. Step 2 gives

```math
(a+b)/\gcd(a,b)\le n/2.
```

Consequently $`a_{ij}/c_i\le(n/2)^{s_i-1}`$ by taking the lcm of $`a_{ij}/\gcd(a_{ij},a_{i\ell})`$ over $`\ell`$. Both $`g_i/c_i`$ and $`a_{ij}/c_i`$ are at most $`n^{s_i-1}`$ since $`s_i\le2^{s_i-1}`$.

**Step 9 [7–8].** The ambient row lattice is generated by $`c_i u_i`$, so $`[\mathbb Z^2:G]\le\prod_i(g_i/c_i)`$. To bound the determinant of original rows on two directions, multiply the Step 7 bound by this index and replace $`b_i,b_j`$ by the chosen rows. This replaces their factors $`g_i/c_i,g_j/c_j`$ in the product bound by the corresponding $`a_{i\ell}/c_i,a_{jh}/c_j`$. Hence the determinant is at most $`2^{m-2}n^{n-m}\le D`$.

**Step 10 [3, finiteness of shifts].** Fix the original rows. There are finitely many possibilities for the merged widths and labels, so fix these and one balancing map. The contact graph in Step 3 is connected: a generic path between vertices crosses finitely many edges, and each portion in a face can be replaced by a path on its polygon boundary. Its quotient on the torus has uniformly bounded size as phases vary. In a compact fundamental domain only boundedly many nearest-integer labels $`k`$ can occur for phases represented in $`[0,1)`$, and each label vector gives at most one vertex.

Translate a vertex to zero. Since edge displacements depend only on the fixed weights and rows, paths of bounded length in the finite quotient give finitely many possible vertex positions. Every merged wall label occurs on an edge since a wall meets a transverse wall and exits the resulting polygon. Thus all component centers have finitely many possibilities from the midpoints of these edge lifts. Inside a component the original arcs occur end to end, so their centers also have finitely many possibilities. This recovers the original phases. Finally translating two independent original rows to zero preserves finiteness since their joint kernel on this two-torus is finite.

**Step 11 [9–10, denominators].** With two phases zero, let the other $`n-2`$ vary in $`[0,1]`$. Strict clearance is feasibility for some integer vector $`k`$ of

```math
1/n<v_i z+\theta_i-k_i<1-1/n\qquad(1\le i\le n).
```

Only finitely many $`k`$ need be tried by using representatives $`z\in[0,1]^2`$ to bound $`k`$, then solving on the full plane. For each $`k`$, infeasibility is certified by a nonzero nonnegative dependence of the signed normals with weighted right sides summing to at most zero, by separation from the open positive orthant. Choose an extreme ray of the cone of dependences. Its support has size at most three since a second independent dependence on that support permits perturbation in both signs. For three normals use integral coefficients given by pair determinants, and for two take determinants against any independent row. Thus their magnitudes are at most $`D`$.

**Step 12 [10–11].** At equality choose one such certificate per $`k`$. The resulting closed conditions on phases and the box bounds cut out a polytope consisting only of equalities by Step 2. It is finite by Step 10 and hence a singleton. The right sides belong to $`\frac1n\mathbb Z`$ and integral row norms are at most $`3D`$. Cramer's rule and Hadamard give part 2. The classification is effective: put an independent pair of rows in Hermite coordinates, bound all others by Step 9 and Cramer's rule, and check the indicated phases by Step 11.

**Step 13 [parallel example].** Merged widths can alternate. Take $`a>b\ge1,\ c\ge1,\ n=2(a+b+c)`$ with $`a,b,c`$ integers. In each of $`x,y`$ forbid intervals centered at $`0,1/2`$ of respective radii $`a/n,b/n`$. In each of $`x+y,x-y`$ forbid the interval centered at zero of radius $`c/n`$. Split each into touching intervals of length $`2/n`$. No direction carries half the rows. If the first two families clear strictly, both $`\|x\|,\|y\|`$ lie in $`(a/n,1/2-b/n)`$, so one of $`x\pm y`$ has distance below $`c/n`$. This gives equality with no simultaneous zero of the original rows.


**Step 14 [checks].** The [oracle](../oracle.py) checks the strict dependencies of Step 11 at 490 shifted systems of three through six rows with nine equalities including repeated tests. It also verifies the Step 13 upper bound and a matching rational witness for 18 choices of the three parameters.
