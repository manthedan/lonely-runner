# Five forbidden outputs in dimension three

[Main results and proof index](README.md)

The exceptional configuration in [the three-color proof](quadratic.md#4-three-parities-in-the-second-color) has four possible reflected outputs and one further candidate. All five enter the following statement.

**Lemma.** Work in coordinates translated to put a chosen input at zero. Use cyclic signs

```math
(s_i,t_i)=(+,+),(+,-),(-,-),(-,+),\qquad i=1,2,3,4.
```

Suppose a zonoid $`Z`$ of dimension at most three contains the ten inputs

```math
u,-u,v,-v,c,\quad a_i=(-c+s_i u+t_i v)/2\ (1\le i\le4),\quad 0.
```

Then $`Z`$ contains at least one of the five outputs

```math
y_i=(c+s_i u+t_i v)/2\ (1\le i\le4),\qquad y_5=-c.
\tag{1}
```

The same conclusion holds with relative interior for both inputs and outputs. Shrinking about a relative interior point, while retaining all ten inputs, reduces this to the closed case. Work in the affine hull.

The last output is important. For example take $`Z`$ to be the sum of the centered segments with half-vectors $`(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)`$ translated by $`(0,0,-2)`$. With $`u=(2,0,0),v=(0,2,0),c=(0,0,2)`$ all inputs belong. In fact $`(x,y,z)`$ belongs exactly when $`|x|,|y|\le2`$ and $`|z+2|\le4-|x|-|y|`$. For the first generator pair with coefficient difference $`x`$, its sum of coefficients ranges from $`-(2-|x|)`$ to $`2-|x|`$, and similarly for the other pair with difference $`y`$. The four upper outputs satisfy $`|x|+|y|=2`$ at height one, where membership requires $`|x|+|y|\le1`$. The fifth output is the center.

## 1. Signed dependencies of four forms

**Proof.** Write $`h_Z(g)=\max_{z\in Z}g(z)`$. Suppose all outputs miss $`Z`$ and choose separating forms $`g_i`$ with $`g_i(y_i)>h_Z(g_i)`$. For four of the forms take a nonzero dependence. Multiply each by the absolute value of its coefficient, obtaining $`f_i`$ with $`\sum \sigma_i f_i=0`$, where each $`\sigma_i`$ is a sign and zeros allow either sign. Still $`\sum f_i(y_i)>\sum h_Z(f_i)`$ over the four chosen indices.

A four-by-ten matrix $`R`$ is a certificate of impossibility if
* each row sums to two and expresses twice the corresponding output on the ten inputs,
* for each pair of rows $`i,j`$ one has $`\|\sigma_i R_i-\sigma_j R_j\|_1\le4`$.

Indeed the rescaled transpose $`(R/2)^{\mathsf T}`$ contracts the $`\ell^1`$ norm on the hyperplane $`\sigma\cdot a=0`$. Match positive and negative masses of $`\sigma_i a_i`$ to reduce to the indicated pairs, without cancellation. Consequently the sum of output evaluations is at most

```math
\sum_{j=1}^{10} h_Z\big(\tfrac12\sum_i R_{ij}f_i\big)\le \sum_i h_Z(f_i).
```

The second inequality holds for centered segments by the contraction, for translations by the row sums, hence for zonoids. This is the [four-point argument](saturation.md) with a rectangular matrix selected after seeing the signs.

Here are the seven certificates. Input letters $`U,L,V,D,C,A,B,E,F,O`$ stand in order for $`u,-u,v,-v,c,a_1,a_2,a_3,a_4,0`$. Each entry gives one row as a formal linear combination of those letters. Thus $`U+C+A-B`$ has three entries one and one entry minus one.

|Outputs|Signs|Row 1|Row 2|Row 3|Row 4|
|---|---|---|---|---|---|
|1234|++++|$`U+C+A-B`$|$`D+C+A-F`$|$`D+C-B+E`$|$`L+C+A-B`$|
|1234|−+++|$`U+V+C-O`$|$`U-V+C+O`$|$`-U+D+C+O`$|$`-U+V+C+O`$|
|1234|−−++|$`-L+V+C+O`$|$`-L+D+C+O`$|$`L+D+C-O`$|$`L+V+C-O`$|
|1235|++++|$`C+A-E+O`$|$`C+A+E-2F+O`$|$`C-A+E+O`$|$`-C+A+E+O`$|
|1235|−−−+|$`U+C-E+F`$|$`U+D+C-O`$|$`D+C-A+F`$|$`-C+A+E+O`$|
|1235|−−++|$`V+C+A-F`$|$`D+C+A-F`$|$`D+C-A+F`$|$`D-C+A+F`$|
|1235|−+−+|$`U-D+C+O`$|$`U+D+C-O`$|$`-U+D+C+O`$|$`U+D-C+2F-O`$|

Substitution verifies the expressions and each row pair has the stated bound by counting entries. For example the first two rows of the first certificate differ by $`U-D-B+F`$ of norm four. The [arithmetic check](check_colors.py) includes all 42 pair comparisons.

On the first four forms, square symmetry and simultaneous sign reversal reduce the nonalternating patterns to all signs equal, one minus, or two adjacent minuses. All are excluded. For a triple together with the fifth, move the triple to $`123`$ and normalize the sign of the fifth positive. The rows for $`1235`$ exclude all plus, three minuses, two adjacent minuses and two opposite minuses in the triple. Reflection swaps positions one and three. Only the case with exactly two positive signs among the triple remains. No dependence of either kind can have a zero coefficient, since a zero would permit a sign choice already ruled out.

## 2. Combining the two dependencies

Every triple of the first four forms is independent. Rescale these forms positively so that $`P+R=Q+S`$ in cyclic order. Write $`t=g_5`$ and express $`-t`$ in those four forms. By square symmetry let $`P`$ have the smaller coefficient of its opposite pair and $`Q`$ the smaller coefficient of the other pair. Use $`P-Q+R-S=0`$ to set the coefficient of $`P`$ to zero. There can be no tie within either opposite pair, since removing one of two tied coefficients would remove the other and leave a dependence on at most three forms including $`t`$. Thus the coefficient of $`R`$ is positive and the coefficient of $`Q`$ is smaller than that of $`S`$. Of the three remaining coefficients precisely two are positive. Thus

```math
-t=-aQ+bR+c'S,\qquad a,b,c'>0.
```

Eliminating $`Q`$ instead gives coefficients $`-a,b-a,c'+a`$ on $`P,R,S`$. Consequently $`b>a`$.

Set $`q=aQ`$, $`r=bR`$, $`s=c'S`$, $`p=kP`$ with $`k=(1/a+1/c')^{-1}`$. These lower-case letters are forms. Then

```math
t=q-r-s,\qquad
p=\alpha q-\beta r+(1-\alpha)s,\qquad
0<\beta=k/b<\alpha=k/a<1.
\tag{2}
```

Since $`p=(\alpha-\beta)q+(1-\alpha)s+\beta(q-r)`$, on every vector the value of $`p`$ lies in the interval spanned by the values of $`q,s,q-r`$.

## 3. The scalar inequality

For real numbers as in (2),

```math
|q-p|+|r+s+p|+|q-r|+|p-s|
  \le |p|+|q|+|r|+|s|+|t|. \tag{3}
```

The left minus the right side is convex separately on $`p\le0`$ and $`p\ge0`$, fixing $`q,r,s`$. Thus it suffices to test $`p=q,s,q-r`$, and $`p=0`$ if zero is in the interval.

For each of the first three choices the left side and the right side are sums of absolute values of linear forms in $`q,r,s,t`$ with $`q-r-s-t=0`$. At $`p=q`$ or $`s`$, match signs in this relation as in Section 1. The right side is additive on such a decomposition, since its five terms are absolute coordinate values with one repetition. For the six pairs in order $`(q,r),(q,s),(q,t),(r,s),(r,t),(s,t)`$, choose a unit on the first coordinate of a pair and a signed unit on the second to satisfy the relation. Direct substitution gives equality on each pair. The common values in the indicated order are $`3,3,3,2,2,2`$ for $`p=q`$ and $`2,3,2,3,2,3`$ for $`p=s`$. Subadditivity on the left proves the comparison. For $`p=q-r`$ cancel common terms to obtain $`|q+s|\le|q|+|s|`$.

At $`p=0`$ we need

```math
|r+s|-|r|\le |q-r-s|-|q-r|.
```

Reverse all signs to suppose $`s\ge0`$. If $`q-r\le0`$ the right side is $`s`$. Otherwise, when $`s>0`$, the interval condition gives $`q\le0`$. Since $`r\le r-q`$, use monotonicity of $`|z+s|-|z|`$ in $`z`$. The case $`s=0`$ is immediate.

## 4. Finishing the inequality

Write $`f=(p,q,r,s,t)`$ in the same cyclic order, with input and output signs permuted together as needed. Using $`t=q-r-s`$, direct expansion gives

```math
\sum_i f_i(y_i)
  = (q-p)(-v)+(r+s+p)(c)+(q-r)(a_1)+(p-s)(a_2).
```

Here parentheses indicate evaluation. All four indicated inputs belong to $`Z`$, so the sum is at most the sum of their four support bounds. By (3) that sum is at most $`\sum_i h_Z(f_i)`$ for centered segments. The four forms on the right sum to $`p+2q=\sum_i f_i`$ by (2), which handles all translations. Additivity and continuity give the comparison for zonoids. This contradicts strict separation and proves (1).

The [independent finite check](check_saturation.py) verifies (3) by another method. The signs of the eight linear forms

```math
p,\ q,\ r,\ s,\ q-r-s,\ p-q,\ p-s,\ p-q+r
```

cut $`\mathbb R^4`$ into cones, each lying in an orthant. The interval condition is a union of closed cones including faces. On each cone the right side of (3) is linear and the left is subadditive and positively homogeneous. It therefore suffices to test the extreme rays. Every such ray is cut out by three independent wall equations. Of the 26 oriented rays obtained by taking both signs of the primitive normals, 22 satisfy the interval condition.
