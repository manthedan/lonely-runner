# The weight outside both recurrent lists

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary covering model, some points have a real displacement that repeats, some have a repeated displacement in the finite adèles, and some have neither. At mean coverage two, the last points must contribute at least **0.5005** to the mean. This holds for any number of recurrence blocks and arbitrary mixtures of translation components. We also allow the set covered by a point to have any measurable shape of finite mean volume.

## 1. Coverings

Use the [stationary process and ordered lists](../residue-phases/README.md#1-setting-and-observations) on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad K=\widehat{\mathbb Z},
  \qquad |[0,1]\times K|=1.
```

Thus the simple marked point process $`X`$ has finite positive intensity $`dg\,\alpha(dx)`$ with this Haar normalization, product ordered factorial pair intensity on positions and marks, and law invariant under translations and simultaneous positive rational dilations. The mark $`x`$ travels unchanged with each point. Write $`Y_R,Y_F`$ for the lists of actual points with [recurrent real and finite displacements](../independent-inputs/README.md#3-application-to-two-recurrence-tests), respectively. Recurrence tests for an atom in the displacement measure within a translation component for the indicated direction. Set

```math
Z=X\setminus(Y_R\cup Y_F),\qquad H=Y_R\cap Y_F.
```

The intersection is also the list with a [recurrent exact displacement](../joint-gaps/README.md#1-the-three-recurrence-tests) in the full group.

Take a jointly Borel family of sets $`D_x\subset G`$. A point at $`g`$ with mark $`x`$ covers $`g+D_x`$. Suppose

```math
\Pr\{0\text{ is covered}\}=1,\qquad m=\int |D_x|\,\alpha(dx)\le 2.
```

For example take $`D_x=[-\ell(x)/2,\ell(x)/2]\times K`$, allowing arbitrarily long or short intervals. We require no shape condition, common center, or bounded union. By stationarity our covering condition is equivalent to covering Haar almost every point almost surely.

For an equivariant sublist $`A`$ with invariant mark rate $`\alpha_A`$ write

```math
w(A)=\int |D_x|\,\alpha_A(dx),\qquad z=w(Z).
```

These weights may be random, with $`w(X)=m`$. Invariance of a rate refers to all translations and positive rational dilations.

## 2. Bounds

Split $`Y_F=S\sqcup T`$ into the [shared and separate lists](../finite-copies/README.md#1-which-blocks-are-shared). A shared finite block is identified by its rational data across independent samples from the same full translation component.

**Theorem 1.** Almost surely

```math
\begin{aligned}
  w(Y_R),\ w(Y_F)&\le m-1.001,\\
  w(Y_R\cup S),\ w(Y_R\cup T)&\le m-1.
\end{aligned}
\tag{1}
```

In particular,

```math
\begin{aligned}
  z&\ge 1-\min\big\{w(S\setminus Y_R),w(T\setminus Y_R)\big\},\\
  z&\ge 2-m+w(Y_R),\\
  z&\ge\frac{3.001-m+w(H)}{2}.
\end{aligned}
\tag{2}
```

For the algebra, the two complements in the second line of (1) are $`Z\sqcup(T\setminus Y_R)`$ and $`Z\sqcup(S\setminus Y_R)`$. Their weights are at least one and sum to $`m+z-w(Y_R)`$. Also $`w(Y_R)=m-z+w(H)-w(Y_F)\ge1.001-z+w(H)`$. This proves (2).

For bounded intervals with lengths bounded away from zero, the [previous lower bound](../residue-phases/README.md#3-a-lower-bound-for-general-mixtures) at $`m=2`$ was $`1.001/(k+1)`$ with at most $`k`$ real blocks, in addition to the bound $`0.002`$ for unrestricted mixtures. The removal of $`k`$ uses the [joint real lattice theorem](../real-hulls/README.md#2-empty-windows). This is a result about a limiting model. It leaves the unrestricted single-grid question open.

## 3. Argument and checks

* [Conditional counts](counts.md) gives the individual miss tests and handles noncompact sets.
* [Nineteen translates](tree.md) proves the strict loss in the first line of (1) for arbitrary measurable shapes.
* [Combining the lists](together.md) proves the second line.
* [Exact finite tests](checks.md) illustrate the inequalities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
