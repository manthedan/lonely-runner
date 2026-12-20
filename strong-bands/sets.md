# Small doubling and propagation from any one set

[Main results and proof index](README.md)

## 1. A cover in each role

We continue with the large family prepared in [amplification §1](amplification.md#1-preparing-one-family). First prune all labels of current incident weight below $`d N`$ until stable. Here $`d`$ is the prepared weight divided by $`100 N^2`$, so $`d=H^{-o(1)}`$. This removes at most $`3d N^2`$. Call the remaining family the core. We will use its full weights in the propagation below.

For each role one can cover the labels there, except for a set of incident weight at most $`d N^2`$, by disjoint sets $`A`$ in that role satisfying

```math
|A|\ge N H^{-C_0},\qquad |A-A|\le N H^{C_0} \tag{9}
```

for a fixed $`C_0`$. Indeed if the labels still uncovered in this role have incident weight larger, there is one fixed coefficient triple with weight at least $`N^2 H^{-4}`$ touching them, since there are $`O(H^3)`$ choices. At least that many distinct pairs participate between those labels and a specified other role by the pair bound. A fixed linear combination of the two labels runs through at most $`N`$ values by the equation. Apply the [elementary graph argument for small difference sets](../short-span/dilate.md#7-a-large-dilate) to these pairs, obtaining a set as in (9) among the uncovered labels. Continue. There are at most $`H^{C_0}`$ sets per role, and restricting to covered labels in all three roles leaves a large family.

We use the difference estimate in two ways. First, with additive copies denoted by $`kA`$,

```math
|kA-lA|\le N H^{O(k+l)}
  \qquad(k,l\ge0,\ k+l>0).
```

This is fact 3 in the cited graph argument. Second, suppose that at angle $`t`$ an arc of length $`1/X`$ contains $`tv\bmod1`$ for $`v`$ in a subset $`U\subset A`$ of size $`N^{1-o(1)}`$.

A maximal disjoint collection of $`a-U`$ with $`a\in A`$ has at most $`|A-A|/|U|=N^{o(1)}`$ members. Thus all of $`A`$ belongs to that many translates of $`U-U`$. It follows that $`tA\bmod1`$ lies in $`N^{o(1)}`$ arcs of length $`1/X`$. The losses here need only be subpower in $`N`$, even if $`U`$ is smaller than $`N H^{-C}`$ for every fixed $`C`$.

## 2. Propagation through the core

Say a set of labels is represented when their multiples by $`t`$ modulo one are covered by $`N^{o(1)}`$ arcs of length $`1/X`$. If two roles on some records are represented, the participating labels of the third role are represented. Indeed a relation with coefficients of height at most $`H^{O(1)}`$ and nonzero third coefficient gives only $`H^{O(1)}`$ times as many arcs as the product of the first two counts. Take the possible coefficients, add the multiplied arcs and take preimages of multiplication by the third coefficient. Any one label may also be represented on its own. Use these operations only a bounded number of times. We will obtain a large restriction of the core with all three roles represented.

At the start a represented set in one role has size $`s N`$ with $`s\ge H^{-C_0}`$ by §1. Name the three positions $`u,v,w`$, with $`u`$ in this set. Follow the [growth argument for group centers](../rescaled-triples/coordinates.md#2-growing-the-represented-set), here on individual labels. Stop at a represented set of size at least $`d N/2`$ in any role.

The weight touching the represented set is at least $`sd N^2`$ by the core degrees. If at $`v,w`$ two such records have different ratios of the coefficients of $`v,w`$, solve the two equations to represent $`w`$ from two represented labels. Cleared coefficients in that equation have size $`O(H^2)`$. If at least $`d N/2`$ distinct $`w`$ are reached, stop. Otherwise drop the records through these $`w`$ for this round. By the cap on $`u,w`$, at least $`sd N^2/2`$ weight from the represented set remains, with at most one ratio per pair $`v,w`$. The load at each such pair is at most $`H^{-\rho}`$ by [amplification §1](amplification.md#1-preparing-one-family). Fixing an appropriate $`w`$ therefore represents at least $`sd H^\rho N/2`$ distinct $`v`$. Since $`d=H^{-o(1)}`$, this increases the size by a factor at least $`H^{\rho/2}`$. Start the next round with the full core and these labels in the first position. At most $`O(1+C_0/\rho)`$ rounds are needed.

At the stopping set, again in the first role, let $`D_v`$ be the incident weight from it at $`v`$. Then $`\sum_v D_v\ge d^2 N^2/2`$. For each $`v`$ there are at least $`D_v`$ distinct $`w`$ on such records. A suitable fixed $`w`$ represents a set of $`v`$ carrying total incident weight from the stopping set at least

```math
N^{-1}\sum_v D_v^2\ge d^4 N^2/4.
```

Keep all the records counted by this last incident weight, allowing all their third labels. The represented sets in the first two positions now represent the third as well. This gives the required large restriction, preserving (6)–(7).
