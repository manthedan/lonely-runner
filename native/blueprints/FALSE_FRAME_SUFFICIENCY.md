# [FALSE_FRAME_SUFFICIENCY](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [scope, also FALSE_LINEAR_COST]. On any determinant-one real plane lattice read all nonzero lattice vectors $`(X,Y)`$ in $`|X|\le2,\ |Y|\le1`$, modulo sign. Group eligible multiples on each primitive ray, and let a hit on any eligible multiple activate its ray. A linear test requires total activation probability at least one. A local pair test requires that the prescribed unary laws of whole ray lists and their independent laws on every pair of distinct rays extend to a probability distribution covering this frame. A different extension may be chosen for each frame. It implies every Hunter–Worsley forest inequality, even with known intersections of bits on one ray. These tests ignore compatibility of several frames and Fourier structure of a common sequence.

Step 2 [profiles]. Write $`A,B,D`$ for residue-independent marginals on the shells $`(0,1/2],(1/2,1],(1,2]`$ of $`|X|`$, and take marginal 1 at zero. Zero occurs only on a null set of generic frames. For an entire primitive ray use one uniform $`U`$ on $`[0,1]`$ for all its rows. Test $`U`$ against the marginal, replacing $`U`$ by $`1-U`$ at odd $`\lfloor\log_2|X|\rfloor`$. This specifies consistent marginal laws for every finite list of multiples, irrespective of the primitive finite label.

Step 3 [elementary geometry]. Some row has $`|X|\le1`$, since the square $`[-1,1]^2`$ has area four. For the same reason each of the three index-two sublattices from the three lines modulo 2 has a row in the full rectangle of area eight. Indeed slightly enlarging each halved box gives area above the covolume, so two points are congruent by integration over a fundamental region. Take differences and pass to the closed limit by discreteness. If one ray contributes two rows, its primitive vector and double are both present. Otherwise no even vector is present and the three sublattices give three distinct rays.

Step 4 [uses 2–3]. Take $`(A,B,D)=(1/2,3/4,1/4)`$. The total positive mass is $`7/8`$. Any primitive vector and its double in the frame activate their ray surely by Step 2. Without such a pair, three rays have individual probabilities at least $`1/2,1/4,1/4`$, respectively. This passes every linear test, even after arbitrary fusion within a ray. For height bound $`C>2`$ one may additionally saturate $`(2-\epsilon,2+\epsilon)`$ for $`0<\epsilon<\min(C-2,1/16)`$, keeping mass below one and passing all such tests with a saturated Case 1 neighborhood.

Step 5 [uses 2–3]. Take $`(A,B,D)=(1/2,1/2,1/2)`$, mass one. If a ray activates surely, use independent rays. Otherwise take any three rays, impose odd parity on their three eligible activation bits, and use independent fair bits on all other rays. The three bits are pairwise independent and uniform. All finite multiple lists are deterministic functions of the bit on their ray, with laws as in Step 2. This passes every local pair test.

Step 6 [sharp in these three shells]. Three strict frames are given by bases

```math
((1/8,2/5),(-5/2,0)),\quad
((4/5,0),(0,5/4)),\quad
((6/5,-2/5),(13/10,2/5)).
```

Inverting each basis gives respectively just two rows of types $`AA`$, two of types $`BD`$, and three distinct rays of types $`ADD`$. No other vector touches the boundary, so these tests persist on open sets. Thus $`A\ge1/2,\ B+D\ge1,\ A+2D\ge1`$. The cost $`(A+B)/2+D`$ is at least $`1/2+(A+D)/2\ge7/8`$. The local pair test adds $`A+2D-2AD\ge1`$ by subtracting both overlaps with the first ray. Hence $`A=1`$ or $`D\ge1/2`$, giving cost at least one. These bounds require no choice of radial coupling.

Step 7 [uses THM_THREE_RAYS]. Neither displayed profile can be the corresponding limit of almost-covering sequences with no additional positive-mass rows. On the last open set, all three probabilities are below one and their sum is at most $`3/2`$. Step 4's optional sliver can be made small enough to avoid that same frame. Thus the connected-factor obstruction is genuinely stronger than the local pair tests.

Step 8 [finite diagnostics]. The oracle uses all 9,100 HNF presentations of determinant $`d^2`$ divided by $`d`$ for $`d\le24`$, with 39,288 signed representatives and 6,340 frames containing a doubled row. It verifies both bounds and all three strict templates. The shell mesh of denominator 80 gives 133,081 feasible triples for the three linear inequalities and 103,361 after the displayed pair inequality. Among these the lower bounds are attained once and twice, respectively. The odd parity law passes 12,544 exact pair checks.
