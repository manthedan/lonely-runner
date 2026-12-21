# 4. Estimates for two rows

[Back to the theorem](README.md) · [Fiber estimates](levels.md)

Use $`\mu=1+\lambda`$ and $`w=2v`$ as in §1.3. This section is used only for the triangle with two units
and one axis position in Section 6. The first estimate counts
all forbidden shifts including those at label zero. The second
estimate counts just the nonzero shifts.

Let $`P`$ be prime, $`P\equiv1\bmod3`$. For each label in $`\mathbf F_P`$
take three fibers in a common cyclic group of order $`m`$ dividing $`n`$, with
signed values $`x_i,y_i,z_i`$ measured as $`3|\text{fiber}|-\mu m`$.
Assume the relation on $`x_i,z_h,y_{i+h}`$ is forbidden for all
$`(i,h)\ne(0,0)`$. Here and below the additive relation can include
the usual translations from lifting the labels.

Put

```math
A=-\sum x_i,\quad C=-\sum y_i,\quad E=\sum z_i,\qquad
M=\max x_i^+,\quad N=\max y_i^+.
```

Let $`r,s,t`$ respectively count the positive labels in the three
families. We can interchange the first two families by negating
the third labels, so take $`r\le s`$.

## 4.1. A signed estimate for many high labels

Assume $`r,s\ge2`$ and $`t>0`$. Then

```math
E\le A+C+\gamma_r M+\gamma_s N,\qquad
\gamma_2=2,\qquad\gamma_j=3/2\quad(j\ge3). \tag{1}
```

Apply the level rule of §1.3,
rescaled to the current units. Each high now has a high partner
because both first families have at least two highs. We may decrease
$`T_i,B_i`$ to make $`T_i+B_i=2u_i`$ while preserving $`B_i\le T_i`$,
since they may both be scaled down by a common factor. In particular
$`T_i\le2u_i`$ and $`B_i\le u_i`$.

At a level write $`a,b,x`$ for the cardinalities of $`K,L,V`$ on
the first labels, $`d,e,y`$ on the second and $`h,f,z`$ on the third.
By Cauchy–Davenport,

```math
x\ge d+t-2\quad(d>0),\qquad x\ge h+s-2\quad(h>0),
```

and cyclic counterparts. In each case we allow one erasure for
the zero pair. Saturation cannot occur except possibly when the
corresponding high set on the output is a singleton at zero. In
this case the bound as written still holds. Indeed the only
representation of zero would have to be the zero pair, so the
two summand cardinalities total at most $`P+1`$.
We have also $`r+s+t\le P+2`$ by the same observation. Similarly
$`x+y\ge P-2+f`$ when $`f>0`$, by adding $`L`$ on the third labels to
the complement of $`V`$ on the second, allowing the same erasure.

Define

```math
\omega_r(a,b)=3\,1_{b>0}+(3-r)_+\,1_{a>0,\ b=0}
```

and similarly on the second family. We claim

```math
a+b+d+e+h+f-x-y-z\le\omega_r(a,b)+\omega_s(d,e). \tag{2}
```

* If $`a,d,h`$ are positive, the left side is at most
  $`6-(r-b)-(s-e)-(t-f)`$ by adding the three pair estimates.
* For $`a,d>0`$, $`h=0`$, it is at most
  $`b+e+4-2t-\max(a+s-2,d+r-2)`$.
  If $`b,e`$ are both positive this is at most four. If just one
  is positive it is at most two. If both vanish it is at most
  $`4-2t-\max(s-1,r-1)`$, sufficient as well.
* For $`a,h>0`$, $`d=0`$, it is at most $`b-a+f-t+6-2s`$.
  This suffices if $`b>0`$ or $`s\ge3`$ or $`r=2`$.
  In the remaining orientation, $`b=0`$, $`s=2`$, $`r\ge3`$,
  we have a nonpositive bound already for $`f=0`$. If $`f>0`$
  use $`x+y\ge P-2+f`$ and $`z\ge a+s-2`$ to bound the left side by
  $`t-P+4-s\le6-r-2s<0`$. This argument includes the reversed
  orientation $`d,h>0`$, $`a=0`$.
* If only $`a>0`$, the bound $`b-a+4-s-t`$ suffices, and likewise
  if only $`d>0`$. If only $`h>0`$ use $`f-h+4-r-s\le0`$.

For $`r=2`$ the integral of $`\omega_r`$ is at most $`4M`$,
using $`\omega_2=1_{a>0}+2\,1_{b>0}`$. For $`r\ge3`$ it is at most
$`3M`$. Integration in (2) gives (1).

## 4.2. The local bound

Suppose $`B,D\ge0`$ and

```math
-B\le A\le2B,\quad -D\le C\le2D,\quad M\le B,\quad N\le D,\qquad
A+C\le(B+D)/2.
```

Then, with $`L=B+D`$,

```math
E\le \eta L,\qquad \eta=5/2,\quad
\text{and we may use }\eta=29/12\text{ when }P=7. \tag{3}
```

We may take $`t>0`$. Put

```math
U=\sum x_i^+,\quad V=\sum y_i^+,\quad
F=A+U,\quad H=C+V,\quad W=\sum z_i^+.
```

Thus $`F,H`$ are the sums of deficits and $`U\le rB`$, $`V\le sD`$.
The one-high and two-high estimates in Section 1
give

```math
z_0^+\le\kappa(F+H),\qquad \kappa=\frac{5}{2(P-1)}\le5/12.
```

Also $`W\le2F`$ if there is a nonzero high second label, by fixing
that label and using all high third labels. With only a zero high
second label we still have $`W\le2F+z_0^+`$. The analogues with
$`H`$ hold upon interchange. Define $`\Delta=W-E`$.

* If $`r=s=0`$ the one-high estimate summed over all compositions
  gives $`W\le P\kappa(A+C)`$, sufficient.
* If $`r=0<s`$, then $`E\le2A`$ unless the only high second label
  is zero. Now $`A\le\min(2B,L/2+D)\le L`$. In the exceptional case
  $`E\le 2\min(2B,L/2+D)+\kappa(L/2+D)\le(2+\kappa)L`$ by splitting
  at $`D=L/2`$.
* If $`r=s=1`$ then $`E\le(1+\kappa)(F+H)\le(1+\kappa)3L/2`$.
* If $`r=1`$ and $`s=2`$ then $`W\le2F`$ and
  $`W\le(1+\kappa/2)(F+H)`$. We have $`\Delta\ge M/2`$ by pairing
  the high first label with a nonzero high second label.
  If $`B\le2L/5`$, use $`E\le2F\le6B`$. Otherwise use

```math
E\le(29/24)(L/2+M+2D)-M/2
  \le(29/24)(5L/2-B)-B/2\le(29/12)L.
```

* If $`r=1`$ and $`s\ge3`$, we have
  $`\Delta\ge(s-1)M/2`$ by distinct nonzero high second labels.
  Hence $`E\le2A+M\le2\min(2B,L/2+D)+B\le5L/2`$.
  When $`P=7`$ use furthermore $`W+\max z_i^+\le2F`$.
  Indeed translating a nonempty superlevel set of positive third
  labels by two distinct nonzero high second labels gives at
  least one additional first deficit at half the level by
  Cauchy–Davenport, since all outputs avoid the high first label.
  As $`\max z_i^+\ge E/P`$, this suffices.
* If $`r=s=2`$, then $`W\le F+H`$ and
  $`\Delta\ge\max(M,N)/2`$, hence $`E\le9L/4`$.
* If $`r=2`$, $`s\ge3`$ we have $`E\le5L/2-D/2`$ by (1).
  For $`P=7`$ we need only check $`D<L/6`$. In this case
  $`s\le P+2-r-t\le6`$. Pairing a fixed nonzero high first label
  with all high second labels gives $`\Delta\ge V/2`$. Thus
  $`E\le2H-V/2\le(4+3s/2)D\le13L/6`$.
* For $`r,s\ge3`$, (1) gives $`E\le2L`$.

This proves (3).

The estimate with $`\eta=5/2`$ extends without the assumption
$`A+C\le L/2`$ in the form

```math
E\le(5/2)L+3(A+C-L/2)_+. \tag{4}
```

Indeed decrease $`A,C`$ to the required range, keeping their original
lower bounds and decreasing their sum by precisely the positive
part. In §4.2 each upper bound used before substituting $`A+C\le L/2`$
is linear in $`A,C`$ with coefficients at most three. All case
splits use the unchanged $`B,D,M,N`$ and high counts. Applying the
same numerical bounds to the decreased values thus costs at most
three times the indicated change. This uses just arithmetic
inequalities on the upper bounds and does not require realizability
of the decreased values.

## 4.3. Omitting the zero shift

For this subsection let $`z_h`$ be defined only for $`h\ne0`$. We
require the forbidden relations for all $`i`$ at each such shift.
The totals $`E,t`$ now refer only to the nonzero shifts. The two
rows are called high if they have at least one high entry each.

If neither row is high then $`E\le(5/2)(A+C)`$ by summing the
one-high bound over all pairs at each positive shift. If only
the second is high then $`E\le2A`$ by pairing a fixed high second
label with all high shifts, and symmetrically with $`2C`$.
If both rows are high and $`t>0`$, then

```math
E\le A+C+M+N. \tag{5}
```

For the proof let $`r,s\ge1`$. Every high has a high partner since
$`t>0`$. Use the same levels as in §4.1, normalized so
$`T_i+B_i=2u_i`$. Now the estimates for the first two families
improve by one, since no pair involving a nonzero shift was
erased. Explicitly,

```math
\begin{aligned}
  x&\ge d+t-1\quad(d>0), & x&\ge h+s-1\quad(h>0),\\
  y&\ge a+t-1\quad(a>0), & y&\ge h+r-1\quad(h>0),\\
  z&\ge a+s-2\quad(a>0), & z&\ge d+r-2\quad(d>0).
\end{aligned}
```

As before these follow from Cauchy–Davenport, with zero omitted
in the last line. The sums cannot saturate as they avoid the
corresponding high sets. In particular $`r+s+t\le P+1`$ by adding
all high first labels to all high shifts. If $`f>0`$ we also have
$`x+y\ge P-1+f`$ by adding the third $`L`$ to the complement of
the first $`V`$.

Put

```math
\omega_r(a,b)=
\begin{cases}
  1_{a>0}+1_{b>0}&r=1,\\
  2\,1_{b>0}&r\ge2.
\end{cases}
```

Its integral is at most $`2M`$. For $`r=1`$ this uses $`T_i+B_i=2u_i`$
at the unique high label. The analogous bound holds on the
second family. We verify the level inequality

```math
a+b+d+e+h+f-x-y-z\le\omega_r(a,b)+\omega_s(d,e). \tag{6}
```

* If $`a,d,h`$ are positive the left side is at most
  $`4-(r-b)-(s-e)-(t-f)`$ by summing three pair bounds.
  We have $`2-(r-b)\le\omega_r(a,b)`$ and similarly for $`s`$.
* For $`a,d>0`$ and $`h=0`$, it is at most
  $`b+e+2-2t-\max(a+s-2,d+r-2)`$. This is at most two if either
  $`b,e`$ is positive and nonpositive if both vanish.
* For $`a,h>0`$ and $`d=0`$, it is at most $`b-a+f-t+4-2s`$.
  The only possible difficulty is $`b=0,s=1,r\ge2,a=1,f=t`$.
  Here $`x+y\ge P-1+f`$ gives an upper bound $`t-P+2\le0`$.
  This also handles the reversed orientation.
* If only $`a>0`$, use $`b-a+3-s-t`$, and similarly for $`d`$.
  If only $`h>0`$ use $`f-h+2-r-s\le0`$.

Integrating (6) gives (5).

## 4.4. Four successive rows

Take four rows as above, of signed deficits $`a,b,c,d`$. Put

```math
B=a+b,\qquad V=b+c,\qquad D=c+d,\qquad S=B+D.
```

Assume that for adjacent rows of deficits $`u,v`$ we have
$`2u+v,u+2v\ge0`$, and the maximum positive part of either
row is at most $`u+v`$. In particular $`B,V,D\ge0`$.

For each distance $`j=1,2,3`$, let $`E_j`$ be a nonnegative number
bounded by the estimates of §4.3 for **every** pair at distance
$`j`$. More explicitly, for rows $`i,h`$ of deficits $`u,v`$ the
bound $`U_{ih}`$ for $`E_{h-i}`$ is $`5(u+v)/2`$ if both rows
have no high entry, twice the deficit of the row with no high
entry if just one has such an entry, and $`u+v+M_i+M_h`$ if
both have high entries. In the last case put

```math
(M_1,M_2,M_3,M_4)=(B,\min(B,V),\min(V,D),D).
```

All these bounds are nonnegative. In particular they are still
valid for a zero left side when the shift family has no highs,
since the adjacent inequalities give $`u+M_i\ge0`$.

We claim

```math
E_1+E_2+E_3\le9S/2. \tag{7}
```

Write one for a row with a high entry and zero otherwise.
The following table gives a bound for the sum by adding the
three indicated pair bounds, taking the average where two
are grouped in parentheses. The pairs are indexed from one,
and the strings cover all cases up to reversal.

    Rows       Distance 1    Distance 2    Distance 3    Upper bound
    0000       23            (13,24)       14            15 S/4
    0100       23            24            14            5a/2+2c+9d/2
    0110       23            13            14            9a/2+3V+5d/2
    1000       34            13            14            9D/2
    1100       34            13            14            9D/2
    1001       34            24            14            2S+V
    1010       (12,34)       13            14            2S+b+d
    1101       (12,23)       24            14            9S/2-(3c+d)/2
    1110       12            13            14            9B/2+5D/2
    1111       23            (13,24)       14            9S/2

In the penultimate line bound the two minima by their respective
averages. In row 0100 the difference from $`9S/2`$ is
$`2(a+2b)+(2b+c)/4+9c/4\ge0`$. For rows 1001 and 1010 use
$`b\le2B`$ and $`c,d\le2D`$. The other comparisons follow immediately
from the adjacent inequalities and the nonnegative deficits on
rows marked zero. This proves (7).
