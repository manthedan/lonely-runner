# 5. A tested prime congruent to two modulo three

[Back to the theorem](README.md) · [Grid theorem](grid.md) · [Integer checker](check.py)

This section proves the theorem for three tested primes when
at least one is two modulo three. It relies on Sections 1 and 2.
The rectangle and cycle arguments in §§5.3 and 5.5 will also be used in
Section 6.

## 5.1. Reduction and notation

Let $`l`$ be the least tested prime congruent to two modulo three.
Other prime divisors of $`n`$ may be smaller, so put $`z=l\lambda\ge1`$.
If $`A\subseteq G=\mathbf Z/n`$ contains no additive triple primitive
on the three tested primes, we claim

```math
3|A|\le(1+\lambda)n. \tag{1}
```

Write $`P<Q`$ for the other two tested primes, $`N=PQ`$, $`m=n/(lN)`$,
$`H=lG`$ and $`K=lNG`$. Thus $`|H|=Nm`$ and $`|K|=m`$. We have
$`P\ge7`$, $`Q\ge11`$, with $`P=11`$ or $`Q=11`$ possible only if
$`l=5`$.
For a point of $`H`$ its **label** is its projection to
$`H/K=\mathbf F_P\times\mathbf F_Q`$. A label with both coordinates
nonzero is a unit. A pair in $`H`$ is primitive on these two primes
if in neither coordinate are both labels zero.

Put $`C=A\cap H`$. For each nonzero residue $`a`$ modulo $`l`$, let $`Y_a`$
be the set in the corresponding coset of $`H`$. Differences within
$`Y_a`$ belong to $`H`$, and every such difference in $`C`$ must come
from a pair which is not primitive on $`P,Q`$. For the pair test we
use the actual $`P,Q`$ residues of members of $`Y_a`$.

Suppose (1) fails. Write

```math
c=\frac{|C|}{Nm},\quad t=N(3c-1),\quad
s_a=\frac{3|Y_a|}m-N.
```

Then

```math
t+\sum_{a\ne0}s_a>zN. \tag{2}
```

The set $`C`$ contains an additive triple primitive on $`P,Q`$.
Otherwise every triple in $`A`$ lies in $`PG`$ or in $`QG`$,
and (1) follows from the grid theorem of Section 2 applied at $`P,Q`$.

We split by the types of such triples in $`C`$. In a primitive
triple at most one of the three positions has each coordinate zero.
Thus at least one position is a unit. We may use either sign of
any of its three positions as a forbidden primitive difference
inside $`Y_a`$.

## 5.2. A dense center and two triangle types

We first exclude $`c\ge2/3`$. The unit part $`C_*`$ of $`C`$ has
density at least $`c-\nu`$ in $`H`$, where

```math
\nu=\frac{P+Q-1}{PQ}\le\frac{17}{77}.
```

Its elements are forbidden ordinary differences within $`Y_a`$.
If $`Y_a`$ is nonempty, take the stabilizer of $`Y_a-Y_a`$ in $`H`$,
of index $`d>1`$. With $`b=|Y_a|/(Nm)`$, Kneser's theorem gives

```math
2b+c-\nu\le1+1/d.
```

For $`d=5`$ the projection of $`C_*`$ meets at least three cosets,
so $`Y_a`$ meets at most one and $`3b-1\le-2/5`$.
For $`d=7`$ the projection of $`C_*`$ meets at least four cosets
since $`c-\nu>3/7`$. Thus $`Y_a`$ meets at most two and
$`3b-1\le-1/7`$. If only one coset is met then $`3b-1\le-4/7`$.
If two are met then $`Y_a-Y_a`$ occupies at least three cosets,
so $`c\le\nu+4/7`$ and $`3c-2\le3(17/77+4/7)-2<4/7`$.

For $`d\ge11`$ we have

```math
3b-1\le(1+3/11+3\nu-3c)/2 < -\tfrac32(c-2/3).
```

In every case $`3b-1<-(3c-2)/(l-1)`$ since $`l\ge5`$.
This is also immediate for an empty $`Y_a`$. Summation contradicts
(2). Hence $`t<N`$.

It follows that some $`s_a>0`$. In particular no primitive triple
in $`C`$ consists of three units, since such a triple $`x,y,x+y`$
makes $`Y_a,Y_a+x,Y_a+x+y`$ pairwise disjoint for every $`a\ne0`$.
There is also no triple with two units and a label having exactly
one zero coordinate. Indeed write the available differences as
$`x,y,x+y`$ with $`x`$ nonzero on the first coordinate and zero on the
second, and $`y,x+y`$ units, interchanging the coordinates if needed.
Normalize the second coordinate of $`y`$ to one. For a fixed $`a\ne0`$
write $`b_i`$ for the size of the row of $`Y_a`$ at second coordinate $`i`$,
and let $`M`$ be the common capacity of a row. For $`i\ne0`$ two
translates of row $`i`$ by $`y,x+y`$ are disjoint since the difference
$`x`$ is forbidden within that row. Both avoid the next row and we
can also translate in reverse. Consequently

```math
2b_i+b_{i\pm1}\le M\quad(i\ne0).
```

Adding the inequalities at $`1,-1`$ pointing to zero gives
$`b_{-1}+b_0+b_1\le M`$. The other rows occur in adjacent pairs,
each pair summing to at most $`2M/3`$. This gives $`s_a\le0`$ for
all $`a`$, a contradiction.

Because $`C_*`$ is ordinary sum-free, the ordinary bound on $`H`$
gives

```math
t\le\lambda N+3(P+Q-1). \tag{3}
```

In fact we shall use

```math
N-t>28\quad(N\ne77),\qquad N-t>21\quad(N=77). \tag{4}
```

The lower bound $`4N/5-3(P+Q-1)`$ from (3) is greater than 28
at $`(P,Q)=(7,19)`$ and $`(11,13)`$, hence also for larger pairs
by monotonicity. This leaves $`P=7`$ and $`Q=11,13,17`$.

If $`3|C_*|>Nm`$, take the stabilizer of $`C_*+C_*`$ in $`H`$, of
index $`d`$. The projection of $`C_*`$ meets $`b`$ classes with $`d<3b\le d+1`$,
so $`d\equiv2\bmod3`$. For $`d=5`$ each class has at most a fraction
$`(6/7)(16/17)`$ of points nonzero at $`P,Q`$, and
$`(2/5)(6/7)(16/17)<1/3`$. For $`d=11`$ the fraction nonzero at
seven is at most $`6/7`$ and $`(4/11)(6/7)<1/3`$. Both cases
contradict the size of $`C_*`$. Thus $`d\ge17`$ and
$`3|C_*|\le(1+1/17)Nm`$. This last estimate holds also when
$`3|C_*|\le Nm`$. Hence $`N-t\ge16N/17-3(P+Q-1)`$, giving (4).

## 5.3. A triangle with two axis positions

Suppose some primitive triple in $`C`$ has two positions with
exactly one zero coordinate each. Up to signs the available
differences are $`x,y,x+y`$ with labels

```math
(1,0),\quad(0,1),\quad(1,1)
```

after scaling the coordinates. On a rectangle of consecutive
horizontal and vertical indices $`i,j`$, without repeated labels,
consider points

```math
w+i x+j y,
```

where the center $`w`$ varies over one coset of $`K`$ contained in
the coset of $`H`$ with $`l`$-residue $`a\ne0`$. The base residue of $`w`$
can be chosen so the labels of these points are the indices modulo
$`P,Q`$. The positions in $`Y_a`$ form an independent set in the
following graph. Adjacent horizontal positions are forbidden
except on the zero row, vertical ones except on the zero column,
and diagonal neighbors in direction $`(1,1)`$ are always forbidden.
Every position on a fixed rectangle is counted at each of its
$`m`$ actual lifts as $`w`$ runs through the chosen coset. The
rectangle itself is read without wraparound.

We use the following three bounds. The zero column and row in
the table are indexed from zero inside the indicated rectangle.

| Width | Height | Zero column | Zero row | Maximum |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 13 | 1 | 11 | 31 |
| 7 | 11 | 1 | 1 | 26 |
| 11 | 11 | 1 | 1 | 41 |

In the first row of the table **every** maximum set contains
the positions $`(2,-2),(4,-4)`$ in the centered coordinates.
These small facts are checked by the function
$`\mathrm{rectangles}`$ in [the checker](check.py).
For each last row keep the maximum size so far and the intersection
of all sets of that size with that last row. Add a legal next row
to every compatible optimum. Take the largest score for the new
last row and intersect the forced positions over ties. Induction
on the height proves the recurrence.

According to the two primes modulo six, use the first rectangle
when both primes are one modulo six, the second when only one
is, and the third when neither is, switching coordinates if needed.
The unused amounts in both dimensions are multiples of six.
Their strips can be tiled with triangles. To see this for six
extra columns avoiding the zero column, use three consecutive
rows centered at the zero row. In each pair of extra columns
these three rows are covered by the two triangles

```math
\{(b,-1),(b+1,-1),(b+1,0)\},\qquad
\{(b,0),(b,1),(b+1,1)\}.
```

The other rows are consecutive along the cycle and occur in
pairs. Away from both axes, each block of two rows and three
columns splits into two triangles, by the same pattern with
coordinates exchanged. Take all extra columns first. For the
extra rows over the central rectangle interchange the two roles.
Here the remainder after the three columns centered at zero has
even length on each side, since the zero-column offset in the
table is odd. Each triangle can be lifted separately as above,
with the same counting by $`m`$ choices of translation.

Thus every $`s_a\le2`$ by the three rectangle maxima. For $`l=5`$
this contradicts (2) and (4). Suppose $`l\ge11`$.
When one of $`P,Q`$ is two modulo three we have $`Q\ge17`$ and
$`l\le Q`$. Using (3), we obtain

```math
\frac{t+\sum_{a\ne0}s_a}{N}
  \le\lambda+\frac{3\cdot23}{119}+\frac27
  \le z\left(\frac1{11}+\frac{3\cdot23}{119}+\frac27\right)<z.
```

This contradicts (2).

When both are one modulo three we use the two forced labels
of the first rectangle. Write $`B_a`$ for the set of actual
centers $`w`$ with zero $`P,Q`$ coordinates in slice $`a`$ that
attain 31. All other centers attain at most 30. Then

```math
s_a\le3|B_a|/m-1,\qquad
w+d,w+2d\in Y_a\quad(w\in B_a),\qquad d=2x-2y.
```

Consequently $`B=\bigcup_{a\ne0}B_a`$ is ordinary sum-free in
the subgroup $`NG`$ of order $`lm`$. Indeed $`w+w'=w''`$ in $`B`$
would give $`(w+d)+(w'+d)=w''+2d`$ in $`A`$, primitive since
the two inputs have all three coordinates nonzero. The ordinary
bound gives $`3|B|\le(1+\lambda)lm`$. Thus $`\sum s_a\le1+z`$,
contradicting (2) since $`zN-t=(z-1)N+(N-t)>1+z`$ by (4).

## 5.4. A triangle through the kernel

There remains only the case that a primitive triple in $`C`$
has a position $`x\in K`$ and two unit positions. Write its
available differences as $`x,y,x+y`$ up to signs, and use the
unit label of $`y`$ to identify $`H/K`$ with $`\mathbf Z/N`$
so that $`y`$ has label one. Thus $`x`$ has label zero.

For each $`j\bmod N`$ collect all members of $`A`$ with label $`j`$
and $`l`$-residue nonzero, and let their number be $`b_j`$. Write

```math
X_j=\frac{3b_j}{(l-1)m}-1,\qquad
u_j=X_j^+,\quad v_j=X_j^-,\qquad M=\max_j u_j.
```

Here a label of a point of $`G`$ still means its actual two
residues modulo $`P,Q`$ in the chosen coordinates. They lie in
cosets of $`NG`$ of order $`lm`$, each with $`(l-1)m`$ available
positions outside $`H`$. The same two-translate argument as in
§5.2 gives

```math
2X_j+X_{j\pm1}\le0\qquad(\gcd(j,N)=1). \tag{5}
```

Our goal in this section is

```math
\sum_{a\ne0}s_a=(l-1)\sum_j X_j<zN-t. \tag{6}
```

This contradicts (2).

The first chain estimate in §5.5 gives $`\sum X_j\le7M/2`$.
For $`l=5`$ this already suffices since $`M\le2`$, except possibly
at $`N=77`$ and $`M>3/2`$. This case will be handled separately.
Let $`d`$ be a label attaining $`M`$. Suppose $`l\ge11`$. Here $`N\ne77`$,
so (4) gives $`zN-t>28z`$. We may assume $`M>8z/(l-1)`$. For every primitive
triple of labels on $`P,Q`$ through $`d`$,
with other labels $`i,j`$, we claim

```math
v_i+v_j\ge 2M/5. \tag{7}
```

Indeed an empty label suffices since $`M\le2`$. Otherwise apply
Kneser to the three underlying sets in the cosets of $`NG`$.
Their ordinary relation is forbidden since they are already
restricted to nonzero $`l`$ residues. The projection counts at
the stabilizer index $`e>1`$ sum to at most $`e+1`$.

* If $`l\nmid e`$, each projection coset in $`NG`$ has precisely a
  fraction $`(l-1)/l`$ outside the forbidden zero $`l`$-residue.
  Thus $`X_k\le 3c_k/e-1`$ for the corresponding count $`c_k`$.
  When $`e\lambda\ge1`$, summing gives
  $`v_i+v_j\ge M-3/e>2M/5`$ since $`M>8\lambda`$.
  When $`e\lambda<1`$, set $`B_k=3c_k-e\equiv-1\bmod3`$. If (7) fails,
  $`B_d\ge eM>0`$ and
  $`B_d\le3+e(v_i+v_j)<3+2B_d/5`$, forcing $`B_d=2`$.
  Then $`e(v_i+v_j)<4/5`$, so both other integers are at least two,
  impossible.
* If $`l\mid e`$ and $`e>l`$ then $`e\ge5l`$. Summation gives
  $`\sum X_k\le3(1+l/e)/(l-1)\le18/(5(l-1))<3M/5`$,
  again enough.
* If $`e=l`$ set $`B_k=3c_k-(l-1)\equiv-1\bmod3`$. These integers
  sum to at most six. But $`B_d\ge(l-1)M>8`$, and failure of
  (7) would give $`B_d<6+2B_d/5`$, impossible.

By the second chain estimate of §5.5, (5) and (7) imply
$`\sum X_j\le0`$. This proves (6) for $`l\ge11`$.

For $`l=5,N=77,M>3/2`$ we instead have $`v_i+v_j\ge1/2`$.
For an empty label this is immediate. For nonempty labels at
$`5\nmid e`$ we have $`\sum X_k\le3/e\le3/7`$ on the three
positions by the preceding projection argument. For $`5\mid e`$
with $`e>5`$ we have $`e\ge25`$ and $`\sum X_k\le9/10`$.
For $`e=5`$ the projection at $`d`$ occupies all four nonzero
residues since $`M>3/2`$. The other two counts sum to at most
two, giving $`v_i+v_j\ge1/2`$. Now the eight pairs in §5.5 save
at least two from the bound $`7M/2\le7`$, so
$`(l-1)\sum X_j\le20<N-t`$. This finishes (6).

## 5.5. The chain estimates

Use a cycle of length $`N=PQ`$ with $`7\le P<Q`$ prime.
For any signed values satisfying (5) and notation as in §5.4
we show $`\sum X_j\le7M/2`$. If $`P=7,Q\ge13`$ or $`P\ge13,Q\ge17`$,
and (7) holds at a maximum, we also show $`\sum X_j\le0`$.

Call labels with $`\gcd(j,N)>1`$ bad and all others good.
Let $`E`$ be the good labels adjacent to at least one bad label.
For consecutive bad labels $`a,b`$ around the cycle let $`g=b-a`$
be the forward gap. Each of $`1,2,4,6`$ occurs as a gap exactly
twice, by the Chinese remainder theorem. Indeed at these
distances the two endpoints must be multiples of different primes
and no intervening label can be bad.

Give each gap half of each endpoint's $`u`$. For $`g\ge3`$ this
is paid by $`v_{a+1}+v_{b-1}`$ by (5). At $`g=4`$ we include
the extra demand $`u_{a+2}`$, losing at most $`M/4`$ in total.
In fact each of the two payments is also at least $`2u_{a+2}`$,
so for $`w=u_{a+2}`$ the possible loss is bounded both by $`w`$
and by $`M-3w`$. At $`g=2`$ the single intermediate position pays
at least the larger half demand, losing at most $`M/2`$.
At $`g=1`$ lose at most $`M`$. We have proved

```math
\sum_\mathrm{bad}u_j+\sum_{g=4}u_{a+2}
  \le\sum_{j\in E}v_j+\tfrac72 M. \tag{8}
```

Each remaining good position $`j`$ may pay its $`u_j`$ with half
the $`v`$ at either neighbor, by (5). The members of $`E`$ can
therefore use the adjacent bad labels, each bad label paying
at most two halves. The other good positions form the interiors
$`a+2,\ldots,b-2`$ of length $`g-3`$ for $`g\ge4`$. Length one
was handled in (8). At even length pair adjacent positions
and pay each with half the $`v`$ of its partner. At length three
the two ends use half of the middle $`v`$ each, and the middle
can use a quarter of each outer $`v`$. At odd length at least
five handle the first five as follows. The two ends use half
of the $`v`$ at their respective inside neighbor. Each of the
three other positions uses a quarter of the $`v`$ at each
neighbor. Pair the rest as before. This proves the first
chain estimate.

Let $`F`$ be the labels whose immediate neighbors and themselves
are good. Delete from $`F`$ the two middle positions in gaps
of six, obtaining $`F'`$. The preceding count leaves at least
a quarter of every $`v`$ on $`F'`$ unused. At $`P=7`$ it leaves at
least half, since the gaps have length at most seven.
Both $`i`$ and $`i+d`$ are in $`F'`$ for at least

```math
(P-6)(Q-6)-4
```

choices of $`i`$, by the Chinese remainder theorem. Each such
pair pays at least $`2M/5`$ by (7), and each label is counted
at most twice. Thus the spare payments cover the loss in (8)
when $`P\ge13,Q\ge17`$ or when $`P=7,Q\ge47`$.

For $`P=7`$ and $`13\le Q\le43`$ we give a finite matching check.
Use (8) unchanged. Each position outside $`E`$ can supply two
copies of $`v_j/2`$. Assign each good label still requiring payment
one copy from an adjacent position. Also assign 18 pairs of
copies, each pair coming from two positions $`i,j`$ with
$`\gcd(i,j,N)=1`$ and $`d`$ one of $`i+j,i-j,j-i\bmod N`$.
Each of these pairs pays $`M/5`$ by (7), and $`18M/5>7M/2`$.
The checker constructs and verifies these assignments for
all nine primes $`Q`$ in this range and every $`d`$ up to
negation. Its search order is immaterial, as the final checks
test all incidences and capacities directly. Reflection of the
cycle treats the opposite $`d`$.

For $`N=77`$ the same checker finds and verifies eight pairs
for every anchor up to negation. Each pair saves at least $`1/4`$
in the application at the end of §5.4. Section 6 will also use
the same construction with twenty pairs at specified anchors.
