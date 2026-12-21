# Detecting translated progressions by two returns

[THM_AFFINE_TRACE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_AFFINE_DIRECTION].** Let $`W=W_N`$ consist of at most $`N`$ distinct positive integers. Assume only

```math
\sup_{b\ge1}|W\cap b[CN]|=o_C(N)\qquad(0<C<\infty).
\tag{1}
```

Here steps are integers and $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. Use uniform time modulo $`N!`$. For $`A\subseteq W`$ write $`X_A(r)`$ for the number of **distinct centers** $`n/v`$ hit by $`v\in A`$ at $`|vt-n|\le r/N`$, $`r>0`$ fixed. Thus $`\mathbb E X_A(r)=2r k_{\mathrm{eff}}(A)/N`$ by taking the least label at each center within $`A`$. Write $`X=X_W`$ and $`(x)_2=x(x-1)`$.

**Step 2 [uses 1].** Fix any sequence $`g=g_N\ge1`$. For positive integer $`R`$ put

```math
B_{g,R,r}=\{\exists j\in[RN]:\|gjt\|\le Rr/N\}.
```

After extraction there are countably many disjoint affine classes $`A`$ defined in Steps 3–4, each with direction step $`g_A`$ and mass $`\lambda_A=\lim k_{\mathrm{eff}}(A)/N>0`$. Write $`g_A\sim g`$ for eventually constant rational ratio. Then

```math
\boxed{\lim_{R\to\infty}\lim_{r\downarrow0}\lim_N
  \frac{\mathbb E[(X(r))_2\,1_{B_{g,R,r}}]}{4r^2}
  =\sum_{A:\ g_A\sim g}\lambda_A^2.}
  \tag{2}
```

In (2) use **both** upper limits or **both** lower limits for the two inner limits. They give the same answer after $`R\to\infty`$. One can take any countable family of prescribed steps on the same subsequence. Formula (6) below gives the complete conditional factorial-moment correction given the centered grids, including arbitrary selection marks.

**Step 3 [uses 1].** At stage $`j=1,2,\ldots`$ take a progression of length $`jN`$ capturing the largest number of remaining labels. Remove these as one piece. Pass to a subsequence on which each fixed piece has a limiting size divided by $`N`$. The masses sum to at most one. Stop at a diagonal $`j_N\to\infty`$ sufficiently slowly for convergence in total variation of the size vector to these masses, allowing a remainder $`S`$. Then $`S`$ is sparse on **all translated progressions** of length $`O(N)`$, since for every fixed $`j\ge C`$ a progression of length $`CN`$ meets it in at most the size of piece $`j`$. Add all zero-mass pieces to $`S`$. At any fixed truncation the omitted positive-mass pieces have total limiting proportion tending to zero with the truncation.

**Step 4 [uses 3].** Extract so step ratios of the pieces and observers are fixed or escape in reduced height $`\max(b,b')/\gcd(b,b')`$. Within a step class with representative $`b`$, merge offsets $`h,h'`$ if

```math
d(h'-a h)=b l_N,\qquad 0\ne a\in\mathbb Q,\quad d\in\mathbb N,\quad l_N\in\mathbb Z,\quad |l_N|=O(N)
\tag{3}
```

eventually, with fixed $`a,d`$. Decide every such bounded test (also against zero) on the extracted subsequence. This is an equivalence relation by clearing denominators. No positive piece has offset equivalent to zero by (1). Each resulting class $`A`$ has representatives $`g_A=b`$, $`h_A=h`$. On each finite prefix its labels have fixed representations

```math
dv=bj+kh,\qquad |j|\le CN,\quad 0<|k|\le C
\tag{4}
```

with $`d`$ common, $`j,k`$ integers, fixing a single representation for each label. For different step classes any two such fixed progression windows intersect in $`o(N)`$ possible labels, by counting common multiples for their differences. For equal step classes, incidence with even one nonzero layer of another offset in a fixed rational window infinitely often would imply (3) on extraction. Use the stabilization in (3) for the finitely many coefficients. In particular each $`A`$ is outside all fixed rational windows of another class and all centered grids, in the sense of [Colored Factors (1)](../../archive/legacy/colored-factors/README.md#3-outside-counts). The tail assertion of Step 3 extends the test from finite prefixes.

**Step 5 [uses 4, INPUT_AFFINE_COLORS].** At a finite prefix of $`A`$ observe one [colored affine lattice](../../archive/legacy/colored-factors/README.md#1-presentations) with slope $`b`$, offset $`h`$ and arbitrary marks recording the labels in (4). There is no bounded relation by Step 4. Read a hit by the column

```math
(x,z,k)=(j/N,\ N((bj+kh)t-dn),\ k)
```

with $`|z|\le dr`$, using level $`d`$. Almost surely in the limit the count of centers is the number of occupied rational lines in these column coordinates. Proportional columns always have the same center. For the converse pass to a limit $`(a,c)`$ of $`(Nb,h)/\max(Nb,|h|)`$. Two columns at the same center satisfy in the limit

```math
(a x+c k)z'-(a x'+c k')z=0.
```

In the ordinary affine Haar law write $`(x,z)=M u+k y`$ with $`u\in\mathbb Z^2`$, $`M`$ the linear frame and $`y`$ uniform in a fundamental parallelogram. For nonproportional columns $`k'u-ku'\ne0`$. If $`a>0`$, the equation is nonconstant affine in $`y`$ with nonzero linear part by invertibility of $`M`$. If $`a=0`$ it would force the vertical component of $`M(k'u-ku')`$ to vanish, also a null event. This uses only the ordinary frames. Localize on compact charts, with finitely many possible columns and null window boundaries. Thus the limit of $`X_A(r)`$ is measurable on this marked factor, using successively larger prefix tests for the full class.

**Step 6 [uses 3–5, INPUT_DISTINCT_UI].** Take all required joint limits and limiting effective masses including $`\lambda_S,\lambda_W`$. Distinct-center counts have uniformly integrable squares at each fixed radius by [Cluster Pairs](../../archive/legacy/cluster-pairs/README.md#1-the-theorems). Passing from finite prefixes to a whole class costs $`o(1)`$ in limiting $`L^2`$ as the prefix grows, since the probability of a tail hit is at most $`2r`$ times the tail proportion and all counts are bounded by $`X`$. Each $`\lambda_A`$ is positive. A positive piece inside $`A`$ has mean raw count tending to a positive constant. These raw counts are uniformly integrable since the count in its entire affine window converges in law and in mean to the translated lattice count (uniform offset gives mean equal to the area, just as the finite label sum does). Thus even the probability of at least one hit has positive lower limit. In fact one piece alone has effective mass equal to its ordinary proportion by Step 5, using layer one, where different columns are never proportional.

**Step 7 [uses 4–6, THM_AFFINE_PAIRS].** Write $`\mathcal B`$ for any countable family of marked centered grid observations including $`g`$, with a single representative per step class. Fixed rational changes are read on rational columns at enlarged levels. Enlarge the marks if needed to keep the desired tests. Then for different classes $`A,A'`$ (allowing $`S`$ in either position) and $`m_A=2r\lambda_A`$,

```math
\mathbb E[X_A\mid\mathcal B]=m_A,\qquad
\mathbb E[X_A X_{A'}\mid\mathcal B]=m_A m_{A'}.
\tag{5}
```

Indeed take $`A'\ne S`$ after interchange. In the first formula observe just $`\mathcal B`$. For the second observe also the affine factor of $`A'`$ and apply [Colored Factors, Theorem 2](../../archive/legacy/colored-factors/README.md#3-outside-counts) to $`A`$. Step 4 checks its hypothesis and Step 5 reads $`X_{A'}`$. Truncation is justified by Step 6. All centered observations at its own step are read on the zero layer of that affine factor. No independence of three different offsets has been used.

**Step 8 [uses 7].** Counts add in the limit. For two classes the expected number of shared centers at radius $`r`$ scales exactly linearly in $`r`$ at every sufficiently large $`N`$, by intersecting the two widest intervals at each shared center. At any smaller fixed radius $`s`$, (5) bounds its limiting upper value by $`4s^2\lambda_A\lambda_{A'}`$. Multiply by $`r/s`$ and send $`s`$ to zero. Thus fixed finite sums have no overlaps in the limit. Use the tail argument of Step 6 for the remaining labels. Consequently $`\lambda_W=\lambda_S+\sum_A\lambda_A`$.

**Step 9 [uses 7–8, THM_AFFINE_PAIRS, THM_ADELIC_ATLAS].** The unconditional factorial moment of each $`X_A`$ equals $`m_A^2`$ by (1) and [Adelic Atlas Step 7](THM_ADELIC_ATLAS.md) with no occupied centered chart. For $`S`$ its conditional factorial moment given $`\mathcal B`$ equals $`m_S^2`$ by [Affine Pairs](THM_AFFINE_PAIRS.md). Expanding the square gives, with $`m_W=2r\lambda_W`$,

```math
\mathbb E[(X)_2\mid\mathcal B]-m_W^2
  =\sum_{A:\ g_A\text{ represented in }\mathcal B}
  \left(\mathbb E[(X_A)_2\mid\mathcal B]-m_A^2\right).
\tag{6}
```

The series converges absolutely in $`L^1`$ by $`2\sum_A m_A^2<\infty`$. Unrepresented classes vanish by [independence of separated colored factors](../../archive/legacy/colored-factors/README.md#2-joint-observations) and Step 5. For a represented class its conditional term uses only the centered observation of its step.

**Step 10 [uses 9].** Apply (6) with just $`g`$, keeping the ordinary grid data. As $`\Pr(B_{g,R,r})\le 2R^2r`$, every fixed $`R`$ gives the upper bound in (2) by positivity and Step 9. For the reverse, choose finitely many matching classes and a finite prefix of each. In one such prefix two distinct centers hit only if

```math
0<|k'j-kj'|\le 2C^2 N,\qquad
\|b(k'j-kj')t\|\le 2C d r/N.
```

For zero coefficient the same combination would give $`k'n-kn'=0`$ for large $`N`$, forcing equal centers. Clear the fixed ratio $`b/g`$. Thus for all sufficiently large fixed $`R`$ the witness event contains **every** such pair. The unconditional factorial formula on each prefix gives the sum of its squared effective masses after division by $`4r^2`$. Step 8 lets us count them simultaneously. Increase prefixes and then the number of classes. This proves (2), with no uniformity in the narrow-window parameter assumed before taking the $`N`$ limit.

**Step 11 [uses 2–10].** In particular, on every subsequence and every joint limit, the conditional factorial moment given the marked centered grid $`g`$ equals $`m_W^2`$ at every fixed $`r`$ if and only if

```math
\sup_h |W\cap(h+g[CN])|=o_C(N)
  \quad\text{for every fixed }C.
```

Here the left property is required for all limiting laws. Indeed a positive piece at a rationally related step splits into finitely many progressions of step $`g`$. Conversely if the sparsity condition fails on a subsequence, some extracted positive piece meets the offending progression in positive proportion by Step 3. Its step must be comparable, and (2) contradicts conditional equality even using only ordinary lattice tests. Simultaneous extraction over positive rational $`r`$ suffices for the converse. The argument identifies second moments only.

**Step 12 [checks].** [The exact replay](../oracle.py) compares ordered-pair integration by signed determinant and by partition at all hit endpoints in 210 cases. It then tests $`b=10007`$, $`h=2971`$, $`h'=7093`$ with four labels each in layers $`h,2h,h'`$. At three radii every pair within one direction triggers the grid event with $`R=3`$. The restricted cross contribution decreases over these three finite samples. The asymptotic result uses Steps 3–10.
