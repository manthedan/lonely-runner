# 3. A punctured group

[Back to the theorem](README.md) · [Fiber estimates](levels.md) · [Grid theorem](grid.md)

Let $`G`$ be cyclic of order dividing $`n`$ and $`P`$ a prime divisor
of $`|G|`$ with $`P=3k+1`$. Put $`H=PG`$, $`D=G\setminus H`$,
$`\mu=1+\lambda`$ and $`w=2v`$ as allowed in §1.3.

**Punctured estimates.**

* If $`A\subseteq D`$ is ordinary sum-free then $`3|A|\le\mu|D|`$.
* Let $`C\subseteq D`$, $`Y\subseteq G`$ and $`(Y-Y)\cap C=\varnothing`$.
  Then

```math
3|C|>\mu|D|\quad\Longrightarrow\quad
3|C|-\mu|D|\le6(\mu|G|-3|Y|). \tag{1}
```

We use the notation, inequalities and level rule of Section 1.

## 3.1. A second period comparison

In this subsection $`D`$ denotes a fiber in a relation.
Suppose $`A,A',B`$ and $`A,F,D`$ are forbidden
triples with $`A,A',F`$ high. Write $`u=u(A)`$, $`L=u(F)`$, $`w=w(B)`$.
Then

```math
w<L\quad\Longrightarrow\quad
v(D)\ge u+(L-w)/3. \tag{2}
```

If $`u\le w/2`$ this follows from $`v(D)\ge L/2`$. Otherwise suppose
$`v=v(D)<u+(L-w)/3`$. Since $`u\le w`$, we have $`v<L`$.
Both relations have positive total signed size, since
$`u>w/2`$ and $`L>v`$. Thus when we apply §1.1 to either relation with all sets
nonempty, the stabilizer index has every prime factor one modulo
three. Indeed the index times $`\lambda`$ is then less than one. Kneser for $`A,F,D`$ at index $`e`$, with $`A,F`$ as inputs, gives
$`b'_A\le3+e(v-L)<3`$ and hence $`b'_A=2`$. If $`D`$ is empty take
$`e=1`$ and $`b'_A=b'_F=2`$, so the same bounds hold by $`v=1+\lambda`$ and $`L\le2`$. Thus
$`e(L-v)\le1`$, whence $`e(L-w)<3/2`$ and

```math
b'_F\le 1+ev<1+eu+e(L-w)/3<7/2.
```

In particular $`b'_F=2`$, $`L\le2/e`$ and $`v\ge1/e`$.

The first triple has positive signed sum since $`u>w/2`$, and $`B`$
is nonempty. At its index $`d`$ with $`A,A'`$ as inputs we have

```math
d w/2\ge b_A-1\ge1,\qquad d>e,\qquad b_A<1+du.
```

Thus the discrepancy of the two projections has relative size
at most $`(2/e-u)/3+1/(3d)<1/e`$, so (4) of Section 1 gives $`e\mid d`$.
Writing $`R=d/e\equiv1\bmod3`$ gives
$`b_A\le1+dw/2<1+R`$, hence $`b_A\le R-2`$. It follows that
$`v-u\ge1/e-u\ge2/d`$. Finally

```math
L-w\le 2/e-2u+2/d\le3(v-u),
```

a contradiction.

## 3.2. Ordinary sum-free sets

For the sum-free assertion use the nonzero labels of $`\mathbf F_P`$
with the sets in their fibers translated to $`H`$. The forbidden
triples are the additive triples of labels. In particular a high
label can be paired with itself. Write $`r=|I|`$, $`a=|K|`$, $`b=|L|`$,
$`v=|V|`$. The high set is ordinary sum-free, so $`r\le k`$ by
Cauchy–Davenport. Suppose $`v<a+b`$. Then $`a>0`$ and $`b>0`$,
since $`K+K`$ contains all doubles and these are nonzero and distinct.
Put $`W=\mathbf F_P^\times\setminus V`$, which contains $`I`$. We have

```math
\big(L+(W\cup(-W))\big)\setminus\{0\}\ \subseteq V.
```

Cauchy–Davenport gives $`2v\ge P+b-3+(|W\cup(-W)|-|W|)`$.
There is no saturation since $`V`$ avoids $`I`$. Thus $`2a+b\ge P-1`$,
forcing $`a=b=k`$, $`v=2k-1`$ and $`W=-W`$. This is impossible since
$`V`$ would then be symmetric of odd size. Integrating the level rule proves
the assertion.

## 3.3. Counting the levels for self-differences

We may enlarge $`C`$ to $`C\cup(-C)`$. Write $`x_i`$ for the signed values
of the fibers of $`Y`$, $`y_j`$ for those of $`C`$ with $`j\ne0`$, and

```math
R=-\sum_{i\in\mathbf F_P} x_i,\qquad
E=\sum_{j\ne0} y_j.
```

We seek $`E\le 6R`$ when $`E>0`$. Denote the high sets by $`I,J`$,
of sizes $`r,s`$ respectively. Here $`J=-J`$ and $`s\ge2`$.
The forbidden triples have labels $`x_i,y_j,x_{i+j}`$ for all
$`i`$ and all $`j\ne0`$. In particular $`(I+J)\cap I=\varnothing`$.

If $`r=0`$, a shift by a label of maximum $`y_j=M>0`$ gives
$`R\ge PM/5\ge E/5`$ by the one-high estimate
$`w_i+w_{i+j}\ge4M/5`$ of Section 1.
This estimate uses just the forbidden relation, so applies here.

Assume $`r>0`$. Every high now admits a high partner. Apply the level
rule separately counting the two kinds of label, using all the
mixed forbidden triples. Write $`a,b,v`$ for the sizes of $`K,L,V`$
on the $`x`$ labels, and $`h,f,t`$ for their sizes on the $`y`$ labels.
The latter three are even by symmetry. Indeed reversing a shift
interchanges the two $`x`$ labels. We use the original levels
of §1.3 without further scaling. Put

```math
D_X=a+b-v,\qquad D_Y=h+f-t.
```

By the level rule, if $`\beta D_X+D_Y\le0`$ at all levels for some fixed
$`0<\beta\le6`$, then $`E\le\beta R`$, proving (1).

Cauchy–Davenport and the level rules give

```math
\begin{array}{ll}
  v\ge a+s-1,\qquad t\ge a+r-2 & (a>0),\\
  v\ge r+h-1 & (h>0),\\
  v+t\ge P-2+b & (b>0),\\
  2v\ge P-1+f & (f>0).
\end{array} \tag{3}
```

For the first line use $`K_X+J`$ and $`K_X-I`$ with zero omitted
in the latter. For the second use $`I+K_Y`$. For the third use
$`L_X+(\mathbf F_P^\times\setminus V_Y)`$ and for the fourth use
$`L_Y+(\mathbf F_P\setminus V_X)`$. None of these sums saturates,
since its nonzero part avoids the corresponding nonempty high set,
or in the $`x`$ case it avoids $`I`$ entirely. We also have
$`2r+s\le P+1`$ from $`(I+J)\cap I=\varnothing`$.

If $`J`$ contains an additive triple $`\alpha,\gamma,\alpha+\gamma`$,
then $`v\ge 2a+1`$ for $`a>0`$. Indeed $`K_X+\alpha+\gamma`$ is disjoint
from both $`K_X+\alpha`$ and $`K_X+\gamma`$, so equality at $`2a`$
would imply $`\alpha=\gamma`$ by primeness. But then $`K_X-\alpha`$
is disjoint from $`K_X+\alpha`$ and would have to equal
$`K_X+2\alpha`$, again impossible. Use $`\beta=6`$. If $`a=0`$ use the
second line of (3) when $`h>0`$. Otherwise put $`d=v-a-b\ge1`$.
When $`h>0`$,

```math
6D_X+D_Y\le -6d+2(v-r+1)-(a+r-2)
  =-4d+a+2b-3r+4\le0,
```

and $`h=0`$ is immediate.

We may therefore assume $`J`$ ordinary sum-free, so $`s\le k`$.
We defer the case $`(r,s)=(k+1,k)`$ to §3.4. Use $`\beta=1`$ when
$`r>s`$ and $`\beta=2`$ when $`r\le s`$.

* If $`a=0`$, we may suppose $`h>0`$. Then $`v\ge h+r-1`$, sufficient
  since $`h\le s`$.
* If $`a>0`$ but $`b=0`$, for $`r>s`$ it suffices to take $`h>0`$
  and use $`D_X+D_Y\le f-2r+3\le0`$ from (3).
  For $`r\le s`$ and $`f=0`$ we have $`2D_X+D_Y\le2-s\le0`$.
  If $`r\le s`$ and $`f>0`$ the last line of (3) gives
  $`2D_X+D_Y\le 2r+s-P+1-t`$. More precisely using
  $`t\ge a+r-2`$ gives $`2D_X+D_Y\le a+h-r+3-P<0`$.
* If $`b>0`$ then

```math
D_X+D_Y\le r+2s-P+2\le 2-3(k-s)/2,\qquad
D_X\le b-s+1.
```

  When $`s<k`$ we have $`s\le k-2`$ by parity, so this suffices.
  When $`s=k`$ and $`r<k`$ both upper bounds are nonpositive using
  the first expression for $`D_X+D_Y`$.
  The remaining case is $`s=r=k`$. Then $`D_X+D_Y\le1`$ and
  $`D_X\le1`$. For $`D_X=0`$ the third line of (3) gives
  $`t\ge3k-1-a\ge2k-1`$, hence $`t\ge2k`$ by parity.
  For $`D_X=1`$ we must have $`a=b=k`$ and $`v=2k-1`$, so
  $`t\ge2k`$ and $`f\le k-2`$ by (3). Thus $`2D_X+D_Y\le0`$
  in all cases.

## 3.4. The critical progression

Suppose $`r=k+1`$ and $`s=k`$. Now $`I-I`$ avoids $`J`$ and has size
exactly $`2r-1=P-k\le P-2`$ by Cauchy–Davenport. By
Vosper's theorem,
after dilation and translating the labels of $`Y`$ we can assume

```math
I=[0,k],\qquad J=[k+1,2k].
```

Index the $`2k`$ low $`x`$ labels $`k+z`$ by $`1\le z\le2k`$.
For each $`i\in I`$ a payment at position $`z=i+j`$,
$`1\le j\le k`$, gives

```math
v(x_{k+z})\ge u(x_i)/2
```

using the high pair at $`i,k+j`$. We use $`u(x_i),v(x_i)`$
to mean the positive and negative parts of the signed number.
If there is another member of $`I`$ at distance $`t`$ from $`i`$
and $`w(y_t)<y_{k+j}`$, then (2) improves this to

```math
v(x_{k+z})\ge u(x_i)+(y_{k+j}-w(y_t))/3. \tag{4}
```

Set $`M=\max_{j\in J}y_j`$, $`M_0=y_{k+1}=y_{2k}`$, and put

```math
\delta_t=(M-w(y_t))_+\quad(1\le t<k),\qquad
\delta_k=(M_0-w(y_k))_+.
```

Then $`E\le\sum_{t=1}^k\delta_t`$, since the low $`y`$ labels occur
in opposite pairs and the high total is at most
$`(k-2)M+2M_0`$. We may assume a positive $`\delta_t`$ exists.

If $`\delta_k>0`$, assign $`i=0,k`$ one payment each at $`z=1,2k`$
respectively, gaining $`\delta_k/3`$ each in (4). Every interior
$`i`$ will receive two payments.

If $`\delta_k=0`$ and $`k\ge4`$, let $`t<k`$ maximize $`\delta_t`$.
The two interior indices $`1,k-1`$ each have a partner at distance
$`t`$. They will each get a single payment at a maximizing shift
for $`M`$, gaining $`\delta_t/3`$ each in (4). All other indices will
get two payments. If $`k=2`$, use the two endpoint payments instead.
They gain $`\delta_1/3`$ each as $`M=M_0`$, and the interior index
receives the remaining two positions $`2,3`$.

Here is a simultaneous assignment when $`k\ge4`$, also covering
$`k=2`$ with $`\delta_k>0`$. Choose $`b\le k/2`$ with $`y_{k+b}=M`$,
possible by symmetry. Preassign one position to each interior
index $`i`$ with $`\delta_i>0`$ and to the two indices receiving single
payments if interior. Use $`z=i+b`$ on the left half $`i\le k/2`$
and $`z=i+k+1-b`$ on the right. These positions are distinct,
lie in their respective halves, and avoid $`1,2k`$. Each such
$`i`$ with $`\delta_i>0`$ has a partner $`0`$ at distance $`i`$,
so (4) gives at least $`u(x_i)+\delta_i/3`$ at its preassigned
position. For a single-payment index use the maximizing $`t`$ above
if that is better.

All remaining payments can be assigned to unused positions in
the intervals $`[i+1,i+k]`$. Use Hall's theorem with one copy of each index per remaining
payment. To check its condition, for a
nonempty set of indices with least and greatest members $`c,d`$,
the union of these intervals is $`[c+1,d+k]`$. The remaining total
demand equals the number of unused positions. It suffices that
the prefixes and suffixes of indices of lengths $`c,k-d`$
respectively have remaining demand at least the number of unused
positions in the corresponding outside intervals of those lengths.
When the endpoints got single payments, each other index has
remaining demand at least one, and the outside intervals omit
at least one position each when nonempty, due to $`1,2k`$ being
used. When $`1,k-1`$ got single payments, the endpoints still need
two each. A prefix or suffix of length at most $`k-1`$ contains
at most one single-payment index, so has demand at least its
length. At length $`k`$ its demand is at least $`k-1`$ and at least
one position in each half is used, as required.

Summing the ordinary and improved payments gives

```math
R\ge\frac13\sum_{t=1}^k\delta_t\ge E/3.
```

This completes the second assertion.

## 3.5. Three refinements used below

In the notation of §3.3 and assuming $`E>0`$, the proof gives

* $`E\le5(1-1/P)R`$ if $`r=0`$, since there are only $`P-1`$ shifts.
* $`E\le3R`$ if $`r>0`$ and $`J`$ is sum-free. If $`r>0`$ and $`J`$
  contains a triple, §2.2 of the grid theorem gives
  $`E\le2R+2\max_i x_i`$.
* $`E\le5R`$ if $`r\le1`$. Only the case $`r=1`$ with a triple in
  $`J`$ needs comment. Use $`\beta=4`$ in §3.3. If $`a=0`$ the same
  argument works. Otherwise $`a=r=1`$ and $`s\ge4`$ since $`J`$ is
  symmetric and contains a triple. Thus $`v\ge4`$ and $`d\ge2`$.
  The displayed estimate there becomes $`4D_X+D_Y\le-2d+4\le0`$.
