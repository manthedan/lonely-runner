# Supported selections in a lattice

[Main results and proof index](README.md)

## 1. Statement and outline

Let a finite list of nonzero vectors $`v_i`$ generate a lattice $`\Gamma`$ of rank $`1\le r\le3`$. Give the columns positive real weights $`\lambda_i`$ and arbitrary marks $`c_i\in C_q=\mathbb Z/q\mathbb Z`$. Write $`L=\sum_i\lambda_i`$. Let $`\mathcal A`$ consist of the marks $`\sum_i n_i c_i`$ obtained with

```math
0\le t_i<\lambda_i,\quad\sum_i t_i>0,\quad n_i\in\mathbb Z,
  \qquad \sum_i t_i v_i=\sum_i n_i v_i,\qquad
t_i=0\ \Longrightarrow\ n_i=0.
```

For every $`1\le m\le q`$,

```math
L>r+m-1\quad\Longrightarrow\quad
0\in\mathcal A\quad\text{or}\quad |\mathcal A|\ge m. \tag{1}
```

There are no line or plane caps. The sharp examples in the [cyclic count](../cyclic-colors/README.md#1-the-count-in-any-translate) apply to (1). In particular at $`m=q`$ the bound forces a supported zero.

In ranks at most two this is the [uncapped corollary](../cyclic-colors/README.md#2-integer-representations-with-prescribed-marks). In rank three we use induction on $`m`$ at all cyclic orders simultaneously. We take as known the [cases $`m=1,2`$ and $`m=q=3`$](../supported/README.md). For $`m\ge3`$ a hypothetical failure can be made minimal. We will exclude every nonzero lattice point of cost at most one. This has two consequences used in [the conclusion of the proof](parities.md).

* At $`m=3`$, the boundary and the interior fit together sufficiently well to lift the two colors to affine labels.
* At $`m\ge4`$, we can compress to seven directions. This leaves only $`m=4`$, with all nonzero parity classes represented. Degree-one moments in each index-two lattice rule out a constant color on any affine parity plane, which suffices in combination with four-point reflection.

## 2. The planar criterion at three colors

We use this statement for every $`3\le m\le q`$. Given a rank-two lattice with an onto character to $`C_q`$, take a list of nonzero columns with total $`>m+1`$ and mass at most two on each line through zero. Call a line heavy when its mass exceeds one. Assume that for every heavy line whose primitive step has color zero the width in a primitive normal is above $`m`$. Then every translate of the open box image contains at least $`m`$ colors.

The [planar criterion](../cyclic-colors/planar.md#2-a-larger-line-cap) proves this for $`m\ge4`$. Here are the details at $`m=3`$, supplementing [the order-three proof](../supported/projection.md#4-two-planar-facts). With no heavy line apply the translated theorem. With a heavy line of step color zero lift each interior integer level of its normal by adjustment along the line. Consecutive levels give consecutive colors in a generating step, as required. Otherwise all heavy lines have nonzero step colors.

Trimming one unit of mass on a heavy line supplies a shift by a primitive step. Indeed the removed lengths contain a closed segment of one primitive unit. Translate the residual open sum by its starting point. The resulting sum and its shift lie in the original open sum since the retained list spans. This works simultaneously on several heavy lines, giving all subset sums of the removed shifts.

If there is just one heavy line, trim one unit there. The residual line caps are one and total exceeds three. By degree-one evaluation and saturation the differences of the residual sites generate the lattice. Thus at least two colors occur and, if exactly two, their difference has order $`q\ge3`$. Such a set strictly grows on adding its translate by the removed nonzero shift.

Suppose at least two heavy lines have shifts of order two. Choose two of them, with masses $`1+b_i,1+b_j`$ where $`b_i\ge b_j>0`$. Their primitive steps lie in a sublattice of index $`q/2\ge2`$, so their determinant has absolute value at least two. Trim only $`i`$. The width transverse to $`j`$ is at least the remaining total minus $`1+b_j`$ plus $`b_i`$, thus above two. Lifting consecutive levels using $`j`$ gives at least two different labels modulo the subgroup of order two. The removed shift gives two colors in each label.

In the remaining cases any two heavy shifts give at least three subset sums. With exactly two heavy lines trim both and use ordinary strict covering at remaining total above two with line caps one. With at least four, trim any two and use the open parallelogram on two untrimmed heavy lines. Its lengths in primitive units exceed one, so it hits the lattice in any translate.

With exactly three heavy lines, if two of them have absolute primitive determinant at least two, again take their masses $`1+b_i,1+b_j`$ with $`b_i\ge b_j`$. Trim both lines other than $`j`$. As above the transverse width to $`j`$ exceeds one, so lift an integer level. Otherwise, up to signs and a lattice basis change, the steps are $`e_1,e_2,e_1+e_2`$. The open sum contains a translate of their centered closed sum with primitive lengths one,

```math
\{(x,y): |x|,|y|,|x-y|\le1\}.
```

In any such translate, round both center coordinates down, round both up by one from their floors, and round only the coordinate of larger fractional part up by one from its floor (break ties arbitrarily). The three sites lie in the translate and their pairwise differences are the three steps up to sign, hence have distinct colors. This completes the planar fact.

## 3. Minimal failures and aperiodicity

Suppose (1) fails at $`m\ge3`$, with the earlier cases available at every order. In rank three the failure has $`L>m+2`$ and $`|\mathcal A|=m-1`$. Use the terminology of [minimal failures](../supported/minimal.md#1-reductions). The cone $`K`$ is pointed and

```math
\mathcal B=\sum_i[0,\lambda_i)v_i.
```

A *site* means a point of the lattice, and a *global site* is any nonzero point of $`\mathcal B\cap\Gamma`$. The supported sites $`S`$ are exactly those global sites lying in the lattice generated by the columns on their minimal cone face. One can make all real counts on this face positive by a small mixing, keeping strict upper slack. This also lets us use any integral representation on that face. In particular every global site interior to $`K`$ is supported.

The cost of a real representation is its total count. As in the cited reduction, every representation of a supported site has cost at least $`L-(m+1)>1`$. Indeed a cheaper representation can be mixed to the full face while retaining this strict inequality. Subtract its counts and let $`b`$ be its mark. The residual mark set $`T`$ lies in $`\mathcal A`$ and has size at least $`m-1`$, so $`T=\mathcal A`$. Adding back the selection gives $`T+b\subseteq\mathcal A`$. This gives equality, impossible since $`b\in T`$ and $`0\notin T`$. Consequently every line has mass at most one, by proportional scaling to the first primitive unit of the lattice generated on the line. Every plane has mass at most $`m+1`$ by rank two. Thus the mass off any proper span exceeds its codimension and [ordinary strict covering](../lattice-trace/moments.md) gives an interior site.

Follow [the hull and energy minimization](../supported/minimal.md#2-a-minimal-failure), now **allowing every mark** on every nonzero lattice point of the initial convex hull with zero. This is a finite set of pairs. Merge repeated equal pairs. Minimize the hull of a failure under inclusion, then fix an attained total and minimize $`\sum\lambda_i\|v_i\|^2`$ at that total. The same compactness argument works since a success uses finitely many witnesses of strict upper slack. The lattice from now on is generated by this chosen list. All preceding reductions apply to it.

Every nonzero lattice point in the new hull which belongs to the lattice of its minimal face is a vertex. To see this, in the averaging argument of the cited proof assign the added point the mark of one fixed integral representation on its face. More explicitly, if $`y=\sum_{v_i\ne y}\theta_i v_i`$ with $`\theta_i\ge0`$ and $`0<s=\sum\theta_i\le1`$, transfer weight $`\epsilon\theta_i/s`$ from each of those columns into a new copy of $`y`$ of weight $`\epsilon`$, keeping every old weight positive. Counts on this copy pull back using the displayed formula with strict upper slack. Its integral coefficient pulls back using the chosen representation, preserving marks. All columns used in this pullback lie in the minimal face of the resulting site, so use the full-face mixing above. Thus success would pull back, whereas the energy strictly decreases by strict convexity including zero as needed.

In particular all distinct geometric columns are vertices. By the planar polygon argument of the same proof, each plane through zero has at most three distinct geometric columns. In the three-column case they are, after possibly interchanging the outer rays,

```math
du,\ v,\ u+v,\qquad d\ge1, \tag{2}
```

where $`u,v`$ are a basis of the lattice generated on that facet for a facet plane, and of the full plane lattice otherwise. Decrease positive weights slightly keeping $`L>m+2`$. Henceforth each geometric column has mass strictly below one and each plane has mass strictly below three.

**The character descends.** Let $`J`$ be the subgroup of $`C_q`$ consisting of marks of integral relations. The quotient marks yield a character from $`\Gamma`$ to $`C_q/J`$. Suppose $`h=|J|\ge2`$ and write $`d`$ for the order of its image. Each attained quotient color on interior sites gives that full coset of $`J`$ in $`\mathcal A`$, since all real counts can be positive. Put $`k=\lceil(m-1)/h\rceil`$. Scale all weights by $`2/3`$. The resulting list satisfies the line and plane caps and has total

```math
>2(m+2)/3\ \ge\ 2+\lfloor m/2\rfloor\ \ge\ 2+k
```

for $`m\ge3`$ (check $`m=3`$ directly). The translated cyclic theorem at order $`d`$ therefore gives at least $`\min(k,d)`$ quotient colors on interior sites. All $`d`$ are impossible since they would include zero. Thus $`|\mathcal A|\ge kh\ge m-1`$. Equality forces $`\mathcal A`$ to be a union of $`J`$-cosets, avoiding $`J`$. But its projection then has fewer than $`m-1`$ colors and misses zero, contrary to (1) at $`\min(m-1,q/h)`$ for the quotient marks. Hence $`J=0`$.

The marks now come from a character $`\chi`$, and we may merge coincident columns. Restrict the target to the image, still of order at least $`m`$ since $`\mathcal A`$ has size $`m-1`$ and misses zero. Denote its order again by $`q`$. The same quotient argument proves

```math
\mathcal A+b=\mathcal A\quad\Longrightarrow\quad b=0. \tag{3}
```

Indeed a nonzero period would again make the set a union of cosets of a nontrivial subgroup avoiding that subgroup.

## 4. No cheap global site

Call a global site cheap if it admits counts of cost at most one. For any cheap $`x`$ of nonzero color, remove portions containing its counts, of total at most one, retaining every weight positive. By (1) at $`m-1`$ every color in $`\mathcal A`$ still occurs at a residual supported site. If adding $`x`$ to each of those sites always gives an interior site of the original system, then $`\mathcal A+\chi(x)\subseteq\mathcal A`$, contrary to (3). Thus **a supported site must survive on some facet containing $`x`$**. Indeed a sum of two cone points on no common facet is interior.

**Extreme rays.** No global site lies on an extreme ray of the cone. Otherwise let $`e`$ be the primitive global step and $`De`$ its unique column, of weight $`\alpha<1`$ with $`D\alpha>1`$. If $`\chi(e)\ne0`$, remove nearly the full weight of that column, including $`1/D`$. This kills every supported site on either incident facet. A two-column facet has none in its generated lattice. In (2), reducing the weight on the given outer ray sufficiently makes the corresponding basis coordinate strictly below one throughout the residual facet, since the only other contributor is the diagonal of weight below one. A supported site would have to be off the rays. This contradicts the survival conclusion.

If $`\chi(e)=0`$, project along $`e`$ to $`\Gamma/\mathbb Ze`$. The projected list has total above $`m+1`$ and each line mass below two since at most two other columns lie in a plane through $`e`$. A heavy line of zero step color corresponds to an original plane of zero character. Such a plane has mass at most two by ordinary selection in the plane, so the transverse width exceeds $`m`$. Section 2 gives $`m`$ colors on projected open sites. Each lifts to an original interior site by adjustment along $`e`$ of length above one. This is impossible.

**Nonzero colors on facets.** On a facet with (2) write the weights as $`\alpha,\beta,\gamma`$ and set

```math
A=d\alpha,\qquad B=\beta,\qquad C=\gamma.
```

Since no global ray site exists, $`A\le1`$, and $`B,C<1`$. Thus the only possible supported site in the relative interior of a facet is $`w=u+v`$, available precisely if $`A+C>1`$ and $`B+C>1`$. These inequalities allow a diagonal amount just below $`C`$ and the two axis amounts filling the coordinates to one.

Suppose a cheap global site $`x=su+tv`$ of nonzero color exists in the relative interior of the facet. By survival the facet must have the above three-column form and $`w`$ must survive any allowed removal. If $`t\ge B+C-1`$, removing the cheap representation prevents $`w`$ by the vertical coordinate. Otherwise $`t<C`$. Use diagonal amount $`\min(s,t)`$, which only reduces the axis counts and does not increase cost. If $`s\le t`$, remove these counts and enough additional vertical or diagonal weight to leave $`B+C\le1`$ in the residual list, possible since $`B+C-1<1`$. If $`s>t`$, remove the diagonal amount $`t`$ and horizontal count

```math
\max\{(s-t)/d,(A+C-1-t)/d\}.
```

Both candidates are below $`\alpha`$. The first yields cost at most one by cheapness. The second costs in total $`(A+C-1+(d-1)t)/d\le1`$ since $`A+C\le2`$ and $`t<1`$. This leaves horizontal length at most one. All these removals can keep the remaining weights positive and exclude $`w`$, contradicting survival.

**Zeros on facets.** A *zero* is a global site of color zero. Suppose that a cheap global zero exists in the relative interior of a facet $`F`$. Its primitive step $`e`$ is cheap by scaling, so $`\chi(e)=0`$ by the preceding argument. Project along $`e`$. A primitive normal to $`F`$ is strictly positive on all outside columns. No nonzero projected zero can arise from the outside columns alone with half-open counts. It would lift to an interior zero by adjusting along the available interval $`(0,1+\epsilon)e`$ in $`F`$, possible by strict upper slack. The positive $`e`$ contribution and an outside column ensure interiority.

No line in the projection of the outside columns has mass above two. Otherwise its original plane $`P`$ must contain three outside columns and none along $`e`$. It meets $`F`$ in the ray of $`e`$. Write the three columns in angular order from this ray as

```math
p,\quad r=p+z,\quad d z.
```

Here $`p,z`$ form a basis of the full plane lattice by Section 3. The first column is primitive because it lies strictly between $`e`$ and $`z`$, hence in the interior of $`K`$ where a primitive step was eligible in the vertex argument. Write $`a,b,c`$ for the three weights, each below one with each pair sum above one. In the positive primitive projected coordinate let $`i=h(p)`$ and $`j=h(z)`$, both positive integers. Then

```math
e=j p-i z
```

by the basis determinant and angular order. Choose

```math
\frac{1-a}{i+j}<t<\min\left\{\frac1{i+j},\frac b i\right\},
```

possible since $`b>1-a`$. The identity

```math
p=(1-t(i+j))p+t i r+t e
```

realizes the interior site $`p`$ at cost at most $`1-t(j-1)\le1`$, impossible.

Reserve the segment $`[0,e]`$ at a cost of at most one, consuming or discarding every column on the line of $`e`$. To verify the cost, let $`T`$ be the full length available on this line and $`c`$ its mass. Both are zero in the absence of such columns. If $`T\ge1`$ use the line alone. Otherwise let $`se`$ be its contribution to the cheap representation, at cost $`r`$. We have $`r\le s`$ and $`c-r\le T-s`$. Increase this contribution to $`Te`$ and scale the other counts by $`(1-T)/(1-s)`$. Their cost is now at most

```math
(1-r)\frac{1-T}{1-s}
  \le1-r-(T-s)\le1-c.
```

Every off-line weight retains positive slack.

The residual facet projects to a horizontal interval containing zero in its interior since there are still columns on both sides of $`e`$. Its primitive length is at least $`\lambda(F)-1`$. Trim it if necessary to length at most two, retaining this lower bound and keeping zero interior. Regard it as an open segment in a translate. With the outside columns the total exceeds $`m+1`$, with line masses at most two. A nonhorizontal heavy line cannot have zero step color since it would give a projected zero from the outside columns alone. If the horizontal step has color zero then the character vanishes on the plane of $`F`$, so $`\lambda(F)\le2`$ and the transverse width is above $`m`$.

Section 2 gives $`m`$ projected colors. All lift using the reserved $`[0,e]`$, including when an endpoint is required. Indeed the residual columns before projection span since the two directions on opposite sides of $`e`$ in $`F`$ are independent and there are outside columns. An open residual preimage plus either endpoint lies in an open subset of the original closed image, hence has an open representation there. This contradicts $`|\mathcal A|=m-1`$. We have proved the cheap-site exclusion.

## 5. Facets carrying a supported site

A facet carrying a supported site carries **no other global site**. Use the coordinates of Section 4. Its supported site is $`w=(1,1)`$, so $`A+C,B+C>1`$. Feasibility of nonnegative $`(s,t)`$ is equivalent to

```math
s<A+C,\qquad t<B+C,\qquad -B<s-t<A, \tag{4}
```

by solving for the diagonal amount. If $`s,t<1`$ and $`s+t<1+C`$, a feasible site is cheap. Indeed the cost is at most the sum of the two axis lengths and diagonal amount, whose infimum is $`\max(s,t,s+t-C)<1`$.

Consider another global site $`x=(s,t)`$ on this facet. Its coordinates are positive by the ray exclusion. If both are at least one, subtract $`w`$ to obtain a nonzero point whose coordinates are strictly below $`A,B`$ respectively and both below $`C`$. It is cheap by using the smaller coordinate diagonally and the excess along one axis. If both are below one we must have $`s+t\ge1+C`$, hence $`s,t>C`$. The site $`w-x`$ is feasible by using the two axes alone and is cheap. If $`s=1`$ and $`t<1`$, then either $`t\ge C`$ and $`w-x`$ is an available ray site since $`1-t\le1-C<B`$, or $`t<C`$ and $`x`$ is cheap via diagonal amount $`t`$ and horizontal amount $`1-t`$. The case $`t=1`$ is symmetric.

Finally suppose $`s>1>t`$, interchanging coordinates if necessary. Then $`x=(s-t)u+tw`$ uses two coefficients in $`(0,1)`$ whose sum exceeds one. By the [fractional-parts pigeonhole](../supported/facets.md#7-splitting-points-in-two-directions), split it into two nonzero lattice points with nonnegative coefficients in those directions. Both are feasible by (4) since each coordinate is bounded by the corresponding coordinate of $`x`$ and their differences are in $`[0,s-t]`$. Write the points as $`(s_i,t_i)`$. If one $`s_i`$ is at least one, the other is at most $`s-1<C`$, giving a cheap site. Otherwise the smaller coordinate sum is at most $`(s+t)/2<1+C`$, again cheap. This proves the assertion.

[Continue to the proof for three and four marks.](parities.md)
