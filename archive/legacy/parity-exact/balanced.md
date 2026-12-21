# A strictly balanced residual sum

[Main results and proof index](README.md)

We finish the case of one line of mass one with an odd column $`A`$, under the additional assumption that every plane through zero has **residual** mass below two. Here residual means after removing $`A`$. Use the [one-line reduction](one.md). In particular $`A`$ is primitive, all other lines have mass below one, all planes have total mass below three and there is no nontrivial finite nonnegative dependence. The columns generate the rank-three lattice $`\Gamma`$, and marks are induced by a character $`\chi`$. The residual sum $`R`$ is hollow in $`\Gamma`$.

The [nearest-point proposition](shell.md) applies. Thus the residual list is finite, all vectors are primitive, and after merging we have distinct vectors $`v_1,\ldots,v_n`$ with $`0<\lambda_i<1`$ and $`\sum_i\lambda_i=3`$. Put $`v_0=A`$, $`\lambda_0=1`$. Write $`Z=[0,1]A+R`$.

A **supported site** $`b`$ has a representation by nonnegative counts strictly below capacity, some positive, with an integer representation on the same support. We permit negative integers and count zero as an allowable integer coefficient there. Its mark is odd. The **cost** of a representation is the sum of its real counts. We consider every representation of a supported site by nonnegative counts strictly below capacity, even if this particular representation does not witness support.

## 1. Two uses of ordinary flag stability

Here is the form of [Gao, Geroldinger, Wang and Zeng, v5, Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27) that we need. Suppose the projected columns $`v_0,\ldots,v_n`$ have positive limiting weights $`\rho_i`$ of total three in ordinary zero-sum-free lists in $`\Gamma/p\Gamma`$ as $`p\to\infty`$, and all other entries have negligible total. On a subsequence there are three successive rows of weight one each.

The first row consists of one vector. If only $`A`$ can have mass one, then $`\rho_0=1`$ and the other rows give a fixed partition of the residual columns into groups $`B,C`$. The $`B`$ vectors have one common nonzero projection modulo $`\mathbb R A`$. They lie in a plane $`P`$ containing $`A`$. All $`C`$ vectors have height one for a primitive integral form $`h`$ with kernel $`P`$. Indeed the theorem gives a field basis whose rows are cosets of successive earlier spans. Each fixed positive-mass column must occur in a row, and we can make these assignments constant on a subsequence. The asserted dependencies and nondependencies then follow over the rationals by testing minors of fixed integer vectors. Take $`h`$ primitive annihilating $`P`$. Its common nonzero value on $`C`$ can be oriented positive, and must be one since all the columns together generate $`\Gamma`$.

For large auxiliary primes use $`\lceil p\lambda_i\rceil-1`$ copies of every column, excluding primes dividing any sublist saturation index. Every nonempty subset summing to zero modulo $`p`$ gives a supported site after division by $`p`$ and therefore has odd mark. Conversely any representation of a supported site at cost $`c`$ gives such a subset of size $`cp+o(p)`$ with the prescribed limiting count proportions. First mix the counts with a fixed representation of the same site witnessing support, in a proportion tending to zero slowly enough that every positive count times $`p`$ tends to infinity. Then round in the integral kernel on the union of supports, at bounded cost. These are the [support and rounding arguments](../parity-limit/selection.md). The complement of this subset is ordinary zero-sum-free, since two disjoint nonempty projected zeros are impossible. Its length is at most $`3(p-1)`$, so every such cost is at least one.

**If cost one is attained**, let $`t_i`$ be the counts. The complement has limiting weights $`\rho_i=\lambda_i-t_i>0`$ and total three. Applying the flag statement gives $`t_0=0`$ and groups $`B,C`$ as above. For the site $`b`$,

```math
h(b)=\sum_{i\in C}t_i\in\{0,1\}.
```

Zero would give original mass two on $`B`$, impossible by the plane gap on $`P`$. Thus the original masses on $`B,C`$ are one and two respectively. The selected $`C`$ columns cannot span rank three since the counts are interior on their support and $`R`$ is hollow. They lie on an affine line of height one, with $`b`$ a proper convex combination. There are at least two since no individual capacity is one. The two extreme points of this support therefore differ by a nonprimitive vector of $`\Gamma\cap P`$.

**If all costs exceed one**, the nearest-point proposition gives $`n\le5`$. There is a rational linear form $`w`$ with $`w(b)=1`$ on all supported sites. Here are the details needed to apply [Sections 4 and 5 of the supported selection proof](../parity-limit/selection.md). All columns are primitive with distinct directions and capacities at most one, so even in the full lattice no nonzero half-open site is on an extreme ray. The cone is pointed. Every supported site admits positive counts on its whole minimal face with upper slack. A supported site exists in the interior by strict covering, since the line and plane bounds give strict inequalities off every proper subspace. The facet argument in Section 4 would produce a supported site of cost at most one if a facet had two supported sites. Hence the four-point argument of Section 5 applies with the interior point as base. The span of differences has dimension at most two and misses the base point by the same midpoint and reduction modulo two argument, giving the stated affine equation.

For this second case choose auxiliary rational capacities $`\lambda'_i`$ preserving $`\lambda'_0=1`$, positivity, total four, the exact set of supported sites, and all comparisons of subset masses with integers. Indeed in a bounded neighborhood there are finitely many possible lattice sites. Membership with any prescribed support and strict upper bounds is a rational linear feasibility test. Integer representability on this support does not change. The finitely many outcomes and comparisons are constant on a relatively open rational polyhedron containing the original capacities, which admits a rational point.

For primes $`p`$ congruent to $`-1`$ modulo a common denominator, set

```math
\mu_0=1,\qquad\mu_i=1-\lambda'_i\ (i>0),\qquad k_i=p\lambda'_i-\mu_i.
```

Take $`p`$ arbitrarily large by [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf#page=1), avoiding the saturation indices and denominators. The $`k_i`$ are nonnegative integers of total $`4p-(n-2)`$. If $`n\le4`$ this is at least $`4p-2`$, impossible by the [Boolean degree argument](../parity-limit/sites.md) with $`w`$.

Thus $`n=5`$ and $`\sum\mu_i=3`$. We claim that the capacities $`\mu`$ admit no supported site, even without any condition on its mark. Suppose $`b'`$ were one. Consider

```math
F(\mathbf t)=(1-\mathbf t^{b'})\prod_{i=0}^n(\mathbf t^{v_i}-1)^{k_i}
  =\sum_u a_u\mathbf t^u.
```

It has order at least $`4p-2`$ at $`\mathbf t=1`$. Both of the following identities hold over $`\mathbb F_p`$.

```math
\sum_{u\in p\Gamma}a_u\equiv0\pmod p,\qquad
\sum_{u\in p\Gamma}a_u (u/p)\equiv0\pmod p.
```

Indeed multiply by $`(t_1t_2t_3)^{-1}`$ in lattice coordinates and substitute $`t_i=1+X_i`$. For an integer $`a`$, the coefficients at $`p-1,2p-1`$ of $`(1+X)^{a-1}`$ modulo $`p`$ vanish unless $`p\mid a`$, in which case they are $`1,a/p-1`$ respectively, by writing $`a-1=pq+r`$ with $`0\le r<p`$. Extracting the coefficient with all exponents $`p-1`$ and then raising one exponent by $`p`$ gives the identities.

For each nonzero contributing $`u\in p\Gamma`$ the point $`u/p`$ is supported at capacities $`\lambda'`$. Add a representation of $`b'`$ if used to the ordinary counts before dividing, noting the strict upper slack from $`k_i+\mu_i=p\lambda'_i`$. The integer representation on this combined support contains $`u`$ in its lattice, hence also $`u/p`$ by the saturation exclusion. Thus $`w(u/p)=1`$. But $`a_0=\pm1`$ by pointedness. Applying $`w`$ to the second identity contradicts the first, proving the claim.

Now take $`\lceil q\mu_i\rceil-1`$ copies over auxiliary primes $`q\to\infty`$ avoiding the same saturation indices. These lists are ordinary zero-sum-free by the claim. The flag statement applies with $`\rho_i=\mu_i`$. Each of the two rows $`B,C`$ contains at least two columns. Their original masses are $`|B|-1,|C|-1`$ by preservation of integer subset sums. By the plane gap $`|B|-1<2`$, so $`B`$ has two columns and $`C`$ three, of original masses one and two respectively.

## 2. Pairing within the last row

In both cases the $`B`$ columns have mass one and lie in $`P`$, with one common projection modulo $`A`$. The $`C`$ columns have mass two at height one. Both groups contain only distinct columns, with each individual mass less than one. At least two $`B`$ columns occur, and any two span $`P`$. The $`C`$ points are not collinear, by the strict residual plane bound.

Pair the masses of distinct $`C`$ labels by assigning weights $`m_{ij}=m_{ji}\ge0`$ for $`i\ne j`$ with $`\sum_{j\ne i}m_{ij}=\lambda_i`$. Such an assignment exists with every edge positive. In fact for a list of weights no larger than half their sum, partition a circle of that circumference into consecutive arcs with those lengths and pair antipodal points, using arc length from any given label to the other as edge weight. No arc meets itself with positive length. Here all weights are strictly below half, so we can first reserve a sufficiently small common positive amount on each edge.

In the plane lattice $`\Gamma\cap P`$, take the $`B`$ columns together with one difference $`v_i-v_j`$ per pair, of weight $`m_{ij}`$. The resulting segments have total weight two. They have a hollow translate, since taking complementary amounts on every paired portion amounts to taking total $`C`$ count one. Explicitly for an orientation $`(i,j)`$ the segment is translated by $`m_{ij} v_j`$. Subtract any one $`C`$ column from the sum to return to $`P`$. All open counts in the new system give open counts on all original residual columns, so hollowness follows from that of $`R`$.

We can choose a positive pairing with all line masses strictly below one in this plane. Otherwise for every positive pairing some line has mass at least one. There are at least three directions from the pairs by noncollinearity, so only one line can do so. It is the same line $`D`$ throughout the convex set of positive pairings, since the condition for each of finitely many directions is closed there. It would remain heavy also at all nonnegative pairings by mixing with a positive one.

Partition the $`C`$ labels by cosets of $`D`$, and let $`a`$ be the largest class mass. One can arrange paired mass in direction $`D`$ exactly $`\max(0,a-1)`$. For $`a\le1`$ pair across classes by the circle argument, distributing portions within each class to its labels.
For $`a>1`$ use the same circle of circumference two, ordering labels so each class occupies one contiguous arc. The largest class meets its antipodal translate in length $`2(a-1)`$, counting each internal pair twice. All other classes have no internal pairs and no label pairs with itself. In either case the total on $`D`$ is below one. Indeed the $`B`$ mass on $`D`$ is below one, and together with the largest class it is below two by the strict residual bound on the plane spanned by $`D`$ and a representative of that class. This proves the assertion.

The [planar lemma](planar.md) now makes every difference of two $`C`$ columns primitive. This rules out the first case of Section 1, where cost one was attained.

## 3. A triangle and two more vectors

We are in the second case with three $`C`$ columns and two $`B`$ columns. Write the $`C`$ columns as $`C_0,C_1,C_2`$, with capacities $`\nu_i=1-m_i`$, where $`0<m_i<1`$ and $`\sum_i m_i=1`$. Their pairing weights are forced, with $`m_i`$ on the edge opposite $`C_i`$. The three edge directions are among the two axes and two diagonals of the planar lemma. They cannot include both diagonals since a sum or difference of the diagonals would be nonprimitive. Thus after relabeling and choosing signs on the axes,

```math
C_0=e_3,\qquad C_1=e_3+e_1,\qquad C_2=e_3+e_2
```

in a lattice basis, with $`e_1,e_2`$ in $`P`$.

Suppose a fourth direction occurs. This is $`e_1+e_2`$. The center of the translated planar sum relative to $`e_3`$ is

```math
\frac12\left(\sum_{i\in B}\lambda_i v_i+\nu_1e_1+\nu_2e_2\right).
```

Both coordinates are half-integral modulo one by the planar lemma. Since each $`B`$ coordinate has magnitude at most one and the $`B`$ weights sum to one, we get $`\sum_{i\in B}\lambda_i v_i=m_1e_1+m_2e_2`$. The diagonal must occur with positive sign to have both coordinates positive. The other vector has both coordinates below one, so after swapping axes the two are $`e_1+e_2,-e_1`$. With weight $`b`$ on the diagonal this gives $`m_1=2b-1`$, $`m_2=b`$, while equality of diagonal weights gives $`m_0=b`$. Their sum would force $`b=1/2`$, contrary to $`m_1>0`$.

Thus the $`B`$ vectors have two of the edge directions. Choose as $`C_0`$ the vertex where those edges meet, changing the basis as above. Write the vectors as $`\pm e_1,\pm e_2`$ with weights $`b_1,b_2`$ of sum one. We have

```math
b_1+m_2<1,\qquad b_2+m_1<1
```

by the strict line bounds on the paired system. At count one the open $`C`$ choices give the points $`e_3+x e_1+y e_2`$ with

```math
0<x<\nu_1,\quad 0<y<\nu_2,\quad m_0<x+y<1.
```

If both $`B`$ signs were negative we could choose $`x<b_1,y<b_2`$ and cancel both coordinates, giving an interior lattice point of $`R`$. Indeed $`\min(b_1,\nu_1)+\min(b_2,\nu_2)>m_0`$ since $`b_1+b_2=1`$ and each $`\nu_i>m_0`$ for $`i=1,2`$. For signs $`+,-`$ take $`\max(m_0,b_2)<x<\nu_1`$ and sufficiently small $`y>0`$, reaching $`e_3+e_1`$. The reversed signs are symmetric. Thus both signs are positive.

The two $`B`$ columns have equal projection modulo $`A`$. By primitivity and interchanging the two axes as needed, $`A=e_1-e_2`$. Use coordinates $`(x,y,z)`$ sending the old vector $`(a,b,c)`$ to $`(a+b,c,-b)`$. Then

```math
A=(0,0,1),\quad B_1=(1,0,0),\quad B_2=(1,0,-1),\quad
C_0=(0,1,0),\quad C_1=(1,1,0),\quad C_2=(1,1,-1).
```

The point $`C_1`$ itself is an interior site of $`Z`$. Take arbitrary open $`C`$ counts totaling one, split the amount taken on $`C_0`$ proportionally between the two $`B`$ counts, and take on $`A`$ the sum of the $`B_2`$ and $`C_2`$ counts. All counts are interior. Thus $`\chi(C_1)=\chi(A)=1`$, leaving exactly the two possibilities $`y+z`$ and $`x+z`$ modulo two.

## 4. The carry comparison in these coordinates

Return to the actual lists. Call the occurrences of these six marked types in the retained coordinates the main positions. Their counts divided by $`p`$ converge to the stated capacities. The remaining $`o(p)`$ positions are exceptional. We show for either character that its displayed **integer** lift, evaluated on the main sum, is constant on nonempty projected zeros with the same exceptional subset.

Take a sequence of exceptional subsets $`T`$, one at each prime. Pass to a subsequence where the least nonnegative residues of their negative sums divided by $`p`$ tend to $`X,S,H\in[0,1]`$ in the three coordinates. A response is a main subset forming a nonempty projected zero together with $`T`$. Along a subsequence its normalized coordinates tend to

```math
X+i,\qquad u=S+j,\qquad H-k
```

for integers $`i,j,k`$ that are the exact offsets for all primes on the subsequence. They are bounded so can be fixed for any pair of responses being compared. Write $`B_1',B_2',C_0',C_1',C_2'`$ for the limiting fractions chosen in units of $`p`$. In particular

```math
0\le u=C_0'+C_1'+C_2'\le2,\qquad
X+i=B_1'+B_2'+C_1'+C_2',\qquad
0\le H+D-k\le1,\qquad D=B_2'+C_2'. \tag{2}
```

The last expression between zero and one is the $`A`$ count. For any two responses $`j-k`$ has the same parity in the first character case and $`i-k`$ has the same parity in the second. Indeed all responses have the same main mark and $`p`$ is odd.

At $`0<u<2`$ the horizontal interval is

```math
[\max(0,u-\nu_0),\ 1+\min(u,\nu_1+\nu_2)].
```

Its length is strictly between one and two since $`0<\nu_0<1`$ and the interval of possible $`C_0'`$ counts has positive length. Thus there is an open horizontal level $`X+i`$, meaning a level strictly inside this interval. All five $`B,C`$ counts can then be taken interior, since this is an interior point of their two-dimensional image.

At such a level $`D`$ varies on a nondegenerate interval by exchanging the two $`B`$ types. Any interior choice with $`H+D`$ nonintegral gives a response for all sufficiently large primes with $`k=\lfloor H+D\rfloor`$. Indeed round the counts and correct the $`o(p)`$ integer discrepancies on a lattice basis of types, for example $`A,B_1,C_0`$. Hence $`k`$ is the same for all such choices. Crossing an integer in the interior of the range would give two consecutive $`k`$ values, impossible by parity. The closed inequality (2) for this $`k`$ extends to every feasible composition at this level by mixing with interior choices. Any actual response at the level must have this same $`k`$, since two integers allowed by (2) for a given composition differ by at most one.

At a horizontal endpoint in this layer, the $`B`$ count is zero or one and $`D`$ varies by at most $`\nu_2<1`$. Thus $`k`$ is unique among actual responses there by parity. If two consecutive horizontal levels occur at the same $`u`$, there is a common $`C`$ composition giving the lower level with no $`B`$ and the upper with all $`B`$. Indeed the interval for the $`C`$ contribution is the horizontal interval with the right endpoint reduced by one. If a level is an endpoint, take the $`C`$ composition from its actual response. The change in $`D`$ is $`b_2\in(0,1)`$, so (2) forces a change in $`k`$ of zero or one. Parity forces zero in the first character case and one in the second. At $`u=0`$ or $`2`$ the $`C`$ counts are fixed and the range of $`D`$ has length at most $`b_2<1`$. The same comparison works if there are two levels. This proves constancy of the appropriate difference $`j-k`$ or $`i-k`$ within each layer.

To compare layers, take a fixed amount one from $`C_1,C_2`$ with both counts interior, possible since $`\nu_1+\nu_2>1`$. Call this allocation $`Q`$. Its horizontal sum is one and its contribution $`D_Q`$ to $`D`$ is in $`(0,1)`$. For $`0<S<1`$ take an allocation of amount $`S`$ from the unit of $`C`$ remaining after removing $`Q`$. Its horizontal sum can vary since both horizontal labels remain. Thus we can reach the prescribed residue $`X`$ by using an interior total of $`B`$. Appending $`Q`$ gives two open levels, with both $`i`$ and $`j`$ increasing by one. Since $`D`$ increases by $`D_Q`$, (2) and parity force $`k`$ to increase by one.

If $`S=0`$ or $`1`$, compare any actual response at $`u=0`$ or $`2`$ to a response at the middle layer $`u=1`$. Add or remove exactly $`p`$ positions of $`C_1,C_2`$ in proportions tending to $`Q`$. This is possible because the original response uses $`o(p)`$ of the $`C`$ positions or omits $`o(p)`$ respectively. Keep the same $`B`$ counts. Choose the proportions of $`Q`$ to make $`H+D\pm D_Q`$ nonintegral, using the continuous freedom in $`D_Q`$. Now the required $`A`$ count is strictly interior in the limit, so the exact residue can be met for large primes. The new subset is nonempty and has both $`i,j`$ changed by one with the prescribed sign. Again (2) and parity force $`k`$ to change by the same amount.

Thus the integer weight is constant over responses at fixed $`T`$ for all large primes. Any sequence of failures would have a pair of responses with fixed distinct offsets after extraction, contrary to the comparisons. At $`T=\varnothing`$ its value is $`p`$ by the interior point $`C_1`$. The [alternating argument over exceptional subsets](../parity-fibers/parallel.md#3-alternating-separately-on-each-exceptional-subset) gives the final contradiction. The projected-zero indicator times the binomial of the main weight choose $`p`$ has degree at most $`4p-3`$ on $`4p-2`$ positions. Its alternating sum is zero by degree but is $`-1`$ by constancy of the weight on responses. This rules out the strictly balanced residual case.
