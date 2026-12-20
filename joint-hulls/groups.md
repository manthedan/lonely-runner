# An algebraic action giving short vectors

[Symmetry](returns.md) · [Windows](windows.md)

Fix the finite initial set $`S`$ obtained in [Returns](returns.md). Use the corresponding $`I_x`$. Call a factor active if the projection of $`I_x`$ to that factor is nontrivial. The pattern is preserved under (2) for every $`d\in P`$ by (9), and some nonempty pattern has positive measure.

## 1. The rational group

Use the [smallest rational group construction](../real-hulls/groups.md#1-a-rational-group-at-a-point) with the joint representatives $`g`$ of [Action](action.md). Thus $`H`$ is the smallest rational algebraic subgroup of the product of special linear groups containing

```math
g_\ell I_{x,\ell}g_\ell^{-1}
  \qquad(\ell\in S)
```

at the indicated places, and $`\mathfrak h`$ is its rational Lie algebra. The group is measurable in representatives by enumeration and polynomial tests, and connected since the generating unipotent lines lie in the identity component. Inactive factors have trivial projection.

Under (2) one can leave $`H`$ unchanged by using the representatives obtained by the right actions (4)–(5), by the transformation of $`I_x`$. Rational left changes conjugate $`H`$. Thus

```math
A=\operatorname{Ad}(g_\infty^{-1})
\mathfrak h_{\mathbb R} \tag{13}
```

is intrinsic and invariant under (2) for $`d\in P`$, since both actions are identity at infinity.

Consider an index of the **real** family. Conditional on $`h,\theta,A`$ its ordinary lattice has Haar law by [Flows §2](flows.md#2-invariant-observations-depending-on-the-width). Here we take the marginal in that lemma by lifting the current invariant dominated law as in [Action §2](action.md#2-the-induction-assertion). The finite variables, including any dependence on the width and the auxiliary frames, can all be integrated out in that argument. The compensating real matrix at a fixed width preserves Haar.

The projection of $`\mathfrak h`$ to this index is therefore full if active. In fact for the fixed projected space $`A_i`$ in (13), its image under $`\operatorname{Ad}(g_{i,\infty})`$ is rational. There are countably many rational subspaces. A Haar lattice lifted to representatives in a measurable fundamental region has distribution absolutely continuous with respect to group Haar. The rationality assertion still holds in those representatives, since changing an integral representative changes the real matrix on the left by a determinant-one integral matrix. Thus some single image occurs on positive group measure. Its preimage is a coset of the stabilizer of $`A_i`$. A measurable subgroup of positive Haar measure is open by continuity of translations on bounded integrable tests. Since $`SL_{r_i}(\mathbb R)`$ is connected this implies $`A_i`$ is an ideal. By simplicity a nonzero projection is full, and activity supplies a nonzero local unipotent line, hence a nonzero projection.

## 2. Finite factors

For each finite-family index now consider the projected rational Lie algebra $`\mathfrak m`$, and at the fixed prime $`p`$ take

```math
\operatorname{Ad}(g_{i,p}^{-1})
\mathfrak m_{\mathbb Q_p}.
```

This space transforms under $`T`$ by conjugation by $`\operatorname{diag}(p,1,\ldots,1)`$ at every step by (5). It is almost surely invariant under this conjugation. Indeed the width-restricted law is stationary, and on iteration any subspace converges to one invariant by this diagonal matrix. In exterior coordinates retain the extreme weight of largest local norm among the nonzero components. Conjugation is scalar on each weight space. This proves the assertion on $`1\le h<q`$, and everywhere by using the dilations by powers of $`q`$, identity at $`p`$ in (5).

Consequently $`\mathfrak m`$ is full if active, by [the local algebra argument for finite frames](../finite-frames/groups.md#2-each-active-projection-is-full). Its hypotheses hold. The projection contains a nonzero local nilpotent where active. The column $`g_{i,p}e_1`$ and row $`e_1^{\mathsf T}g_{i,p}^{-1}`$ represent the physical form and drift up to inverse units, both rationally independent, and the only rational matrices preserving the column line are scalars by [the test at one place](../finite-frames/frames.md#1-a-test-at-one-place). The three weight spaces are the same as there. In particular a nontrivial unipotent radical would supply a forbidden rational fixed space, and both shear directions must occur. A commuting rational matrix must preserve the image line of a nonzero pure upper shear, hence be scalar. Complete reducibility and brackets give all shear directions and then the full algebra.

## 3. One direction of escape for every active factor

The rational Lie algebra $`\mathfrak h`$ now projects onto every active simple summand. We show it contains $`Z_0`$ whose projection to **each** active summand is nonzero and diagonalizable over $`\mathbb Q`$. There is no need to exclude graphs between lattices.

Indeed a rational subalgebra with these full projections is a direct sum of simple algebras, with each active projection an isomorphism on one summand and zero on the others. Project away the last factor and argue by induction. The kernel in that factor is an ideal, hence full or zero. In the zero case the new factor is given by a surjection from a direct sum of simple algebras, so by an isomorphism from just one, since the images are commuting ideals.

In each summand take a nonzero diagonal element of trace zero in one of its identified special linear algebras. Use their sum for $`Z_0`$. Every active image has adjoint operator diagonalizable with rational eigenvalues, by the isomorphisms. Therefore the matrix itself is diagonalizable with rational eigenvalues.
Indeed its nilpotent Jordan part has zero adjoint action, hence is scalar and zero. All eigenvalue differences are rational and the trace is zero. This also gives a rational eigenbasis.

Choose a nonzero integer row in a negative eigenspace for each active projection. Through our tuple of integral representatives, the orbit obtained by left multiplying at infinity by $`\exp(t Z_0)`$ with identity at every finite place has these ordinary lattice vectors tending to zero simultaneously as $`t\to+\infty`$, since the row vectors are multiplied by decaying exponentials before the fixed real representatives.

## 4. Conditional measures and induction

Fix a pattern of activity. As in [Real Hulls, Groups §3](../real-hulls/groups.md#3-invariant-measures), condition on the base $`h,\theta`$ and $`I_x`$. Use the conditional invariance of [Returns §1](returns.md#1-a-profile-on-finitely-many-places), project to the arithmetic quotient at $`S\cup\{\infty\}`$ using representatives integral outside $`S`$, and condition further on the finite determinants in integral representatives at $`S`$. These determinants are preserved by $`I_x`$ because it has determinant one at every place. After fixed diagonal unit changes on the right at the finite places we obtain an invariant probability on a product of spaces

```math
SL_r(\mathbb Z[1/S])\backslash
  \left(SL_r(\mathbb R)\times\prod_{\ell\in S}SL_r(\mathbb Q_\ell)\right).
```

The right changes conjugate the acting group, so the defining rational group in §1 is unchanged. The projections still give the same ordinary real lattices.

Disintegrate into ergodic measures for this fixed group generated by unipotent lines. Use the unipotent measure theorem with trivial diagonal group as in the cited step, [Einsiedler and Lindenstrauss, Theorem 5.6](https://arxiv.org/pdf/2307.04163#page=27).
The ambient group is the full product of local points of a rational product of special linear groups, and the subgroup generated before closure has the same invariance and ergodicity as its closure. As there the component through almost every point has full support on an orbit through the representative of an open finite-index subgroup of the local points of a rational algebraic group. That algebraic group contains $`H`$ by the definition in §1, since the local unipotent groups conjugated by the representative belong to it. Thus the connected real path of §3 belongs to the orbit. Inactive coordinates are constant in the ergodic component.

It follows that in almost every such ergodic component there is positive probability of all active ordinary lattices having nonzero vectors shorter than any prescribed $`\epsilon>0`$. The condition is open in the quotient since the ordinary lattice is read in a chart of representatives integral invertible at the finite places. Use the path at one typical point of the component and then full support. Thus on a positive pattern this simultaneous shortness has positive conditional probability almost surely given the base and all inactive ordinary lattices. For example, any positive set specified by these latter data still meets the shortness event in positive measure, by applying the ergodic decomposition with the base and symmetry group fixed and then integrating. This uses no measurable simultaneous choice of decompositions.

Now prove the assertion of [Action §2](action.md#2-the-induction-assertion) by induction on tuple size, for every allowed dominated invariant measure. The case with no finite factors is already proved. Otherwise by Returns there is a positive pattern with at least one active factor. On this invariant restriction the inactive projection still has the required domination. Apply induction there, and then the preceding paragraph. Thus the whole tuple has the desired conditional shortness property on this restriction.

The restrictions can exhaust the measure. Indeed any invariant remainder of positive measure admits another such piece by the same argument. Count mass on $`1\le h<q`$ and successively take a piece of at least half the supremum of available masses. This leaves a null set there, hence also on the entire width range by dilations by powers of $`q`$. Mixing over the countably many pieces gives the assertion, proving Theorem 3.
