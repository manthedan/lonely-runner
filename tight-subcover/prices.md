# A two-time inequality for a sparse count

[Main result](README.md)

## 1. A criterion

Take an almost cover $`V=W\sqcup S`$ of at most $`N`$ speeds with a minimal prefix as in [the proof](README.md#2-proof). Write $`X`$ for the count of winning intervals in $`W`$, elected in $`W`$, and $`U`$ for the indicator of any hit in $`S`$, all at radius $`1/N`$ in phase. Almost coverage gives $`X+U\ge1`$ in any limiting law. Pass to subsequences with

```math
m=\lim\mathbb E X,\qquad
w=\lim 2|W|/N,\qquad
u=\lim\mathbb E U\le s=2-w,\qquad m\le w\le2.
```

We use the same symbols for limiting counts.

Assume the following two properties.

1. In every limiting law,

```math
\mathbb E (X)_3\le w^3-6(m-1)_+(w-m),\qquad
(x)_j=x(x-1)\cdots(x-j+1).
\tag{1}
```

2. Use the same winners in $`W`$ under arbitrary label intervals in any fixed bounded range of the scaled error $`N(vt-n)`$. For any two such interval families count winning hits and ordered pairs of winning hits at distinct centers. The counts are uniformly integrable in the limit. In any joint limit, conditional on $`U`$ at the same time, the expected single counts are their limiting means and the expected ordered pair count is the product of those means. Fix the intervals deterministically at each $`N`$, extracting all the means in question.

In [the application](README.md), (1) follows by [the centered cubic estimate](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) on taking limits with fixed cap and then increasing it by monotone convergence. The second property is the only special role of $`S`$.

**Criterion.** These properties imply $`u=1`$.

## 2. One time

Suppose $`u<1`$. On $`U=0`$, we have $`X\ge1`$ with conditional mean $`m`$ and second factorial moment $`m^2`$. Therefore $`m>1`$, since at $`m=1`$ the conditional count would be identically one. Write

```math
C(x)=(x)_3,\qquad A=20(1-m)+7m^2,\qquad B=2m(m-1).
```

On any conditioning event where the two moments hold, $`\mathbb E C(X)`$ in the conditional law is at least $`B`$, by $`x(x-2)(x-3)\ge0`$ on nonnegative integers. If also $`X\ge1`$ it is at least

```math
A_*=\max\left(A,30(1-m)+9m^2,\frac{m^4}{m-1}-2m^2\right).
```

Indeed the first two terms follow from $`(x-1)(x-k)(x-k-1)\ge0`$ for $`k=4,5`$, and the last from Cauchy on $`X`$ with weight $`X-1`$. Note $`A\ge B`$ since $`A-B=20-18m+5m^2>0`$.

Write

```math
T=w^3-6(m-1)(w-m).
```

The case $`m\le w\le7/4`$ is already impossible. In fact

```math
\mathbb E C(X)-T\ge (w-1) A_*+(2-w)B-T
```

by $`u\le2-w`$. The right side is concave in $`w`$ at fixed $`m`$. At $`w=m`$ it is at least $`m(m-1)(2-m)^2>0`$ using the Cauchy bound. At $`w=7/4`$ use $`30(1-m)+9m^2`$ for $`1<m\le4/3`$ and $`A`$ for $`4/3\le m\le7/4`$. The resulting gaps are respectively

```math
\frac54m^2-\frac{13}2m+\frac{425}{64},\qquad
  -\frac14m^2+m-\frac{55}{64}.
```

Both are positive on the indicated intervals, by monotonicity and substitution at $`m=4/3`$. This contradicts (1).

## 3. Choosing a displacement

Thus $`w>7/4`$ and $`s<1/4`$. Set $`b=1/3`$ and choose $`0<h\le2/N`$ by

```math
\sum_{v\in W}\alpha_v\min(vh,2/N)=b,
\tag{2}
```

where $`\alpha_v`$ is the fraction of centers won in $`W`$. This is possible by $`m>1`$. The left side is the expected number of the original intervals in $`W`$ that depart by displacement $`h`$.

We claim

```math
\lim_{D\to\infty}\limsup_N
N^{-1}\#\{v\in V:Nvh>D\}=0.
\tag{3}
```

Otherwise one can pass to a subsequence and choose $`a_N,d_N\to\infty`$, $`a_N/d_N\to0`$, so the fast labels $`Nvh>d_N`$ have a positive limiting proportion and the intermediate labels $`a_N<Nvh\le d_N`$ number $`o(N)`$. For instance pass to limits at each integer cutoff and then choose two cutoffs increasingly slowly. Elect globally on $`V`$ and count only winners from the fast labels. Their mass is at most $`b+s+o(1)<1`$. Indeed every global winner from $`W`$ wins also in $`W`$, and fast labels contribute their full winning lengths in (2).

Let $`F`$ be the event of no hit from the slow labels $`Nvh\le a_N`$. It has at most $`2a_N/h`$ boundary points. Except for a set of measure $`o(1)`$ from the uncovered points and the intermediate labels, $`F`$ is covered by the fast winners just described. Apply the [weighted variance enlargement](../fixed-height/scales.md) with $`K=\min(\sqrt{d_N/a_N},\sqrt N)`$. Enlarge these winning intervals about their centers by $`K`$ with weights $`1/K`$. The new count has the same integral and variance $`o(1)`$ since the winning label and retention depend only on the reduced denominator, and the new radius at denominator $`q`$ is at most $`1/(2q)`$. Every interval meeting $`F`$ stays within distance $`2Kh/d_N`$ after enlargement, so the neighborhood has measure $`|F|+o(1)`$. Integrating the enlarged count gives

```math
|F|\le (b+s)|F|+o(1).
```

The slow prefix would still almost cover, contradicting minimality. This proves (3).

## 4. Conditional counts and the last departure

At times $`t,t+h`$ count the winning intervals of $`W`$ present at both times, only at $`t`$, only at $`t+h`$. Denote the counts by $`a,y,z`$ respectively, counting common coverage only for the same interval on the real lift. Their means tend to

```math
m-b,\quad b,\quad b.
```

Write $`U_0,U_1`$ for the hit indicators of $`S`$ at the two times. In a joint limiting law, conditional on **either one bit separately**, the means and every factorial moment of degree two in $`a,y,z`$ equal the products of the indicated powers of the means.

Indeed use the time of the chosen bit as origin. At a fixed cutoff $`Nvh\le D`$, the tests use the intersection and the differences of

```math
[-1,1],\qquad [-1,1]\pm Nvh
```

at each label, with null endpoints ignored. They are disjoint, and a second numerator at a single label cannot occur for large $`N`$. Thus the second hypothesis in §1 applies. Increasing $`D`$ costs vanishing probability by (3) and the original raw means. All counts are bounded by the sum of the two endpoint counts, whose squares are uniformly integrable in the limit by §1 and stationarity. This justifies the passage to the limit. The same argument holds for intermediate points, always using just one conditioning bit and taking its time as origin.

For either $`i=0,1`$ we have

```math
\Pr(U_i=0,\ a=0)\le b^2/2+bu.
\tag{4}
```

We prove this for $`i=0`$. For $`i=1`$ reverse time. Insert a partition $`0=h_0\le\cdots\le h_J=h`$ of fixed size $`J`$, with departure means from $`W`$ by $`h_j`$ equal to $`jb/J`$ using (2).
As in [the last departure estimate](../return-pairs/mesh.md#1-the-last-departure-on-a-partition), use real lifts. Let $`L_j`$ count the original winning intervals in $`W`$ that depart between $`h_{j-1}`$ and $`h_j`$. Let $`R_j`$ count the winning intervals in $`W`$ present at $`t+h_j`$ and absent at $`t`$, and put $`U_j'=U(t+h_j)`$. In a further joint limiting law every partition point is covered almost surely. On $`U_0=0`$ with $`a=0`$, select the first $`j`$ by which every original winning interval in $`W`$ has departed. Since there was at least one, $`L_j\ge1`$ and $`R_j+U_j'\ge1`$. Thus

```math
\Pr(U_0=0,\ a=0)
  \le \sum_{j=1}^J\mathbb E[L_j(R_j+U_j')]
  =\sum_{j=1}^J\frac bJ\left(\frac{jb}J+u\right)
```

by the disjoint-interval pair calculation and the single mean conditional on $`U_j'`$. The terminal law is fixed. Send $`J\to\infty`$.

## 5. The integer inequality

For any nonnegative integers $`a,y,z`$ and bits $`e,f`$ with $`a+y+e,a+z+f\ge1`$, put

```math
\begin{aligned}
  P(a,y,z)&=20(1-a)+7(a)_2+6(a-1)(y+z)
    +\tfrac32((y)_2+(z)_2)-2yz,\\
  Q(a,y,z)&=-10+9a+4y-z-\tfrac52(a)_2-3ay
    -\tfrac12(y)_2+(z)_2+yz.
\end{aligned}
```

We use the inequality

```math
\frac{C(a+y)+C(a+z)}2
\ \ge\ P(a,y,z)+eQ(a,y,z)+fQ(a,z,y)-3(2-e-f)1_{\{a=0\}}.
\tag{5}
```

It suffices to check $`0\le a\le6`$, $`0\le y,z\le5`$ and all four bit pairs, omitting states without both endpoint constraints. In fact double both sides. For $`y\ge5`$ the forward difference of the right side in $`y`$ is at most $`12a+10y`$. The coefficient of $`z`$ in this difference is $`-4+2e+2f\le0`$. The corresponding difference on the left is $`3(a+y)_2\ge12(a+y)`$. Use symmetry for $`z`$. For $`a\ge6`$ the right side difference in $`a`$ is at most $`28a+12(y+z)`$, while the left side difference is at least $`6a(a-1)+3(2a-1)(y+z)`$. Thus reducing each large coordinate to its cutoff suffices. [The arithmetic checks](check.py) test the finite box with integers.

## 6. Comparison

Apply (5) to $`e=U_0`$, $`f=U_1`$ in the limiting law. Denote by $`P_*,Q_*`$ the evaluations at $`m-b,b,b`$ with powers in place of falling factorials. Then

```math
\begin{aligned}
  P_* &= A+(8-2m)b-4b^2,\\
  2Q_* &= B-A+(4m-12)b+4b^2<0.
\end{aligned}
```

Stationarity, §4 and (4) give

```math
\mathbb E C(X)\ \ge\ P_*+2uQ_*-6(b^2/2+bu)
\ \ge\ P_*+2sQ_*-6(b^2/2+bs).
```

Substitute $`b=1/3`$. This yields

```math
\mathbb E C(X)-T\ \ge\
(1-5s)(m-4/3)^2+\frac19+\frac43s-6s^2+s^3.
```

For $`0\le s\le1/5`$ the first term is nonnegative and the remaining concave expression is positive at both ends. For $`1/5\le s\le1/4`$ we have $`1<m\le2-s\le9/5`$, so the first term is at least $`-49/900`$. The remaining concave expression exceeds $`49/900`$ at both ends. This contradicts (1) and proves the criterion.
