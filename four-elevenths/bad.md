# A family with no common rational class

[Scales](scales.md) · [Graph lemma](README.md#2-notation-and-proof-guide)

## 1. Congruence classes

Use the graph of [Scales §4](scales.md#4-new-exponents-and-distinct-images). Use the branch $`I`$ at an edge $`\mathfrak e=(x,p,y)`$ given by

```math
p x-y=I+O(1/Y),\qquad x,y\in[0,1). \tag{7}
```

For a rational $`f=A/E`$ in reduced form, of height $`\max(|A|,E)\le H^{100}`$, take the class $`C(y,f)`$ of all edges $`\mathfrak e=(x,p,y)`$ with

```math
p^\sharp\mid A+E I. \tag{8}
```

This implies $`p^\sharp\nmid E`$. No closeness to $`y`$ is required in (8).

For each label a class contains $`\lesssim1`$ edges. Indeed (8) determines $`I`$ modulo $`p^\sharp`$ and $`|I|\lesssim P`$, giving subpower choices by (3). With the label and branch fixed the bin determines the row to within $`\lesssim1/X`$. Furthermore two distinct classes at one bin intersect in $`\lesssim1`$ edges, since $`p^\sharp`$ must divide the nonzero cross determinant of the two fractions. The divisor bound and (3) give subpower choices for $`p`$.

Use $`\xi=s^2/100`$ and call a class large if it has at least $`P H^{-\xi}`$ edges. At any bin, the number $`L`$ of large classes and their total size $`S`$ satisfy

```math
L P H^{-\xi}\le S,\qquad
S^2\lesssim P\lambda(S+L^2).
```

Indeed Cauchy–Schwarz over the $`\lesssim P\lambda`$ edges uses the intersection bound. Since $`\lambda H^{2\xi}/P`$ saves a power, we have $`S\lesssim P\lambda`$, $`L\lesssim\lambda H^\xi`$. This gives $`\lesssim K\ell`$ total memberships globally. Edges in multiple large classes number at most $`\lesssim R\lambda^2 H^{2\xi}=K H^{2\xi}`$, a power saving against $`K\ell`$.

## 2. Selecting bad pairs

At a row with labels $`p,q`$ and first edge $`\mathfrak e=(x,p,y)`$ call $`(\mathfrak e,q)`$ good if

* the first edge belongs to a unique large class, and
* at least $`P H^{-\xi}`$ edges in this class have $`q`$ among the labels at their row.

There are $`\gtrsim K\ell^2`$ pairs failing this on a subsequence. Otherwise the failures save a fixed power. We spell out the entropy argument from [Double Angles Classes §3](../double-angles/classes.md#3-sharing-a-second-label) for this fixed tolerance. Choose a uniform row $`\mathsf X`$ and independently at the row choose $`n=\lceil 8/s\rceil`$ uniform labels $`\mathsf P,\mathsf Q_1,\ldots,\mathsf Q_{n-1}`$ with replacement. Write $`\mathbf Q=(\mathsf Q_i)_i`$, $`\mathsf C`$ the unique large class with its bin at the first edge when defined, a dummy symbol otherwise. With probability $`1-o(1)`$ all pairs using first label $`\mathsf P`$ and second label $`\mathsf Q_i`$ are good.

Use entropy to base $`H`$. Exceptional events of probability $`o(1)`$ cost $`o(1)`$ since all alphabets have polynomial size. The total membership count, the fixed-label bound and the number of possible good second labels give

```math
\mathcal H(\mathsf C)\le\chi+l-\mu+\xi+o(1),\quad
\mathcal H(\mathsf X\mid\mathsf P,\mathsf C)=o(1),\quad
\mathcal H(\mathsf Q_i\mid\mathsf C)\le l+\xi+o(1).
```

The last estimate uses that a class accounts for $`\lesssim P\ell`$ pairs and a good second label uses at least $`P H^{-\xi}`$ of them. The full entropy is $`\chi+n l+o(1)`$. The chain rule in the order $`\mathsf C,\mathbf Q,\mathsf P,\mathsf X`$ gives

```math
\mathcal H(\mathsf P\mid\mathbf Q)
  \ge\mu-n\xi-o(1).
```

Exchangeability and reduction of entropy under conditioning give a lower bound $`n(\mu-n\xi)-o(1)`$ for the joint entropy of the labels. Hence $`n t\le\chi+n^2\xi\le3+(8+s)^2/100<4`$, whereas $`t>s/2`$.

Choose $`\Omega`$ of size $`\gtrsim K\ell^2`$ consisting of bad pairs, discarding first edges in multiple large classes and pairs with $`p^\sharp=q^\sharp`$. For every fixed $`y,q,f`$, the pairs of $`\Omega`$ at $`y,q`$ whose first edge is in $`C(y,f)`$ thus number fewer than $`P H^{-\xi}`$.

## 3. Coarse bins

Assign $`(\mathfrak e,q)`$ in $`\Omega`$ to the bin $`v`$ containing $`p q x`$ modulo one in an equal partition of width comparable to $`P/Y`$. Write $`y'`$ for the original bin of $`q x`$, so $`\|p y'-v\|,\|q y-v\|\lesssim P/Y`$ modulo one, using bin centers.

Let $`m_{p,v}`$ count original bins $`y'`$ with $`p y'`$ within $`\lesssim P/Y`$ of $`v`$ modulo one, with a common subpower factor allowing all occurrences above. Take $`A_v=\sum_p m_{p,v}`$ across the full label range. Since $`R P/Y\lesssim1`$ by (6), [the projection bound](../double-angles/compression.md#1-a-shortest-label-scale) gives

```math
\sum_v A_v^2+P\sum_{p,v}m_{p,v}^2\lesssim R P^2,\qquad
\sum_v A_v\lesssim R P. \tag{9}
```

The last estimate just counts all label and bin pairs allowing neighbors.

At fixed $`v,q,y`$ the possibilities for $`(p,y')`$ are counted by $`A_v`$. With these data we have $`\lesssim1`$ choices of $`x`$ from $`\|p x-y\|,\|q x-y'\|\lesssim1/Y`$. Indeed for the difference of two solutions the corresponding nearest integers are exactly proportional by $`P/Y`$ saving a power. Thus a second solution is within $`\lesssim1/X`$ of one of $`(p,q)\lesssim1`$ translates of the first, and we use row spacing.

Choose a dyadic band $`A_v\asymp_*P^{1+\tau}`$ retaining $`\gtrsim R P^2`$ pairs of $`\Omega`$. We have $`\tau\ge0`$ by (9) since at most $`\lesssim A_v^2`$ pairs contribute at any $`v`$. Consequently

```math
\#\{v\text{ in the band}\}\lesssim R P^{-2\tau},\qquad
\#\{(v,q,y)\text{ in the band}\}\lesssim R P^{1-\tau}. \tag{10}
```

The latter bound counts all possibilities from $`A_v`$ on this band.

By further pruning we may impose

```math
m_{p,v},m_{q,v}\lesssim P^\tau,\qquad
\#\{\text{pairs at }(v,q,y)\}\asymp_*P^{1+\tau} \tag{11}
```

whenever present, while retaining $`\gtrsim R P^2`$ pairs. Indeed there are $`\lesssim R P/L`$ triples $`(v,q,y)`$ with $`m_{q,v}>L`$ by (9), each contributing $`\lesssim P^{1+\tau}`$ pairs. Take $`L`$ a sufficiently large common subpower times $`P^\tau`$. The same argument applies to $`m_{p,v}`$ by exchanging the label roles, since the product assignment to $`v`$ is symmetric. Now use (10) to discard triples with few remaining pairs.

For fixed $`y,q`$ there are at most $`\lesssim P\lambda`$ pairs by the bin degree, so

```math
0\le\tau\le T.
```

At a fixed $`y`$ all pairs together number at most $`\lesssim P\lambda\ell= P^2`$ by the row and bin degrees. Thus at each $`y`$ there are at most $`\lesssim P^{1-\tau}`$ triples $`(v,q,y)`$ by (11). Keep $`\Omega`$ as notation for the retained family.

We proceed to [count paths with one auxiliary label](records.md).
