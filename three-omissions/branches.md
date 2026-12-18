# Three omissions using twice as many labels as free coordinates

[Main results and proof index](README.md)

Use [the fourth-stage preparation](../fourth-stage/recovery.md#2-the-record-and-the-missing-position) with earlier modulus $`P`$. Write $`x_*=\mu+[P]`$. For $`d=5,6`$ put

```math
k=d+3,\qquad p=d+2,\qquad m=2d.
```

Here $`p`$ is a number of labels, unrelated to the auxiliary primes. Use thresholds

```math
f_7=\frac{29064087546319}{10302517519851},\qquad
f_8=\frac{47316817313997889}{17381517847713381}.
```

Suppose

```math
f_p\alpha<x_*<3\alpha.
```

We work at a common column on a sufficiently long ordered block of positions homogeneous in finite colors specified below. All local systems and lists have bounded sizes, bounded degrees and polynomial coefficient heights. A list on a given tuple can use its labels, the earlier projective class there and anchor data. A success is an active homogeneous equation on at most $`d`$ positions, permitted to depend on other labels of the tuple.

## 1. A preliminary rank calculation

Use the [normal-space construction](../branches/normals.md#2-good-columns-and-short-vectors) on all $`p`$-subsets with $`x_*-2\alpha<\delta_0<\alpha`$. At sufficiently large even width there are no good columns, since $`f_p>\rho_p`$ where $`\rho_7=82418/29689,\rho_8=2416/893`$. At each $`p`$-subset choose a short vector in the corresponding transformed gradient span, of support $`S`$ among the $`p`$ slots and entries bounded in absolute value by $`N^{\delta_0}`$. Thin so the support pattern is the same everywhere.

Small supports and consecutive supports of size $`p-1`$ have [direct recoveries](recovery.md). Suppose now $`S`$ is full or has size $`p-1`$ and is nonconsecutive. On each $`k`$-subset combine the removal systems used on its $`p`$-subsets. Their joint transformed gradient span has dimension at least three.

In the full case use [the rank-three argument](../branches/initial.md#2-three-independent-vectors-on-consecutive-slots) at length $`p`$ instead of eight, coloring also by whether the rank of the short vectors is at least three. A homogeneous block of rank two gives a common kernel of dimension $`p-1`$ projecting bijectively on each $`p-1`$ positions and containing the signed product labels. The short vectors then contradict [packing](../branches/packing.md), since $`\delta_0<\alpha`$. In the nonconsecutive case the supports inside a $`k`$-tuple are connected by single replacements and their union has at least $`p+1`$ slots by [sliding](../tangent-rank/sliding.md#4-recording-and-recovering-residues). Starting with one vector, introducing each new position gives a further independent vector. This gives rank at least three.

By the [gradient projection criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation), either there is a success on the $`k`$ labels or we have an irreducible active equation on **every** $`d+1`$ among them, with full support there. Indeed one can cancel any two positions. Include every choice of bounded removal systems, projected equations and active reductions in the lists. Color the $`k`$-tuples by success and its support when it occurs.

We next prove that if no such preliminary success occurs, there must still be a success on some $`m`$ labels in a sufficiently long homogeneous block. The additional lists on $`m`$ labels are specified in the proof. Thus in this case we obtain **both** a success on $`m`$ and the full-support equations on all $`d+1`$ projections of each $`k`$-tuple. For the proof by contradiction suppose there is no success on any $`m`$ positions. This also rules out successes on smaller tuples, extending them by any fillers.

## 2. Consistency and packing

Use the normal procedure again on every $`k`$-subset, with a sufficiently large fixed even width $`D`$ and cutoff $`\delta<\alpha/3`$ sufficiently close to $`\alpha/3`$, chosen in Section 3. Include every derivative system on good columns and every removal system, as usual using the one applying at the actual incidence. Thin for good or removed and, in the good case, for the leading exponent sets of all the spaces $`V_q`$.

The chosen irreducible equation on any $`d+1`$ labels is independent up to a scalar of the completing $`k`$-tuple. Otherwise two nonassociate irreducible equations depending on all these positions could be combined by a resultant eliminating one position, giving a nonzero homogeneous equation on at most $`d`$. Include all such tests and active reductions on the union of their two label sets, of size at most $`d+5\le m`$. Normalize the equations to primitive representatives.

At any $`k`$ or $`k+1`$ positions take the transformed gradients from all contained $`k`$-subsets, including the $`d+1`$ equations just obtained. Their rank is exactly the number of positions minus $`d`$. The lower bound follows using the initial $`d`$ positions and each further one. Any additional independent vector would permit a combination supported on at most $`d`$ by cancellation. The projection criterion would give a success on that tuple, using the bounded combined lists. All transforms use the same nonsingular diagonal at each position.

If all $`k`$-tuples are in the removed case, the gradients on the $`d+1`$ positions therefore give a common kernel of dimension $`d`$, projecting bijectively on every $`d`$ positions. Indeed the gradients on each $`d+2`$ span dimension two, independently of choices of completing labels, by the rank assertion on any enclosing $`k`$-tuple and the absence of combinations on at most $`d`$. Use [the common matrix argument](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix). The short vector from each $`k`$-tuple belongs to the span of its $`d+1`$-slot gradients by dimension. The common kernel contains $`h_i=B_iC_i/\gcd(B_i,C_i)`$ by homogeneity. Its basis matrix has entries of polynomial height with exponents independent of the block length, by using the first $`d`$ slots as a coordinate basis and solving each further entry from one gradient on $`d+1`$ slots. Now packing applies with rank $`d`$ and subsets of size $`k`$, since $`3\delta<\alpha`$. It excludes this case on sufficiently long blocks, subject to the usual initial exceptional tuples.

## 3. Two estimates for the good-column bound

Use the central monomial set and parameters

```math
\mathcal E=\{e\in\{0,\ldots,D\}^k:\textstyle\sum_i e_i=kD/2\},
  \quad n=|\mathcal E|,\qquad
w=\frac{kDn}2-\frac{(D+1)^k-n}2.
```

Recall that for each good $`k`$-tuple the space $`V_q`$, $`1\le q\le kD/2`$, consists of the polynomials supported on $`\mathcal E`$ vanishing to order at least $`q`$ on the good columns. Order exponent vectors lexicographically from the last slot backwards and take the smallest as leading. Use the common sets $`E_q`$ of distinct leading exponents of an echelon basis of $`V_q`$. The normal-space bound gives

```math
x_* w\le kDn\alpha+(x_*-2\alpha-\delta)J,\qquad
J=\sum_q|E_q|. \tag{1}
```

Number the $`k`$ slots from zero. A word $`s`$ has one bit per gap $`0,\ldots,d`$ of $`d`$ free slots, including both outer gaps. For a placement $`I=(i_0<i_1<i_2)`$ define

```math
c(x,s,I)=\sum_{j=0}^2 |x_{i_j}-s_{i_j-j}|.
```

Let $`c_s(x)`$ be its minimum over all placements and $`d_s(x)`$ its minimum over placements with the three gap indices $`i_j-j`$ distinct, permitting repetitions of the last gap when $`k=8`$. We show in Section 4 that either

```math
\begin{aligned}
  J&\le D\sum_{e\in\mathcal E} c_s(e/D)
  &&\text{for some word }s,\quad\text{or}\\
  J&\le D\sum_{e\in\mathcal E}\min(d_s(e/D),d_t(e/D))
  &&\text{for }s,t\text{ differing in at least two bits}.
\end{aligned} \tag{2}
```

As $`D`$ tends to infinity through even integers, $`w/(Dn)\to W_k=(k-1/b_k)/2`$, where $`b_k`$ is the central section density, equal to the coefficient called $`b_k`$ there divided by $`(k-1)!`$, from [the height determinant](../height-cap/determinant.md#3-the-exponents-for-six-seven-and-eight-rows). Each right side of (2) divided by $`Dn`$ tends to the uniform mean of the corresponding function on $`\sum_i x_i=k/2`$ in the unit cube. This is Riemann summation on the first $`k-1`$ coordinates.

The [calculation on the slice](clipping.md) bounds all these means by

```math
M_8=\frac{7063228433}{10080000000},\qquad
M_9=\frac{5078021051}{8064000000}.
```

Here $`M_k<W_k`$ and $`f_p=(k-(7/3)M_k)/(W_k-M_k)`$. Thus $`x_*>f_p\alpha`$ allows the choice of $`0<\delta<\alpha/3`$ sufficiently close to $`\alpha/3`$ and $`D`$ sufficiently large that (2) contradicts (1). The coefficient $`x_*-2\alpha-\delta`$ of $`J`$ is positive.

## 4. One representative per gap

Take $`d`$ free positions in the long homogeneous block, leaving at least five extras in every gap. They are ordered by their indices in this block. The last gap is special and does not need a representative in the main simultaneous system.

### Compatibility of pairs

For each extra position $`i`$, use the chosen irreducible equation $`F_i(Y,U_i)=0`$ on it and the free slopes $`Y`$. In any system below on at least $`k`$ positions containing them, this equation comes from a $`k`$-tuple inside the system by Section 2. Each $`F_i`$ is irreducible over $`\mathbb Q(Y)`$ in $`U_i`$ by primitivity. On each pair of extras prepare the [separating-sum branch](../branches/branches.md#2-a-finite-family-of-algebraic-branches) for these two equations. This uses only $`F_i,F_j`$, with the separating integer chosen deterministically from them, and a choice of irreducible factor satisfied at the actual slopes. A factor on $`Y`$ alone would already yield a success. Choose one factor per pair for the entire block. At any independent complex values of $`Y`$ over $`\mathbb Q`$, all pairs in this chosen branch are conjugate over $`\mathbb Q(Y)`$.

For every choice of three to $`d`$ extras, impose their $`F_i`$, all their chosen pair branches and all the good derivative systems on the free positions with any three of these extras. Each system uses at most $`2d`$ positions altogether. All equations hold at the actual column. By [elementary specialization](../tangent-rank/local.md#3-a-specialization-fact) any independent complex values of $`Y`$ extend to a solution. Otherwise there is a homogeneous equation on the free positions and we include its active reductions as successes. All choices in these tests are in the bounded local lists on at most $`2d`$ positions.

An assigned pair of values in the chosen branch extends to a solution on the same free slots and that pair plus any one further extra. Start with one solution on the three, transport its first two values by conjugacy, and extend the field embedding to the third value by its minimal polynomial. Similarly any root of $`F_i`$ can be used at position $`i`$ when solving any of the simultaneous systems containing it, by irreducibility and extension of embeddings.

### The last gap

For position $`u`$ in the full ordered block put $`b_u=B_0^u`$ with $`B_0`$ a fixed integer larger than $`D+1`$ and all equation degrees plus one. Choose algebraically independent complex free values of size and phase

```math
Y_u=\epsilon^{b_u}(1+o(1)),\qquad\epsilon\downarrow0.
```

These exist by avoiding countably many algebraic specializations at each coordinate. Give each possible extra value sign zero at magnitude at most $`\epsilon^{b_u}`$ and one otherwise. For every extra position in the **last** gap the only possible sign is one. Indeed the constant term of $`F_i`$ in that position is nonzero as a polynomial since $`F_i`$ is irreducible of full support. Its term of smallest weight is unique and has weight strictly below $`b_i`$. All terms containing the extra variable would be $`O(\epsilon^{b_i})`$ if its sign were zero.

### The two possibilities

Pass to a subsequence fixing all attainable sign patterns for the finitely many systems and the sign sets on individual equations. Call a gap flexible if **some** extra position in that gap can take both signs among the roots of its fixed $`F_i`$. The last gap is never flexible.

Suppose first that at least two gaps are flexible. Choose one representative from each gap except the last, taking the two representatives in those flexible gaps to admit both signs. On the free positions and these $`d`$ representatives, take all words of signs of simultaneous solutions, appending the forced last bit. By irreducibility and the extension property above, each of the two indicated bits varies in this set. Thus there are two words $`s,t`$ differing in at least two bits. Indeed a set of binary words with pairwise distance at most one has at most one varying bit.

For any placement of three extras in distinct gaps, use the representatives in those gaps. Each word is realizable on that placement with the corresponding derivative system. When the last gap is absent simply restrict the solution. Otherwise the placement uses only two representatives. Extend their values by the pair property to any extra in the last gap, where the sign is automatic. Repetitions of the last gap are also possible. For two positions there and one elsewhere, use irreducibility to prescribe the value of the latter in the three-position system. If all three are in the last gap use any solution. This gives the second estimate in (2) by the argument below.

Suppose instead at most one gap is flexible. In every nonflexible gap take three positions of one fixed sign, possible by the five available positions. If there is a flexible gap, take any simultaneous solution with five positions there. This uses $`d+5\le 2d`$ labels. Choose three of those five with the same sign. We thus get a word $`s`$ and can realize every placement with these signs, allowing repeated gaps. Indeed if the placement uses all three of the chosen positions in the flexible gap, restrict that solution. If it uses just two there, extend the assigned pair in its chosen branch to the third position outside the gap by conjugacy. With just one assigned position use irreducibility of its equation and extension of the embedding. With none, any solution of the three-position system works. This gives the first estimate in (2). The choice of positions here can depend on $`\epsilon`$, since only finitely many choices occur and we can pass to a subsequence.

### The order inequality

For each realized placement and $`e\in E_q`$ use the basis element with that leading exponent on the selected $`k`$ positions. It vanishes to order at least $`q`$ by the derivative system. Divide the coordinates by the corresponding $`\epsilon^{b_u}`$ and remove the leading power of $`\epsilon`$ from the rescaled polynomial. In each extra slot with sign one invert the new coordinate and clear denominators by its $`D`$th power. All coordinates are then bounded and orders at the current nonzero points are preserved. The resulting polynomial tends coefficientwise to a monomial times a nonzero scalar by the weight ordering. Pass to a limit of the points. The six or five free coordinates tend to one and the monomial still vanishes to order at least $`q`$. The sum of its exponents on the extras is $`D\,c(e/D,s,I)`$, so

```math
q\le D\,c(e/D,s,I).
```

The same leading sets on every $`k`$ positions allow all the indicated placements. Counting the possible positive integers $`q`$ for each $`e`$ gives (2), as required.
