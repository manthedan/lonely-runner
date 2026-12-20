# Many rows near rationals

[Main results and proof index](README.md)

## 1. Two directions of the same count

Allow factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$ throughout this chapter, with $`P\to\infty`$. Let

```math
K\asymp_* P^k,\qquad Y\asymp_*P^{k+1-\beta},\qquad X=PY,\qquad
k\ge2,\quad 0<t<1,\quad t+\beta<1,\quad\beta<1/2.
```

Take $`\asymp_* K`$ rows spaced $`\gtrsim 1/X`$, with $`\asymp_* P^{1-t}`$ **prime** labels $`\asymp_* P`$ per row leading to $`\lesssim KP^{-2t}`$ chosen bins of width $`\asymp_*1/Y`$. Keep at most one edge per row and label. Assume the degree at each bin is $`\lesssim P^{1+t}`$.

**Lemma 2.** Take $`W\le P^2`$ with $`W^2/K\le P^{3/2}`$. For any fixed $`\kappa>0`$ the following cannot hold on $`\gtrsim K`$ rows. There is a reduced fraction $`a/d`$ with

```math
d\max(1,X|x-a/d|)\le W,\qquad
W/Y\le P^{-\kappa}. \tag{2}
```

Here $`a`$ can include the choice of real lift.

Suppose otherwise. Choose one such fraction at each of these rows, with $`x\in[0,1)`$. Select dyadic bands

```math
d\asymp D,\qquad \max(1,X|x-a/d|)\asymp U
```

retaining $`\gtrsim K`$ rows. We have $`DU\ll W`$. Drop incident primes dividing $`d`$, costing only boundedly many per row.

An edge into a bin with center $`y\in[0,1)`$ gives a reduced fraction $`a_y/d`$ with

```math
a_y\equiv p a\bmod d,\qquad |y-a_y/d|\lesssim U/Y.
```

This fraction is unique at the bin for its denominator by $`DU/Y`$. At a fixed bin, denominator and prime the integer branch in $`p x-y`$ is determined modulo $`p`$ by $`a_y`$, so has subpower choices. At each such branch the width and spacing give only subpower choices of row.

Group edges at each bin by denominator. Keep a dyadic band of group degrees $`\asymp_*P^c`$ carrying $`\gtrsim K P^{1-t}`$ edges, so $`0\le c\le1`$. Write

```math
m=1+t-c\ge t.
```

We may first restrict the denominators in this count so that each denominator $`d`$ still in use has $`n_d`$ rows from the chosen bands and $`\gtrsim n_d P^{1-t}`$ edges in groups of this size. Indeed rows partition by their assigned denominator, so a sufficiently small common subpower fraction of $`P^{1-t}`$ as lower bound on the mean degree costs little. Write $`\mathcal D`$ for the resulting set of denominators.

Fix $`d\in\mathcal D`$. The number $`b_d`$ of bins now used for this denominator satisfies

```math
b_d\lesssim n_d P^{m-2t}.
```

In this graph take ordered pairs of edges at a common row, with distinct labels $`p,p'`$. There are $`\gtrsim n_d P^{2-2t}`$ by Cauchy. At fixed endpoint bins $`y,y'`$ such labels satisfy

```math
p' a_y-p a_{y'}\equiv0\bmod d,\qquad
|p' V_y-p V_{y'}|\lesssim P,\qquad V_y=Y(y-a_y/d).
```

Indeed $`V_y=(p/P)X(x-a/d)+O(P^{o(1)})`$. When $`U`$ has positive limiting exponent, $`|V_y|\asymp_* U`$. Thus the primitive pairs are in an index-$`d`$ lattice in a symmetric region of area $`\lesssim P^2/U`$, intersecting the strip with the square of the label bounds. At subpower $`U`$ use just the square. There are

```math
\lesssim 1+P^2/(DU) \tag{3}
```

possibilities, by triangulating at rank two and by primitivity at lower rank. The multiplicity per label pair is subpower by the preceding branch estimate.

For the opposite count take two edges at one bin with distinct labels. There are $`\gtrsim n_d P^{1-t+c}`$ such pairs if $`c>0`$. At fixed rows $`x,x'`$ the two labels satisfy

```math
p a-p'a'\equiv0\bmod d,\qquad
|p V_x-p' V_{x'}|\lesssim P,\qquad V_x=X(x-a/d).
```

The same argument gives (3) and now the labels fix the bins.

Since $`DU\lesssim P^2`$, comparing the two counts gives

```math
n_d P^{2-2t}\lesssim b_d^2 P^2/(DU),\qquad
n_d P^{1-t+c}\lesssim n_d^2 P^2/(DU).
```

The second inequality is used only for $`c>0`$.

Consequently, writing $`|\mathcal D| DU/K\asymp_*P^e`$ on a subsequence,

```math
e\le 2m-2t,\qquad e\le m\quad(c>0),\qquad e\le3/2. \tag{4}
```

The first two bounds follow by summing the corresponding lower bounds for $`n_d`$ over $`\mathcal D`$. The last follows from $`|\mathcal D|\ll D`$ and the hypothesis on $`W^2/K`$.

## 2. Removing one center

Keep bins used by $`\gtrsim P^m`$ of these groups. The count of chosen bins and group size allow this cut at a sufficiently small subpower fraction with $`\gtrsim K P^{1-t}`$ edges remaining. We therefore have $`\gtrsim K`$ rows each with $`\gtrsim P^{1-t}`$ labels into these bins.

Use the speed list

```math
\{p d':\ p\text{ a prime in the label range},\
d'\in\mathcal D\}
```

without repetitions. Give every speed radius $`C D U/Y`$ for a sufficiently large subpower $`C`$. At any time $`s`$ within $`1/X`$ of one of the remaining rows $`x`$, each of its retained labels $`p`$ yields $`\gtrsim P^m`$ hits. Indeed if the image bin is $`y`$, take the fractions $`a_y'/d'`$ of all its retained groups. Writing $`I`$ for the branch of $`p x-y`$, the hit with speed $`p d'`$ has center

```math
\frac{I+a_y'/d'}{p}.
```

These centers are distinct at fixed $`p`$, since the fractions are reduced with different denominators. All arguments here use real lifts, also for rows next to zero. Each speed arises from subpower many factorizations. Thus after removing any one center we still have

```math
\gtrsim P^{1-t+m}
```

hits, since $`m\ge t>0`$. This argument explains why possible coincidences between different primes are harmless.

The union of the time intervals has measure $`\gtrsim K/X`$ by spacing. The total mean for the list is $`\lesssim |\mathcal D|P DU/Y\lesssim P^{e+\beta}`$. If $`c>0`$ this exponent is strictly below $`1-t+m`$ by (4) and $`t+\beta<1`$. When $`c=0`$, we have $`m=1+t`$, so the desired threshold exponent is $`2`$. In this case we use $`\beta<1/2`$, giving the strict comparison by $`e\le3/2`$.

Apply [Raw Center Tail, Theorem 1](../raw-center-tail/README.md) with a sufficiently small subpower factor on the lower threshold. The number of speeds is polynomial and the mean is bounded below by an inverse power. Letting the arbitrary loss in that result tend to zero gives

```math
\beta-2\le 2(e+\beta)-3(1-t+m).
```

For $`c>0`$ this is impossible since

```math
2e+\beta-1+3t-3m\le\beta-1+t<0
```

by using the first bound of (4) at $`m\le2t`$ and the second one at $`m\ge2t`$. At $`c=0`$ the same left side is at most $`\beta-1<0`$. This proves Lemma 2.
