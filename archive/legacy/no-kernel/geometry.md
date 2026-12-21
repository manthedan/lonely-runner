# Pair geometry in a box of arbitrary side lengths

[Main results and proof index](README.md)

For an independent pair of rows the right normalization is the common factor of the linear functional on the saturated plane spanned by that pair. We can sum after this normalization even when the original speeds have arbitrarily many prime factors.

Let $`d\ge2`$ be fixed, $`L_i\ge1`$ integers, and

```math
B=\prod_i[-L_i,L_i],\qquad
P=\prod_i L_i\le NQ,\qquad Q\to\infty,\qquad Q=N^{o(1)}.
```

Order the axes so $`L_1`$ is largest and $`L_2`$ second largest. For $`n\in\mathbb Z^d`$, take a set $`V`$ of at most $`N`$ distinct positive integers $`v=n\cdot b_v`$, with one chosen $`b_v\in B\cap\mathbb Z^d`$ per speed. We use the term independent for a pair whose two chosen rows are linearly independent. Write

```math
\lambda=\inf_{\substack{0\ne u\in\mathbb Z^d\\ n\cdot u=0}}\max_i |u_i|/L_i,
  \qquad H(v,w)=\max(v,w)/\gcd(v,w).
```

Constants in counts may depend on $`d`$.

## 1. Reduced pair heights

Assume $`\lambda\ge N`$. For each fixed $`0<\nu<1`$ and each $`v`$, there are at most $`N^{\nu+o(1)}`$ independent partners with $`H(v,w)\le N^{1+\nu}`$, uniformly without any upper bound on $`n`$.

First the gcds $`a=\gcd(v,w)`$ for these partners take only $`N^{o(1)}`$ values. Choose a basis for the span of $`b_v`$ and their rows from this finite collection, with corresponding speeds $`v_i`$. Each $`v_i/v`$ has denominator $`q_i\le N^{1+\nu}`$. Choose a nonzero minor $`\Delta`$ of these basis rows of order their rank. Then $`|\Delta|\le d!P`$. By Cramer's rule every row in the collection has basis coordinates in $`(1/\Delta)\mathbb Z`$. Hence

```math
\frac v{\gcd(v,w)}\ \mid\ |\Delta|\prod_i q_i.
```

The right side is a single positive integer of polynomial size. Its divisor count is $`N^{o(1)}`$.

Fix one such $`a`$. Use scaled coordinates $`x_i=b_i/L_i`$ and the linear functional $`\ell(x)=\sum n_i L_i x_i`$. In these coordinates take the lattice of all rows with $`a\mid n\cdot b`$ and the region

```math
\|x\|_\infty\le1,\qquad |\ell(x)|\le a N^{1+\nu}.
```

Its lattice points include the anchor and an independent partner. Write $`W`$ for the span of all lattice points in the region, with dimension $`r\ge2`$. Put $`D=\|\ell|_W\|_2>0`$ using the Euclidean functional norm. The lattice restricted to $`W`$ has rank $`r`$. Its kernel under $`\ell`$ has rank $`r-1`$ since its image is a nonzero subgroup of $`a\mathbb Z`$. The kernel covolume is $`\gg_d\lambda^{r-1}`$ by packing balls of radius $`\lambda/2`$. The step between consecutive lattice layers perpendicular to $`\ell|_W`$ is at least $`a/D`$. Thus the covolume in $`W`$ is at least a constant times $`a\lambda^{r-1}/D`$. On the other hand the $`r`$-volume of the region in $`W`$ is $`O_d(aN^{1+\nu}/D)`$ by slicing.

Triangulate the convex hull of the points with all points used as vertices. Each full-dimensional simplex has volume at least the covolume divided by $`r!`$, and each vertex belongs to at least one such simplex. Consequently the number of points is

```math
O_d(N^{1+\nu}/\lambda^{r-1})=O_d(N^\nu).
```

Summing over $`a`$ proves the assertion. The same proof gives $`O_d(R/\lambda^{r-1})`$ per gcd with any polynomial threshold $`R`$ in place of $`N^{1+\nu}`$. In particular, at threshold $`N^{2+1/4}`$ each gcd with $`r\ge3`$ costs $`O_d(N^{1/4})`$.

## 2. Common factors after restriction to a plane

Here no lower bound on $`\lambda`$ is needed. For an independent pair let $`W=\operatorname{span}_{\mathbb R}(b_v,b_w)`$ in the original coordinates, $`L(W)=W\cap\mathbb Z^d`$ and

```math
g_W=\gcd\{n\cdot b:b\in L(W)\}>0.
```

For every $`T\ge1`$,

```math
\#\{(v,w)\text{ independent}:\gcd(v,w)/g_W>T\}\ll_d P^2/T.
\tag{1}
```

Indeed, put $`A_W=\operatorname{area}(B\cap W)/\det L(W)`$. For any positive integer $`s`$, the test $`s\mid(n\cdot b)/g_W`$ cuts out an index $`s`$ sublattice of $`L(W)`$ by the definition of $`g_W`$. If two independent rows satisfy it in $`B`$, the triangle argument of §1 bounds their total available points by $`O(A_W/s)`$. If there are no two independent rows the pair count is zero. The pair count for $`s>T`$ is thus at most $`O(A_W^2/T)`$ after summation.

It remains to show

```math
\sum_W A_W^2\ll_d P^2
```

over the planes that contain an independent pair in $`B`$. A translate of $`B\cap W`$ contains at least $`A_W`$ points of $`L(W)`$ by averaging the translation modulo that lattice. Subtracting one gives at least $`A_W`$ lattice points in $`2B\cap W`$. Choose two fixed independent points $`u_1,u_2\in B\cap L(W)`$. For every ordered pair of points in $`2B\cap L(W)`$, add to each member one of $`0,u_1,u_2`$ to make the resulting pair independent. This is possible since each set of three candidate points spans $`W`$. There are at most nine preimages of an output pair, so $`3B\cap L(W)`$ contains $`\gg A_W^2`$ ordered independent pairs. Each determines its plane uniquely. There are just $`O_d(P^2)`$ pairs in the enlarged integral box, proving (1).

For a pair of simultaneous hits with integer numerators $`m_v,m_w`$, put

```math
\Delta_W=\frac{v m_w-w m_v}{g_W}\in\mathbb Z.
```

For each positive integer $`s`$ and independent pair, at radius $`1/N`$,

```math
\Pr(\text{both hit at different centers},\ s\mid\Delta_W)
  \ll \frac{\gcd(v,w)/g_W}{sN^2}.
\tag{2}
```

Indeed $`\Delta_W`$ is nonzero and has magnitude at most $`(v+w)/(Ng_W)`$. For each candidate signed multiple of $`s`$ there are at most $`\gcd(v,w)`$ numerator lifts modulo $`(v,w)`$, meaning modulo common integral time translation. Each costs at most $`2/(N\max(v,w))`$ in probability.

## 3. Two-coordinate minors

For two rows $`b,c`$ write $`D_{ij}=b_i c_j-b_j c_i`$. For every fixed $`i\ne j`$ and $`s\ge1`$ the number of ordered pairs in the box with $`0\ne D_{ij}\equiv0\bmod s`$ is

```math
\ll_d P^2\tau(s)/s.
\tag{3}
```

Sum freely over all remaining coordinates. In the plane, use the two-axis rectangle with radii $`I,J`$ and write a nonzero first row as $`tu`$ with $`u`$ primitive, $`t>0`$. Put $`R=1/\max(|u_1|/I,|u_2|/J)\ge1`$. The determinant of $`u`$ with the second row has magnitude at most $`2IJ/R`$, and must be a nonzero multiple of $`s/\gcd(s,t)`$. Each possible determinant gives $`O(R)`$ rows on its affine line. This gives $`O(IJ\gcd(s,t)/s)`$ choices in total. Over nonzero first rows the sum of $`\gcd(s,t)`$ is at most $`O(IJ\tau(s))`$ by summing $`l\mid s`$ with $`l\mid t`$ and using $`O(IJ/l)`$ possible rows from divisibility of a nonzero coordinate. This proves (3).

Suppose also $`P\gg_d N`$ as follows from near coverage and distinct labels. Then $`L_1\gg_d N^{1/d}`$ and $`L_2\le(NQ)^{1/2}`$. Call a row shifted if it has a nonzero coordinate outside the first axis. Among ordered pairs of labels where at least one row is shifted, apart from $`o(N^2)`$ pairs, there exists some $`j\ge2`$ with

```math
|D_{1j}|\ge Q^{-8} L_1 L_j.
\tag{4}
```

For each $`j\ge2`$, the count of labels with $`0<|b_j|<Q^{-4}L_j`$ is $`O_d(PQ^{-4})=o(N)`$. For a shifted first member choose any nonzero $`b_j`$ with $`j\ge2`$ after these omissions. Fixing all but coordinate one of the second member, the failure of (4) for this $`j`$ gives an interval for $`c_1`$ of length at most $`2Q^{-4}L_1`$. Thus at most $`O_d(P(Q^{-4}+1/L_1))=o(N)`$ second members are exceptional. Reverse members as needed. In particular parallel pairs with a shifted member are negligible.

## 4. Consequence for central scores

Consider triples at three distinct hit centers with a chosen primitive integral relation of nonzero entries $`a=(a_1,a_2,a_3)`$ satisfying

```math
\sum_k a_k b_{v_k}=0,\qquad \sum_k a_k m_{v_k}=0.
```

Suppose each scored hit has a distinguished pair including a shifted label, chosen among finitely many types so that within each type, fixing time and the two labels, the sum over third labels is bounded by an absolute constant. Then apart from $`o(1)`$ total integrated score, the three rows have rank two and

```math
h=\max_k|a_k|\le Q^{30}.
\tag{5}
```

Indeed, at the distinguished pair use (4) and require $`\gcd(v,w)/g_W\le Q^{10}`$ by (1). Either removal affects $`o(N^2)`$ pairs and costs $`o(1)`$ by the elementary simultaneous-hit probability at different centers, at most $`4/N^2`$. The rows then have rank exactly two and their common plane is $`W`$. In particular $`g_W`$ divides all three speeds. The cross product of the first and $`j`$th scalar columns of the coefficient matrix is a nonzero integral multiple of $`a`$. The cross product of the speed triple divided by $`g_W`$ and the numerator triple is also an integral multiple of $`a`$. Thus the absolute entry $`s`$ opposite the pair divides both $`D_{1j}`$ and $`\Delta_W`$. By (2), (3), and the distinguished completion bound the cost when $`s>Q^{20}`$ is at most

```math
O_d\left(Q^{12}\sum_{s>Q^{20}}\tau(s)/s^2\right)=o(1).
```

Here one can use $`\sum_{s\le X}\tau(s)\ll X\log(2X)`$ and dyadic summation. Since every entry of the first cross product has magnitude at most $`2L_1 L_j`$, (4) gives $`h\le 2 Q^8s\le Q^{30}`$. This proves (5). This step allows arbitrarily large divisor counts on the original speeds, as well as sides of length one outside the first axis.
