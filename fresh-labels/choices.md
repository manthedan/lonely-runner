# Two counts on the same band of paths

[Main results and proof index](README.md)

We prove two upper bounds for the outer limit of $`d`$ in [Paths §3](paths.md#3-a-common-repetition-exponent). Take further subsequences whenever an exponent is needed.

## 1. Fresh labels at both endpoints

We claim

```math
d\le 8t. \tag{10}
```

Suppose otherwise. Return to the individual sequences.

At each tag $`r`$ in a class take all ordered choices of marks $`(q_1,q_2)`$, one label at each of the two endpoints of its path, using all incident labels of the regularized system. The marks may agree with one another or with a path label. Each tag has $`\asymp_*P^{2j}`$ choices. Crucially, within one class the number of pairs of marks used over **all** tags is only $`\lesssim\ell^2`$, since each endpoint keeps its first original row. Every mark must be present at that row.

Group by class and ordered pair of marks. Keep a common dyadic band of numbers $`\asymp_* P^\delta`$ of tags per group, retaining $`\asymp_*P^{n+2j}`$ single-tag choices. There are at most $`\lesssim P^{n-d}\ell^2`$ groups, so

```math
d+2j-2(1-t)\le\delta\le d.
```

In the outer limit we get $`\delta\ge d-2t>0`$. Thus at all sufficiently late sequences we can take all ordered pairs of **distinct** tags $`r,s`$ in these groups. Our occurrences are these pairs with their class and marks. They have count exponent

```math
N=n+2j+\delta.
```

Use [Projections](projections.md) simultaneously for the two marks, writing $`A_i,L_i,l_i,b_i`$ and so on for their parameters. To see (5), a fixed system contributes $`\lesssim P^{s_0+2J}`$ paths, with $`\lesssim P^{2j+\delta}`$ choices per path including the other tag. At a fixed marked edge in the first system the path of $`r`$ has one prescribed endpoint, giving $`\lesssim P^{2J}`$ paths. Only the other mark and the second tag remain, giving $`\lesssim P^{j+\delta}`$ choices.

The two restrictions of the label sets satisfy

```math
l_1+l_2\le d-\delta. \tag{11}
```

Indeed the number of path pairs before counting the marks is $`\lesssim P^{n+d}`$. Each such pair fixes both tagged rows at the two endpoints. By the upper degree bounds after (6), they allow $`\lesssim P^{2j-l_1-l_2}`$ choices in all. Compare with $`N`$.

At the other extreme fix the triple, the tagged rows and both marks. There are at most $`\lesssim P^g`$ paths of tag $`r`$, by the record bound at the two endpoints from Paths §3. Each prescribes its class, hence also the path of $`s`$. Per triple there are $`\lesssim P^{s_0+j-c+L_i}`$ choices of tagged row and mark at endpoint $`i`$ by (6) and the degree bound. Consequently

```math
\begin{aligned}
  N&\le w+c+2(s_0+j-c)+L_1+L_2+g,\\
  L_1+L_2&\ge c+\delta+G-g.
\end{aligned} \tag{12}
```

Pass to the **outer limit**. At the endpoint with larger $`L_i-3l_i`$ drop the subscript. By (11)–(12) and (3),

```math
2(L-3l)\ge c+4\delta-3d\ge c+d-8t>c.
```

Using $`F=c-L-b`$ and (7)–(8) gives

```math
b+3l<\min(z-c/2,\ c/2-z/3)\le z/3\le 1/9.
```

In particular $`l+b\le1/9`$ and $`F-3l-b>0`$, contradicting [Lemma 2](comparison.md#1-comparing-the-ranks). This proves (10).

## 2. The two actual labels at the middle

We also claim in the outer limit

```math
d\le 8z/9. \tag{13}
```

Suppose $`d>8z/9`$, in particular $`d>0`$. Start again with the same band of paths within each sufficiently late sequence. Take all ordered pairs of distinct tags in each class. This time the two marks are the two actual labels at the middle row of the path, indexed according to the leg to endpoint $`i=1,2`$. They agree across the tags by the definition of a class.

The occurrences have count exponent $`N=n+d`$. They satisfy (5) for each mark, since a fixed system gives $`\lesssim P^{s_0+2J+d}`$ occurrences and a prescribed marked edge in that system gives $`\lesssim P^{\rho+j+\rho+d}`$ by the other three edge choices and the tag count. Use [Projections](projections.md) for both marks simultaneously, with $`l_i,b_i`$ the resulting left and right degree losses.

Count the retained occurrences from the **outer** edge on leg $`i`$ in the first system. There are $`\lesssim P^{w+s_0+j}`$ choices of this edge. The other tag $`s`$ has $`\lesssim P^z`$ possibilities by (2) at its right vertex. Indeed the label at the outer endpoint belongs to the projected path and the lifted endpoints agree within $`\lesssim1/T`$, so the other tag uses a right vertex within $`\lesssim1/X`$.

Now the triple is fixed. Through this right vertex there are at most $`\lesssim P^{\rho-b_i}`$ choices for the first marked edge, including the tagged row at the middle. With that row fixed the other marked edge has $`\lesssim P^{j-l_{3-i}}`$ choices. Finally the remaining outer edge in the first system has $`\lesssim P^\rho`$ choices. The resulting first path determines its class and the path for the chosen $`s`$. Thus

```math
w+s_0+2J+d\le w+s_0+j+z+\rho-b_i+j-l_{3-i}+\rho,
  \qquad b_i+l_{3-i}\le z-d.
```

In the outer limit choose the smaller $`l_i`$ and drop the subscript. Then $`b+l\le z-d<z/9`$. Hence (8) gives $`F-3l-b>0`$, again contradicting Lemma 2. This proves (13).

Combining (4), (10) and (13) contradicts the assumed violation of the first inequality of (1). The maximum of $`\min(8t,8z/9)`$ is $`8/33`$, at $`t=1/33`$, giving the second inequality as well. This proves [Theorem 1](README.md#1-result).
