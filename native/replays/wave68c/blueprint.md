# Wave 68C · Translated windows in two speed bands

## THM_W68C_PROGRESSION_MISS

**Step 1 [OBJ_W68C_RETURN].**
Time $`t`$ is uniform modulo one. A $`K`$-hit means $`\|vt\|\le K/N`$, with distance to integers.
Fix $`0<c\le1,\ K\ge1,\ 0<\epsilon<1/4`$, integer $`N>4(K+1)`$ and positive integer step $`g`$.
Set $`\gamma=c/(2(K+1)),\ J=\lfloor\gamma\epsilon N\rfloor\ge8`$.
Condition on the union $`D_g`$ of windows $`\epsilon\le N(jgt-a)\le2\epsilon`$ with $`2\le j\le J,\ a\in\mathbb Z,\ (j,a)=1`$.
Two witnesses give $`|ja'-j'a|\le4J\epsilon/N<1`$, hence coincide. Thus
$`\Pr(D_g)=(\epsilon/N)\sum_{j=2}^J\varphi(j)/j\ge\epsilon J/(8N)`$.
Indeed including 1 the sum is at least $`J(1-\sum_{m\ge2}m^{-2})\ge J/4`$ by the union bound over prime divisors and integral comparison after 2.

**Step 2 [uses 1, removing coincident centers].**
For any integer $`v\ge cNg`$, conditional on $`D_g`$ the probability of a $`(K+1)`$-hit is at most $`64(K+1)/N`$.
Indeed the center $`a/(jg)`$ of the witness and a hitting center $`b/v`$ cannot coincide modulo one. Using nearest lifts, coincidence would give
$`|vt-b|\ge v\epsilon/(Njg)\ge2(K+1)/N`$.
Now drop primitivity and enlarge the witness to $`\|jgt\|\le2\epsilon/N`$, counting only distinct centers.
Put $`w=jg,\ d=(v,w),\ L=vw/d`$. Modulo one, center differences form the mesh $`1/L`$ with multiplicity $`d`$ by the cyclic group homomorphism.
The overlap of intervals of radii $`2\epsilon/(Nw),(K+1)/(Nv)`$ is even and nonincreasing in absolute separation on the line, supported inside $`(-1/2,1/2)`$.
Omitting zero, the two right-endpoint sums cost at most $`dL`$ times its integral, the product of the two lengths.
This gives $`8\epsilon(K+1)/N^2`$ per $`j`$. Sum and divide by Step 1.

**Step 3 [uses 1–2, progression amplification].**
For fixed positive integers $`r,s`$ with $`rg/s`$ integral, consider any subset of $`h+(rg/s)[CN]`$ above or at $`cNg`$, where $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$, $`C>0`$ and $`h`$ is integral.
If one such $`v`$ has a $`K`$-hit on $`D_g`$, then all $`v+\ell rjg`$ for $`0\le\ell\le\lfloor1/(2r\epsilon)\rfloor`$ have $`(K+1)`$-hits since $`\ell r|jgt-a|\le1/N`$.
These distinct labels belong to $`h+(rg/s)[(C+s)N]`$ and remain above or at $`cNg`$. By Step 2 their enclosing list above this cutoff has conditional expected count at most $`64(K+1)(C+s)`$.
Thus the conditional probability of any original hit is at most $`128r\epsilon(K+1)(C+s)`$.

**Step 4 [uses 1–3, countable pieces].**
Let $`N\to\infty`$, allowing $`g=g_N`$. Suppose a list above or at $`cNg`$ is partitioned into pieces as in Step 3 with fixed parameters per index, eventually for each index.
Require that after the first $`m`$ pieces the limsup total remaining size divided by $`N`$ tends to zero as $`m\to\infty`$.
For any fixed $`K`$ and arbitrarily small fixed $`\epsilon`$, the probability of $`D_g`$ and no $`K`$-hit on the list has positive liminf. In fact this holds for every sufficiently small fixed $`\epsilon`$.
First choose the truncation so Step 2 costs less than $`1/4`$ in limsup for the tail, then choose $`\epsilon`$ so Step 3 costs less than $`1/4`$ in total for the prefix. Apply Step 1.
This order handles unbounded denominators $`s`$ and unbounded progression lengths in units of $`N`$.

## THM_W68C_MIXED_BAND

**Step 5 [OBJ_W68C_FIBERS, statement].**
Fix $`0<c\le1,\ C\ge2,\ 0<\rho<1/2`$. For integers $`N\to\infty`$, let $`M\ge N`$ be real and $`V=A\sqcup B`$ consist of at most $`N`$ distinct positive integers,
$`A\subset[cN,CN],\ B\subset[M,CM],\ |B|\le3N/4`$.
Let $`W_\rho`$ consist of $`t=(a+x/N)/q`$ modulo one for $`2\le q\le\rho N,\ (a,q)=1,\ 0<x<\rho`$.
We prove a uniform positive lower bound on the measure in $`W_\rho`$ having no 1-hit. Suppose along a sequence this measure tends to zero.
The runner and return events are periodic modulo one, so time uniform modulo $`N!`$ gives the same probabilities and allows the frame inputs below.

**Step 6 [uses 5, extracting progressions].**
Keep $`A`$ as one step-1 piece. From $`B`$ successively remove at stage $`i`$ the intersection of the remainder with a translated positive-integer-step progression of length $`iN`$ maximizing that intersection.
Extract until every fixed removed proportion has a limit $`\alpha_i`$ in units of $`N`$. Their sum is at most one.
Stop at a diagonal $`i_N\to\infty`$ so slowly that the sum of absolute proportion errors through $`i_N`$ tends to zero.
Put the remainder and removed zero-limit pieces into $`S`$. Uniformly in step and translation, every progression of length $`LN`$ for fixed $`L`$ meets $`S`$ in $`o(N)`$ labels.
Indeed for each fixed $`i\ge L`$ the remainder intersection has limiting upper proportion at most $`\alpha_i`$ by maximality, and the added pieces cost $`o(N)`$. Send $`i`$ to infinity.

**Step 7 [uses 5–6].**
Group the remaining pieces including $`A`$ by eventually fixed rational step ratio. By further diagonal extraction all other step ratios escape in reduced height (maximum of reduced numerator and denominator).
Use representative $`g=1`$ for the base group, and one actual step per other group.
For a representative capturing proportion $`\alpha_i>0`$ in the band, $`(\alpha_i N/2)g\le CM`$ eventually by span. Hence all labels in its group are at least $`c_g Ng`$ for fixed $`c_g=\alpha_i/(2C)>0`$. Use $`c_1=c`$ for the base group.
The normalized sizes converge in sum by Step 6, so each group satisfies the tail requirement of Step 4. At each fixed prefix the progressions have the required fixed rational ratios.

**Step 8 [uses 6–7, INPUT_AFFINE_COLORS].**
Here are the precise frame tests for a finite prefix. Within each group choose a basis among offsets $`h_i`$ modulo rational combinations equal to $`gj/d`$, $`d`$ fixed positive integral, $`j`$ integral of size $`O(N)`$.
Decide each bounded test by extraction first (countably many integer coefficients, denominators and bounds). Such combinations form a rational subspace by clearing denominators.
With basis vector of offsets $`h`$, each piece can therefore be written $`dv=gj+h^\top b`$ with fixed $`d,b`$, $`|j|=O(N)`$ and a deterministic selection mark on the horizontal indices. Use separate marks per piece. Explicitly, substitute each rational step ratio and each offset expansion into the progression, then multiply by a common denominator to get the displayed representation.
No nonzero relation $`gj+h^\top b=0`$ with $`|j|/N+|b|`$ bounded survives on any subsequence by the basis choice.
The cited rank-one independence theorem gives independent limiting marked observations across these separated groups, including all fixed congruence levels.
A hit is read on $`(j/N,N((gj+h^\top b)t-n),b)`$ by the mark, $`d\mid n`$ and vertical absolute value at most $`dK`$.
Step 1 is read on the zero layer by the primitive lattice columns in its rectangle. Removing $`j=1`$ costs $`O(1/N)`$. Primitivity is visible in any integral lattice basis.
These bounded tests have null boundaries by the ordinary Haar frame law (or by the first moment in shrinking strips, excluding the zero column). Thus the independence applies to the events themselves.

**Step 9 [uses 7–8, THM_W68C_PROGRESSION_MISS].**
Fix an integer $`H\ge1`$, set $`K=1+CH`$. For the base group require $`D_1`$ of Step 1 with $`c_1`$ and sufficiently small fixed $`\epsilon<\rho/4`$.
Let $`E_N`$ require this and no $`K`$-hit on $`V\setminus S`$. Its probability has positive lower limit on the extracted sequence.
Indeed pass to joint limits of finite tests. Each group's avoidance probability is positive by Step 4, even with the extra base condition.
Truncating within groups or across groups costs at most $`2K/N`$ times the omitted size before conditioning. Hence the finite independence passes to the full group events, with joint probability their infinite product.
This product is positive since outside the base the sum of failure probabilities is at most $`2K`$ by the raw size bound.
On $`E_N`$ every $`t+u/(NM)`$, $`|u|\le H`$, still belongs to $`W_\rho`$ since $`jH/M\le\gamma\epsilon H<\epsilon/2`$ in Step 1. All structured labels still avoid 1-hits since $`v/M\le C`$.

**Step 10 [uses 5–9, THM_AFFINE_PAIRS, INPUT_DISTINCT_UI].**
Elect the least label of $`S`$ at every rational center $`n/v`$ it supplies, with $`\omega_v`$ the fraction won modulo one. Its interval contains all losing intervals there.
In the $`u`$ coordinate give each elected center position $`-N(vt-n)/y_v`$ and length $`2/y_v`$, $`y_v=v/M\in[1,C]`$. Take all integer lifts.
Extract a weak limit $`\lambda`$ of $`N^{-1}\sum_{v\in S}y_v\omega_v\delta_{2/y_v}`$ on the compact length range. Thus $`\int a\,d\lambda(a)\le3/2`$.
For the laws given $`E_N`$, the limit of the intensity measures is $`du\,\lambda(da)`$ and the ordered distinct-point factorial second measures converge to its product.
Indeed a position interval $`I`$ on a length bin tests $`N(vt-n)\in-y_v I`$ on selected labels, with unconditioned mean $`|I|\sum y_v\omega_v/N`$ there.
For finite truncations Step 6 supplies translated sparsity and Step 8 the observation hypotheses of Affine Pairs. It preserves the means and gives the product after subtracting the identical point, conditional on these observations in joint limits.
For each fixed truncation one may extract the observations afresh since the conditional identities fix the mixed moments with its indicator in every joint limit.
For bins with null boundary pass to the full event by Step 9. On any fixed position box all counts are bounded by distinct hit centers in a fixed scaled radius, whose squares are uniformly integrable by the cited input.
Thus changing the indicator on an event of vanishing probability costs vanishing mixed moments, even for products. Divide by the positive limiting probability. Rectangles determine both limiting moment measures.

**Step 11 [uses 5, 9–10, THM_VARIABLE_PALM].**
Choose the subsequence for $`\lambda`$ before varying $`H`$. For each fixed $`H`$ take a local weak limit of these conditional counting measures on position and length. Bounded second moments give tightness on each compact box and pass the first moments. Factorial measures are at most product by lower semicontinuity on nonnegative compact continuous tests (subtract the continuous diagonal before taking limits).
At each fixed $`|u|\le H`$ the conditional probability of missing $`u`$ tends to zero by Steps 5 and 9, translation invariance of unconditioned time and division by $`\Pr(E_N)`$. Hitting $`u`$ by a closed interval is a closed event since lengths lie in $`[2/C,2]`$. Thus the limit covers there, simultaneously by rational tests and local finiteness.
Translate by an independent uniform point of $`[-H,H]`$ to the origin, preserving the intensity and product bound. Send $`H`$ to infinity along a further local weak limit by the same compactness argument, keeping the same $`\lambda`$.
This law is stationary since each fixed translation changes the averaging law by vanishing total variation. It covers zero almost surely, and factorial domination excludes coincident points.
Variable Palm rules out even a sequence of stationary interval laws with this product bound, mean length at most $`3/2+o(1)`$ and miss tending to zero. The constant sequence contradicts it. This proves Step 5.

**Step 12 [uses 5, 11, common offset].**
Write $`\eta>0`$ for the eventual lower bound and $`\sigma=\eta/8`$. Raising the threshold to $`(1+2\sigma)/N`$ loses at most $`4\sigma`$ by summing shell lengths.
Let $`P_q(x)`$ be the fraction of units clearing this higher threshold at $`(a+x/N)/q`$. The integral over $`0<x<\rho`$ of $`\sum_{2\le q\le\rho N}\varphi(q)P_q(x)/(Nq)`$ is at least $`\eta/2`$ by change of variables.
Thus at some common $`x`$ the sum exceeds $`\eta/2`$. At least $`\eta N/4`$ moduli have $`P_q(x)\ge\eta/4`$ since each summand is at most $`1/N`$.
Every winning unit retains clearance above $`(1+\sigma)/N`$ on the closed time window of radius $`\sigma/(CMN)`$ there. This counts successful units without assuming a bound on the average number of hits on the others.

**Step 13 [uses 12, OPEN_W67D_MIXED_BAND application].**
Take $`N=k+1,\ A=(\lfloor k/4\rfloor,\lfloor k/2\rfloor]\cap\mathbb Z`$, $`|V|=k`$, $`B\subset[M,2M]`$, $`M\ge N`$. Then $`c=1/5,C=2,\rho=1/4`$ work and $`|B|\le3N/4`$ by floors.
For admissible $`q`$ the protected set requires $`\|vu\|\ge1/N`$ on speeds divisible by $`q`$. On its intersection with an interval, $`F_q`$ averages the number of other speeds below threshold at $`u+a/q`$ over offsets and units.
Subtract $`1/2`$ from any winning time window. At modulus 2 the even speeds are strictly protected throughout and the only unit sees no odd hit. Hence $`F_2=0`$.
Construct such a window without knowing constants by cutting one period at all $`(m\pm1/N)/v`$ in range and taking the middle half of any longest strict cell, then subtracting $`1/2`$. A midpoint tests the entire open cell because threshold equality requires a cut. This takes polynomially many exact operations for $`k^3\le M\le k^4`$. No occupancy assumption is needed.

**Step 14 [finite replay and OPEN_W68C_LARGER_TAIL].**
At $`k=80,\ M=k^3`$ take the Step 13 base and $`B=12488[41,81]\cup(M+[20])`$, with integer intervals. The overlap has one label. Every denominator through 81 occurs, and $`\gcd(b,360360)`$ includes intermediate values.
At $`x=1/5`$ all units for $`q=2,3,4`$ clear on windows of radius $`1/(20MN)`$ around their Step 12 times, so all three averages vanish on the corresponding offsets.
For each fixed $`0<\xi<1/4`$, does the Step 5 conclusion persist with $`|B|\le(1-\xi)N`$? The resulting mean-length budget $`2(1-\xi)`$ need no longer fall within Step 11's exclusion.
