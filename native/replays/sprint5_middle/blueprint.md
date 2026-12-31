# Three middle classes by a coprime coupling

**Step 1 [claim].** Take $`C=9/4`$ or $`7/3`$, actual distinct positive integer speeds $`V_n`$ through $`\lfloor Cn\rfloor`$, $`|V_n|\le n+o(n)`$, with $`\Pr_t(\min_{v\in V_n}\|vt\|>1/n)\to0`$ on the unit circle.
Let $`f`$ be a subsequential weak density of $`n^{-1}\sum_{v\in V_n}\delta_{(v/n,v)}`$ against length times Haar probability on $`[0,C]\times\widehat{\mathbb Z}`$, extended by zero. Thus $`0\le f\le1,\ \int f\le1`$.
Assume Case 1, meaning no profinite unit $`s`$ makes $`\sum_{j\in\mathbb Z}(f(x+2j,r+js)+f(-x-2j,-r-js))=1`$ almost everywhere.
Set $`a=1-C/3,\ A=2-a,\ I=(1,A),\ W=(A,2)`$.
**There exists a uniform $`\delta>0`$ such that for every pair $`S`$ of classes mod 6, $`\int_{x\in I,\ r\bmod6\notin S}f\ge\delta`$.**
By THM_W80E_MIDDLE_AND_MOD6 the only possible support pair is $`S=\{1,5\}`$. Suppose henceforth that in $`I`$ all other classes are absent. All function statements are almost everywhere.
Use $`H_b(y)`$ for mean occupancy conditional on class $`b\bmod6`$, $`D_r(x)=1-H_r(x)`$ for mean deficit. Integrating a class mean carries factor $`1/6`$. By THM_W80E_UNIT_MEAN_EXT,

```math
U=\int_{x\in W,\ (r,6)=1} f\ \ge\ 5a/36.
```

**Step 2 [THM_ALL_RAYS Steps 8–9].** A strict determinant-one lattice frame gives the positive horizontal hit labels in the window $`(0,C]\times[-1,1]`$, with primitive profinite marks on a generating pair. For columns $`(x,R),(y,-S)`$ with $`yR+xS=1`$ this is the cited shear with denominator $`y`$ and parameter $`-S`$. The relevant hit sum is at least one. Indeed a fused ray's activation is at most the sum of the occupancies of its multiples by the finite union bound and change of variables in the weak limit. For a single label its activation is its occupancy. On a three-direction frame with a zero hit, **one of the other two occupancies equals one**, since otherwise the total activation is below two and no ray is certain.
The projection of primitive pairs onto one mark has positive conditional completion probability almost surely, also with any compatible partner class mod 6. Outside 2,3 the probability is $`\prod_{p\mid r,\,p\ge5}(1-1/p)>0`$ by finiteness in expectation of $`\sum_{p\mid r}1/p`$.

**Step 3 [2, geometry after BARRIER_W58A_TRIPLES Steps 10–12].** Here are the constructions used, including at $`7/3`$, beyond that card's stated scope. In each triple take $`0<x<1<y<A,\ x+y<A`$.
* M gives $`x,y,x+y`$ if $`y>C/2,\ x+2y<3`$. Choose $`R`$ just above $`(1+x)/(y+2x)`$ with $`S=(1-yR)/x`$. Then $`1/2<R<1,\ 0<S<1,\ R+S>1,\ 2R-S>1`$.
* X gives the same if $`x+2y>C,\ 2x+3y<4`$. For $`y>C/2`$ use M, since $`x+2y<(4+y)/2<3`$. Otherwise on $`yR+xS=1`$ interpolate from just inside $`R>3/4,\ S>1/2,\ 2R-S>1`$ near $`(3/4,1/2)`$ towards $`(1,1)`$. The initial weighted sum is below one and the terminal one above. In both constructions opposite coefficients miss by $`R+S>1`$, a second $`y`$ fails by size or vertical coordinate alone and $`x+2y>C`$ excludes mixed rows with two $`y`$'s. Two $`x`$'s with at most one $`y`$ fail vertically.
* D2 gives $`x,2x,y`$ if $`0<x<1<y<C,\ x+y>C,\ 2x+y<3`$ (here no restriction on $`x+y`$ from $`A`$). Choose $`R`$ just below $`(1-x)/(y-x)`$. Then $`1/3<R<1/2,\ 1/2<S<1,\ R+S>1`$, proving the list.
* For pure rows, zero shear with $`k<q<k+1,\ q>C+kx`$ gives just $`x,\dots,kx`$ when $`kx<C`$. Indeed only coefficients of $`x`$ through $`k`$ are allowed and a nonzero multiple of $`q`$ puts the result outside. For $`0<x<1`$ another pure row uses denominator $`x`$ at zero shear with generic companion, giving every multiple through $`C`$.

**Step 4 [2–3, averaging].** For M or X fix any primitive residues $`r,b`$ mod 6 of $`x,y`$, so $`\gcd(r,b,6)=1`$. The three conditional means on $`x,y,x+y`$ sum to at least one. Use independent Haar lifts at 2,3. At each $`p\ge5`$ put mass $`1/p`$ on each of the three distinct kernels of the forms in the projective line, distribute the remainder equally among other lines, then take uniform nonzero vectors on the chosen line and Haar lifts. Each output is Haar by scale invariance and its kernel mass. Local total variation from the independent product is $`O(p^{-2})`$, by comparing line masses with $`(p-1)/p^2`$. Thus the infinite product law is absolutely continuous by truncating to finitely many changed factors and taking the total variation limit. This justifies averaging the primitive inequality.

**Step 5 [2–3, OBJ_SPRINT5_COPRIME_CONTRACTION].** If only the low label and one middle label survive, write $`D,H`$ for their respective conditional deficit and occupancy at those real coordinates. The two labels are a unimodular basis. Independently lift their classes at 2,3 and at $`p\ge5`$ sample their two divisibility indicators with probabilities

```math
(10,01,00)\ \longmapsto\ (1/p,1/p,1-2/p)
```

and independent conditional Haar coordinates. Again the marginals are Haar, the pair primitive, and the product law absolutely continuous since each local variation is $`O(p^{-2})`$.
On centered functions the conditional expectation operator has norm at most $`1/4`$. Locally only the centered divisibility indicator survives conditional averaging and its correlation is $`-1/(p-1)`$. At 2,3 centered functions vanish under averaging. On finite products expand orthogonally by constant and centered factors, then pass by density of finite-coordinate functions in $`L^2`$.
The two actual deficits have product zero by Step 2. Their variances are bounded by the Bernoulli variances at their means. Hence

```math
D(1-H)\le \tfrac14\sqrt{D(1-D)H(1-H)},\qquad
H\ge \Psi(D):=\frac{16D}{1+15D}\ge D.
```

This also holds for **bin means** if the entire product of the low and surviving middle bins qualifies except for null sets. Fubini gives $`\operatorname{ess\,inf}H\ge\Psi(\operatorname{ess\,sup}D)`$ by monotonicity. No averaging of a concave function is required.

**Step 6 [2–5, the upper half].** For $`1/2<x<C/3`$ the image $`2x`$ is in $`I`$ and even, hence absent. For

```math
C-A<x<3-C,\qquad 1/2<x<C/3
```

take D2 with $`C-x<y<\min(A,3-2x)`$. If $`x`$'s mark is odd take $`y`$'s class even and prime to three. If even and prime to three take $`y`$'s class 3. Thus only class 0 can have deficit there by Step 2.
On $`1/2<x<C/3`$ use a pure triple if $`x<(4-C)/3`$ or $`x>C/4`$, otherwise a pure quadruple. Use Step 3 with $`k=3`$ in the first region and the horizontal construction elsewhere, using $`5x>C`$.
Since $`3C/4\le A`$, a third image can contribute only for $`x>A/3`$ and a fourth only in the gap $`((4-C)/3,C/4)`$ when nonempty. For $`C/3<x<1`$ use the pure pair, whose second image also contributes only above $`A`$. A deficit is bounded by the indicated image occupancy or zero if none is available.

**Step 7 [6, overlaps].** Multiplication by $`k`$ on real coordinate and mark together preserves measure onto its image. These paid images all avoid the mass $`U`$. To keep them disjoint discard the following possible overlapping sources, charging at most their measure.
* $`3x`$ can meet $`2z`$ only for $`A/3<x<2/3`$ and $`x`$'s mark even. This whole interval lies in the D2 region, leaving class 0 only, of cost $`a/18`$.
* $`4x`$ can meet $`3z`$ only for $`x`$ in the gap, also in the D2 region. Discard all its class 0, costing $`\max(0,C/4-(4-C)/3)/6`$. Fourth images exceed two so cannot meet doubles.
The total loss $`L`$ is $`1/72,11/648`$ respectively. The deficit integral on $`(1/2,1)`$ is at most mass above $`A`$ minus $`U`$ plus $`L`$. Total mass at most one now forces

```math
\int_{0<x<1/2}(1-f)-\int_{x\in I}f\ \ge\ U-L\ \ge\
\begin{cases}1/48&C=9/4,\\1/72&C=7/3.\end{cases} \tag{1}
```

**Step 8 [2–5, lower half].** For $`0<x<1/2`$, M admits $`C/2<y<\min((3-x)/2,A-x)`$. If $`r=1,5`$, take $`b`$ even with $`3\mid r+b`$. Both middle labels vanish, so the low class is full. For $`r=0`$ take $`b=1,5`$ in turn, giving $`D_0(x)\le H_b(y)+H_b(x+y)`$ on M and X.
For $`r=2,4`$ set $`s=3-r\bmod6`$, and for $`r=3`$ let $`s=1,5`$ in turn. Taking $`b=s`$ kills the sum label, taking $`b=-s-r`$ kills the $`y`$ label. Thus $`H_s(y),H_{-s}(x+y)\ge\Psi(D_r(x))`$, each using its own primitive pair. All classes are taken modulo 6.

**Step 9 [8, exact discretization in model.py].** Let $`N=8,12`$ respectively, $`T=\lfloor2NA\rfloor`$. Use unit-box variables
$`D_{i,r}`$ for bin means over $`x=(i+t)/N,\ 0\le i<N/2,\ r=0,2,3,4`$,
and $`H_{j,b}`$ over $`(j+t)/(2N),\ 2N\le j<T,\ b=1,5`$, $`0<t<1`$.
The objective $`2\sum D-\sum H`$ is at least $`12N`$ times the left side of (1), since any unbinned middle tail is dropped. It must be at least 2.
* For $`i<N/4`$ use $`x<1/4`$ and Step 3's pure pair with $`k=2`$. Average over the two classes $`r,r+3`$ for $`r=0,2,4`$ to get
$`D_{i,r}+D_{i,r+3}+D_{2i,2r}+D_{2i+1,2r}\le2`$, treating unit deficits as zero. Together the two preimage classes map uniformly onto the doubled class.
* For integers $`j`$ use $`y=(j-t)/(2N)`$, $`x+y=(j+2i+t)/(2N)`$. Check the two endpoints for the closure of the same M or X region, including $`y\ge1,\ x+y\le T/(2N)`$. Average Step 8's linear inequalities over the line. This is valid even on a boundary. Contract the segment slightly toward a strict interior point of that M or X region, translate to good lines by Fubini, then pass to the limit by $`L^1`$ continuity under translations and dilations of every label, whose affine slope stays nonzero.
* For $`r=2,3,4`$, test rectangles in $`(x,y)`$ or $`(x,x+y)`$ by the same inequalities on their four corners. These linear tests ensure Step 5 holds throughout the interior. For each resulting pair $`D,H`$ impose $`D\le H`$. When branching on that $`D`$, impose $`D\le1/4,\ 64D\le19H`$ or $`D\ge1/4,\ 4D+15\le19H`$ for all such neighbors. The inequalities follow from the two secants of the concave $`\Psi`$.

**Step 10 [9, verify.py].** The certificates split by low variable in lexicographic order of the eligible index list. Each leaf specifies a partial assignment. Pairwise incompatibility and exact counts of extensions verify coverage of all binary assignments. On each leaf add nonnegative integer multiples of the generated inequalities and use $`v\le1`$ to pay any coefficient shortfall against $`10^8`$ times the objective. Negating rows and objective invokes the native oracle's exact minimization dual checker. The respective maxima of the upper bounds are $`195533539/10^8,\ 22704719/12500000`$, both strictly below 2, a contradiction. The exact replay uses no optimizer. The finite controls check the sprint examples separately and are not hypotheses.

**Step 11 [1,10, THM_HIDDEN_HOLES Step 2].** All actual Case 1 profiles here form a compact family for each fixed height. The cited proof up to $`5/2`$ takes a diagonal of realizing lists, preserves positive distance from both grids by uniform isolation, and hence keeps Case 1. The lists in the diagonal keep the same smaller height. Each integral in Step 1 is continuous by null interval boundaries and clopen residue conditions. Its minimum is positive when the family is nonempty. Take the minimum over the finitely many pairs and heights. This proves the claim. Mixed profiles, support triples in general, the $`12/5`$ height and both finite test families remain outside this result.
