# Paths at fine resolution

[Main results and proof index](README.md)

[Lifting tuples](tuples.md) · [Recovering branches](closure.md)

## 1. Paths with bounded multiplicity

Use the fixed $`(\mathbf p,\mathbf w)`$ and graph of the
[previous chapter](tuples.md#2-counting-right-cells). Write the
midpoints of cells for their vertices. Apply
[the second moment estimate](../dense-completion/completion.md#1-a-centered-estimate)
to the left vertices at scale $`\widetilde X`$. This gives
$`\lesssim KP^{1+k\sigma}`$ for the sum of squared edge multiplicities
at fixed right vertex and label, since
$`KP^{1+k\sigma}/\widetilde X`$ saves a power. The estimate allows
the slack in

```math
\|q s-t\|\lesssim P/\widetilde X
```

on an edge from $`s`$ to $`t`$. Discard edges with this multiplicity
above $`P^{2\delta}`$. Then discard vertices of degree below
$`P^{1-2\delta}`$ iteratively on both sides.
The costs are respectively $`\lesssim KP^{1+k\sigma-2\delta}`$
and $`\lesssim KP^{1-\delta}`$. Thus $`\gtrsim KP^{1-\delta/2}`$
edges remain.

From each remaining left vertex take paths of length $`2m`$,
using labels $`q_1,\ldots,q_{2m}`$ with pairwise gcds at most
$`P^{5\delta}`$. At each choice the previous labels forbid
$`\lesssim P^{1-5\delta}`$ labels by the divisor bound and counting
multiples. This costs $`\lesssim P^{1-3\delta}`$ edges.

There are $`\gtrsim K P^{-\delta/2}`$ starting vertices by uniqueness
of a left edge at a given label. Hence the number of paths is
$`\gtrsim KP^{2m-(4m+1)\delta}`$. Write
$`s=s_0,s_1,\ldots,s_m=s'`$ for their left vertices, using real
representatives in $`[0,1)`$. For each path record its endpoints
and the integers

```math
\begin{gathered}
A=\prod_{i=1}^m q_{2i-1},\qquad B=\prod_{i=1}^m q_{2i},
  \qquad C\in\mathbb Z,\qquad
|A s-B s'-C|\lesssim P^m/\widetilde X ,\\
\gcd(A,B)\le P^{5m^2\delta}.
\end{gathered}
```

These follow from $`\|q_{2i-1}s_{i-1}-q_{2i}s_i\|\lesssim P/\widetilde X`$
and the pairwise gcd condition.

At most $`\lesssim P^{5m^2\delta}`$ paths give a fixed record.
Indeed factoring $`A,B`$ specifies the labels up to subpowers.
Compare two paths with the same labels and endpoints. Writing
$`v_i`$ for the difference of the two left vertices at position $`i`$,
we have $`v_0=v_m=0`$ and
$`\|q_{2i-1}v_{i-1}-q_{2i}v_i\|\lesssim P/\widetilde X`$.
With $`Q_i=q_2 q_4\cdots q_{2i}`$ this gives
$`\|Q_i v_i\|\lesssim P^i/\widetilde X`$ by induction.

Replace $`v_i`$ by its approximant $`w_i'`$ of denominator dividing
$`Q_i`$, with error $`\lesssim1/\widetilde X`$ and endpoints zero.
The relations

```math
q_{2i-1} w'_{i-1} = q_{2i} w'_i \pmod1
```

are exact since $`P Q_i/\widetilde X`$ saves a power.
The solution group with both endpoints fixed to zero has size
dividing $`B`$, by allowing the terminal vertex to vary freely
subject to these relations. This larger group has size exactly
$`B`$ by successive choice of the preimages. Reversing direction
shows that the size also divides $`A`$. For each group element,
comparing to one fixed path leaves only subpower many choices of
vertices by spacing and the already fixed labels.
This proves the multiplicity bound. Since $`4m+1\le2m^2`$,
the number of distinct records is at least

```math
\gtrsim K P^{2m-7m^2\delta}. \tag{9}
```

## 2. One denominator

We give the resulting scales in
[the planar count](../fixed-margin/lifts.md#4-many-approximants-of-one-denominator).
At each endpoint pair consider all integer triples satisfying

```math
|A|,|B|\lesssim P^m,\qquad
|A s-B s'-C|\lesssim P^m/\widetilde X
```

with uniform subpower factors large enough for our records.
Three independent triples are impossible by the determinant
bound $`\lesssim P^{3m}/\widetilde X=o(1)`$.

At rank at most one the records have multiplicity
$`O(P^{5m^2\delta})`$ per endpoint pair by their gcd bound.
Against (9), their total over at most $`\lesssim K^2P^{2\delta}`$
pairs saves a power by $`K\lesssim P^m`$ and $`10m^2\delta\le.025`$.

At rank two keep a common dyadic band $`g_*`$ for the number
of triples in this region, preserving (9). Put $`V=P^{2m}/g_*`$.
There are

```math
\gtrsim K V P^{-7m^2\delta}
```

different endpoint pairs, so $`V\lesssim K P^{8m^2\delta}`$. At
each of these pairs there are real rationals $`s^\circ,(s')^\circ`$
and a common integer $`l`$ such that

```math
1\le l\lesssim V,\quad l s^\circ,l(s')^\circ\in\mathbb Z,\qquad
|s-s^\circ|,\ |s'-(s')^\circ|\lesssim V/(l\widetilde X).
```

Indeed projection of the plane to $`(A,B)`$ is injective as two
independent triples would otherwise have all minors bounded
by $`\lesssim P^{2m}/\widetilde X=o(1)`$. After scaling the
three displayed linear forms by their respective bounds, the
planar hull has bounded area. Triangulate it with all the
points as vertices. One triangle has scaled area $`\lesssim1/g_*`$.
Take the two integer edge vectors from one vertex, and take $`l`$
the absolute determinant in their first two coordinates.
Solving their two equations exactly gives the assertions by
Cramer's rule and the other two minor bounds.

Count left vertices with such approximants of reduced denominator
$`e_0`$ in dyadic ranges

```math
U_0\le\max(1,\widetilde X|s-s^\circ|)<2U_0,\qquad
e_0 U_0\lesssim V.
```

Write their number as $`n(e_0,U_0)`$, counting also the right
endpoints $`s'`$ since they too are left vertices.
Every vertex has at most one approximant with these bounds
since $`V^2/\widetilde X`$ saves a power. By Cauchy over divisors
and the logarithmically many bands for each $`l`$,

```math
\begin{aligned}
  K V P^{-7m^2\delta}
  &\lesssim\sum_{l\lesssim V}
    \left(\sum_{e_0\mid l,\,l U_0\lesssim V}n(e_0,U_0)\right)^2\\
  &\lesssim\sum_{e_0,U_0}\frac V{e_0 U_0}\,n(e_0,U_0)^2.
\end{aligned}
```

Since $`\sum n(e_0,U_0)\lesssim K P^\delta`$, some pair satisfies

```math
n(e_0,U_0)\gtrsim e_0 U_0 P^{-8m^2\delta},\qquad
e_0 U_0\lesssim K P^{8m^2\delta}. \tag{10}
```

## 3. Returning to the bins

For each left vertex in (10) choose a surviving edge and its
original tuple. At $`s^\circ=n/e_0`$ use (8) to form

```math
f=\Sigma s^\circ-j=a/e,\qquad
e=e_0/G,\qquad G=\gcd(e_0,\Sigma)
```

in reduced form. Then $`|y-f|\lesssim U_0/Y`$. The count per bin
in [the construction](tuples.md#1-a-common-preimage) is
$`\lesssim\lambda^k`$. Thus at least
$`\gtrsim e_0 U_0 P^{-9m^2\delta}`$ different bins occur, since
$`k\sigma\le m^2\delta`$. There are at most $`\lesssim e U_0`$
bins this close to real rationals of denominator $`e`$ by spacing
and $`U_0/Y=o(1)`$. Consequently

```math
G\lesssim P^{9m^2\delta}.
```

For each edge of the tuple,
$`p_i\mid G(a+e j)=\Sigma n`$ and
$`p_i\mid\operatorname{den}(w_i)(j-I_i)`$. Thus

```math
\frac{p_i}{\gcd(p_i,a+e I_i)}
  \le G\operatorname{den}(w_i)
  \lesssim P^{10m^2\delta}<P^\omega
```

for large $`N`$, using $`2k\sigma\le m^2\delta`$.

Choose one dyadic $`U\asymp_* U_0`$ large enough to have
$`|y-f|\le U/Y`$ throughout. By (10), $`eU\le K P^\omega`$, and
each such $`f`$ is a candidate. Its class contains all edges of
the tuple by (5). Thus it is rich, since tuples with all edges
in the same class of a candidate which is not rich were discarded
in [the tuple selection](branches.md#4-tuples).
There are at least $`eU P^{-\omega}`$ such bins for this same
pair $`(e,U)`$ since $`9m^2\delta<\omega`$. It follows that $`(e,U)`$
belongs to $`\mathcal F`$, contradicting that these edges were
unassigned. This proves Lemma 4.
