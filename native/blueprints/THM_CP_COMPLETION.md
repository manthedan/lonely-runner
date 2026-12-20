# THM_CP_COMPLETION

[THM_CP_COMPLETION](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_CP_DEFECT].** Let $`X`$ be stationary simple on $`\mathbb R`$ with marks in a nonempty compact metric space $`E`$ (a singleton is allowed), intensity $`dx\,\lambda(da)`$ with $`m=\lambda(E)<\infty`$. Write $`\alpha^{(2)}`$ for ordered distinct-point expectation. Assume

```math
D=dx\,dy\,\lambda(da)\lambda(db)-\alpha^{(2)}\ge0.
```

Call $`D`$ completely positive (CP) if on every finite family of disjoint bounded continuity cells $`B_i\subset\mathbb R\times E`$ the matrix $`D(B_i\times B_j)`$ is a finite sum of $`zz^t`$ with $`z\ge0`$. Continuity refers to intensity. The following are equivalent.

* $`D`$ is CP.
* For every $`\eta>0`$ there is an independent stationary addition of intensity $`\eta`$ in total giving the superposition exactly product ordered factorial measure at its new intensity, marks included.
* $`X`$ is a local weak limit of stationary processes whose intensities converge weakly in marks to $`\lambda`$ and whose ordered factorial measures converge vaguely to $`dx\,dy\,\lambda(da)\lambda(db)`$.

Also, any such limit is automatically simple with the stated intensity and $`D\ge0`$. This characterizes the defects permitted by escape of second moments. No higher moment assumptions are made.

**Step 2 [necessity].** Work first on the candidate limit, with no simplicity assumption. Local counts have uniformly bounded second moments by compact cutoffs. Hence first moments pass and lower semicontinuity gives domination of the ordered factorial measure by the limiting product. Indeed the integral of a nonnegative continuous compactly supported test against the sample pair measure is continuous by subtracting the single-point diagonal from the product. Domination excludes multiplicities, even with different marks at one location. Counts $`Z`$ in the chosen cells converge jointly in law by null boundaries. For each integer $`K`$, the contribution of $`\sum Z_i>K`$ to the prelimit raw second matrix is CP. The cone is closed since its trace-one section is the convex hull of a compact set of rank-one matrices and hence compact in finite dimensions. The raw second matrices converge to the product plus the prescribed one-point diagonal, which cancels on subtraction. First pass to the limit subtracting the bounded contributions, then send $`K\to\infty`$ to get the CP assertion.

**Step 3 [bounded mass].** By stationarity write $`D=dx\,h(d(y-x),da,db)`$, using translation invariance in the first location at fixed difference and marks. Nonnegative variance of counts in an interval of length $`T`$ gives

```math
\int (1-|r|/T)_+\,h(dr,da,db)\le m.
```

Thus $`H=\int h\le m`$. When $`H=0`$ simply add an independent Poisson process of the desired intensity with constant mark.

**Step 4 [CP to cluster shapes].** Suppose $`H>0`$. Partition $`[0,T)\times E`$ into finitely many continuity cells of diameter at most $`1/T`$, using covers by balls of null boundary in the mark space. Decompose the CP matrix as $`\sum_z zz^t`$ with nonzero factors. Choose a factor with probability proportional to $`\|z\|_1^2`$ and make a probability $`P`$ putting masses $`z_i/\|z\|_1`$ at fixed cell representatives. For independent draws $`(x,a),(y,b)`$ given $`P`$, the unconditional law of $`(y-x,a,b)`$ tends weakly to $`h/H`$. Indeed before rounding the representatives the normalized restriction of $`D`$ gives $`(1-|r|/T)_+h`$ normalized to mass one. Rounding changes the arguments by at most $`4/T`$.

**Step 5 [anchoring, uses 4].** Translate $`P`$ by minus the real coordinate of a further independent draw given $`P`$, obtaining $`P'`$. The laws of $`P'`$ are tight on the space of probability measures. In fact their expected mass off $`[-R,R]\times E`$ is a difference tail in Step 4. Along integer $`T\to\infty`$, choose $`R_j`$ so this is at most $`\epsilon 4^{-j}`$ for every $`T`$ used. With probability at least $`1-\epsilon`$ all those outside masses are at most $`2^{-j}`$, a closed tight family. Extract a limiting random probability $`Q`$. Pair differences and marks are unchanged by the shift, so by continuity of products the averaged law from two independent draws given $`Q`$ is precisely $`h/H`$. The real marginal of $`Q`$ is diffuse almost surely, since $`D`$ has no mass at separation zero.

**Step 6 [exact repair, uses 5].** Choose an integer $`k\ge2`$ with $`H/(k-1)\le\eta`$. Use independent Poisson parents at rate $`H/(k(k-1))`$, each drawing a fresh $`Q`$ and placing $`k`$ independent children from it relative to that parent. Keep only children. This stationary process has total intensity $`H/(k-1)`$, hence is locally finite. Ordered pairs of children of different parents give precisely the product of its intensity measures by Poisson independence. Same-parent pairs contribute $`dx\,h`$, since integrating the parent location gives Lebesgue measure on the first location and Step 5 gives the difference and marks. Add an independent Poisson process to make the total added intensity $`\eta`$. All cross terms with the original process are product terms, and the extra $`dx\,h`$ cancels the deficit exactly. The product pair law excludes coincidences. Finally additions of intensity tending to zero disappear locally in probability, proving the remaining implication.

**Step 7 [scope].** The correction need not have the same relative frequencies of marks as the original process. An exact multiplicative rescaling is unnecessary. This is a statement about point processes, without any claim that the added points come from speeds.
