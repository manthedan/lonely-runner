# Pooling the real lists

[Theorems](README.md) · [Averaging](averaging.md) · [Transfer](transfer.md)

Use the ordered law of [Averaging §1](averaging.md#1-allowed-observations). We need [Mixed Frames, Theorem 1](../mixed-frames/README.md#2-result) for finitely many real and finite lists in their own coordinates, under the same restrictions on positive rates and ranks. Use one width $`h`$ with $`dh/h`$.

## 1. Real blocks

Pool the real indices, identifying blocks **across charts** by [Real Hulls (1)](../real-hulls/README.md#1-the-law). For spaces $`U_i,U_j`$, real evaluations $`L_i,L_j`$ and drift vectors $`u_i,u_j`$ require a rational isomorphism $`M:U_i\to U_j`$ and a nonzero real $`c`$ with

```math
L_j M=cL_i,\qquad M u_i=c u_j. \tag{7}
```

This is a measurable equivalence relation by enumeration and composition. Each real chart has the same real translation field as the original sample, with unchanged finite translations and the usual dilations. Thus (7) is invariant under translations and dilations.

Two maps in (7) agree up to rational scalar by applying [the drift theorem](../prime-ratios/maps.md) to their composition with one inverse, in just one chart. Consequently the [within-block comparison](../real-hulls/windows.md#2-comparisons-within-a-block) holds for pooled blocks. The local inclusion indices are independent of the choice of scalar, and their changes are governed by the union of the two local user lists. The real comparison is block diagonal in the physical and quotient coordinates by (7). The quotient metrics scale by the same rule outside the two real user lists. This supplies exactly the operator norm and covolume comparisons there.

## 2. The real marginal

For one representative per pooled block we verify [Mixed Frames, Real Factors](../mixed-frames/real.md), including the conclusion on subtuples. In its Lemma 1 use the joint real marginal carrying the real component data of all these lists. We use each chart on its own points, with **no** product assumption between the processes. Here is a check of the inputs of that lemma.

* On this probability the [action on modules](../real-hulls/modules.md#1-a-common-group-of-dilations) is unchanged. All indices have the same dilations. Use the union of the finite lists of users and construct frames conditionally independently as there. At any finite place the joint user list still has bounded size by summing over the finitely many indices.
* [The cost bound](../real-hulls/cost.md) holds with the same proof. Its estimates use one marginal at a time, adding the costs and failure probabilities. The common integral translation used to sample nested residues within a marginal is still available. Restrictions imposing joint data preserve all the upper estimates by domination. The [two almost sure prime inputs](../real-hulls/primes.md#1-two-inputs-in-the-original-law) likewise use one index at a time.
* The argument with conditional profiles, small neighborhoods and coding uses the displayed right actions there, their base histories and these cost bounds. It retains the real flow test and finite extra coordinates exactly as in [Real Factors §1](../mixed-frames/real.md#1-a-real-action-and-finite-coordinates). In particular the coding step conditions on a joint observation preserved by the scale changes, then bounds possible lattice values inside each fiber. It requires no common hidden location or independent samples of the different cosets. The contradiction from overlapping prime changes uses the two almost sure inputs at just one retained index.
* In [the algebra argument](../real-hulls/groups.md#2-projections-and-links), stability of the rational Lie algebra in real coordinates under the diagonal scaling follows from stationarity of the joint probability under a fixed prime. Each active projection is full by the individual drift test. Any graph between projections preserves the two shear spaces separately and gives precisely (7) between the indices, excluded by choosing different pooled blocks. The Haar measure and induction steps in Real Factors §2 thus give Lemma 1 for this joint probability.

Now [Real Factors §3](../mixed-frames/real.md#3-adding-joint-observations) applies directly, projecting back to this joint real marginal with the unscaled physical coordinates. The weight in that proof is a bounded density by projection, using independent uniform finite extra coordinates as reference. The extension may include any auxiliary data for the finite lists with the stated dilation action. In particular the conclusion permits all the invariant cuts in the product theorem.

## 3. Adding the finite lists

For each finite list take its own block representatives. Apply [the induction of Mixed Frames](../mixed-frames/product.md), precisely as in [the several-chart argument](../mixed-neighbors/measure.md#4-several-changes-of-coordinates) for its lattice assertions. The reanchoring of finite translations need not preserve any of the cells. We record what is used.

* A finite index reads its splitting and its lattice on the component for finite translations at the centered width. This is the original finite invariant field. Its diagonal actions and determinant tests use the usual dilations, unchanged on the charted process. No comparison of finite coordinates of the **points** in different charts is needed here.
* The change of basis and determinant tests for real indices and their bounded user lists are available jointly by §2. The partition by projective links uses these data and the common change of width. It can drop indices across the lists. The real-only case and the real projections of the group in §4 of that induction are handled by §2 above.
* When at least one finite index remains, the arithmetic contradiction for the existence of a nonempty active pattern uses one such index, under domination by its own marginal on compact width ranges. The contribution of the real modules uses the costs checked in §2. Full projection on each active finite index uses its own marginal hypotheses. The joint graph exclusion, determinant recording and induction on inactive indices are unchanged.

Thus on the countable invariant partition in that theorem, given the base and width, the retained ordinary lattices are independent Haar with the stated uniform laws of finite directions. The shortest lengths control all omitted indices as in its (2). One may include as base coordinates any countable family of statistics invariant in the width action outside their own finite invariant exceptional lists. This last permission concerns conditioning the lattice law. The observation field in [Averaging](averaging.md#1-allowed-observations), used for point counts, has a different definition.
