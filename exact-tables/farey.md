# Farey gaps and finite certificates

[Main results and proof index](README.md)

## 1. Polygons

Fix small rational $`0<\delta<1/4`$. We will supply both strips $`(0,\delta]`$ and $`(1-\delta,1]`$ on the speed scale $`m/N`$, at total cost $`2\delta`$. Use [the Farey calculation](../primitive-removal/repair.md) in an order-$`N`$ gap

```math
a/q\le t\le b/r,\qquad bq-ar=1,\quad
X=q/N,\quad Y=r/N,\quad t=a/q+s/(qr).
```

Then $`X,Y\le1`$, $`X+Y>1`$, $`0\le s\le1`$. If either denominator is at most $`\delta N`$, both endpoint denominators are available from the strips. Their strict hit ranges $`s<Y`$ and $`s>1-X`$ cover the gap. So take $`X,Y>\delta`$.

All possible strict hits are given by the forms $`uq+vr`$ indexed by

```math
p=(u,v)\in\mathbb Z_{\ge0}^2,\qquad 0<u+v\le2C/\delta.
```

In fact this range suffices whenever $`X,Y>\delta/2`$. The scaled label is $`h_p=uX+vY`$ and the hit test for its numerator $`ua+vb`$ is

```math
L_p<s<R_p,\qquad L_p=(vY-XY)/h_p,\quad R_p=(vY+XY)/h_p.
```

At a missed time put forms with $`h_p>C`$ in $`E`$. Among the others put the strict hits in $`H`$ and put each remaining form in $`A`$ for $`R_p\le s`$ or in $`F`$ for $`L_p\ge s`$. The set $`H`$ is nonempty by circular pigeonholing, and its labels are all absent. Each $`p\in A`$ has $`u\ge1`$ and each $`p\in F`$ has $`v\ge1`$. For $`p\in A,p'\in F`$,

```math
R_p\le L_{p'}\quad\Longleftrightarrow\quad
h_{p+p'}\le\det(p,p').
```

Use the following open polygon for each such partition, dropping empty polygons,

```math
\begin{gathered}
\delta/2<X,Y<1,\qquad X+Y>1,\\
h_e>C\ (e\in E),\qquad h_p<C\ (p\in H),\\
h_{p+p'}<\det(p,p')\quad(p\in A,\ p'\in F).
\end{gathered} \tag{1}
```

A missed time always supplies a point in the closure of one of the retained polygons. Indeed shrinking both $`X,Y`$ by the same sufficiently small positive proportion gives a point of the open polygon arbitrarily close to the original one. The full partition need not be realized after shrinking.

Conversely at any point of (1) the interval

```math
\max(\{0\}\cup\{R_p:p\in A\})
  <s<
  \min(\{1\}\cup\{L_p:p\in F\})
```

has positive length. This follows from the strict determinant comparisons and $`R_p<1`$ on $`A`$, $`L_p>0`$ on $`F`$. On that interval there is no strict hit if all the labels of $`H`$ are absent. The $`E`$ labels are above the cutoff, and those of $`A,F`$ miss. We do not require the $`H`$ labels to hit.

## 2. Transfer and certification

For each retained polygon use the forms of $`H`$ and require a primitive input pair $`(q,r)`$. If $`p_N(V_N)\to0`$, the count of inputs in the open polygon at which all those forms are absent is $`o(N^2)`$. On each compact interior subset the displayed interval has length bounded below by continuity. Such primitive pairs give distinct gaps, each with missed measure at least a fixed positive multiple of $`N^{-2}`$. This proves the estimate on compact subsets. Exhaust the polygon, since the number of input pairs in boundary strips divided by $`N^2`$ has upper limit tending to zero with the width.

Use [Theorem 2](transfer.md) simultaneously for these finitely many systems and the desired statistics, including mass. Add the two strips from §1. Adding the strips preserves every absence certificate. The change to each test has limiting size $`O(\delta)`$ for its own fixed data. Indeed each form is nonzero and the inverse images of the strips in the bounded test domain have volume $`O(\delta)`$. Taking $`\delta`$ sufficiently small first and then choosing the transfer accuracy gives the required approximations.

A certificate consists of a choice of $`\delta`$, the inclusion of the strips, and passage of [test (1)](transfer.md#1-statement) for every retained polygon and its forms in $`H`$. Each missed time would violate one such test, using $`(q,r)`$ modulo the table modulus. This proves strict coverage for every $`N`$ and finishes Theorem 1.

For a finite verification enumerate the partitions with the restrictions of §1. Check nonemptiness of (1) by strict linear feasibility. For nonempty polygons the closure is exactly the corresponding weak intersection by convexity. Enumerate the allowed pairs of residues and intersect the closure with the conditions putting each $`h_p`$ for $`p\in H`$ in an unselected table interval. Each resulting system must be infeasible. The constraints are linear with specified open or closed faces, so this is a rational computation when $`C`$ and the table data are rational.

The same certificate also works for real scale $`N\ge1`$ with the selection rule unchanged. Use Farey order $`\lfloor N\rfloor`$. The integer sum of the two denominators still exceeds $`N`$, and the first $`\lfloor N\rfloor`$ speeds provide strict hits by circular pigeonholing.

## 3. An equivalent test using open cells

There is also a direct criterion for a fixed table. Take any

```math
0<X,Y\le1,\quad X+Y>1,\quad
a_0,b_0\bmod Q,\quad\gcd(a_0,b_0,Q)=1.
```

Use every nonzero nonnegative pair $`p=(u,v)`$ with $`h_p\le C`$ selected by the bit at $`(h_p,ua_0+vb_0)`$. Draw an edge between two selected pairs exactly when

```math
h_{p+p'}>|\det(p,p')|.
\tag{2}
```

**Proposition.** For every fixed table, even without strips, the following are equivalent.

1. Its lists have $`p_N(T_N)\to0`$ along some unbounded sequence.
2. For all the data above the graph has a path from a pair with $`v=0`$ to a pair with $`u=0`$.
3. Its lists are strict covers at all real scales $`N\ge1`$.

Indeed, (2) is exactly overlap of the two open hit intervals. Each interval contains its center $`vY/h_p\in[0,1]`$ and only the specified axis pairs cover the endpoints. Thus the path condition means the intervals cover $`[0,1]`$, proving the implication from item 2 to item 3. Item 3 implies item 1 immediately.

If a path fails, shrink both coordinates by the same sufficiently small positive proportion. Only a fixed finite set of pairs can enter the cutoff near this point. All selection bits stay unchanged because the table intervals are open on the left and closed on the right. Previously disjoint intervals now have strict separation by (2), and the horizontal coordinates are strictly below one. Thus the complement contains an interval of positive length. This remains true, with a fixed lower bound on the length, in a small open box around the new point. One can take the shrinkage small enough to have all tested positions off the table boundaries and the cutoff.

There are $`\gg N^2`$ coprime pairs in this scaled box with residues $`a_0,b_0`$ for every large integer $`N`$. Use the [prime tail estimate](transfer.md#1-statement) and the Chinese remainder theorem. The density factor outside the prescribed modulus is $`\prod_{p\nmid Q}(1-p^{-2})>0`$, with $`p`$ ranging over primes. The corresponding Farey gaps give a positive lower bound on missed measure, disproving item 1.

With the strips of §1 we need consider only $`X,Y>\delta`$. The axis labels suffice elsewhere. Use only pairs with $`u+v<C/\delta`$ and subdivide this polygon by the lines where $`h_p`$ is a table breakpoint or the cutoff, and the equality lines of (2). The graph is constant in each open cell, and the shrinking argument shows that checking one point in each such cell suffices. This gives an alternative finite certificate. In particular no checks of separate cells of dimension zero or one are needed. [The table check](check_tables.py) uses this form.
