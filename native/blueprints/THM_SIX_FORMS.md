# THM_SIX_FORMS

[THM_SIX_FORMS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_TORSION_EXTENSION, THM_VOLUME_ANCHOR, INPUT_FOUR_SPEEDS].** For $`k\ge1`$ let $`T\subset\mathbb T^{k+4}`$ be a connected $`k`$-subtorus with no zero coordinate, and $`L(T)=\max_{x\in T}\min_i\|x_i\|`$. We classify $`L(T)<1/5`$. For comparison [Yi, Gill, Kim and Bu, Theorem A4.1](https://arxiv.org/pdf/2610.40694v3#page=125) classify $`k=2,3`$ below $`2/11`$.

Represent $`T`$ by nonzero integral rows on $`\mathbb T^k`$. Maximize $`|F|-a\operatorname{rank}F`$ on sublists, allowing the empty list, where $`5/2<a<1/(2L(T))`$. For $`s=\operatorname{rank}F`$ we have $`as\le |F|\le4+s`$, hence $`s\le2`$. On a connected component of each attainable $`F`$-fiber the outside rows are integral forms with shifts. Each outside sublist has size at most $`a`$ times its rank there, by maximality and rank contraction. The [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) lifts that phase with all outside distances $`>L(T)`$, since $`2aL(T)<1`$. Thus $`F`$ is nonempty with exactly the same clearance. In rank one the [four-speed theorem](https://arxiv.org/pdf/2610.40694v3#page=2) forces five rows, in rank two the size lower bound forces six. The others give free coordinates by rank.

**Step 2 [uses 1].** In rank two, five parallel rows give a five-speed circle times a free coordinate. Exactly four parallel rows are impossible since one can clear those at $`1/5`$, and on a component of the remaining fiber two tests of forbidden measure $`2/5`$ each do not cover. Henceforth no four are parallel. In a basis of their row lattice the six rows generate $`\mathbb Z^2`$. Any rank-two sublist of at most five rows clears $`1/5`$. Indeed orient representatives of two consecutive projective directions so their sum lies strictly in the intervening gap. Restrict to the circle on which the sum vanishes. No row vanishes there and the chosen pair agree up to sign, leaving at most four speeds.

**Step 3 [uses 2].** No line modulo five contains four rows, counting zeros. Otherwise four or five lie on that line and have rank two over the reals. Clear this sublist at $`1/5`$ and translate by the five multiples of a nonzero orthogonal digit divided by five. Each other row forbids at most two choices. Thus at most two rows vanish modulo five.

**Step 4 [uses 3].** For $`x=(y+\beta)/5`$, $`y\in\mathbb R^2`$, $`\beta\in\mathbb F_5^2`$, a row $`5w`$ needs $`\|wy\|\ge1/5`$. Each other row $`v`$ forbids at most two parallel lines in $`\beta`$, only one if $`vy`$ is integral. The following budgets never cover $`\mathbb F_5^2`$.

* At most eight lines in at most five directions with at most two per direction. Pad to eight lines and normalize the directions into the five slopes $`d\in\mathbb F_5`$. In the product of the eight affine equations, the highest part is

```math
\frac{(Y^5-YX^4)^2}{(Y-bX)(Y-cX)}
```

for some possibly equal $`b,c`$. Its $`X^4Y^4`$ coefficient is $`(b-c)^4-2\ne0`$. It survives reduction modulo $`X^5-X,Y^5-Y`$, ruling out vanishing everywhere by interpolation.
* One direction of capacity four and all others of total capacity four, each at most two. With four lines in the distinguished direction a remaining parallel line needs five others. For three lines pad to four, and otherwise apply the preceding budget.

Two zero rows are impossible. Clear both heavy tests at $`y`$ by the measure bound and apply the first budget to the remaining four distinct directions.

**Step 5 [uses 4].** Suppose there is one zero row $`5w`$. Call the other five rows light. Their classes in the projective line have multiplicities at most two by Step 3. Whenever $`fy,gy`$ are both integral for two light rows $`f,g`$, and the line budgets in Step 4 apply, we must have $`wy\in\mathbb Z`$. Indeed the image of this common kernel under $`w`$ is a circle subgroup avoiding the closed good interval, hence trivial. Consequently for $`f`$ nonparallel to $`w`$, and $`u`$ the real vector with $`fu=0,wu=1`$, we have $`|gu|\le1`$. For $`gu\ne0`$ apply the kernel assertion at $`u/(gu)`$.

**Step 6 [uses 5].** Suppose a direction modulo five is repeated by $`f,g`$. Step 5 applies to this pair by the first budget for the multiplicities $`(2,1,1,1)`$, or the second for $`(2,2,1)`$. If $`f`$ is nonparallel to $`w`$ take $`y=u/5`$. Then $`fy=0`$ and $`|gy|\le1/5`$. The two rows together forbid at most two lines since both forbid the line through zero. The same budgets give a good digit, impossible. Thus both are parallel to $`w`$ over the reals. There is exactly one repeated direction and the three other rows are all nonparallel to $`w`$.

**Step 7 [uses 4–6].** For any two of those three singletons Step 5 applies by the second budget. In the digit plane choose coordinates $`(z,t)`$ so the repeated bans are $`z=\mathrm{constant}`$. The three singleton directions give three different slopes. Choose one $`f_0`$ whose slope is not the midpoint of the other two, and shear to give it slope zero. The others now have slopes $`b,c`$ with $`b+c\ne0`$. Put $`y=\rho u`$ using Step 5 with $`f_0`$, for $`1/5\le\rho\le4/5`$. The singleton bans are fixed over this interval. They are

```math
t=0,\qquad t=bz,\ bz+b',\qquad t=cz,\ cz+c',
```

since each of the two other evaluations is nonzero of fixed sign and absolute value below one. They can exhaust $`t`$ only when the sum $`2(b+c)z+b'+c'`$ vanishes, for at most one $`z`$. Thus $`f,g`$ of Step 6 (the repeated rows) must together forbid at least four $`z`$ throughout. Each of their evaluations $`h\rho`$ therefore avoids integers throughout, forcing $`|h|<5/4`$. Indeed if $`m=\lfloor4|h|/5\rfloor\ge1`$, then $`|h|/5<(m+1)/4\le m`$. At $`\rho=1/5`$ the two bans now share zero, impossible.

**Step 8 [uses 5].** If the five light directions are all distinct modulo five, Step 5 applies to every light pair by the first budget. Orient and cyclically order their real rays in a half-plane so the first four are nonparallel to $`w`$. Take a digit vector $`d`$ with $`a_j=v_jd\ne0`$ for all five rows, using the missing direction. For each $`i=1,2,3,4`$ take $`f=v_i,\ y=u/5`$. On $`\beta=\xi d,\ \xi\ne0`$ row $`i`$ never fails. The others have nonzero evaluations $`v_jy`$ of absolute value at most $`1/5`$, of opposite signs on the two sides of $`i`$. Thus covering all four $`\xi`$ requires

```math
\{a_j:j<i\}\cup\{-a_j:j>i\}=\mathbb F_5^\times,
```

by solving the forbidden equations for $`\xi^{-1}`$ up to common sign. Sum the entries and compare consecutive indices to obtain $`a_i+a_{i+1}=0`$ for $`1\le i\le3`$. This gives $`a_2=a_4`$, contradicting the test at $`i=1`$.

**Step 9 [uses 3,8, OBJ_TORSION_EXTENSION].** With no zero rows modulo five, all six directions must occur or a fifth-torsion point clears $`1/5`$. Write $`T`$ now for the six-row plane. For $`m\ge1`$ denote its $`m`$-torsion by $`T[m]`$. Put

```math
G=\begin{pmatrix}1&0\\0&1\\1&1\\2&1\\3&1\\3&2\end{pmatrix},
  \qquad U=G\mathbb T^2.
```

We give the full finite tests in [verify_six_forms](../oracle.py). For a matrix $`R`$ representing $`T[5]`$ and a word $`w\in(\mathbb Z/m)^6`$, test whether every $`w/m+R\beta/5`$ fails to clear $`1/5`$, with $`\beta\in\mathbb F_5^2`$. This is an integer comparison of the residues of $`5w+ mR\beta`$ modulo $`5m`$ with $`[m,4m]`$.

Normalize the first two rows to unit vectors over $`\mathbb F_5`$. Up to order and signs the others are $`(s_i,i s_i)`$, $`s_i\in\{1,2\}`$ for $`1\le i\le4`$. Among these 16 matrices, ten admit a two-dimensional binary space of words passing the failure test at $`m=2`$ and each such space is unique. These ten are precisely the normalizations of $`G`$ by choosing an ordered pair for the first two rows and a relative sign. The check takes all pairs of distinct failing nonzero words and retains exactly those whose binary sum also fails. Thus after signed permutation $`T[5]=U[5]`$ and $`T[2]=U[2]`$.

**Step 10 [uses 9].** For each dyadic $`m\ge4`$ represent $`T[m]`$ as a graph on the first two coordinates. This works since they give an invertible matrix modulo two. If $`T[m/2]=U[m/2]`$, the graph matrix at level $`m`$ has the form $`G+(m/2)E`$ with the first two rows of $`E`$ zero, the last four binary. At $`m=4,8,16`$ the same exact tests leave only $`E=0`$ out of 256 choices at each level. It suffices to check parameter pairs with some odd entry.

For $`m\ge32`$ if $`E\ne0`$, choose a nonzero column $`e`$ of $`E`$. Then $`T`$ contains $`e/2`$ plus a translate in $`U`$ of $`U[5m/2]`$, by taking the corresponding graph column and adding $`U[m/2]`$ and $`U[5]`$. For each of the fifteen shifts $`e/2`$ the finite check on $`e/2+U[20]`$ attains clearance at least $`1/4`$. Round the two parameters of this witness to the translated grid. The loss is at most $`5/(5m)=1/m`$ since every row of $`G`$ has norm at most five in $`\ell^1`$. This contradicts $`L(T)<1/5`$. Thus $`T=U`$ by density of dyadic torsion.

**Step 11 [uses 1–10].** The six distances for $`U`$ are the pairwise distances of $`0,x,y,z`$ with $`x+y+z=0`$ modulo one, using $`x=A,y=A+B,z=-2A-B`$ in input coordinates $`(A,B)`$. Up to negation, for positive clearance the three ordered representatives have sum one, forcing clearance $`\le1/6`$ with equality at $`1,2,3`$ divided by six. This value occurs for speeds $`1,2,3,4,5`$. Thus in clearance convention, for every $`k\ge1`$,

```math
S_k(k+4)=\operatorname{acc}S_k(k+5)=S_1(5)\quad\text{on }(0,1/5].
```

The endpoint is attained by four consecutive speeds beginning at one with one repeated. Indeed any distinct limiting sequence of values in $`S_k(k+5)`$ has a subsequence with every integral character eventually trivial or eventually nontrivial on the corresponding subtorus. Those eventually trivial form a saturated lattice. Its kernel contains all sufficiently late tori by finite generation, and their Haar measures converge to its Haar measure by characters. Thus the clearances converge to its clearance, and it must have larger dimension, since equal dimensions would force eventual equality. The limiting torus has codimension at most four. The same rank bound of Step 1 for smaller codimensions either gives a line on at most four rows, impossible strictly below $`1/5`$, or no nonempty maximizing sublist, also impossible. At the endpoint the number $`1/5`$ is already realized. Conversely append to a five-speed list a large multiple of all maximizing-time denominators. The maximum strictly decreases since the old maximum occurs only at finitely many rational breakpoints or intersections and the added speed vanishes at each. Moving an old maximizer by half the reciprocal added speed proves convergence, and adding free coordinates gives the lower inclusion.
