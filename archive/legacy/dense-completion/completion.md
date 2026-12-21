# Completing the multiplier graph

[Main results and proof index](README.md)

[Statements](README.md)

All estimates $`\lesssim,\gtrsim,\asymp_*`$ allow uniform factors
$`N^{o(1)}`$. A range $`p\asymp_*P`$ of labels in a sum is a fixed
common range of positive integers, of cardinality $`\lesssim P`$.
We use polynomial scales throughout.

## 1. A centered estimate

Take $`D`$ points $`y`$ on the circle mutually separated by
$`\gtrsim 1/Y`$. Assume $`P\ge1`$ and $`P/Y`$ saves a fixed power.
Partition the circle into equal cells $`z`$ of length
$`\asymp_*P/Y`$. Let $`m_{p,z}`$ count points for which $`p y`$
belongs to $`z`$ or is within a given $`\lesssim P/Y`$ of $`z`$.
Then

```math
m_{p,z}\lesssim D P/Y+E_{p,z},\qquad
E_{p,z}\ge0,\qquad
\sum_{p,z} E_{p,z}^2\lesssim D P. \tag{1}
```

This is the centered version of
[the projection estimate (6)](../fixed-margin/prefix.md#2-an-averaged-projection-bound).

Indeed let $`f`$ be a sum of smooth nonnegative bumps of common
width $`\asymp_*1/Y`$ about the points, obtained from one fixed
function at least one on a neighborhood of zero, periodized.
Choose enough subpower slack in the width that for every $`u\in z`$

```math
m_{p,z}\le\sum_{j\bmod p} f((u+j)/p).
```

We have $`\int f,\int f^2\lesssim D/Y`$ by spacing. The mean of
this last sum is $`p\int f`$ and its Fourier coefficients at
nonzero $`k`$ are $`p\widehat f(pk)`$.

Take $`E_{p,z}`$ to be the cell average of the absolute centered
sum. By Cauchy and Parseval,

```math
\sum_{p,z} E_{p,z}^2
  \lesssim YP\sum_p\sum_{k\ne0}|\widehat f(pk)|^2
  \lesssim DP.
```

Use rapid decay for the tail beyond a sufficiently large fixed
power, then the divisor bound at $`pk\ne0`$ and Parseval on $`f`$.

Thus whenever $`DP/Y\lesssim1`$,

```math
\sum_{p,z}m_{p,z}^2\lesssim DP. \tag{2}
```

For an arbitrary set $`\mathcal Z`$ of $`\lesssim J`$ cells one
has, **without** this condition,

```math
\sum_{z\in\mathcal Z}\sum_p m_{p,z}
  \lesssim DJP^2/Y+P\sqrt{DJ}. \tag{3}
```

## 2. Two labels at a row

Let $`X=YP`$ with $`P/Y`$ saving a fixed power. Take $`\asymp_*K`$
rows $`t`$ mutually separated by $`\gtrsim1/X`$. Each has
$`\asymp_*\ell`$ distinct labels $`p\asymp_*P`$ joining it to a bin
$`y`$ containing $`p t`$, in a fixed set $`\mathcal Y`$ from a
partition into equal bins of length $`\asymp_*1/Y`$. Write

```math
\lambda=P/\ell,\qquad J=K/\lambda^2,\qquad
|\mathcal Y|\lesssim J.
```

Suppose there are $`\gtrsim K\ell^2`$ ordered choices of a row
with two of its labels $`p,q`$ satisfying $`(p,q)\lesssim1`$. Assume

```math
KP/(\lambda Y)\le N^{-\epsilon} \tag{4}
```

for some fixed $`\epsilon>0`$. Let $`A_z`$ be as specified below. For every dyadic band $`A_z\asymp P R`$ carrying $`\gtrsim K\ell^2`$ such choices we claim the following conclusion.

**Completion lemma.** One has $`1\lesssim R\lesssim\lambda`$.
For some $`1\lesssim T\lesssim R`$ there is a set of $`\lesssim K/T^2`$ bins in the same partition
such that $`\gtrsim K`$ original rows $`t`$ each have $`\gtrsim P/T`$
different positive integer multipliers $`q\asymp_*P`$ taking $`t`$
into this set.

To prove it, use the bin centers as representatives. Take cells
$`z`$ of width $`\asymp P/Y`$. Apply (2) to the $`\lesssim J`$ bin
centers from $`\mathcal Y`$, permissible since $`JP/Y\lesssim1`$
by (4) and $`\lambda\gtrsim1`$. Define

```math
A_z=\sum_p m_{p,z},\qquad
\sum_z A_z^2\lesssim JP^2 \tag{5}
```

by Cauchy. Choose the slack in $`m_{p,z}`$ so that for each
ordered choice $`(t,p,q)`$ above, if $`p t`$ lies in $`y`$,
$`q t`$ lies in $`y'`$ and $`p q t`$ lies in $`z`$, then both
$`(q,y)`$ and $`(p,y')`$ are counted in $`A_z`$.

These two pairs determine the ordered choice up to subpowers.
Indeed two rows $`t_1,t_2`$ at such pairs have $`p(t_1-t_2)`$ and
$`q(t_1-t_2)`$ within $`\lesssim1/Y`$ of integers. Cross multiplication
shows exact proportionality of these integers, since $`P/Y`$
saves a power. Thus the possible second rows are within
$`\lesssim1/X`$ of translates of the first by multiples of
$`1/(p,q)`$, giving only subpower many choices by spacing.

The number of ordered choices is $`\gtrsim K\ell^2=JP^2`$.
Take any dyadic band $`\mathcal Z`$ with $`A_z\asymp P R`$ carrying
$`\gtrsim JP^2`$ choices, so $`|\mathcal Z|\lesssim J/R^2`$ by (5).
At least one such band exists on a subsequence by pigeonholing.
Since $`\sum_z A_z\lesssim JP`$ and each cell accounts for
$`\lesssim A_z^2`$ choices, we have $`R\gtrsim1`$.

Each bin $`y`$ may be assumed to receive $`\lesssim P\lambda`$
edges for this calculation. Indeed apply (2) to the rows
at scale $`X`$ with target bins of width $`\asymp_*P/X`$ to get
a sum of squared counts by label and bin $`\lesssim KP`$.
This uses $`KP/X=K/Y\lesssim1`$, by (4) and $`\lambda\lesssim P`$.
Summing over labels first costs another $`P`$ by Cauchy. Thus
bins exceeding a sufficiently large subpower times $`P\lambda`$
cost a sufficiently small subpower times $`KP/\lambda=K\ell`$
edges and hence similarly few of the $`K\ell^2`$ ordered choices.
Keep the original counts $`A_z`$ throughout.

There are $`\lesssim JP/R`$ possibilities for $`(q,y)`$ counted
by $`\mathcal Z`$ by summing $`A_z`$ on this band. Each accounts for
$`\lesssim P\lambda`$ ordered choices by the bin bound. This gives
$`R\lesssim\lambda`$. For a fixed $`(q,y)`$ we also have the bound
$`\lesssim PR`$, since it can occur in only subpower many of the
cells, each with at most $`A_z`$ possible partners. Discard bins
$`y`$ with too few different such $`q`$, retaining $`\gtrsim JP^2`$
choices with $`\gtrsim P/R`$ different such $`q`$ at each bin in use.
Indeed the discarded choices at each bin cost at most a sufficiently
small subpower times $`(P/R)(PR)=P^2`$.

We thus have $`\gtrsim K\ell`$ first edges $`(t,p)`$ to these bins
$`y`$, since there were at most $`\lesssim\ell`$ second labels per row.
Take the $`\gtrsim K`$ rows $`t`$ with $`\gtrsim\ell`$ such first edges.
For each of these edges choose $`\asymp_*P/R`$
multipliers $`q`$ taking $`y`$ near $`\mathcal Z`$, regardless of
whether $`q`$ was a label at $`t`$.

At each such row there are now $`\gtrsim\ell P/R`$ pairs $`(p,q)`$.
Group the $`q`$ by dyadic ranges of the number of first labels
$`p`$ at this $`q`$. Keep a band carrying $`\gtrsim\ell P/R`$ pairs,
and choose the same band on $`\gtrsim K`$ rows by pigeonholing.
Writing its lower end as $`\ell T/R`$, we have

```math
1\lesssim T\lesssim R,\qquad
\gtrsim P/T\text{ choices of }q\text{ per row in this band}.
```

Indeed there are at most $`\lesssim P`$ multipliers in all, and
at most $`\lesssim\ell`$ first labels per row.

Let $`D`$ count the bins of width $`\asymp_*1/Y`$ containing the
corresponding $`q t`$ on these rows. Each such bin center has
$`\gtrsim\ell T/R`$ labels $`p`$ taking it within $`\lesssim P/Y`$
of $`\mathcal Z`$, since $`p(qt)=q(pt)`$. Applying (3) with $`D`$
these centers and cell count bound $`J/R^2`$ yields

```math
D\ell T/R\lesssim DJP^2/(R^2 Y)+P\sqrt{DJ}/R.
```

The first term loses a fixed power by (4), since its ratio to
the left side equals $`KP/(\lambda R T Y)`$.
Thus $`D\lesssim K/T^2`$.
