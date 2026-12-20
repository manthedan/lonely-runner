# What each real block costs

[Results](README.md) · [Conditional bounds](joint.md)

Assume a cover with $`0<a\le\ell(x)\le b<\infty`$ and $`m\le2`$ as in [the application to two recurrence tests](../independent-inputs/README.md#3-application-to-two-recurrence-tests). Use $`w(L)`$ for the contribution of an equivariant list $`L`$, meaning its invariant rate of total interval length, and let $`I=[-b/2,b/2]`$.

Split $`Y_F=S\sqcup T`$ into the [shared and separate blocks](../finite-copies/README.md#1-which-blocks-are-shared), using both orderings in the full law. Recall that $`S`$ uses blocks whose rational data can be identified across independent copies conditional on $`\mathcal I_G`$. We need the different conclusions for $`S`$ and $`T`$ in [Theorems 2 and 3 of Independent copies](../finite-copies/README.md#2-conditional-laws), with the interval $`I`$ included there. We use $`U_{F,S}`$ and $`U_{F,T}`$ for their sums in (1).

## 1. Two union bounds

For every block $`B`$ of linked real classes, including the empty choice, we claim

```math
w(Y_R\cup S)\le m-1,\qquad
w(B\cup T)\le m-1. \tag{15}
```

**All real classes with the shared list.** Put $`D=X\setminus(Y_R\cup S)`$. Its conditional intensity given $`\mathcal I_G,Y_R`$ is $`dg\,\alpha_D(dx)`$. Indeed the complement of $`Y_R`$ has this property with its own rate by [the real conditional mean](../mark-queries/application.md#1-applying-the-carrier-theorem), since the real Kronecker factor includes $`\mathcal I_G`$. This applies also in the ordered law, using the [construction on extensions](../independent-inputs/directions.md#1-smaller-factors). Thus the conditional intensity of $`D`$ is diffuse by domination. The observation field is preserved by the affine action, so apply the [diffuse part calculation](../prime-weyl/visible.md#2-a-conditional-count-measure) to $`D`$ for each mark test. Its conditional first intensity is a multiple of Haar, and broad counts identify the multiple since the rate is known.

Let $`E`$ be a miss of zero by $`Y_R`$. We have $`w(Y_R)\le1-1/1000`$ by the [separate-list bound](../independent-inputs/cover.md#3-applying-the-estimate). The component intensity therefore gives $`\Pr(E\mid\mathcal I_G)\ge1/1000`$. On this miss we must have a covering interval from $`D`$ or a point of $`S`$ in $`I\times K`$. Use the conditional mean for $`D`$ and the restricted (3) for $`S`$. Thus

```math
(1-w(D))\Pr(E\mid\mathcal I_G)
  \le \mathbb E[U_{F,S}(I)\mid\mathcal I_G].
```

If $`w(D)\le1-\epsilon`$ on a positive event, this inequality has right side at least $`\epsilon/1000`$ throughout that invariant event. The small conditional mean conclusion of Theorem 3 of Independent copies contradicts this. This proves the first inequality in (15).

**One real block with the separate list.** The observation field of Theorem 2 of Independent copies contains $`\mathcal I_G`$. Thus

```math
\operatorname*{ess\,inf}(U_{F,T}(I)\mid\mathcal I_G)=0.
```

Apply [the restricted (4) and (14)](joint.md#4-cases-of-small-predictions) to $`B,T`$. The weight of their complement must be at least one. More explicitly, if it were at most $`1-\epsilon`$ on a positive invariant event, the real prediction $`U_{R,B}`$ would be at least $`\epsilon`$ on that event, contradicting (14). This proves the second inequality in (15).

## 2. What remains

The union of $`Y_R\cup S`$ and $`B\cup T`$ is $`X\setminus Z`$ and their intersection contains $`B`$. Hence (15) implies

```math
m-z+w(B)\le 2m-2,\qquad z\ge 2-m+w(B). \tag{16}
```

This argument needs no disjointness of the two recurrence tests.

If $`Y_R`$ uses at most $`k`$ blocks, their weights sum to $`w(Y_R)`$. The separate-list bound gives $`w(Y_F)\le m-1-1/1000`$, so $`w(Y_R)\ge1+1/1000-z`$. Now (16) gives

```math
(k+1)z\ge 1+1/1000+k(2-m). \tag{17}
```

The claims are simultaneous for every component value of the number of blocks that is finite. When all finite blocks are shared the first part of (15) gives $`z\ge1`$. When all are separate and there is at most one real block the second part gives $`z\ge1`$. The case of many small real blocks in a general translation mixture remains open.
