# Rational classes of incoming edges

[Main result](README.md#2-graph-formulation) · [Previous chapter](prefix.md)

## 1. Branches and classes

Use the graph obtained in [Prefix §4](prefix.md#4-the-number-of-labels-per-row), with

```math
\lambda=P/\ell,\qquad 1\lesssim\lambda\le P^{10\sigma}.
```

By [Prefix (6)](prefix.md#2-an-averaged-projection-bound) the sum of squared edge multiplicities at fixed $`(p,y)`$ is $`\lesssim KP`$, since $`KP/X`$ saves a fixed power. Discard edges with this multiplicity above a sufficiently large subpower times $`\lambda`$, losing less than half the edges. Keep $`\asymp_*K`$ rows each having $`\asymp_*\ell`$ labels by dropping those left with too few. Write $`\mathcal L_x`$ for the labels at row $`x`$. Each bin has $`\lesssim P\lambda`$ edges.

Fix the constants and scale

```math
k=12,\qquad \delta=10^{-6},\qquad
\Delta=K P^{100\delta}.
```

A candidate for the bin $`y`$ is a reduced **real** fraction $`f=a/e`$ in ordinary distance

```math
1\le e\le\Delta,\qquad
|y-f|\le \Delta/(eY).
```

There are at most $`P^4`$ candidates, since at denominator $`e`$ there are $`O(1+\Delta/Y)`$ and $`\Delta/Y`$ saves a power. Do not identify two candidates differing by an integer.

For a candidate $`f=a/e`$ let $`C(y,f)`$ be the class of edges $`(x,p,y)`$ with

```math
p x-y=I+O(H^{o(1)}/Y),\qquad
d=\frac p{\gcd(p,a+e I)}\le P^{.001}. \tag{9}
```

Thus $`d\lesssim 1`$ by [Prefix (7)](prefix.md#3-putting-a-small-divisor-last). At a fixed $`p`$ the class has $`\lesssim1`$ edges. For each possible $`d`$ the condition $`p/d\mid a+e I`$ forces $`e`$ coprime to $`p/d`$, hence determines $`I`$ modulo $`p/d`$. Each possible branch leaves $`\lesssim1`$ rows by spacing. Two distinct classes at $`y`$ intersect in $`\lesssim1`$ edges. Indeed $`p`$ must divide $`d d'(a e'-a'e)`$ for two instances of (9). There are $`\lesssim1`$ choices for $`d,d'`$ and the determinant is a nonzero integer of polynomial size.

Call a class rich if it has at least $`P^{.6}`$ edges. For each $`y`$ let $`S`$ be the sum of the sizes of its $`R`$ rich classes. Counting memberships by Cauchy gives

```math
S^2\lesssim P\lambda (S+R^2),\qquad R\le S P^{-.6},
  \qquad S\lesssim P\lambda.
```

Indeed the $`R^2`$ term is absorbed since $`\lambda\le P^{10\sigma}`$. Consequently the total of these memberships is $`\lesssim K\ell`$, since $`|\mathcal Y|\lesssim K/\lambda^2`$. At each bin there are $`\lesssim R^2\lesssim P^{.8}\lambda^2`$ ambiguous edges belonging to at least two rich classes, a power saving in the aggregate.

## 2. Sharing another label

Consider all pairs of an edge $`(x,p,y)`$ and another label $`q\in\mathcal L_x`$, allowing $`p=q`$. There are $`\asymp_* K\ell^2`$ pairs. Fix $`0<\eta<.1`$.

Call a pair good if the edge belongs to a unique rich class $`C(y,f)`$, with $`f=a/e`$, and both of the following hold.

* At least $`P^{1-\eta}`$ edges in the class have $`q`$ among the labels at their rows.
* For some dyadic $`\overline U\ge1`$ with $`e\overline U\le\Delta`$ and $`|y-f|\le\overline U/Y`$, at least $`e\overline U P^{-50\delta}`$ different bins $`y'`$ have a candidate $`f'`$ of denominator $`e`$ with $`|y'-f'|\le\overline U/Y`$ and $`|C(y',f')|\ge P^{1-\eta}`$.

**Lemma 3.** The proportion of pairs which are not good saves a fixed power, which can depend on the sequence and $`\eta`$.

Suppose to the contrary there is a family $`\Omega`$ of $`\gtrsim K\ell^2`$ bad pairs on a subsequence. We can discard all pairs involving an ambiguous edge by §1. Let $`\Omega_{yq}`$ be the set of edges at $`y`$ paired with $`q`$ in this family.

## 3. Coarser bins

Put the products $`q y`$ into equal coarse bins $`z`$ of width comparable to $`P/Y`$ on the circle. Let $`A_z`$ count all pairs $`(p,b)`$ with $`p`$ a positive integer in the common $`\asymp_* P`$ range of labels, $`b\in\mathcal Y`$, and $`p b`$ within $`B P/Y`$ of the center of $`z`$ modulo one. Use $`B\lesssim 1`$ sufficiently large to include every $`(q,y)`$ with $`q y`$ in $`z`$ and the following additional pairs.
 For $`(x,p,y)\in\Omega_{yq}`$ take $`b`$ containing $`q x`$. Then $`p b`$ and $`q y`$ differ modulo one by $`O((p+q)/Y)`$, so require this $`(p,b)`$ also to be counted.

By [Prefix (5)](prefix.md#2-an-averaged-projection-bound), summing over subpower many neighboring bins and using Cauchy,

```math
\sum_z A_z^2\lesssim K P^2(1+KP/Y)
  \le 2 K P^{2+2\sigma}. \tag{10}
```

Here and below we use $`X/K\ge P^{2-2\sigma}`$, $`K\le P^{3+4\sigma}`$ by [Prefix §4](prefix.md#4-the-number-of-labels-per-row). Drop from $`\Omega`$ all pairs with $`q y`$ in a bin $`z`$ with $`A_z>P^{1+100\sigma}`$. This discards $`\lesssim K P^{1-98\sigma}`$ choices $`(y,q)`$, each with $`\lesssim P\lambda`$ pairs. Their total is smaller than $`K\ell^2=K P^2/\lambda^2`$ by a fixed power.

## 4. Counting tuples

Retain $`\gtrsim K\ell^2`$ pairs with $`|\Omega_{yq}|\gtrsim P`$, possible since there are $`\lesssim K P/\lambda^2`$ choices of $`(y,q)`$. Count ordered $`k`$-tuples of edges in each such $`\Omega_{yq}`$. Require that no prime exceeding $`P^{.002}`$ divide two of the labels $`p_i`$. For any given $`p_i`$, the number of edges excluded for the next position is $`\lesssim P^{1-.002}\lambda`$, by counting multiples and using §1. Thus the count, including $`q`$ in the data, satisfies

```math
\#\{\text{tuples}\} \gtrsim K P^{k+1}/\lambda^2. \tag{11}
```

Drop any tuple all of whose edges belong to one candidate class $`C(y,f)`$ with

```math
|C(y,f)\cap\Omega_{yq}|<P^{1-\eta}.
```

For classes which are not rich this costs $`\le P^{4+.6 k}=P^{11.2}`$ tuples per $`(y,q)`$, negligible in (11). For rich classes the cost is at most

```math
P^{(1-\eta)(k-1)}
\sum_{y,f,q}|C(y,f)\cap\Omega_{yq}|
  \lesssim P^{(1-\eta)(k-1)}K\ell^2,
```

where the sum is restricted to rich classes and we used the total memberships and the row label bound from §1. This also saves a power. Thus (11) still holds. We finish the contradiction by [lifting these tuples to finer scales](lifts.md).
