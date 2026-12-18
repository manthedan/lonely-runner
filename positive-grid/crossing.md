# Pair heights across a progression layer

[Main results and proof index](README.md)

We use positive integer speeds and

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Throughout this chapter fix $`B>1`$. Suppose a list $`S`$ satisfies

```math
\sup_{g\ge1}|S\cap g[1,N^B]|=o(N). \tag{1}
```

We will need a height gap for pairs from $`S`$ and arbitrary second lists. Only the part of $`S`$ in a bounded number of progression layers will be tested.

## 1. Active layers

Consider an integral affine form on a box

```math
v(j)=h+\sum_{i=1}^d b_i j_i,\qquad
j\in\mathbb Z^d,\quad |j_i|\le A L_i,\qquad
\min_i L_i\to\infty,\quad \prod_i L_i\asymp N.
```

Here $`d`$ is fixed, $`A>0`$ is fixed and at least one $`b_i`$ is nonzero. Call the layer active if in some such fixed box it supplies $`\gg N`$ distinct labels of $`S`$. Set

```math
g=\gcd(h,b_1,\ldots,b_d),\qquad
M=\max(|h|,\max_i |b_i|L_i).
```

For an active layer and any fixed $`\xi>0,C>0`$, uniformly over $`1\le w\le N^C`$ and for **every** fixed box as above, all but $`o(N)`$ indices have

```math
v(j)\ne0,\qquad H(|v(j)|,w)\ge N^{B-\xi}.
\tag{2}
```

This includes indices that supply no selected label.

In fact by (1) at least one selected value in the witnessing box exceeds $`gN^B`$, hence $`M\gg gN^B`$. For $`\delta\to0`$ the fraction of any fixed box with $`|v(j)|\le\delta M`$ is $`O_{d,A}(\delta+1/\min_i L_i)`$. If this strip is nonempty some varying coefficient has $`|b_i|L_i\gg_{d,A} M`$, so we may count by fixing the other coordinates. In particular $`|v(j)|/g\ge N^{B-\xi/2}`$ except on $`o(N)`$ indices.

At a prime $`p`$ and any $`a\ge1`$ the fraction of the box with $`p^a\mid v(j)/g`$ is at most $`p^{-a}+O_A(1/\min_i L_i)`$. If one varying coefficient after division by $`g`$ is a unit at $`p`$, expose its coordinate last. Otherwise the constant term is a unit and there are no such indices. Thus

```math
\mathbb E_j\log_N\gcd(w,v(j)/g)=o(1)
```

uniformly in $`w`$. Indeed the accumulated error over $`p^a\mid w`$ is $`O_A(C/\min_i L_i)`$. The sum of $`\log_N(p)/p^a`$ over those powers costs $`o(1)`$ on a fixed finite set of primes and at most $`C/P`$ at primes above any fixed $`P`$. A zero value causes no problem here since $`\gcd(w,0)=w`$. Except on $`o(N)`$ indices we therefore have $`\gcd(w,v(j)/g)\le N^{\xi/2}`$. Since $`\gcd(w,v(j))\le g\gcd(w,v(j)/g)`$, this proves (2).

If only the selected values of a given layer are required, (2) on them needs no assumption about their number. Indeed (1) itself excludes $`v(j)/g\le N^B`$ among all but $`o(N)`$ distinct selected values.

## 2. Use in lattice presentations

Take a fixed layer $`k`$ of a [lattice presentation](../level-pairs/README.md#1-statements) with a shrinking horizontal basis of determinant $`1/N`$. In the notation there, the label of $`j`$ is $`aBj+h^Tk`$, with the basis matrix denoted by $`B`$ in that formula only. Use [the reduction of the basis](../level-pairs/collapse.md#1-statement) to cover each fixed physical window by a box as in §1, itself lying in another fixed window. Thus for a positive-density selected layer, (2) applies throughout any fixed enlarged window in the **same** layer. Labels in that box are polynomially bounded, and nonzero indices have distinct nonzero speeds for large $`N`$ by applying the presentation hypothesis also to differences. The origin, if present, can be omitted.

A fixed common denominator in the indices is cleared by multiplying all speeds by that denominator and reindexing as in [the two-selection setup](../level-pairs/two.md#1-statement). Condition (1) survives this operation. Indeed $`g\mid cv`$ and $`cv/g\le N^B`$ imply

```math
g/\gcd(g,c)\mid v,\qquad v/(g/\gcd(g,c))\le N^B.
```

For fixed integer quotients $`v/q`$ one can also multiply first by a common multiple of the denominators, so the transformed labels are a finite union of integral dilates of sublists. The same assertion follows. Multiplying all speeds by the same constant preserves their pair heights and the joint distribution of the hits, by the corresponding multiplication of uniform time.

For a finite collection of layers we may pass to a subsequence on which their normalized selected sizes converge and discard the layers of zero limiting density. This changes any bounded-window hit count with probability $`o(1)`$, by its first moment bound. The remaining layers are active. In particular none can be the zero layer in horizontal dimension one, whose entire window would lie, up to signs and the origin, among $`O(N)`$ consecutive multiples of its step. For any $`O(N)`$ polynomially bounded positive comparison labels, (2) excludes all but $`o(N^2)`$ crossing pairs below the stated height. It applies to two active layers as well. We make no claim of activity for auxiliary layers that have no positive-density selection.
