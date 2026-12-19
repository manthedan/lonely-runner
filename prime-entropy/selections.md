# The part approximable by finite entropy selections

[Results and proof index](README.md) · [Entropy facts](entropy.md)

## 1. A maximal selection

Forget all marks except the position $`g\in G`$. For any $`G`$-stationary point process $`Y`$ of finite intensity and distinct positions consider its selections, meaning sublists $`Z\subseteq Y`$ with $`(Y,Z)`$ jointly $`G`$-stationary, in any extension. The entropy of a selection here is the entropy of the process of its positions under the lattice $`L`$. Its rate $`r(Z)`$ in point counts is $`\mathbb E Z(D)`$.

A thinning of a selection of finite entropy still has finite entropy. In fact retaining a sublist of $`Z`$ costs at most $`r(Z)\log 2`$ in addition to the original entropy. Given the whole process $`Z`$, code the indicators of retention on each translate of $`D`$. More explicitly, use the finite-entropy partition recording the count in $`D`$ and the bits in some measurable order of the actual points there. The count has finite entropy by the geometric bound at a fixed mean. This partition together with the $`Z`$ factor generates the sublist. For its additional entropy rate, take finite partitions of the $`Z`$ factor fine enough to approximate the conditional entropy of this partition given $`Z`$. At each site the remaining cost is bounded by this conditional entropy up to arbitrarily small error. Finite unions of finite entropy selections have finite entropy by subadditivity.

Call a selection approximable if it is an increasing union of finite entropy selections in a joint stationary extension. Equivalently it admits finite entropy subselections up to arbitrarily small loss in point rate. For the equivalence join a sequence of extensions by conditioning on the original process with its selection, and use finite unions. Stationary extensions can always be joined this way. The product of the conditional laws is equivariant for each fixed translation, which suffices for stationarity. Equality up to zero point rate is equality almost surely, by stationarity and the countable tiling. Approximability is preserved under thinning and countable union by the preceding observations.

There is a largest approximable selection $`C(Y)`$. Indeed join over $`Y`$ a sequence of approximable selections approaching the supremum of attainable point rates and take their union. This attains the supremum. Its conditional law given $`Y`$ is a point mass, since two conditionally independent copies can be united without increasing the point rate. Thus $`C(Y)`$ is measurable in $`Y`$, equivariantly up to null sets. The same union argument gives maximality over arbitrary extensions.

For a finite union $`Y=\bigcup_j Y_j`$ of jointly stationary processes,

```math
C(Y)=\bigcup_j C(Y_j). \tag{4}
```

Indeed one inclusion follows by taking unions, joining over the individual processes if necessary. Intersecting $`C(Y)`$ with each $`Y_j`$ gives the reverse inclusion. We also have $`C(Y/n)=C(Y)/n`$ for every integer $`n`$ supported on $`T`$. A stationary extension scales to a stationary extension. Scaling by $`1/n`$ takes the $`L`$ action on the new selection to the $`nL`$ action on the old one, a subgroup of index $`n`$, so finiteness of entropy is preserved in both directions. Likewise multiplication by a positive rational supported on $`S`$ preserves the construction, now by conjugacy through a lattice automorphism.

Apply this to $`X`$ from [the theorem](README.md#1-the-action) and write $`C`$ for its maximal selection, carrying the original marks where used. By (4) and scaling, (1) preserves the joint law of the whole process with its selection. No independence of the lanes is used.

## 2. Observation rates

For $`Y=X`$ or $`C`$ let $`h_Y(m,e,b,\pi)`$ denote the entropy rate of the partition counting points in $`D`$ in the cells specified by

```math
\lfloor ms\rfloor,\quad a\bmod eK_S,\quad
\lambda\bmod bK_T,\quad \pi(x).
```

Here $`m`$ is any positive integer, $`e,b`$ are supported on $`S,T`$ respectively, and $`\pi`$ is a finite partition. These countable partitions have finite entropy by the geometric bound. Their lattice translates generate the full process as all resolutions increase. Write $`h_Y(m)`$ for the rate with only the first observation.

We have

```math
h_C(m)=o(\log m). \tag{5}
```

Indeed choose a finite entropy subselection $`Z`$ with remaining intensity $`a_0<\epsilon`$. Its counts cost at most its entropy, and the remaining counts per site cost at most

```math
m\left((1+a_0/m)\log(1+a_0/m)
  -(a_0/m)\log(a_0/m)\right)
  \le \epsilon\log m+O(1)
```

by comparison with geometric laws of mean $`a_0/m`$, for $`\epsilon\le1`$. Send $`m`$ to infinity first. Adding any fixed $`e,b,\pi`$ costs at most $`r(C)\log(eb|\pi|)`$ extra per site by recording the cells within each count. Thus (5) applies at every fixed additional resolution.

## 3. Information between lanes

Fix $`n`$ as in (1). The $`n`$ lanes are the restrictions to individual residues modulo $`n`$. Observe the partition with parameters $`(m,e,nb,\pi)`$ separately in each lane. The rate in any one lane equals

```math
n^{-1}h_Y(nm,e,b,\pi). \tag{6}
```

To see this, record that lane at the translates by $`0,\ldots,n-1`$ together under the action of $`nL`$. This multiplies its rate by $`n`$ by the transversal calculation in [Entropy §1](entropy.md#1-rates). Under (1) the blocks become $`[i/n,(i+1)/n)\times K_S`$ for $`0\le i<n`$, now acted on by $`L`$. Their real bins are the $`nm`$ bins. In the finite $`S`$ coordinate division by $`n`$ is a unit operation and the translations permute the $`e`$ cells. The label modulo $`nb`$ on a fixed residue becomes exactly a label modulo $`b`$. This gives (6).

Thus the total information rate of the lane observations is

```math
h_Y(nm,e,b,\pi)-h_Y(m,e,nb,\pi)
  \le h_Y(nm,e,b,\pi)-h_Y(m,e,b,\pi)
  \le r(Y)\log n. \tag{7}
```

The last step records one of $`n`$ subdivisions per point. Passing to refinements proves that the total information rate of the full $`X`$ lanes is at most $`c\log n`$.

For $`C`$ the rate in (7) is zero at every finite resolution. Otherwise replace $`m`$ successively by $`nm,n^2m,\ldots`$. The left side, being an information rate, cannot decrease since all lane observations are refined. Summing the first differences on the right would contradict (5). The full marked $`C`$ lanes therefore have zero total information rate. By [Lemma 1](entropy.md#2-information-and-replicas) they are **conditionally independent given $`\mathcal P`$**, the Pinsker factor of the original $`X`$ process.
