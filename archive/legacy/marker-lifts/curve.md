# Quadratic modular lifting from a curve of projective ratios

[Main results and proof index](README.md)

Let $`Y,Z`$ be lists of at most $`N`$ distinct unit residues each modulo an arbitrary integer $`M\ge N^{2+\xi}`$, with $`\xi>0`$ fixed. On $`N^{2-o(1)}`$ edges $`(i,j)`$ suppose

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M,\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)},
```

with both entries nonzero units modulo $`M`$. Use $`a_{ij}=B_{ij}/C_{ij}`$. We may reduce these fractions and put the sign in the numerator.

Assume the following representation on the edges. In a fixed-dimensional projective space there is a geometrically irreducible curve of bounded degree with rational row points $`x_i`$ of polynomial height. There are rational functions $`R_j`$ on the curve with

```math
a_{ij}=u_i R_j(x_i), \tag{1}
```

where $`u_i`$ are nonzero rationals of polynomial height. Each $`R_j`$ is given by two homogeneous forms of the same bounded degree with rational coefficients of polynomial height. Their evaluations are nonzero on the edges. The constants in these bounds are fixed, while the curve, polynomials and points may vary with $`N`$. There is no hypothesis on the column directions or on the number of repetitions of each point $`x_i`$.

**Theorem.** On $`N^{2-o(1)}`$ of the original edges there are rational units $`Y_i,Z_j`$ of polynomial height and a common unit $`h`$ modulo $`M`$ such that

```math
Y_i\equiv y_i/h,\qquad Z_j\equiv z_j/h,\qquad
a_{ij}=Z_j/Y_i.
```

In particular no completion of the matrices of integral numerators or denominators is required.

## 1. Two reductions

Call a subfamily dense if it has $`N^{2-o(1)}`$ edges. Work by contradiction along a sequence with a fixed power saving on the size of every lifted family, passing to subsequences and dense restrictions as necessary. Prune to minimum degree $`N^{1-o(1)}`$ by successively removing labels of degree less than the original edge count divided by $`4N`$. Any set of $`N^{1-o(1)}`$ surviving columns may be kept with all its edges.

**Rational products.** A rational product of a row term and a column term on a dense subfamily suffices, as does such a product over a larger field. Indeed by the power mean there are $`N^{4-o(1)}`$ rectangles with all four edges in that subfamily. Fix an edge $`i_0,j_0`$ lying in $`N^{2-o(1)}`$ such rectangles. On the opposing edges take

```math
Y_i=1/a_{ij_0},\qquad Z_j=a_{i_0j}/a_{i_0j_0},\qquad h=z_{j_0}.
```

The rectangle identities give the conclusion. If $`M>N^5`$ every such identity follows from the congruence alone by comparison with the two cleared products, so we may take $`M\le N^5`$.

**Ordinary bounded rank.** If $`a_{ij}`$ or $`1/a_{ij}`$ has a rational matrix completion of bounded rank and polynomial height on a dense subfamily, we are done. Indeed write that matrix as a sum of a bounded number of products of polynomial-height row and column functions, by taking bases and using minors. Its reduced positive denominator at an edge divides $`v_i w_j`$ for row and column integers of polynomial size. Factor that denominator into a divisor of $`v_i`$ and one of $`w_j`$. Fix the first per row, then the second per column on a dense subfamily by the divisor bound. On each rectangle the other integral entries then have zero determinant modulo $`M`$ and hence over the integers by the size bound. This gives the required rectangle identities.

**Repeated parameters.** Group the rows by equality of $`x_i`$, fix a dyadic size range holding $`N^{1-o(1)}`$ rows and, along a subsequence, denote the common group size by $`N^{\rho+o(1)}`$. All these rows retain their original degrees. If $`\rho=1`$, one group gives the rational-product reduction at once by (1). Suppose then that $`0\le\rho<1`$. On a dense restriction we will have new integral entries $`B'_{ij},C'_{ij}`$ differing by fixed row divisors from $`B_{ij},C_{ij}`$, such that

```math
|B'_{ij} C'_{ik}|\le N^{2-\rho+o(1)}
```

for every two incident edges of the same row.

In each group choose an anchor row $`i_0`$. Keep the edges $`(i,j)`$ with $`(i_0,j)`$ also present. We can keep $`N^{1+\rho-o(1)}`$ edges in that group, since averaging over anchors gives the sum of the squared column degrees in the group divided by the group size. Write $`u_i/u_{i_0}=p_i/q_i`$ in lowest terms with positive denominator. On every remaining edge,

```math
a_{ij}=\frac{p_i B_{i_0j}}{q_i C_{i_0j}}.
```

By the divisor bound, on losing a subpower factor we can fix $`f_i=\gcd(p_i,C_{i_0j})`$ and $`g_i=\gcd(q_i,B_{i_0j})`$ per row. Thus $`r_i=p_i/f_i`$ divides $`B_{ij}`$ and $`s_i=q_i/g_i`$ divides $`C_{ij}`$, using reduced entries throughout. For fixed $`j`$ in this group the two numbers $`f_i,g_i`$ have only subpower many choices, being divisors of the anchor entries there. Given them and $`r_i,s_i`$ we know $`a_{ij}`$ and hence the original $`y_i`$, so $`i`$ itself. The rows with $`|r_i|s_i\le N^{\rho-\epsilon}`$ therefore cost at most $`N^{1+\rho-\epsilon+o(1)}`$ edges in this group for each $`\epsilon>0`$. Taking $`\epsilon`$ slowly to zero, we obtain the assertion with $`B'_{ij}=B_{ij}/r_i`$ and $`C'_{ij}=C_{ij}/s_i`$. Both divisors are units modulo $`M`$ on retained rows.

Prune once more to minimum degree $`N^{1-o(1)}`$. Each curve point now occurs on at most $`N^{\rho+o(1)}`$ rows. Until Section 6 we continue to use the original $`B_{ij},C_{ij}`$.

## 2. Short separable ratios of columns

Put $`\delta=\min(\xi/8,1/8)`$ and for each pair of columns $`j,k`$ choose a shortest nonzero vector $`(s,t)`$ in the lattice

```math
\Lambda_{jk}=\{(s,t)\in\mathbb Z^2:\ s z_j\equiv t z_k\bmod M\}.
```

It has length $`L\ll\sqrt M`$ and both coordinates are nonzero. We call a pair short if $`L\le N^{1+\delta}`$ and write $`\lambda_{jk}=t/s`$. We claim that on no dense set of short pairs can $`\lambda_{jk}`$ factor into a row and a column term, even over an extension field.

In fact $`d=\gcd(s,t)`$ divides $`M`$, by extending this shortest vector to a basis. Fix $`d`$ on a dense set by the divisor bound. The reduced ratios are units modulo $`M_0=M/d`$, have height at most $`H=N^{1+\delta}/d`$, and lift $`z_j/z_k`$ modulo $`M_0`$. As in the first reduction, factoring gives exact rational lifts of the two lists with a common scale on a dense family of these pairs. This allows repeated labels modulo $`M_0`$.

Consequently $`N^{1-o(1)}`$ columns lie in one box modulo $`M_0`$,

```math
z_j\equiv h a_j/b_j,\qquad 0<|a_j|\le A,\quad 1\le b_j\le B,
  \qquad AB\le H N^{o(1)}, \tag{2}
```

where $`h`$ and the two integer factors are units there. For detail, apply [the two-anchor decomposition](../modular-boxes/lifts.md#2-two-anchors) to exact rational ratios of the two lifted lists. For fixed $`\epsilon>0`$, the power mean gives $`N^{2-o(1)}`$ ordered pairs on one side with $`N^{1-o(1)}`$ common opposite neighbors. If one such pair has exact height at least $`H N^{-\epsilon}`$, the decomposition with this single exact lift covers its neighbors by $`N^{o(1)}`$ boxes of area at most $`H N^\epsilon`$. This argument needs no bound on repeated labels. Otherwise repeat on the first list on both sides, with threshold $`H N^{-\epsilon}`$. A bounded number of repetitions suffices since ordinary height is at least one. Let $`\epsilon`$ decrease slowly to zero to get (2).

Keep the columns of (2) in the original graph. For each row $`i`$, every neighboring column in these lists supplies a lift

```math
p/q=(a_j/b_j)/a_{ij}\equiv y_i/h\bmod M_0,
  \qquad T=\max(|p|/A,q/B)\le Y_0=N^{1+o(1)}
```

in reduced form with $`q>0`$. A fixed lift occurs at most $`Y_0 N^{o(1)}/T`$ times by [the single-lift gcd sum](../modular-boxes/lifts.md#5-enlarging-a-box). There is no multiplicity factor from the reduction of $`M`$. Indeed given this lift and $`a_j/b_j`$, the rational $`a_{ij}`$ is fixed and determines the original $`z_j`$ modulo $`M`$.

As in [box enlargement](../modular-lifts/boxes.md#2-enlarging-a-box), determinant spacing shows that apart from one lift of least $`T`$ the number up to $`T`$ is $`O(ABT^2/M_0)`$. Two distinct such lifts require $`2ABT^2\ge M_0`$, and on each of $`|p|/A\le q/B`$ and its complement use the spacing in the ratio or its reciprocal. The contributions of all other lifts per row sum dyadically to at most

```math
\frac{Y_0^2 AB}{M_0}N^{o(1)}
  \le N^{1+\delta-\xi+o(1)}.
```

The remaining least-lift assignments give the required rational product on a dense original family. This proves the claim.

## 3. Divisors on the curve

For algebraic arguments take the smooth projective normalization over the algebraic closure. We may discard rows above singular points. Their number is at most $`N^{\rho+o(1)}`$ by the multiplicity bound, since a curve of bounded degree in fixed dimension has boundedly many singular points. Each $`R_j`$ has bounded degree as a function, by the Bézout bound on the zeros and poles of its presentation.

After a dense restriction of the columns, write

```math
\operatorname{div}(R_j)=D+P_j-Q_j, \tag{3}
```

where $`D`$ is fixed across the columns, $`P_j,Q_j`$ are effective divisors of respective fixed degrees $`p,q`$, and the three supports for each $`j`$ are disjoint. For any fixed geometric point of the curve, at most a power-saving number of columns have that point in the support of $`P_j`$ or $`Q_j`$, uniformly in the point. To do this, maximize the sum of the absolute multiplicities of a list of fixed common zeros and poles of fixed orders, among all restrictions to $`N^{1-o(1)}`$ columns along subsequences. The maximum is bounded. A violation of the claimed power saving permits fixing one more point and its order on such a family after passing to a subsequence. Pigeonhole the two remaining degrees.

Both $`p,q`$ must be positive. If $`q=0`$, all $`R_j`$ belong to the fixed linear space of functions with poles bounded by the negative part of $`D`$. This space has bounded dimension by mapping to principal parts and using that everywhere regular functions are constant. Similarly if $`p=0`$, the reciprocal functions belong to such a space. Either case gives the ordinary bounded-rank reduction of Section 1. To see the polynomial-height assertion there, choose a basis from the indicated functions. Discard points where their presentations have zero denominators. This loses only boundedly many different points. For each further column solve for its expansion in this basis by values at row points where its presentation is also defined. There are enough such points to determine the expansion, since every nonzero combination involved has boundedly many zeros by the common pole bound. The evaluations are rational of polynomial height, hence the coefficients are too by minors. These expansions give a bounded-rank completion of polynomial height including the row factor or its reciprocal.

For any fixed number of independently drawn columns, except on a power-saving proportion of the tuples the supports of all their $`P_j,Q_j`$ are pairwise disjoint, by the uniform bound. In the rest of the proof always impose this disjointness. For distinct positions $`j,k`$ the rational function $`R_j/R_k`$ has pole divisor $`Q_j+P_k`$ and zero divisor $`P_j+Q_k`$, so it has degree

```math
d_0=p+q\ge2.
```

## 4. Three reference columns

Choose three reference columns numbered $`0,1,2`$ and put

```math
U=R_1/R_0,\qquad V=R_2/R_0.
```

Both have degree $`d_0`$, and $`V`$ is not a rational function of $`U`$. Indeed $`U`$ has a pole at each point of $`P_0`$ and $`Q_1`$. The function $`V`$ has a pole on the first set and is finite and nonzero on the second.

It follows that outside a bounded set of values $`c`$, the function $`V`$ takes at least two different values on the fiber $`U=c`$. In detail the image in $`\mathbb P^1\times\mathbb P^1`$ is an irreducible curve of bidegrees at most $`d_0`$, by counting the general fibers of the two projections. Its equation has degree at least two in the second variable. Nonvanishing of the leading coefficient and discriminant gives the assertion in characteristic zero, since the image of the complete curve is closed. Exclude also the fiber at infinity. Let $`E`$ contain all the excluded fibers, zeros and poles of the reference functions, and the support of $`D`$. Its cardinality is bounded.

For any effective divisor $`A`$ of degree $`d_0`$ supported away from $`E`$, the restrictions of $`1,U,V`$ to $`A`$ span dimension at least two. Here restriction records the Taylor expansions through one less than the indicated multiplicities. Otherwise $`U,V`$ would equal constants modulo $`A`$. From the degree of $`U`$, the whole zero divisor of $`U-c`$ for the first constant $`c`$ would equal $`A`$. The assertion about the values of $`V`$ on this fiber gives a contradiction.

## 5. Disjoint zero divisors of column pairs

In addition to the three references choose $`m`$ pairs of further columns, where $`m`$ is fixed and will be taken large. For a given pair $`j,k`$ put

```math
L_{jk}=R_j-\lambda R_k.
```

On a short pair use $`\lambda=\lambda_{jk}`$ of Section 2. Otherwise we may choose any nonzero rational $`\lambda`$. We can arrange that the zero divisors

```math
A_{jk}=\operatorname{div}_0(R_j/R_k-\lambda)
```

of degree $`d_0`$ avoid $`E`$ and are disjoint for the different pairs. In addition we can require at least $`N^{1-o(1)}`$ common row labels for the entire tuple in the original graph.

Indeed consider the pairs successively, avoiding the bounded set $`E`$ and the supports of the previously chosen zero divisors. At any fixed point $`P`$ of this forbidden list, first remove columns whose moving divisors pass through $`P`$. This costs a power-saving proportion by Section 3. All remaining column functions have the same order at $`P`$, so the value of $`R_j/R_k`$ there is the quotient of their nonzero leading coefficients in a common local parameter. Equality to $`\lambda_{jk}`$ on short pairs costs a power-saving proportion of pairs by Section 2, since those quotients factor. This bound is uniform over points, since contrary choices on a subsequence would contradict that section. On the other pairs choose a rational $`\lambda`$ avoiding the finitely many forbidden values. Thus the undesired tuples have a power-saving count for any fixed $`m`$, including the support and distinctness tests. The power mean gives $`N^{2m+4-o(1)}`$ choices of the tuple and a common row. Each bad tuple costs at most $`N`$ choices of the row. Pigeonhole a surviving tuple with the required common neighborhood.

## 6. A space of small integral columns

On all common rows in our tuple, for a lattice vector $`(s,t)`$ of Section 2 the column

```math
\frac{s B'_{ij} C'_{ik}-t B'_{ik} C'_{ij}}{M} \tag{4}
```

has integer entries by the congruences, since taking out the common factor $`r_i s_i`$ preserves divisibility by $`M`$. The shortest vector gives entries at most $`N^{1-\rho-\delta+o(1)}`$ in absolute value. On a pair which is not short a second independent vector gives the same bound. Indeed extend a shortest vector of length $`L`$ to a basis and reduce the second vector parallel to it. The latter length is $`O(M/L)`$, so the second column has entries at most $`N^{2-\rho+o(1)}/L`$.

By (1), after dividing (4) by the common row factor $`u_i C_{ij} C_{ik}/(r_i s_i)`$, we obtain evaluations of $`(s R_j-t R_k)/M`$. Thus the span in question includes $`L_{jk}`$ on every pair, by the use of the second vector when necessary. We only claim inclusion in the span. The actual integer columns used below always come from the lattice.

Use products of one column from (4) for each pair, with the following modifications.

* At one freely chosen pair $`j,k`$, replace its column by $`B'_{ij} C'_{ik}`$.
* On the three reference columns take the product of one numerator and the other two denominators, with any of the three choices of numerator.

The resulting integer vectors have absolute entries at most

```math
N^{(m-1)(1-\rho-\delta)+5+o(1)}. \tag{5}
```

After dividing by a common row factor $`u_i^{m+1}(r_i s_i)^{-m}\prod_j C_{ij}`$, using every position in the product, they are evaluations of rational functions of bounded degree on the curve. Their span as functions has dimension at least $`2m`$. Indeed after a further formal division by $`R_0\prod_{j,k}L_{jk}`$, the span contains

```math
\frac{R_j}{L_{jk}}\{1,U,V\}
```

for every pair $`j,k`$. The poles of $`R_j/L_{jk}`$ are precisely $`A_{jk}`$ with the full indicated multiplicities, by writing it as $`(R_j/R_k)/(R_j/R_k-\lambda)`$. The principal parts on $`A_{jk}`$ of the displayed three functions have rank at least two by Section 4. The three functions from any other pair are regular at those points. Thus the $`m`$ blocks together give dimension at least $`2m`$, as claimed.

## 7. The determinant

Choose $`h=2m`$ of the actual integral columns whose functions are independent. The determinant on some $`h`$ common rows is nonzero and divisible by $`p_0^{h(h-1)/2}`$ for a prime $`p_0`$ of size $`N^{1-\rho-\epsilon+o(1)}`$, with $`0<\epsilon<1-\rho`$ arbitrarily small and fixed.

Here are details of this local construction. Choose one row per distinct point, giving at least $`N^{1-\rho-o(1)}`$ rows. In a fixed affine chart with a nonconstant coordinate $`t`$ on the curve, omit the boundedly many points outside it. For each other coordinate $`w`$ take a nonzero irreducible planar equation $`F(t,w)=0`$ for the closure of the projected curve. Its degree is bounded by the degree of the curve by intersecting with general lines. It has positive degree in $`w`$, with $`\partial_w F`$ nonzero on the curve, by characteristic zero. These equations can be given rational coefficients of polynomial height. Indeed solve for an equation of least degree on the rational points, by minors and then clearing denominators. A bounded-degree equation through all these points holds on the curve by Bézout, so an equation of least degree is proportional to the indicated irreducible one over the algebraic closure. Remove the boundedly many zeros on the curve of the chosen derivatives.

Choose $`p_0`$ so that a positive fraction of the points have all chart denominators and these derivatives units at $`p_0`$. Also require the rational function presentations in the selected columns to have integral coefficients locally and denominators nonzero modulo $`p_0`$ at these points, and the common row factors multiplying their evaluations to be integral locally. All nonzero integers involved are polynomially bounded since $`m`$ is fixed. The omissions exclude only boundedly many primes per point in the indicated dyadic interval, so the prime exists by averaging. There are $`O(p_0)`$ residue classes, since each other coordinate at a given $`t`$ satisfies a bounded-degree univariate equation with a simple root at the point. Some class has $`N^{\epsilon-o(1)}`$ distinct points. These span the $`h`$ functions by the bounded zero count for every nonzero combination.

Take $`h`$ independent evaluations in that class. Around one of the points each other coordinate is a power series in the increment of $`t`$ with $`p_0`$-integral coefficients, by the unit derivative. Indeed the coefficients are solved recursively, and for the convergent series on the class the root is unique in its residue by taking differences. Applying the series to the regular function presentations and expanding the determinant gives the asserted divisibility, since each nonzero term uses distinct Taylor degrees. This is the local calculation in [the finite extension argument](../cube-charts/chart.md#3-the-finite-extension-argument) with one free coordinate. The row factors preserve divisibility and nonvanishing.

Taking base-$`N`$ logarithms, (5) now requires

```math
(1-\rho-\epsilon)(m-1/2)\le(m-1)(1-\rho-\delta)+5.
```

Take $`\epsilon=\min(\delta,1-\rho)/2`$ and $`m>12/\delta`$, a contradiction. This proves the theorem.
