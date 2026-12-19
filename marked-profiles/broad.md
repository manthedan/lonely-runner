# Residual colors on a broad vertical interval

[Main results and proof index](README.md)

## 1. Statement

Use the [sparse pair and the presentation](README.md#1-counts-and-profiles), with $`D=d+1\ge3`$. Take $`P\ge2`$ fixed before the limit in $`N`$. The presentation may depend on $`P`$. Let $`T`$ count columns in one fixed layer with horizontal coordinates in a fixed bounded window and vertical coordinate $`z`$ in $`[-CP,CP]`$. Omit the origin. Allow a selection by arbitrary bits depending on the original horizontal index, including any desired sign restriction. Allow further restrictions from the ordinary data, for example on the vertical integer at a fixed level. They may be made separately on each column. We work with the limiting variables. Let $`T^*`$ count all columns on the layer in an enclosing bounded horizontal box and this vertical window.

Include the ordinary and coefficient observations $`\mathcal Z`$ of [the plane theorem](../plane-colors/README.md#1-the-law) for this presentation and the indicated horizontal colors. Include the bits for every fixed multiple of a primitive column. This is possible after further extraction. For

```math
R=T-\mathbb E[T\mid\mathcal Z]
```

we have

```math
\big|\mathbb E[YR]\big|/P
  \ll m_1m_2 P^{-c}+O_A(P^{-A}),\qquad
c=1/(32D^2),\quad A>0.
\tag{3}
```

Here $`Y`$ counts the sparse pair in the original bounded scaled error intervals and $`m_1,m_2`$ are the single means. The estimate holds as well for any nonnegative limiting variable $`Y`$ with conditional mean $`m_1m_2`$ on $`\mathcal Z`$ and bounded $`L^{5/4}`$ norm. The constants use just the dimension, the enclosing windows, this norm bound and $`A`$. By [the conditional moments](../slope-colors/README.md#1-statement), (3) estimates the difference from $`m_1m_2 \mathbb E T`$ after dividing by $`P`$.

Indeed that theorem gives the conditional mean, and $`Y\le X_1 X_2`$ has bounded $`L^{5/4}`$ norm. Each sparse count is bounded by the number of distinct rational centers in the enclosing interval, uniformly bounded in $`L^{5/2}`$ by [the finite tail bound](../ratio-root/unequal.md#1-statement) with $`\epsilon=1/4`$ there. This bound passes to the limiting law by truncation.

## 2. Removing short vectors

Rescale the first $`D`$ coordinates by

```math
\operatorname{diag}(L,\ldots,L,L/P),\qquad L=P^{1/D}.
```

The layer is a translate of a unimodular lattice $`\Lambda`$ in these coordinates. By the [ordinary Haar law](../progressions/incidence.md#1-conditional-counts) and invariance, $`\Lambda`$ has Haar distribution. The columns in question lie in a ball of radius $`C_1 L`$, with $`C_1\ge1`$ fixed. Write $`\rho`$ for the length of a shortest nonzero lattice vector. By the lattice mean value formula

```math
\mathbb P(\rho<r)\ll_D r^D.
```

For every translate,

```math
T^*/P\ll 1+\rho^{-(D-1)}.
```

If the points in this ball have affine span of dimension at most $`D-1`$, use packing at distance $`\rho`$ in that span. Otherwise choose $`D`$ independent differences of length at most $`2 C_1 L`$. If their lattice has index $`k`$ in $`\Lambda`$, then in each coset the fundamental parallelepipeds at these points have disjoint interiors, volume $`k`$ and lie in a ball of radius $`O_D(C_1 L)`$. Summing over the $`k`$ cosets gives the claim. Removing the origin has no effect on the bound.

Call the frame bad when $`\rho<P^{-\xi}`$, with $`\xi=1/(16D^2)`$. Dyadic summation gives

```math
\mathbb E[(T^*/P)1_{\mathrm{bad}}]\ll P^{-\xi}.
```

Since $`|R|\le T^*`$ and $`T^*`$ and this event are ordinary, their contribution to (3) is $`O(m_1m_2 P^{-\xi})`$.

## 3. Parallel lines on a good frame

Choose a shortest lattice vector, measurably in the ordinary data. Its length is bounded above by a constant depending only on $`D`$, since a ball of radius $`\rho/2`$ injects up to boundaries into the volume-one quotient. Partition the points of the layer in the ball into lines parallel to this vector. Each such line contains $`O(LP^\xi)`$ points there. The number of lines is $`O(L^{D-1}P^{D\xi})`$. Indeed each line meeting the ball supplies $`\gg L`$ points after a fixed enlargement by a constant factor depending on $`D`$, and packing in the enlarged ball bounds the total by $`O((LP^\xi)^D)`$.

In the extended frame including the layer coordinates, each such affine line lies in a rational plane through zero, spanned by any one column on it and the chosen vector with layer zero. The only possible exception to two-dimensional span is one line through zero. On every other line the columns are pairwise nonproportional. By [conditional independence on a plane including affine layers](../plane-colors/limits.md#2-passing-to-the-conditional-law) the contributions of these columns are mutually independent given $`\mathcal Z`$. The choices of columns, lines and planes are allowed since they are measurable from the frame on countably many charts.

For every fixed positive integer $`k`$, the conditional $`L^{2k}`$ norm of a centered sum on one of these lines is $`O_k(\sqrt{LP^\xi})`$. In the expanded moment every nonzero summand uses each index at least twice, and each centered term is bounded by one. Use the trivial $`O(LP^\xi)`$ bound on the possible line through zero. By the triangle inequality, on good frames

```math
\frac{\mathbb E[|R|^{2k}\mid\mathcal Z]^{1/(2k)}}{P}
  \ll_k P^{-1/(2D)+(D+1/2)\xi}
  +P^{-(D-1)/D+\xi}\ll_k P^{-1/(3D)}.
```

Thus on good frames the event $`|R|/P>P^{-1/(4D)}`$ has probability $`O_B(P^{-B})`$ for any fixed $`B`$, by choosing $`k`$ large enough. The bound on $`T^*/P`$ from §2 is polynomial there. Hölder with the stated norm bound for $`Y`$ therefore makes the contribution of this event $`O_A(P^{-A})`$. Off it, use $`\mathbb E Y=m_1m_2`$. This proves (3).
