# The reduced incidence graph

[Main results and proof index](README.md)

[Main result](README.md) · [Dense labels](dense.md) · [An odd number of edges](odd.md)

## 1. Graph data

Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$.
All the parameters below are polynomially bounded in $`N`$. Take

```math
Y=N h,\qquad X=Y L,\qquad K=h L^2,\qquad
b=[h]>0,\qquad 0<[L]\le1/3.
```

Take $`\asymp_* K`$ points $`t`$ on the circle at mutual distances
$`\gtrsim1/X`$, referred to as rows. Suppose they obey, for fixed $`c>0`$,

```math
\sum_{1\le d\le Z}
\#\{t:\|d t\|\le Z/X\}^2\ll K Z N^{-c}
  \qquad(1\le Z\le K N^c). \tag{1}
```

Here $`\|\cdot\|`$ is distance to the nearest integer. We can allow
subpower slack in both bounds involving $`Z`$ on the left by reducing
$`c`$. Condition (1) is equivalent with a possible reduction of $`c`$
to [the reduced denominator estimate](../joint-large-values/paths.md#1-separated-samples-and-occupancy),
by [the divisor argument for (21)](../threshold-cubics/lift.md#3-lifting-and-new-occupancy).

Suppose each row has $`\gtrsim\ell`$ distinct positive integer labels
$`m\asymp_*L`$, with $`0<[\ell]\le[L]`$, for which $`m t`$ belongs to
one of a collection of $`\lesssim h\ell^2`$ bins from an equal partition
of the circle into intervals of length $`\asymp_*1/Y`$. Call these the graph data.

We use the reduction of
[Joint paths §2](../joint-large-values/paths.md#2-repeated-multiplier-choices)
with $`P'=L`$, keeping the reduction through the exponents of (13)
without the subsequent choice of length. In fact
[the frequent-divisor construction](../square-root-grid/paths.md#5-a-repeated-small-graph)
uses only the assumed edge count, bin widths and number, spacing
and polynomial scales, with its divisor bound extended to any
fixed polynomial range. Its pruning gives $`\gtrsim K\ell`$ edges
on copies of rows and bins, with subpower many copies of each.
Each edge belongs to just one copy on either side. Write $`R_t`$
for the positive integer on a row copy and $`(B_w,j_w)`$ for the
feature of a bin copy of representative $`w`$. Thus

```math
\begin{gathered}
R_t\asymp_* R,\qquad B_w\asymp_* B,\qquad
R\lesssim L/\ell,\qquad B\lesssim\sqrt\ell,\qquad S=L/(R B),\\
u=m/(R_t B_w)\asymp_* S,\qquad u\in\mathbb N,\qquad
  \left\|u R_t t-\frac{w+j_w}{B_w}\right\|\lesssim R S/X.
\end{gathered} \tag{2}
```

Put $`s=[S]\ge[\ell]/2>0`$, $`f=[B]\ge0`$. The calculation of
[the three path ratios](../relative-heights/inputs.md#2-available-range)
rules the data out if any integer $`k\ge2`$ makes all three numbers

```math
b-2(k-1)s+(2-k)f,\qquad
(k+1)s-1-(k-1)f,\qquad
(2k-1)s-1-b-f \tag{3}
```

negative. The calculation uses (1) itself and no other information
about how the graph was obtained. In particular the restriction on
$`K^3/X^2`$ from proving occupancy is no longer needed.

## 2. Compressing a row divisor

When $`f=0`$, we can replace the row scale $`L`$ by $`S`$, retaining
graph data with the same $`N,h,\ell`$ and occupancy of the form (1).
We will use this only when $`[\ell]=s`$.

Take one copy per retained row with
$`\gtrsim\ell`$ choices. This is possible on $`\gtrsim K`$ rows by
pruning and the copy bound. The labels $`u`$ are distinct up to
subpower multiplicity since $`m=uR_t B_w`$ with $`B_w\lesssim1`$.

Put $`X'=Y S`$ and $`K'=h S^2\asymp_* K/R^2`$. Group the points
$`\tau_t=R_t t`$ modulo one into cells of width comparable to $`1/X'`$.
A cell contains the images of at most $`\lesssim R^2`$ rows, since
there are $`\lesssim R`$ choices of $`R_t`$ giving $`R_t`$ branches each,
and for each branch the original spacing permits only subpower
multiplicity.

We claim the number of occupied cells is $`\lesssim K'`$.
Keep $`D`$ representatives among their points, mutually separated
by $`1/X'`$, with $`D`$ at least a fixed fraction of the cell count.
Each representative has $`\gtrsim\ell`$ labels $`u`$ landing by (2)
in $`\lesssim h\ell^2`$ possible bins of length $`\asymp1/Y`$,
since $`B_w`$ is subpower and each old bin copy costs subpower many
new bins. By [orthogonality (18)](../threshold-cubics/lift.md#1-two-bounds-by-orthogonality)
at scale $`X'`$ the sum of squared multiplicities over label and
new bin pairs is $`\lesssim D S`$. Indeed $`D S\lesssim K S\lesssim X'`$
since $`L^2\lesssim N`$. Cauchy gives

```math
(D\ell)^2\lesssim (S h\ell^2) D S,
```

proving the claim.

There are thus $`\gtrsim K'`$ cells containing $`\gtrsim R^2`$ images.
Take a separated selection of $`\gtrsim K'`$ representatives of such
cells. To prove occupancy at these representatives, suppose
$`\|d\tau\|\le Z/X'`$ with $`1\le d\le Z`$. For every row giving a
point in the same cell we have

```math
\|dR_t t\|\lesssim Z R/X.
```

Let $`b_u`$ count rows with $`\|u t\|`$ within this last bound for
$`1\le u\lesssim ZR`$. For $`Z\le K' N^{c/2}`$ we get from (1)

```math
\begin{aligned}
  \sum_{d\le Z}\#\{\tau:\|d\tau\|\le Z/X'\}^2
  &\lesssim R^{-4}\sum_{d\le Z}
    \Big(\sum_{r\asymp_*R} b_{dr}\Big)^2\\
  &\lesssim R^{-3}\sum_{u\lesssim ZR} b_u^2
    \lesssim K' Z N^{-c}.
\end{aligned}
```

We used Cauchy and the divisor bound, then $`ZR\lesssim K/R`$ times
$`N^{c/2}`$. Decreasing $`c`$ proves the required occupancy. The label
and bin counts for these new rows have already been checked.
