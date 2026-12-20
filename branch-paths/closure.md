# Recovering the branches

[Main results and proof index](README.md)

[Candidates](branches.md) · [Fine paths](fine.md) · [Statements](README.md)

## 1. Overlap of rational approximants

Take points on the circle of spacing $`\gtrsim1/T`$ and a finite
family of pairs $`(e,U)`$ with $`e\ge1`$ integral and $`U\ge1`$ real.
An approximant to a point is a reduced fraction of denominator
$`e`$ within $`U/T`$ of the point modulo one, for some pair in the
family. Write $`W=\sum_{(e,U)} eU`$. Then the number of points
with two distinct approximants modulo one is

```math
\lesssim W^2/T. \tag{11}
```

Indeed the differences between all fractions of denominators
$`e,e'`$ form the subgroup of order $`\operatorname{lcm}(e,e')`$,
with multiplicity $`\gcd(e,e')`$ before imposing reduction. For
two distinct fractions approximating the same point with these
denominators and parameters $`U,U'`$, the difference is nonzero
and within $`(U+U')/T`$ of zero. Thus there are
$`O(e e'(U+U')/T)`$ possible pairs of fractions. Each pair accounts
for $`\lesssim\min(U,U')`$ points by spacing. Sum to get (11).

## 2. Unique approximants

Apply [Lemma 4](branches.md#2-the-denominator-family), keeping
the $`\gtrsim K\ell`$ assigned edges and choosing one witnessing
candidate $`f=a/e`$ per edge. Thus $`|y-f|\le U/Y`$ for
$`(e,U)\in\mathcal F`$. At its row we have

```math
x^\circ=\frac{f+I}{p}=\frac{b}{e d},\qquad
|x-x^\circ|\lesssim U/X, \tag{12}
```

where $`d`$ is as in (5). The fraction $`b/(e d)`$ is reduced since
$`a+eI`$ is coprime to $`e`$ and its gcd with $`p`$ equals $`p/d`$.

The total cost of the bin family is $`\lesssim KP^{1/4+\omega}`$
by (6). For the row family take all pairs
$`(e d,C U)`$ for $`(e,U)\in\mathcal F`$ and $`1\le d\le P^\omega`$,
with $`C\lesssim1`$ sufficiently large. Its cost is
$`\lesssim K P^{1/4+3\omega}`$.

By (11) at both scales and (2), there are at most

```math
\lesssim K P^{-1/2+2\omega+\sigma}
  \quad\text{exceptional bins},\qquad
  \lesssim K P^{-3/2+6\omega+\sigma}
  \quad\text{exceptional rows}
```

with more than one approximant. The edge cost saves a power
against $`K\ell`$ by (3) and (4). At each remaining vertex the
chosen approximant is therefore unique, even as a real fraction.
Indeed all radii tend uniformly to zero and we fixed real
representatives. The approximation at a given row has one
denominator $`e d`$. Hence its possible divisors $`d`$ in (12)
number $`\lesssim1`$ by the divisor bound.

Each $`d`$ divides the edge label $`p`$. The
[common divisor exclusion](incidence.md#1-the-two-exponents)
therefore permits requiring $`d\lesssim1`$ on a restriction
retaining $`\gtrsim K\ell`$ edges. Indeed if those with
$`d\ge P^\rho`$ for fixed $`\rho>0`$ have this order, choose the
most frequent such divisor per row to contradict the exclusion.
Send $`\rho`$ to zero sufficiently slowly.

At fixed $`y,p,d`$ the class condition gives
$`p/d\mid a+e I`$. As $`\gcd(a,e)=1`$, this determines $`I`$
modulo $`p/d`$. There are only $`\lesssim1`$ choices for the
branch since $`|I|\le p+1`$ and $`d\lesssim1`$. Each branch costs
$`\lesssim1`$ rows by spacing. Thus the number of edges at a
bin and label is $`\lesssim1`$ in the restriction.

Consequently $`K\ell\lesssim|\mathcal Y|P\lesssim K\ell^2/P`$.
We have proved $`\ell\asymp_*P`$.

## 3. Paths at fixed denominators

Use [the argument inside a single denominator](../fixed-margin/closure.md#3-paths-at-one-denominator)
with length adapted to $`m`$. Fix $`d`$, a dyadic range $`e\asymp E`$
and a dyadic range

```math
V\le\max(1,Y|y-f|)<2V
```

retaining $`\gtrsim KP`$ edges. Then $`E V\lesssim K P^\omega`$.
All vertices have degree at most $`\lesssim P`$ and the graph
has $`\lesssim K`$ vertices. Discard vertices iteratively below
a common minimum degree $`\gtrsim P`$ chosen to keep
$`\gtrsim KP`$ edges. Group by $`e`$. These graphs have disjoint
vertices since each vertex has one approximant and $`d`$ is fixed.
For their numbers $`r_e,s_e`$ of rows and bins respectively, we
have $`r_e\asymp_*s_e`$ and $`\sum_e r_e\gtrsim K`$.

Fix a group with edges and write

```math
z_x=X(x-x^\circ),\qquad z_y=Y(y-f),\qquad l=p/d.
```

For the corresponding numerators $`b,a`$ at the two vertices,
(12) gives

```math
l b\equiv a\bmod e,\qquad
z_y=(p/P)z_x+O(N^{o(1)}).
```

In particular $`a,b,l`$ are units modulo $`e`$.

From any bin $`y`$ take all paths of length $`2j`$ with $`j=m+1`$.
For a terminal bin $`y'`$ use products $`A,B`$ of $`l`$ on the odd
and even steps respectively. They satisfy

```math
A,B\asymp_*P^j,\qquad
A a_{y'}\equiv B a_y\bmod e,\qquad
|A z_{y'}-B z_y|\lesssim P^j.
```

Given $`y'`$ and $`A`$, the integer $`B`$ lies in one residue modulo
$`e`$ and an interval of length $`\lesssim P^j/V`$, using just its
size if $`V=1`$. This gives $`\lesssim P^j/(e V)`$ choices since
$`eV\lesssim P^{m+\omega}`$. A product pair gives $`\lesssim1`$
paths from the starting bin by factorization and the subpower
multiplicities at fixed labels on either side. Thus

```math
P^{2j}\lesssim\#\{\text{paths from }y\}
  \lesssim s_e P^{2j}/(e V).
```

It follows that $`r_e\gtrsim e V`$ in each such group.
By (12) with the actual offsets defining $`V`$, every row there
has a rational approximant of denominator $`e d`$ within
$`\lesssim V/X`$. Hence $`\gtrsim K`$ rows are covered at total
cost $`\lesssim\sum_e e d V\lesssim\sum_e r_e\lesssim K`$.
This contradicts (1), proving Lemma 3.
