# Fractions at the original scale

[Preimage lemma](lift.md#1-the-claim-needed-from-a-lift) · [Main results](README.md#2-a-graph-lemma)

## 1. Bounding the lists

We use the lists (11). Their total size over the original rows is $`\lesssim K`$. Indeed fix a dyadic band $`d\asymp Q`$ and fixed $`U`$ in (11). For a single denominator there is at most one real approximation per row, since $`Q U/X`$ saves a power. Two distinct denominators $`d,d'`$ have at most

```math
\lesssim (Q U)^2/X
```

rows in common. For two approximations $`n/d,n'/d'`$ at such a row, $`n d'-n'd`$ is a nonzero multiple of $`(d,d')`$ of absolute value $`O(Q^2 U/X)`$. For each such integer there are $`O((d,d'))`$ solutions with both fractions within $`o(1)`$ of $`[0,1]`$, and each pair accounts for $`\lesssim U`$ rows by spacing.

Write $`S`$ for the number of memberships and $`D`$ for the number of denominators used in this band. Cauchy–Schwarz over the rows gives

```math
S^2\lesssim K\big(S+D^2(Q U)^2/X\big),
  \qquad S\gg D Q U H^{-2b-\delta}.
```

The latter uses all rows counted in (11), choosing real lifts close to the given representatives. By (10), $`K H^{4b+2\delta}/X`$ saves a power so we can absorb the term involving $`D^2`$. This proves $`S\lesssim K`$. There are only logarithmically many dyadic bands in each parameter.

Discard rows with more than a sufficiently large subpower number of memberships, retaining $`\asymp_* K`$ rows of [the graph of Factors §4](factors.md#4-the-surviving-labels). Keep an edge at such a row only if $`p^\sharp`$ is coprime to every denominator in its list. Each row loses $`\lesssim P H^{-\theta}`$ labels by the divisor bound, negligible since $`\theta>t`$.

## 2. Rich classes

At each bin $`y`$ take the class $`C(y,f)`$ indexed by the real rational $`f`$, consisting of the remaining edges with $`p x^\circ-I=f`$ for a list member $`x^\circ`$ of the incident row. Use only nonempty classes. At each bin the total of class sizes is $`\lesssim P\lambda`$ by the multiplicity and list bounds. Globally that total is $`\lesssim K\ell`$.

Every class contains $`\lesssim1`$ edges at a fixed label $`p`$. Indeed if $`f=a/e`$ in reduced form, then

```math
x^\circ=(a+e I)/(e p),\qquad
p^\sharp\mid a+e I
```

by the deletion in §1. Thus $`(p^\sharp,e)=1`$, the residue of $`I`$ is fixed modulo $`p^\sharp`$, and there are subpower choices of $`I`$ since $`p/p^\sharp\lesssim1`$. At fixed branch the row is specified up to subpower choices by spacing.

Two different classes at one bin intersect in $`\lesssim1`$ edges. As in [Fixed Margin Classes §1](../fixed-margin/classes.md#1-branches-and-classes), $`p^\sharp`$ must divide the nonzero cross determinant of the two class fractions. This is a polynomially bounded integer by (11) and the bound on labels. Thus there are subpower choices for $`p`$ by (9) and the divisor bound.

Fix sufficiently small $`\eta>0`$, say $`0<\eta<.1`$. Call a class rich if its size is at least $`P H^{-\eta}`$. At a bin there are $`\lesssim\lambda H^\eta`$ rich classes. Thus the number of edges in two or more rich classes is

```math
\lesssim R\lambda^2 H^{2\eta}
  =K H^{2\eta},
```

a power saving compared to $`K\ell`$ by (5).

## 3. Sharing a second label

Consider the pairs $`((x,p,y),q)`$ of [Lift §1](lift.md#1-the-claim-needed-from-a-lift), using only the remaining edges at both labels. Call such a pair good if

* the edge $`(x,p,y)`$ belongs to a unique rich class, and
* at least $`P H^{-\eta}`$ edges of that class have $`q`$ as a remaining label at their row.

The number of pairs which are not good saves a fixed power compared with $`K\ell^2`$. Otherwise on a subsequence take $`\Omega`$ of size $`\gtrsim K\ell^2`$ consisting of such pairs, discarding pairs whose first edge belongs to two rich classes. We may do so by §2 and the degree bound.

Apply Lemma 4. From its collection of tuples remove all those whose two edges lie in a common class with fewer than $`P H^{-\eta}`$ members in $`\Omega_{yq}`$. The cost is at most

```math
P H^{-\eta}\sum_{y,f,q}|C(y,f)\cap\Omega_{yq}|
  \lesssim P H^{-\eta} K\ell^2.
```

Indeed each class membership occurs with $`\lesssim\ell`$ second labels. This cost saves a power even for $`\tau=0`$, since $`K\ell^2=K P^2/\lambda^2`$. Lemma 4 therefore supplies a remaining tuple with (12), hence with both edges in a common class. By the last deletion that class is rich and has the stated number of second labels $`q`$. Both pairs are good by the original exclusion of multiple rich classes. This contradiction proves the claim.

We now have

```math
\ell\asymp_* P. \tag{26}
```

This follows verbatim by [the conditional entropy argument](../fixed-margin/closure.md#1-full-label-degree), using $`\eta/\log_H P`$ in place of its tolerance in exponents to base $`P`$. We recall the calculation below.

Choose a uniform remaining row $`\mathsf X`$ and then $`m+1`$ independently uniform labels $`\mathsf P,\mathbf Q=(\mathsf Q_1,\ldots,\mathsf Q_m)`$ at it. Here $`m`$ is arbitrary and fixed. Send $`\eta`$ to zero sufficiently slowly that with probability $`1-o(1)`$ every pair using first label $`\mathsf P`$ and second label $`\mathsf Q_i`$ is good. This is possible since for fixed $`\eta`$ each bad pair has probability $`\lesssim1/(K\ell^2)`$ and their number saves a power. Let $`\mathsf C`$ denote the rich class including its bin for that first edge if unique, or a dummy symbol otherwise.

Use entropy $`\mathcal H`$ to base $`H`$. Exceptional events of probability $`o(1)`$ cost $`o(1)`$ since the alphabets have polynomial size. Thus

```math
\mathcal H(\mathsf C)\le\chi+l-\mu+o(1),\qquad
\mathcal H(\mathsf X\mid\mathsf P,\mathsf C)=o(1),\qquad
\mathcal H(\mathsf Q_i\mid\mathsf C)\le l+o(1).
```

The first two bounds use the membership count and fixed-label bound. For the third, each class contains $`\lesssim P`$ edges, accounting for $`\lesssim P\ell`$ pairs with second labels. Thus at most $`\lesssim\ell H^\eta`$ labels can be good there. The full joint entropy is $`\chi+(m+1)l+o(1)`$. Applying the chain rule in the order $`\mathsf C,\mathbf Q,\mathsf P,\mathsf X`$ gives

```math
\mathcal H(\mathsf P\mid\mathbf Q)\ge\mu-o(1).
```

By exchangeability of the labels and since conditioning only decreases entropy, their joint entropy is at least $`(m+1)\mu-o(1)`$. Thus $`(m+1)(\mu-l)\le\chi`$. This holds for every $`m`$, proving (26).

## 4. Closing the graph

Keep one good pair per represented first edge using the preceding slow diagonal choice. This gives $`\gtrsim KP`$ edges assigned to a rich class $`C(y,f)`$ and to a row list member $`x^\circ`$, satisfying

```math
p x^\circ=f+I.
```

Writing $`d`$ for the reduced denominator of $`x^\circ`$, keep a common

```math
d_*=(p,d)\lesssim1,\qquad e=d/d_*\asymp E,\qquad
U\le\max(1,X|x-x^\circ|)<2U
```

with fixed dyadic $`E,U`$. This selection costs subpowers by (9), §1 and the polynomial bounds (11). The reduced denominator of $`f`$ is $`e`$. We have

```math
E U\lesssim K H^{2b+\delta},\qquad
|y-f|\lesssim U/Y.
```

Thus $`E U/Y`$ saves a power by (10), as does $`E d_* U/X`$.

Group the edges by $`e`$. The row and bin counts summed over groups are each $`\lesssim K`$. For rows this follows from the list bound. For bins it follows since each has $`\lesssim\lambda H^\eta\lesssim1`$ rich classes by (26). Every degree is $`\lesssim P`$ in the full graph. Iteratively delete vertices within groups of degree below a common threshold $`\gtrsim P`$ chosen to retain $`\gtrsim KP`$ edges. If $`r_e,s_e`$ are the remaining row and bin counts in nonempty groups, then

```math
r_e\asymp_* s_e,\qquad \sum_e r_e\gtrsim K.
```

Within each group the rational assignments are unique at each vertex by the two strict gaps just noted. With $`x^\circ=n/(e d_*),\ f=a/e,\ z_x=X(x-x^\circ),\ z_y=Y(y-f)`$ this gives

```math
(p/d_*) n\equiv a\bmod e,\qquad
z_y=(p/P) z_x+O(H^{o(1)}).
```

As in [the fixed-denominator path argument](../fixed-margin/closure.md#3-paths-at-one-denominator), start at a row $`x`$ and take twelve edges ending at a row $`x'`$. Write $`A,B`$ for the products of $`p/d_*`$ on odd and even steps respectively. Both are $`\asymp_* P^6`$ and

```math
A n_x\equiv B n_{x'}\bmod e,\qquad
|A z_x-B z_{x'}|\lesssim P^6.
```

Given $`x'`$ and $`B`$, this puts $`A`$ in one residue class modulo $`e`$ and in an interval of length $`\lesssim P^6/U`$, using $`|z_x|\ge U`$ when $`U>1`$. We have $`E U\lesssim P^6`$ by $`\chi\le3,\ b<.4,\ \mu>.9`$ and the choice of a sufficiently small $`\delta`$. Thus there are $`\lesssim P^6/(e U)`$ possibilities for $`A`$. For given $`A,B`$ there are subpower choices of labels and then of paths, by the fixed-label bound in §2 at bins and the graph definition at rows.

Counting $`\gtrsim P^{12}`$ paths gives $`r_e\gtrsim e U`$, so $`E U\lesssim K`$. Consequently

```math
\sum_e n_{e d_*}(2U)^2\ge\sum_e r_e^2
\gtrsim K E U.
```

The denominators are distinct and $`E d_* U\asymp_* E U\lesssim K`$. This contradicts [the occupancy bound (2)](README.md#2-a-graph-lemma), proving Lemma 3.

We finish with [the transfer to the theorems](transfer.md).
