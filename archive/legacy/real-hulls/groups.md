# From a symmetry to product Haar

[Large primes](primes.md) · [Windows](windows.md)

Fix any finite initial set $`S`$. Use [the group $`I_x`$](profiles.md#2-stabilizers) for that set. Call a factor active if the projection of $`I_x`$ to it is nontrivial. These designations are invariant under (3).

## 1. A rational group at a point

At any representative $`g`$ of the lattice tuple, let $`H`$ be the smallest rational algebraic subgroup of $`\prod_i SL_{r_i}`$ containing the local groups

```math
g_v I_{x,v} g_v^{-1},\qquad v\in S\cup\{\infty\}.
```

Here $`I_{x,v}`$ is the projection at $`v`$. The full group is a product over the places since it is generated topologically by local lines. Take the intersection of the rational algebraic subgroups with the indicated property. This choice is measurable in representatives, for the groups can be enumerated by finite lists of rational polynomials, a finite intersection suffices by the ascending chain condition on ideals, and inclusion can be tested on countable dense sets. The subgroup is connected, since each algebraic unipotent line lies in the algebraic identity component, which is defined over $`\mathbb Q`$. Inactive projections are trivial.

Write $`\mathfrak h`$ for its rational Lie algebra. Consider the real subspace

```math
\operatorname{Ad}(g_\infty^{-1})\mathfrak h_\mathbb R.
\tag{13}
```

A representative change conjugates the defining rational group by a rational matrix, so (13) is intrinsic. Under $`T_p`$ one may use the representative $`g a_p`$. The rational subgroup stays the same by (5)–(6), and (13) transforms by conjugation by $`a_{p,\infty}^{-1}`$. Stationarity therefore forces (13) to be stable under this conjugation. Indeed in exterior coordinates a largest weight with nonzero component dominates all smaller weights on iteration. Its space is an eigenspace, so the limits are invariant subspaces. The distribution is unchanged on iteration.
## 2. Projections and links

We give the algebra argument for (13), as in [the local proof for finite displacements](../finite-frames/groups.md#2-each-active-projection-is-full). In an active factor of rank $`r`$, the rational projected group contains a nonzero local nilpotent in its Lie algebra $`\mathfrak m`$. On columns the distinguished real line is that of $`g_\infty e_1`$, and the complementary hyperplane is the kernel of $`u_0=e_1^{\mathsf T}g_\infty^{-1}`$. Both the column and row have rationally independent coordinates by the physical embedding and the drift property. The only rational matrix satisfying $`u_0 M=c u_0`$ is scalar by [the real drift map theorem](../prime-ratios/maps.md).

The group is reductive. Otherwise the unipotent radical has a nonzero proper rational fixed space on columns by triangularization and descent. Its realification is preserved by the real normalizer of the Lie algebra, since the radical is characteristic. By (13) it must contain the distinguished line or lie in the complementary hyperplane, both impossible.

In the real frame, $`\mathfrak m_\mathbb R`$ splits under the three weights on matrices, the two off-diagonal blocks and the diagonal blocks together. If it is entirely block diagonal each rational element preserves the drift row line and so is scalar, hence zero by trace. If just one off-diagonal block occurs, it is an abelian ideal consisting of nilpotent matrices, contrary to reductivity and semisimplicity of the center's action. Thus both occur.

In particular a pure nonzero lower-left block belongs to the algebra. Its kernel is the complementary hyperplane. Every rational matrix commuting with the algebra preserves this kernel and is therefore scalar. The same holds over $`\mathbb R`$ by extension of the linear equations for commutation. By complete reducibility, the representation on real columns is irreducible. The span of the first axis and all lower-left directions is invariant by brackets with the diagonal blocks and by the two shear parts. Hence all lower-left directions occur. The dual argument gives all upper-right directions, so the brackets give the full $`\mathfrak{sl}_r`$.
A rational subalgebra projecting fully to each simple summand is the direct sum unless some two projections are related by a rational Lie isomorphism. This follows by projecting off one factor and induction. The kernel is full or zero in that last factor, and a surjection from a direct sum onto a simple Lie algebra uses just one summand.

Such an isomorphism would involve equal ranks. In the real frames (13) requires it to preserve both shear spaces separately since their weights are distinct and the same across factors. As in [the graph calculation](../finite-frames/groups.md#3-excluding-graphs-between-active-factors), on columns and rows it has the forms $`v\mapsto Bv`$ and $`a\mapsto a B^{-1}`$ by the Killing form. Thus it is conjugation by $`\operatorname{diag}(1,B)`$ in real frames. In the rational bases, the intertwining equations have a one-dimensional space of solutions, generated by a rational invertible $`T`$ with

```math
T=c\,g_{j,\infty}\operatorname{diag}(1,B)
g_{i,\infty}^{-1}
```

for a nonzero real $`c`$. On rational rows the map $`v\mapsto vT^{-1}`$ then satisfies both equations (1) with the same multiplier. Indeed in normalized real frames it acts by $`c^{-1}\operatorname{diag}(1,B^{-1})`$ and undoing determinant normalization multiplies the whole action by one scalar. This contradicts distinct blocks.

It follows that $`H`$ is exactly the product on the active factors, by connectedness.
## 3. Invariant measures

By Lemma 2 in Profiles condition on the entire base $`\theta`$ and on $`I_x`$. Project the lattice variables to the ordinary and $`S`$ coordinates using integral representatives. More explicitly, the quotient now uses $`GL_{r_i}^+(\mathbb Z[1/S])`$ on the left with the same determinant normalization at infinity. This projection is well defined using representatives integral outside $`S`$. It intertwines the right action of $`I_x`$.

On this quotient retain the finite determinants in integral representatives. They are well defined since such representatives differ by integral determinant-one matrices. They are fixed by $`I_x`$, since its generators have determinant one and one can return to integral representatives after such an action by a determinant-one rational matrix. For the latter assertion the local integrality conditions specify a rational lattice of covolume one by their indices, giving a positive basis of determinant one. Condition further on these determinants. Multiply on the right at the finite places by fixed diagonal unit matrices to give determinant one, conjugating $`I_x`$ accordingly. This does not change the defining rational group in §1. We have now reached the product of the spaces

```math
SL_r(\mathbb Z[1/S])\backslash
  \left(SL_r(\mathbb R)\times\prod_{\ell\in S}SL_r(\mathbb Q_\ell)\right).
```

Disintegrate the resulting invariant probability into ergodic components of its fixed unipotent-generated group. Use [Einsiedler and Lindenstrauss, Theorem 5.6](https://arxiv.org/pdf/2307.04163#page=27), exactly as in [the unipotent measure step for finite blocks](../finite-frames/groups.md#1-unipotent-measures). The ambient rational group is a product of special linear groups with all its local points at the indicated places, the lattice is arithmetic, the group of invariance is generated topologically by local algebraic one-parameter unipotent groups, and the diagonal group can be trivial by [Definition 1.2](https://arxiv.org/pdf/2307.04163#page=2).
One may apply the theorem to the subgroup generated by the lines before taking its closure, since invariance and ergodicity are unchanged by that closure. The component through almost every point is Haar on the closed orbit through it of a group containing the acting group. In the coordinates of §1, before conjugating by the representative, the orbit group is an open finite-index subgroup of the local points of a rational algebraic subgroup. The latter therefore contains $`H`$. It is trivial on inactive factors, whose coordinates are constant by ergodicity and where the arithmetic stabilizers are discrete. Thus the component gives product Haar on the active factors, with all inactive points fixed. Here the open finite-index subgroup on the active factors is full, since a finite-index subgroup contains the divisible additive groups of elementary unipotents, which generate the special linear groups.

Project to the real lattices. The active coordinates have product Haar law independent of the base and the inactive real coordinates under the restriction to any given active pattern of positive probability. Indeed the arithmetic Haar measure projects to real Haar by invariance under the real group. The preceding disintegrations are applied to conditional probabilities with the indicated parameters fixed. Their conclusions are product integral identities on countable determining classes, so no simultaneous choice of ergodic decompositions at uncountably many parameters is needed.

## 4. Conclusion

Prove the conditional product assertion by induction on the number of factors in any subtuple, for all the dominated laws under consideration, starting with the empty tuple. On any invariant event of positive probability one can normalize and repeat the entire argument for this restricted law. By [the large-prime argument](primes.md#3-stabilizing-an-algebraic-line) some finite $`S`$ then has a nonempty active pattern on a further positive invariant event. On that event the active factors have the product law in §3. The remaining factors together with the base have an invariant law with the required domination. Apply induction there. Thus on this further event all real lattices have product Haar law conditional on the base.

Disjoint such events exhaust up to null sets. For example, successively take one event of at least half the supremum of available positive masses in the remainder. Any remaining positive invariant event at the end would still admit such a piece, which is impossible as the masses chosen tend to zero. Mixing the product identities over that countable partition gives the same identities under the original law. This proves Theorem 1.
