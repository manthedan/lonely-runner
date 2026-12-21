# Nineteen tests without an interval assumption

[Statement](README.md) · [Conditional counts](counts.md)

Fix $`Y=Y_R`$ or $`Y_F`$ and let $`B=X\setminus Y`$. Use the scaled covering shapes from [the positivity argument](counts.md#3-each-recurrent-list-misses), denoted here by $`D_x`$. Condition throughout on $`\mathcal I`$, so the rates are fixed. Write $`r>0`$ for the probability of a miss by $`Y`$ at zero. The mean number from $`B`$ is unchanged on such a miss, giving $`w(B)\ge1`$. Put

```math
e=w(B)-1,\qquad w(Y)=m-1-e\le 1-e.
```

The [interval proof](../independent-inputs/cover.md#1-a-general-estimate) uses consecutive multiples of one displacement. For general shapes the expected number that change membership may oscillate. We choose a tree of test positions.

## 1. Two test positions

For either list $`A`$ define

```math
d_A(t)=\frac12\int |D_x\triangle (D_x+(t,0))|\,\alpha_A(dx).
```

This is symmetric and subadditive by translation invariance and the triangle inequality. It is continuous by continuity of translations in $`L^1`$ and dominated convergence, starts at zero and tends to $`w(A)`$ as $`|t|\to\infty`$. For the last claim approximate each finite-volume set by a bounded one and again use dominated convergence.

For the two test positions $`(0,0),(t,0)`$ let $`L,R`$ count the members covering just the first and just the second, respectively. Write $`X_0,X_t`$ for the full counts from $`A`$. By the conditional intensities, product factorial pairs and disjoint tests,

```math
\mathbb EL=\mathbb ER=d_A(t),\qquad \mathbb E LR=d_A(t)^2.
```

The deterministic inequality

```math
L\le LR+(X_0-1)_+ +1_{\{X_t=0\}}
```

holds since when $`R=0`$ and $`X_t>0`$ at least one member covers both.

Apply this to $`Y`$. We have $`\mathbb E(X_0-1)_+=w(Y)-1+r`$. Taking $`d_Y(t)=1/2`$ gives

```math
r\ge 1/8+e/2. \tag{4}
```

If $`w(Y)=1/2`$ take the limit, and if $`w(Y)<1/2`$ use $`r\ge1-w(Y)`$ and $`e\le 1-w(Y)`$.

Apply the inequality now to $`B`$, writing $`d=d_B`$. On the event $`E`$ that $`Y`$ misses both positions, $`X_0,X_t\ge1`$. Take expectations against $`1_E`$, using [item 2](counts.md#1-first-intensities) for the linear terms and the unconditional bound in this component for the product. Thus

```math
(d(t)-e)\Pr(E)\le d(t)^2. \tag{5}
```

All formulas hold for each pair of real test positions in the conditional law. One way to avoid any exceptional-set issue is first to take rational times, using stationarity and almost sure coverage at those countably many points. The counts are continuous in mean under changes of the test positions by the symmetric difference formula. Thus the miss probabilities, including the joint probabilities, extend continuously and the inequalities hold for all real times. Here conditioning is on the common invariant field, which preserves stationarity.

## 2. A tree of displacements

Assume $`0\le e<1/1000`$. Take $`e<\delta<1/1000`$ and $`u=5/4`$. Starting from zero we choose nineteen real times with

```math
d(t_i-t_j)\ge u\delta\qquad(i\ne j).
```

Each new time can be chosen with equality to one earlier time. Indeed the continuous function $`t\mapsto\min_j d(t-t_j)`$ over the earlier times is zero at the last chosen one and tends to $`1+e`$ at infinity. Join the new time to an earlier one attaining equality. This makes a tree. By subadditivity, for a pair at tree distance $`k`$,

```math
u\delta\le d(t_i-t_j)\le ku\delta.
```

With $`f(x)=x^2/(x-1)`$ for $`x>1`$ put $`h_k=\max(f(u),f(ku))`$. The function $`f`$ is convex, so $`h_k`$ bounds it throughout $`[u,ku]`$. In particular $`h_k`$ is nondecreasing. By (5) the joint miss probability is at most $`\delta h_k`$.

On any tree of $`n`$ vertices the sum of $`h_k`$ over unordered pairs is at most $`\sum_{k=1}^{n-1}(n-k)h_k`$. To see this, remove a leaf. The sorted distances from that leaf to the other vertices are bounded termwise by $`1,\ldots,n-1`$ since a path to a farthest vertex includes every intermediate distance. Induct on $`n`$.

Let $`M`$ be the number of our positions missed by $`Y`$. The integer inequality $`\binom M2\ge2M-3`$, (4) and the tree bound give

```math
\frac74+19e\le 38r-3\le\mathbb E\binom M2
  \le\delta\sum_{k=1}^{18}(19-k)h_k < 1755\delta.
```

For the last comparison $`h_k=25/4`$ through $`k=4`$, and thereafter $`h_k=25k^2/(4(5k-4))`$. The [finite check](checks.md) evaluates the rational sum. Letting $`\delta\downarrow e`$ gives $`7/4\le1736e`$, impossible. This proves the first line of [Theorem 1](README.md#2-bounds).
