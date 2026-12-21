# Compressing common divisors

[Main results](README.md#2-a-graph-lemma)

## 1. A shortest label scale

Suppose [Lemma 3](README.md#2-a-graph-lemma) fails. Use logarithmic exponents to base $`H`$, passing to subsequences for limits. First fix a positive lower bound $`\rho`$ on the limiting exponent of $`\ell`$. We write

```math
N\asymp_* H^\nu,\qquad h\asymp_* H^\alpha,\qquad
P\asymp_* H^{\mu_0},\qquad
\ell\asymp_* H^l,\qquad \lambda=P/\ell\asymp_* H^{t_0}.
```

Impose $`\rho\le l`$, $`P\ge H^{\rho/2}`$. Impose [occupancy (2)](README.md#2-a-graph-lemma) with right side constant one and exponent

```math
c=c_0(1+\log_H P)
```

for some sufficiently small fixed $`c_0>0`$. This is possible on an initial sequence by decreasing the original exponent. This choice allows a fixed power of slack in (2) when the exponent of $`P`$ strictly decreases.

Choose a sequence satisfying these conditions with the least possible $`\mu_0`$. It exists by taking one sufficiently late member of each sequence approaching the infimum, so all subpower losses are bounded by powers tending to zero. For the bin widths take the nearest dyadic width at each stage, enlarging the collection of bins by a bounded factor and using the new bin containing each image. This normalization may be done within each sequence before the diagonal selection. Keep $`\asymp_*\ell`$ labels per row. Put $`R=K/\lambda^2`$ for the bin bound up to subpowers.

Use the [averaged projection bounds (5)–(6)](../fixed-margin/prefix.md#2-an-averaged-projection-bound). For $`\lesssim J`$ points of spacing $`\gtrsim1/T`$, take all integer multipliers $`a\asymp_* L`$ within a specified common positive range, with $`L/T`$ saving a fixed power. Let $`m_{a z}`$ count the points sent into bin $`z`$ of a partition at width $`\asymp_*L/T`$. Then

```math
\sum_z \left(\sum_a m_{a z}\right)^2
  +L\sum_{a,z}m_{a z}^2\lesssim J L^2(1+J L/T). \tag{3}
```

For the separate squares when $`JL/T`$ is large use the same proof, with the zero frequency kept. Only the first sum will need this range. Both estimates allow a subpower number of neighboring bins by Cauchy–Schwarz.

At an edge use representatives of the row $`x`$ and bin center $`y`$ in $`[0,1)`$, and the branch $`I`$ given by

```math
a x-y=I+O(1/Y),\qquad I\in\mathbb Z.
```

## 2. Common divisors

Take any restriction retaining $`\gtrsim K\ell`$ edges. Neither of the following features can hold, with $`D`$ growing by a fixed power.

* At each remaining bin $`y`$ a divisor $`d_y\asymp D`$ divides every label entering it and the branches agree modulo $`d_y`$.
* At each remaining row $`x`$ a divisor $`d_x\asymp D`$ divides every remaining label there.

Use dyadic lower ends $`D`$ and put $`P'=P/D`$, allowing a subpower adjustment of $`D`$ so $`P'\ge1`$ if necessary.

**Bins.** For the common residue $`j_y`$ in $`[0,d_y)`$ put

```math
y'=(y+j_y)/d_y.
```

Every corresponding edge gives

```math
(a/d_y)x=y'+O(1/(YD))\pmod1.
```

Group the $`y'`$ into bins $`z`$ at width comparable to $`1/(Y D)=P'/X`$ and write $`r_z`$ for their multiplicities. Then $`\sum r_z\lesssim R`$ and $`r_z\lesssim D`$. Indeed with $`d_y`$ specified one recovers $`y`$ to within $`O(1/Y)`$ modulo one, leaving boundedly many possibilities.

For each $`y'`$ in $`z`$, its entering edges are counted by $`\sum_a m_{a z}`$ from (3) at $`J=K`$, $`T=X`$, $`L=P'`$, including neighbors and using the original rows and the divided labels. For a fixed original bin, a row and a divided label determine its edge. Thus

```math
K^2\ell^2\lesssim D R\, K (P')^2=K^2\ell^2/D
```

by Cauchy–Schwarz, since $`KP'/X\le P^2/N`$ saves a power. This is impossible.

**Rows.** Keep $`\asymp_*K`$ rows each with $`\gtrsim\ell`$ remaining labels, by dropping those with few. Then $`P'\gtrsim\ell`$. Project to $`d_x x`$ modulo one at resolution

```math
1/X',\qquad X'=X/D=Y P',\qquad K'=K/D^2.
```

A cell of width comparable to $`1/X'`$ has $`\lesssim D^2`$ preimages in the rows, by counting $`d_x`$ and branches and using row spacing. Choose a common dyadic multiplicity on cells accounting for $`\gtrsim K`$ rows. If there are $`J`$ such cells, then $`K'\lesssim J\lesssim K`$.

Use their centers as new rows. At each we have $`\gtrsim\ell`$ distinct labels $`a/d_x\asymp_* P'`$ from a single chosen preimage. Their images are in the original bins or a subpower number of neighbors since the rounding error after multiplication is $`\lesssim P'/X'=1/Y`$. Apply (3) and Cauchy–Schwarz. As $`J P'/X'\lesssim P^2/N`$,

```math
J^2\ell^2\lesssim R J (P')^2.
```

Hence $`J\asymp_* K'`$ and the chosen multiplicity is $`\asymp_* D^2`$. This also gives the required bin bound $`R=K'\ell^2/(P')^2`$.

We verify the occupancy bound for the new rows. Let $`n'_q`$ count these and let $`\widetilde n_e`$ count original rows as in (2) but with unreduced fractions also allowed. For $`c'=c_0(1+\log_H P')`$ and $`Q U\le K' H^{c'}`$, each preimage of a new row counted by $`n'_q(U)`$ lies within distance $`\lesssim U/X`$ of a fraction with denominator $`d_x q`$. Therefore, using $`U_*\asymp_* U`$ large enough,

```math
\sum_{q\asymp Q} n'_q(U)^2
  \lesssim D^{-3}\sum_{e\asymp_* D Q}\widetilde n_e(U_*)^2
  \lesssim D^{-3} K D Q U H^{-c}
  = K' Q U H^{-c}.
```

In the first inequality divide by $`D^2`$ for the preimage count, square and use Cauchy over $`\lesssim D`$ values of $`d_x`$. Each $`e`$ occurs at most subpower many times by the divisor bound. For the second inequality reduce to denominators $`r\mid e`$, using Cauchy over divisors and (2) on each dyadic range of $`r`$ with multiplicity $`\lesssim DQ/r`$. These ranges are allowed since $`D Q U_*\lesssim K H^{c'}/D`$ and $`c-c'`$ stays positive by a fixed amount.

That same difference absorbs the subpower losses, so (2) holds with constant one at exponent $`c'`$. We obtained a graph of strictly smaller limiting label exponent, contradicting §1. This proves both exclusions.

## 3. A lower bound on the row degree

Let $`\beta_0=3\mu_0-\nu`$. If $`\beta_0<0`$, the [first-type repeated paths](../joint-large-values/paths.md#2-repeated-multiplier-choices) already give $`\ell\lesssim1`$. Indeed $`P^3/N`$ then saves a fixed power, and the required graph data are (1)–(2) with $`P`$ growing by a power. Consequently

```math
\beta_0\ge0,\qquad \mu_0\ge1-s/3.
```

We claim

```math
t_0\le\max(\alpha-\mu_0,\beta_0). \tag{4}
```

Otherwise $`t_0>0`$ and the [three-edge path proof](../threshold-cubics/graph.md#3-three-edges) applies with $`L=P`$. Its common-feature input follows from §2. Namely, for either feature and any fixed $`b>0`$, sum over vertices the largest number of edges at that vertex having one feature with divisor at least $`H^b`$. This sum is smaller than $`K\ell`$ by a fixed power. Otherwise keep maximizing features and restrict to a common dyadic divisor range. This contradicts §2, also for any further restriction retaining $`\gtrsim K\ell`$ edges.

For the remaining comparisons use [§§3–5 there](../threshold-cubics/graph.md#3-three-edges). The rank-one and rank-three ratios are bounded up to subpowers by

```math
h\ell/P^2\asymp_*H^{\alpha-\mu_0-t_0},\qquad
\ell P^2/N\asymp_* H^{\beta_0-t_0}.
```

Both save fixed powers. The recovery and rank-two arguments use $`P/Y,P^3/X`$ saving fixed powers, true since $`N\ge H^{3-s}`$. With right count $`R=h\ell^2`$ and their $`W\lesssim h P\ell\lesssim K`$, their mixed ratio is at most

```math
\frac{\sqrt{K R}\,W^2}{X Y}
  \lesssim h P^2\ell^3/N^2
\asymp_* H^{(\alpha-\mu_0)+2\beta_0-3t_0}.
```

This also saves a fixed power, as does $`W/Y`$. Thus their mixed estimates and replacement of the first row are valid with the present spacing, occupancy and feature bounds, giving a contradiction.

In particular

```math
t_0\le s,\qquad
l=\mu_0-t_0\ge\min(2\mu_0-\alpha,\nu-2\mu_0)\ge1-s>.8. \tag{5}
```

We now [shorten labels while keeping both row scales fixed](factors.md).
