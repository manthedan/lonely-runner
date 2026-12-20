# THM_MARKED_PACKING

[THM_MARKED_PACKING](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CORRECTED_GAPS].** We work with positive interval lengths as marks. A stationary family on $`\mathbb R`$ has mean measure $`dx\,\lambda(da)`$ for centers and lengths. Say it satisfies the marked pair bound if the ordered distinct-point factorial measure is at most

```math
dx\,dx'\,\lambda(da)\,\lambda(da'). \tag{1}
```

We allow infinite total intensity provided $`\lambda`$ is finite above every positive length. Counts use multiplicity. Write $`m=\int a\,\lambda(da)`$ and $`e=\mathbb E(C-1)_+`$ with $`C`$ the number of intervals covering zero, so $`\mathbb E C=m`$.

2. **Step 2 [uses 1]. Theorem.** There is no sequence satisfying (1), $`m\to1/2`$ and $`e\to0`$. The proof also gives a finite cyclic obstruction in Steps 3–9 for use when (1) fails. It extends the Palm gap argument of THM_W23B_MU_STAR_GT_3Q by subtracting *both endpoint half-lengths* before taking cumulative densities.

3. **Step 3 [uses 1]. Gap lemma.** Consider sequences of indexed disjoint intervals on the line, repeated periodically in the cyclic case. View their centers $`x_j`$ in increasing order from a typical center $`x_0=0`$, with marks $`a_j>0`$. Assume the law is invariant under reindexing and recentering, $`\mathbb E(x_1-x_0)\le1`$, and $`\mathbb E a_0\to1/2`$. Put

```math
R_j=x_j-(a_0+a_j)/2,\qquad j\ge1.
```

Assume that for each fixed $`k`$ the cumulative measure

```math
H_k=\sum_{j=1}^k\operatorname{law}(R_j,a_0,a_j)
```

on every fixed interval $`I=[0,z]`$ with $`z>0`$ satisfies, for all Borel mark sets $`B,C`$,

```math
H_k(I\times B\times C)\le |I|\Lambda(B)\Lambda(C)+o(1), \tag{2}
```

with finite measures $`\Lambda`$ of total mass tending to one. The error may depend on the tests. Suppose $`\operatorname{law}(a_0)\le\Lambda`$. **Such sequences are impossible.**

4. **Step 4 [uses 3].** For every fixed $`k`$,

```math
\int r\,dH_k\ \le\ k(k+1)/2-k\mathbb E a_0\ \longrightarrow\ k^2/2
```

on the right. The nonnegative residuals and both marks have uniformly bounded first moments. Extract weak limits for all $`k`$, allowing length zero. Let $`\nu`$ be the probability limit of the typical mark, also the limit of $`\Lambda`$ by domination and total mass. The limiting $`H_k`$ has mass $`k`$ and moment at most $`k^2/2`$. For all $`z\ge0`$,

```math
H_k([0,z]\times B\times C)\le z\nu(B)\nu(C)
```

in the limit for $`\nu`$-continuity sets $`B,C`$. Indeed take continuity radii above $`z`$ in (2) and decrease to $`z`$.

5. **Step 5 [uses 4].** The residual distribution function is bounded above by $`\min(z,k)`$. The integral of its complement to $`k`$ is therefore at least $`k^2/2`$. Equality of moments forces the distribution function to be $`\min(z,k)`$ everywhere by right continuity. On $`[0,k]`$ every mark rectangle in Step 4 must also attain equality: partition the marks into the four rectangles from $`B,C`$ and their complements and sum the bounds. Thus the limit is $`1_{[0,k]}dr\,d\nu\,d\nu`$. Taking successive differences, the law of $`(R_j,a_0,a_j)`$ converges for each fixed $`j`$ to the product of uniform probability on $`[j-1,j]`$ and $`\nu\otimes\nu`$.

6. **Step 6 [uses 5].** For real continuous $`0\le f\le1`$ and $`t>0`$, the real part of

```math
\mathbb E f(a_0)f(a_j)\exp(it(x_j-j))
```

therefore has the same limit for every $`j\ge1`$:

```math
c=\frac{\sin(t/2)}{t/2}
\iint f(a)f(b)\cos\big(t((a+b)/2-1/2)\big)\,d\nu(a)d\nu(b). \tag{3}
```

In particular the two marks enter by their *sum*. For each $`K`$ expand the expected square modulus of $`\sum_{i=0}^{K-1} f(a_i)\exp(it(x_i-i))`$ and divide by $`K`$. Reindexing and passage to the limit give $`0\le\int f^2\,d\nu+(K-1)c`$. Thus $`c\ge0`$.

7. **Step 7 [uses 6].** Since $`\int a\,d\nu\le1/2`$, choose a support point $`a\in[0,1]`$. Put $`u=|a-1/2|`$ and take $`t`$ according to the following ranges, breaking ties either way:

```math
\begin{array}{c|ccc}
  u&[0,1/8]&[1/8,2/7]&[2/7,1/2]\\ \hline
  t&3\pi&5\pi&9\pi/5
\end{array}
```

At $`(a,a)`$ the sine and cosine factors in (3) have strictly opposite signs in each case. Choose a continuous bump positive at $`a`$ and supported sufficiently close. Then $`c<0`$, proving the gap lemma.

8. **Step 8 [uses 1,3]. Removing overlaps.** Assume $`m\to1/2`$, $`e\to0`$. This step also applies to finitely many intervals of lengths $`<1/2`$ repeated with period one, with uniform shift for stationarity. Call an interval bad if its overlap with the union of the others has length above $`\delta`$ times its own length. The total bad length per unit volume is at most $`2e/\delta`$, by integrating $`C1_{\{C\ge2\}}\le2(C-1)_+`$. In the stationary case one exchanges length charged from centers in a unit cell with charge received in that cell, by translating each integer cell and summing nonnegative terms. Choose $`\delta\downarrow0`$ slowly so this is $`o(\delta)`$.

   For $`s>0`$ let $`q_s=\lambda((s,\infty))`$. Pick $`s_0`$ with $`\int_0^{s_0}q_s\,ds=\delta`$ by continuity. Under the averaging measure $`q_s\,ds/\delta`$ on this range the expected fraction of bad points above $`s`$ tends to zero. Choose a threshold $`s`$ with $`0<q_s<\infty`$ and that fraction $`o(1)`$. One may impose any fixed finite number of further nonnegative errors tending to zero in the same average. Delete lengths at most $`s`$ and all bad intervals. The loss of total length per unit volume is at most $`\delta+o(\delta)`$. Shrink the remaining lengths by factor $`1-2\delta`$ about the same centers. These intervals are strictly disjoint: containment before shrinking would make the smaller bad, and any other positive overlap was at most $`\delta`$ times the smaller length.

9. **Step 9 [uses 8]. Palm normalization.** Write $`q`$ for the retained intensity, so $`q/q_s\to1`$. Multiply locations and remaining lengths by $`q`$ to get intensity one and mean length per unit volume tending to $`1/2`$. At a typical center use the law obtained by summing over centers in $`[0,1)`$ and translating each to zero. This is a probability law with mean mark tending to $`1/2`$. In the cyclic case it is simply uniform over the retained centers in a period. In the stationary case, nonempty realizations have no extreme center almost surely since such a center would have a translation-invariant finite law. Intervals are locally finite after the cutoff. Passing any nonnegative observation at a center to its predecessor leaves the integrated observation unchanged, by the same exchange between unit cells as in Step 8. This proves reindexing invariance. Charging the length to the next center by its covered unit cells likewise gives mean spacing at most one, allowing empty realizations.

10. **Step 10 [uses 1,3,9].** Take $`\Lambda`$ to be the image of $`q^{-1}\lambda|_{(s,\infty)}`$ under $`a\mapsto q(1-2\delta)a`$. It dominates the typical mark and has mass tending to one. The pair bound (1) before deleting bad intervals gives (2) with zero error: at given scaled lengths $`a,b`$, the positive separation is restricted to $`I+(a+b)/2`$, of unchanged length $`|I|`$. Sum over the first endpoints in the unit cell after scaling, counting all qualifying ordered pairs for an upper bound. The gap lemma now proves Step 2.
