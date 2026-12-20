# Combining the lists

[Statement](README.md) · [Conditional counts](counts.md) · [Nineteen translates](tree.md)

We use the [two union bounds for residue phases](../residue-phases/blocks.md#1-two-union-bounds). This time we can keep all real blocks in both inequalities. We give the details including the truncation for unbounded shapes.

## 1. Shared blocks

Let $`B=X\setminus(Y_R\cup S)`$. Suppose on a positive event of $`\mathcal I`$ we have $`w(B)\le1-\rho`$ for some $`\rho>0`$. In [the bounded part argument](counts.md#2-a-bounded-part-and-a-small-tail) choose $`\varepsilon<\rho/2000`$. For the resulting scaled shapes put $`E=\{Y_R\text{ misses zero}\}`$. Given the full translation component $`\xi`$, we have

```math
\Pr(E\mid\xi)\ge1-w(Y_R)\ge 1/1000
```

by the first line of (1) and $`m\le2`$. On $`E`$ there must be a covering member of $`B`$ or of $`S`$. The mean covering count of $`B`$ given $`\xi,Y_R`$ equals $`w(B)`$ by [item 3](counts.md#1-first-intensities), so

```math
(1-w(B))\Pr(E\mid\xi)
  \le \mathbb E[U_{F,S}(I)\mid\xi]+\varepsilon.
```

This bounds the conditional mean of the prediction below by $`\rho/2000`$ on our event. It contradicts the [small conditional mean for shared blocks](../finite-copies/small.md#3-shared-blocks), which works on every positive invariant event. Thus $`w(B)\ge1`$ almost surely.

## 2. Separate blocks

Now let $`B=X\setminus(Y_R\cup T)`$. Suppose again that $`w(B)\le1-\rho`$ on a positive event of $`\mathcal I`$. Choose $`\varepsilon<\rho/2`$ in (3). Use the conditional expectations given $`\mathcal A`$ for the cover by the scaled shapes. Count $`B`$ on its exact covering test. The [conditional counts and tail estimate](counts.md#2-a-bounded-part-and-a-small-tail) give

```math
1\le w(B)+U_R(I)+U_{F,T}(I)+\varepsilon.
```

The two predictions are independent given $`\xi`$, since the real and finite translation component fields are [conditionally independent over their intersection](../residue-phases/joint.md#3-a-necessary-inequality). The [conditional essential infimum of the separate prediction](../finite-copies/small.md#2-separate-blocks) is zero given $`\xi`$, by conditioning down from the field there. It follows that $`U_R(I)\ge\rho/2`$ almost surely on our event. This contradicts [the simultaneous real window theorem](../real-hulls/README.md#2-empty-windows). Thus $`w(B)\ge1`$ also in this case, finishing (1).
