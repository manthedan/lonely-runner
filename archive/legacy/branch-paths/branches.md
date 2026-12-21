# Candidate fractions and their branches

[Main results and proof index](README.md)

[Graph reduction](incidence.md) · [Lifting tuples](tuples.md)

## 1. Classes at one bin

Use the graph fixed in [the reduction](incidence.md). Put

```math
\omega=1/25,\qquad k=4m+2,\qquad
\delta=10 k^2\sigma.
```

We have $`k\le5m`$ and $`10m^2\delta\le.025<\omega`$.

For $`y\in\mathcal Y`$, a candidate is a reduced real fraction $`f=a/e`$
satisfying

```math
1\le e\le K P^\omega,\qquad
|y-f|\le K P^\omega/(eY).
```

There are at most $`\lesssim P^{m+\omega}`$ candidates at each bin,
since $`K P^\omega/Y`$ saves a power.
Its class consists of the edges $`(x,p,y)`$ with branch $`I`$ satisfying

```math
d=\frac{p}{\gcd(p,a+eI)}\le P^\omega. \tag{5}
```

Call the candidate rich if there are at least $`P^{3/4}`$ edges in
this class.

For two distinct candidates $`a/e,a'/e'`$ at $`y`$, an edge common
to their classes requires $`p\mid d d'(a e'-a'e)`$. Thus by the
divisor bound and (4) their intersection has size
$`\lesssim P^{2\omega}\lambda`$. If $`S`$ is the total number of
memberships in the $`r`$ rich classes at this bin, Cauchy gives

```math
S^2\lesssim P\lambda(S+r^2 P^{2\omega}\lambda),
  \qquad r\le S P^{-3/4}.
```

The second term is absorbed by (3), so $`S\lesssim P\lambda`$ and
$`r\lesssim P^{1/4}\lambda`$.

## 2. The denominator family

Take the family $`\mathcal F`$ of pairs $`(e,U)`$ with $`e`$ integral,
$`U\ge1`$ dyadic and $`eU\le KP^\omega`$, for which at least
$`eU P^{-\omega}`$ bins $`y`$ have a rich candidate $`a/e`$ with
$`|y-a/e|\le U/Y`$. For each such bin we count only one
candidate at this denominator, and we may use the same candidate
at logarithmically many scales. The preceding bound gives

```math
\sum_{(e,U)\in\mathcal F} eU
  \lesssim |\mathcal Y| P^{1/4+\omega}\lambda
  \lesssim K P^{1/4+\omega}. \tag{6}
```

An edge is assigned if it belongs to the class of some rich
candidate as above with $`(e,U)\in\mathcal F`$.

**Lemma 4.** The number of unassigned edges saves a fixed power
against $`K\ell`$.

## 3. Adding a label

Suppose instead we have $`\gtrsim K\ell`$ unassigned edges on a
subsequence. Pair each with every label $`q`$ at its row, allowing
$`p=q`$. The number of pairs is $`\gtrsim K P^2/\lambda^2`$.

Partition the circle into equal cells $`z`$ of width comparable
to $`P/Y`$. Take

```math
A_z=\#\{(p,b):p\asymp_*P,\ b\in\mathcal Y,\
\|p b-z\|\le B P/Y\},
```

using the midpoint as $`z`$, the full common label range and a
sufficiently large $`B\lesssim1`$. For every pair of an edge
$`(x,p,y)`$ with $`q`$, take the cell $`z`$ containing $`q y`$.
Then $`(q,y)`$ and $`(p,b)`$ with $`b`$ the bin of $`q x`$ contribute
to $`A_z`$, since $`p(qx)=q(px)`$. By
[the averaged projection bound](../fixed-margin/prefix.md#2-an-averaged-projection-bound)
at scale $`Y`$, allowing subpower many neighboring cells, we have

```math
\sum_z A_z^2\lesssim KP^2(1+KP/Y)
  \lesssim K P^{2+\sigma}.
```

Discard pairs using $`z`$ with $`A_z>P^{1+5\sigma}`$. There are
$`\lesssim K P^{1-4\sigma}`$ choices of $`(q,y)`$ discarded, each
costing at most $`\lesssim P\lambda`$ pairs by (4).
This saves a power against $`K P^2/\lambda^2`$ by (3).

## 4. Tuples

For each remaining $`(q,y)`$ take the set of edges paired with it.
These sets have size $`\gtrsim P`$ on a restriction carrying
$`\gtrsim K P^2/\lambda^2`$ pairs, since there are
$`\lesssim K P/\lambda^2`$ choices of $`(q,y)`$. From each such set
take ordered $`k`$-tuples of edges $`(x_i,p_i,y)`$ requiring

```math
\gcd(p_i,p_j)\le P^{2\sigma}\qquad (i\ne j).
```

Indeed for each fixed previous label the divisor bound and
counting multiples exclude $`\lesssim P^{1-2\sigma}`$ labels, each
of multiplicity $`\lesssim\lambda`$ in the set. Thus, counting
$`(q,y)`$ as part of the data, there are

```math
\gtrsim K P^{k+1}/\lambda^2 \tag{7}
```

tuples. Drop those lying entirely in the class of any one candidate
which is not rich. This costs at most $`\lesssim P^{m+\omega+3k/4}`$
tuples per $`(q,y)`$, negligible since $`m+\omega<k/4`$.

We show that the remaining tuples imply that a single pair $`(e,U)`$
qualifies for $`\mathcal F`$ through candidates of classes containing
these tuples. This will contradict the choice of unassigned edges.
