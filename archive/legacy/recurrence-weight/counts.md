# Conditional counts for general shapes

[Statement](README.md) · [Nineteen translates](tree.md) · [Combining the lists](together.md)

## 1. First intensities

Use the [ordered extension and component conventions](../residue-phases/components.md). Write $`\xi`$ for the full translation component, $`\mathcal I_G`$ for the field it generates and $`\mathcal I`$ for the field of events invariant under translations **and** positive rational dilations. Use a countable generating family when conditioning on marks.

We recall three consequences of the earlier results.

1. For any equivariant selection $`A`$ its rate $`\alpha_A`$ is $`\mathcal I`$-measurable, its first intensity given $`\xi`$ is $`dg\,\alpha_A(dx)`$, and given $`\mathcal I`$ it has product factorial pairs with this intensity. These are the [conditional rate and pair identities](../independent-inputs/location.md#2-the-atoms), with the first identity given $`\xi`$ also following by translation invariance in a component and identification by broad counts.
2. For $`Y=Y_R`$ or $`Y=Y_F`$, the complement has first intensity
   $`dg\,\alpha_{X\setminus Y}(dx)`$ given $`\xi,Y`$. Use [the real carrier argument](../mark-queries/application.md#1-applying-the-carrier-theorem) and the [finite conditional law](../finite-blocks/README.md#1-stationary-process). In either direction its component includes $`\xi`$. The formulas apply with the equivariant orderings, as in the [factor argument on extensions](../independent-inputs/directions.md#1-smaller-factors).
3. Any equivariant sublist $`A\subset X\setminus Y`$ also has first intensity $`dg\,\alpha_A(dx)`$ given $`\xi,Y`$. Indeed for each mark test the conditional measure is diffuse by domination in item 2. The conditioning is an equivariant observation, so the [diffuse part calculation](../prime-weyl/visible.md#2-a-conditional-count-measure) makes the conditional measure a multiple of Haar. Its rate is known from $`\xi`$, identifying the multiple. This is the same argument as for the [first union bound](../residue-phases/blocks.md#1-two-union-bounds).

All first intensity formulas are measure identities. Thus for any of these conditionings the expected number of intervals or other sets from $`A`$ covering a fixed test point equals $`w(A)`$ when the indicated identity holds for $`A`$. The covering set at zero in position and mark space is given by $`-g\in D_x`$. Monotone convergence extends the formulas to this test from bounded tests. The same applies to pair tests given $`\mathcal I`$, including tests determined after fixing invariant rates.

## 2. A bounded part and a small tail

For any $`\varepsilon>0`$ choose a positive integer $`d`$ and a bounded interval $`I=[-L,L]`$ with

```math
\int |dD_x\setminus(I\times K)|\,\alpha(dx)<\varepsilon.
\tag{3}
```

Here $`dD_x`$ scales both coordinates. Multiplication by $`d`$ preserves Haar volume on $`G`$. The boxes $`d^{-1}(I\times K)`$ exhaust $`G`$ by taking $`d`$ through factorials and $`L/d`$ increasing to infinity. Use integrability and monotone convergence. The process with shapes $`dD_x`$ still covers zero almost surely, by dilation invariance, and all the weights are the same. Use the rescaled shapes for each argument at this error tolerance.

Let $`\mathcal A`$ be the [residue phase observation](../residue-phases/README.md#2-conditional-bounds) including $`I`$. It contains $`\mathcal I_G`$. The probability given $`\mathcal A`$ that any point covers zero from outside $`I\times K`$ is at most $`\varepsilon`$ by [the unchanged first intensity](../residue-phases/joint.md#1-the-observation) and symmetry of this box. The same bound holds given $`\xi`$. For $`D=R,F`$ use $`U_D(I)`$ of [the site estimates](../residue-phases/README.md#1-setting-and-observations). The conditional chance of any point of $`Y_D`$ in this box given $`\mathcal A`$ is at most $`U_D(I)`$, and the estimate works also with the restricted sums for $`S,T`$. The variable $`U_R(I)`$ is a function of the real translation component, and the finite sums are functions of the finite translation component.

## 3. Each recurrent list misses

Fix $`D=R`$ or $`F`$. On every positive event of $`\mathcal I`$ the essential infimum of $`U_D(I)`$ is zero. For $`R`$ use [the simultaneous real windows theorem](../real-hulls/README.md#2-empty-windows). For $`F`$ use [the finite prediction estimate (14)](../residue-phases/joint.md#4-cases-of-small-predictions). These statements require no covering assumption.

For $`\varepsilon=1/4`$ in (3) the conditional chance of a miss by $`Y_D`$ given $`\mathcal A`$ is at least $`1-\varepsilon-U_D(I)`$. On every positive invariant event this is positive on some set of positive probability. Here we use the rescaled shapes, which also cover in the full process. Consequently the miss probability given $`\mathcal I`$ is positive almost surely. This is the only positivity input needed in [the nineteen point argument](tree.md).
