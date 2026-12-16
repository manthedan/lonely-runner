# 2. Two tested primes

[Back to the theorem](README.md) · [Fiber estimates](levels.md)

Let $`G=\mathbf Z/n`$ with $`(n,6)=1`$ and parameter $`\lambda`$ as
in the theorem. In this section $`p<q`$ are any two prime divisors
with $`p\ge7`$. Put $`H=pqG`$ and
$`D=G/H=\mathbf F_p\times\mathbf F_q`$, $`N=pq`$. An additive
triple of labels is **primitive on the grid** if neither coordinate
is zero on all three members. A **unit** on the grid has both
coordinates nonzero.

**Grid theorem.** Suppose $`A\subseteq G`$ has no additive triple
primitive on the grid. Then

```math
3|A|\le (1+\lambda)n. \tag{1}
```

When $`p,q\equiv1\bmod3`$ and $`A\cap H=\varnothing`$, we also have

```math
3|A|\le (1+\lambda)(n-|H|). \tag{2}
```

Take the fibers of $`A`$ at all labels of $`D`$ for (1), or at all
nonzero labels for (2). Each primitive triple on these labels
gives a forbidden relation of the fibers. Use the signed values
$`x_i,u_i,v_i,w_i`$ and the high set $`I`$ of Section 1. Suppose
the total signed sum is positive and put $`r=|I|`$, $`M=\max u_i`$.

## 2.1. The corner

At a label attaining $`M`$, sum the one-high estimate of Section 1
over the primitive choices of the second input. A deficit is counted
at most twice. For the full grid this gives

```math
\sum u_i>\sum v_i\ge (p-1)(q-1)M/5. \tag{3}
```

If the corner were high then all units would be low by $`0+i=i`$,
giving $`r\le p+q-1`$. This contradicts (3) for $`p\ge11`$.

Let $`p=7`$. If the corner is high write $`b,c`$ for the numbers of
nonzero highs on the axes of orders $`7,q`$ respectively and $`U,V`$
for the sums of their positive values. At $`q\ge13`$ we have
$`b+c+1>6(q-1)/5`$, hence $`b\ge2,c\ge8`$. At $`q=11`$ we have
$`\lambda\ge1/11`$, so the denominator in (3) improves to four
by Section 1. This gives $`b+c+1>15`$, hence $`b\ge5,c\ge9`$.

The $`bc`$ unit intersections have total deficit at least $`cU/2`$
and at least $`bV/2`$ by the two-high estimate. If $`b\ge3`$ this
gives

```math
U+V+u_0\le(2/8+2/3+5/72)\sum v_i<\sum v_i.
```

If $`b=2`$ necessarily $`q=13,c=12`$. The intersections already pay
$`V`$. The maximum $`L`$ on the axis of order 13 exceeds
$`(72/5-3)M/12=0.95M`$. In each of the four other columns with
nonzero first coordinate, sum the one-high estimate along the
shift by this maximum. This gives an additional deficit at least
$`4qL/5>3M\ge U+u_0`$. Both cases contradict positivity.

Thus the corner is never high. A nonzero maximizing label has at
least $`(p-1)q`$ primitive partners, even with the corner omitted.
Indeed a unit still has $`pq-2`$ partners in the punctured grid.
We conclude that

```math
r>(p-1)q/5,\qquad r>(p-1)q/4\quad\text{at }(7,11).
\tag{4}
```

## 2.2. Symmetrizing an axis

Choose an axis of order $`P`$ and put $`Q=N/P`$. Use that axis as
row zero and write

```math
y_i=\max(x_{i,0},x_{-i,0})\quad(i\ne0),\quad
J=\{i:y_i>0\},\quad s=|J|,\quad Y=\sum_{i\ne0}y_i.
```

We show $`J`$ is ordinary sum-free. Suppose it contains
$`a,b,a+b`$. In any nonzero parallel row abbreviate its signed
values to $`x_i`$ and put

```math
K=\{i:x_i>0\},\quad c=|K|,\quad T=\sum_i(x_i)_+,\quad
U=\sum_i(y_i)_+,\quad M=\max_i(x_i)_+,\quad L=\max_i y_i,\quad
R=-\sum_i x_i.
```

Here $`M`$ refers only to this row. We will prove $`R\ge0`$ and
$`Y\le6R`$. This contradicts the positive total as $`Q-1\ge6`$.

If $`K`$ is empty, summing the one-high estimate along a shift of
maximum $`y_i`$ gives $`R\ge PL/5\ge Y/5`$. Otherwise write
$`K_z=\{i:x_i\ge z\}`$ and $`J_z=\{i:y_i\ge z\}`$ for $`z>0`$.
Both signs of each axis shift are available since the two row
labels may be interchanged. Every point of $`K_z+J`$ has deficit
at least $`z/2`$.

When $`K_z`$ is nonempty, $`|K_z+J|\ge2|K_z|+1`$. Indeed
$`K_z+a+b`$ is disjoint from $`K_z+a`$ and from $`K_z+b`$.
Equality at $`2|K_z|`$ would imply $`K_z+a=K_z+b`$, hence $`a=b`$
by primeness and $`K_z`$ nonempty and proper. But then $`K_z-a`$
is disjoint from $`K_z+a`$ and would have to equal $`K_z+2a`$,
again impossible.

By Cauchy–Davenport $`|K_z+J|\ge |K_z|+s-1`$ when $`K_z\ne\varnothing`$.
Also $`K+J_z`$ has at least $`c+|J_z|-1`$ points of deficit at least
$`z/2`$ when $`J_z\ne\varnothing`$. Neither sum saturates since
both avoid $`K`$. Each nonzero difference in $`K_z-K`$ has
$`y_i\le-z/2`$, for both signs are forced. There are at least
$`|K_z|+c-2`$ such differences when $`K_z`$ is nonempty, since
$`3c+1\le P`$ by the preceding disjointness.

Integrating the four counts over $`z>0`$ gives

```math
\begin{aligned}
  2R&\ge M,\qquad 2R\ge(s-1)M-T,\qquad
    2R\ge U+(c-1)L-2T,\\
  2Y&\le 2U-(c-2)M-T.
\end{aligned}
```

If $`L\ge M`$, substitute $`U\le2R-(c-1)M+2T`$ into the last
inequality. Otherwise substitute $`U\le sM\le2R+M+T`$.
In both cases $`T\le cM`$ gives

```math
Y\le2R+2M\le6R. \tag{5}
```

This proves the claim. The argument proving (5) works for any
family of nonzero forbidden shifts and any one row avoiding those
differences, provided the symmetrized high shifts contain a triple.

All primitive triples of highs are already excluded by Section 1,
so $`I`$ is now ordinary sum-free. On an axis of order $`P`$ there
are at most $`a_P=\lfloor(P+1)/3\rfloor`$ highs. Put
$`B=a_p+a_q`$. By (4),

```math
r\ge5B/2+1. \tag{6}
```

For $`p\ge11`$ use $`B\le(p+q+2)/3`$. For $`p=7`$, use $`B\le(q+7)/3`$
when $`q\ge19`$ and check $`q=11,13,17`$ directly using integrality.
In particular there is a high unit, which serves as a high partner
for every high label. In the punctured grid one may pair a unit
with itself, and pairing a nonunit with a unit never sums to zero.

## 2.3. A finite inequality for nested sets

Apply the level rule of Section 1. Put $`W`$ equal to the labels
outside $`V`$ in the grid under consideration. At every level

```math
L\subseteq K\subseteq I\subseteq W.
```

There is no primitive triple with roles $`L,W,W`$ or $`K,K,W`$ in
any order. Write $`\alpha=\gamma/2`$. We need

```math
|V|\ge\alpha(|K|+|L|). \tag{7}
```

If $`K`$ is nonempty and has no unit, add the members of $`K`$ on
the more numerous axis to all unit members of $`I`$. These sums
are in $`V`$ by the level rule. Cauchy–Davenport in each occupied
parallel row gives at least $`|K|/2-1`$ extra points beyond the
unit members, with no saturation since the sums avoid $`I`$.
Hence $`|V|\ge r-B+|K|/2-1\ge2|K|`$ by (6). Empty $`K`$ is immediate.

Suppose $`K`$ contains a unit $`x`$. Now $`0\notin W`$ by $`0+x=x`$.
If $`L`$ is empty then both $`K+x`$ and $`K-x`$ avoid $`W`$ and these
translates are different since $`2x`$ generates $`D`$. This proves
(7) even for the punctured grid.

### A violating triple on an axis

Suppose an ordinary triple of one of the two forbidden kinds occurs.
It must lie on an axis of order $`P`$, using the row convention of
§2.2. Write $`l_j,k_j,w_j`$ for row sizes of $`L,K,W`$, and $`a=a_P`$,
so $`k_0\le a`$.

If an $`L,W,W`$ triple occurs there we have, for $`j\ne0`$,

```math
2w_j+l_j\le P. \tag{8}
```

Indeed choose the first two axis positions $`x,y`$ up to signs so
that $`y-x`$ is the third up to sign. Then $`W_j,W_j+x,L_j+y`$
are pairwise disjoint by the primitive conditions. Similarly a
$`K,K,W`$ triple gives $`2k_j+w_j\le P`$ by using $`W_j,K_j+x,K_j+y`$.
In both cases $`w_j+k_j+l_j\le P`$ for each nonzero row.

If (7) fails, the total $`|W|+|K|+|L|`$ must be at least $`N+1`$
on the full grid, or $`N`$ on the punctured grid. Thus
$`w_0\ge P+1-2a`$ or $`w_0\ge P-2a`$ respectively.
In each nonzero row $`K_j-K_j`$ avoids $`W_0`$. Consequently
$`2k_j+w_0\le P+1`$ and $`k_j\le a`$, using $`P\equiv1\bmod3`$
in the punctured case.

Some nonzero row has $`l_j>0`$. Otherwise $`l_0>0`$ and $`W_j-W_j`$
avoids $`L_0`$ in every nonzero row, giving $`w_j\le(P-1)/2`$.
The total deficit on these rows is at least
$`(Q-1)((P+1)/2-a)>2a`$, greater than the maximal axis excess
over $`P-1`$.

Take such a row $`j`$. Since $`L_j-W_j`$ avoids $`W_0`$,

```math
l_j+w_j+w_0\le P+1,\qquad k_j+k_0+l_0\le3a.
```

When $`P\equiv1\bmod3`$ the total on these two rows is at most
$`2P`$, sufficient on the full grid. On the punctured grid we
would need equality here and in every remaining row, in particular
$`k_0=l_0=k_j=a`$. Then (8) holds in both cases since $`K_0=L_0`$.
In any different nonzero row $`h`$, equality
$`w_h+k_h+l_h=P`$ forces $`w_h=k_h\le a`$, giving a total at most
$`3a=P-1`$, impossible.

When $`P\equiv2\bmod3`$ we are on the full grid and the two rows
sum to at most $`2P+2`$. A total above $`N`$ thus forces
$`k_j+k_0+l_0\ge P`$, in particular $`l_0>0`$. Every other nonzero
row $`h`$ has deficit at most one and $`w_h\le(P-1)/2`$. Thus

```math
|K|+|L|\ge P+(Q-2)(P-1)/2\ge 4(P+1)/3.
```

Since $`\lambda\ge1/P`$, the saving
$`(1-\alpha)(|K|+|L|)\ge2`$ proves (7).

### Ordinary avoidance

There are now no ordinary configurations of the indicated kinds.
Let the sum $`L+(W\cup(-W))`$, disjoint from $`W`$, have stabilizer
of order $`h`$ and index $`d=N/h>1`$. In the quotient write
$`l,k,w,w'`$ for the projected sizes of $`L,K,W,W\cup(-W)`$.
By Kneser's theorem and the supposed failure of (7),

```math
d\le w+k+l\le 2w+l\le w+w'+l\le d+1. \tag{9}
```

On the full grid the first inequality is strict.

If $`w=k+1`$, necessarily we are on the punctured grid. All three
sets fill their occupied cosets, $`w'=w`$ and $`w+k+l=d`$. The
projection of $`K`$ is sum-free, so $`k\le(d-1)/3`$ by the ordinary
bound at order $`d`$, whose prime factors are all one modulo three. Hence $`w=(d+2)/3`$, odd. But the projection of $`W`$ is
symmetric and avoids zero, impossible.

Suppose $`w=k`$. The total number of holes across occupied cosets
of the three sets is at most $`h`$, strictly less on the full grid.
The common projection of $`K,W`$ is sum-free. Indeed a projected
triple of three distinct labels would lift to $`K,K,W`$ by using
the two least deficient fibers among the three. They have fewer
than $`h`$ holes in total and thus cover every target by addition
or subtraction. For a repeated label and a different third label,
put $`W`$ at one repeated position and $`K`$ at the distinct one.
Again their deficiencies sum to less than $`h`$. The repeated coset
also has its $`K`$ deficiency, at least its $`W`$ deficiency, and each
occupied coset is nonempty. Finally a triple with all labels
equal would put zero in the projection. Since $`w\ge d/3>1`$
there would also be a triple with just two labels equal.

If all primes dividing $`d`$ are one modulo three, then
$`3w\le d-1`$ by the ordinary bound at order $`d`$, contradicting (9).
Otherwise we are on the full grid, so $`2w+l=d+1`$. When $`d`$ is
prime, $`3w\le d+1`$ implies $`w=l=(d+1)/3`$, and $`d\lambda\ge1`$.
When $`d=N`$ we have $`k+l\ge(d+1)/2`$ since $`l>0`$ and
$`N\ge7/\lambda`$. Either way

```math
(1-\alpha)(k+l)=\frac{3\lambda(k+l)}{2(1+\lambda)}
  \ge1.
```

Consequently $`|W|+\alpha(|K|+|L|)\le h(w+\alpha(k+l))\le N`$,
again impossible.

This finishes (7) at every level. Integrating by (6) of Section 1
proves the grid theorem.
