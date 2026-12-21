# Application to integer labels

[Main results and proof index](README.md)

Suppose $`V`$ consists of at most $`N`$ positive integers with

```math
H(x,y)=\frac{\max(x,y)}{(x,y)}>N^{1+\delta}\qquad(x,y\in V,\ x\ne y)
```

for fixed $`\delta>0`$. There is no upper bound on the labels. Fix $`C_1,\delta'>0`$. Designate any family of ordered triples of distinct labels with

```math
D=\frac{\max(x,y,z)}{(x,y,z)}\ge N^{2+\delta'},\qquad
ax+by+cz=0,\qquad 0<\max(|a|,|b|,|c|)\le C_1N \tag{12}
```

for some integers $`a,b,c`$. If there are $`\gg N^3`$ designated triples, then $`\gg N^3`$ lie in a single rank-two progression of size $`O(N)`$, with the parametrization still injective after expanding both side lengths by $`N^{1+\delta'/2}`$. Hence $`\gg N`$ labels have only $`O(N)`$ distinct pair sums. In particular $`E(V)\gg N^3`$ by Cauchy–Schwarz, with $`E`$ the ordered additive energy.

## 1. Lifting to two dimensions

Use the argument of case 1 of [the inverse theorem](../critical-triples/inverse.md#1-statement), with the following adjustment allowing unrestricted labels. Every relation in (12) has all coordinates nonzero by the pair bound, and we can take it primitive. In place of the bounded-height input use [the arbitrary-height theorem](../dense-planes/divided.md#1-statement) with its extra hypothesis. Indeed the reduced heights of **all pairs** of distinct labels are larger than $`C_1 N`$, hence on any subfamily of $`N^{3-o(1)}`$ triples we obtain $`N^{3-o(1)}`$ triples in a single box of the form (20) of [the extraction proof](../critical-triples/inverse.md#3-covering-the-triples-by-subpower-many-sets).

Fix a small $`\theta>0`$. Every subfamily with more than $`N^{3-\sigma}`$ triples for some sufficiently small $`\sigma>0`$ has a box containing $`N^{3-\theta}`$ triples with $`N^{1-\theta}\le IJ\le N^{1+\theta}`$ and injective through enlargement by $`N^{1+\delta'/2}`$. Otherwise take $`\sigma\downarrow0`$ and contradict the preceding result. Remove these groups greedily. With $`\theta`$ decreasing sufficiently slowly this covers all but $`o(N^3)`$ triples by $`m=N^{o(1)}`$ boxes with the stated injectivity and $`IJ=N^{1+o(1)}`$ uniformly. The steps of these boxes may have unrestricted heights.

Now use [the overlap map](../critical-triples/overlap.md#2-proper-boxes). In each box at most one label is on the axis of unshifted rows, since reduced pair heights exceed both side lengths. Erase all such labels at cost $`o(N^3)`$ triples. Erase also labels in any intersection of two box lists smaller than $`N/((m+1)^2\log N)`$. This again loses $`o(N^3)`$ triples. Boxes meeting at any remaining label thus have $`N^{1-o(1)}`$ common shifted labels before this last deletion. The overlap map requires no bound on the steps. Its calculations use only the integral rows and enlarged injectivity.

Discard second-role labels of degree below a small fixed multiple of $`N^2`$, retaining $`\gg N^3`$ triples. A first-role label $`x`$ of degree $`\gg N^2`$ has $`\gg N`$ second-role neighbors, in turn incident with $`\gg N^3`$ triples altogether. As in [the two-step transfer](../critical-triples/overlap.md#3-using-the-pair-weight-bound), choose one target box incident to $`x`$, and for each such neighbor $`y`$ one box incident to the pair $`(x,y)`$. Each triple through $`y`$ transfers first by overlap at $`y`$ to this chosen pair box, then by overlap at $`x`$ to the target. Formula (21) of the overlap map bounds both changes and their denominators by subpower factors in side-length units. Thus for $`\gg N^3`$ triples the final coordinates have the form

```math
v=g(Ai_v+Bj_v),\qquad |i_v|\le I,\quad |j_v|\le J,
  \quad 1\le I\le J,\qquad IJ=N^{1+o(1)}
```

with $`g,A,B`$ positive integers, $`(A,B)=1`$, and each rational pair of denominator $`N^{o(1)}`$. Moreover

```math
\max(AI,BJ)/N\ge N^{1+\delta'/2-o(1)}.
```

Indeed the target box has injectivity through enlargement by $`N^{1+\delta'/2}`$, so its kernel vector $`(B,-A)`$ gives the displayed bound using the lower bound on $`IJ`$. The transfer enlarges the box sides by subpower factors and keeps its functional. The final representation of each label is unique within these bounds, since otherwise clearing a difference of two such rows gives a kernel vector violating enlarged injectivity. One could equally take any smaller positive exponent gap in this argument.

Consequently (12) lifts exactly to a relation on $`X_v=(i_v,j_v)`$. After clearing the three denominators, a failure would give a nonzero integer multiple of $`(B,-A)`$ with entries bounded by $`N^{1+o(1)}I,N^{1+o(1)}J`$, contradicting the displayed bound. The $`X_v`$ have pairwise distinct projective directions, since two proportional rows would give label ratio of reduced height at most $`N^{1+o(1)}`$ using any common nonzero coordinate. This step uses the pair height assumption on the whole list.

## 2. The density conclusion

Take $`S=\operatorname{diag}(\sqrt{J/I},\sqrt{I/J})`$. For the primitive representatives of these directions we have

```math
\|S u_v\|^2\le N^{o(1)}\|S X_v\|^2\le N^{1+o(1)}.
```

The lifted relations yield primitive normals of height at most $`C_1N`$. By [the minor argument](minors.md), $`\gg N^3`$ designated triples lie in an origin-centered ellipse of area $`O(N)`$ times the covolume of a lattice containing all their vectors. Pass to the lattice generated by the vectors of these triples. The covolume can only increase. The label functional is integral on this lattice and two independent vectors are present.

Use [the reduced-basis calculation](../dense-planes/box.md#3-a-box-in-a-basis), mapping the ellipse to a unit disk inside the square. The covolume in these coordinates is $`\gg 1/N`$. Thus we get a box of integral coordinates with positive side bounds $`I',J'`$ satisfying $`I'J'\ll N`$. The resulting two steps after applying the label functional may be taken nonnegative. If the parametrization fails to be injective after enlargement by $`N^{1+\delta'/2}`$, the kernel calculation there gives

```math
D\le4N^{1+\delta'/2}I'J'\ll N^{2+\delta'/2}
```

for every captured triple, impossible. This also gives positivity of both steps. The same box doubled gives only $`O(N)`$ possible sums.
