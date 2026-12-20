# Dilation and the Fourier span

[Results](README.md) · [Local test](local.md) · [Uniqueness](lines.md)

## 1. Passage to the real directions

On the event in component space where the [set of isomorphisms](lines.md#2-passing-to-almost-every-component) is nonempty, choose one member measurably and use its real extension $`M`$. This event is invariant under each integer dilation. The projective class of $`M`$ is unique there and hence is unchanged by those dilations. The ranks are equal, say $`r`$.

For each coset let

```math
B_i=\{v: |L_i v|\le 1,\ \bar v\in K_{i,\infty}\},
  \qquad \bar v=v+\mathbb R u_i,
```

the unit ball in its real direction space. Define

```math
d_M=\left(\frac{\operatorname{vol}(M B_1)}
{\operatorname{vol}(B_2)}\right)^{1/r}
```

using any common Lebesgue measure on the target.

Consider the two quantities

```math
\frac{\|\overline{Mu_1}\|_{K_{2,\infty}}}{d_M},
  \qquad  \frac{\sup_{v\in B_1,\ L_1v=0}|L_2 Mv|}{d_M}.
```

Both are functions of the projective class. Extend them by zero where the set is empty. In the change $`\omega\mapsto D_q\omega`$, outside the exceptions to (8), the two real bodies of the quotients scale by $`q`$. We may compute both quantities using the same map. Each ball volume has then scaled by $`q^{r-1}`$ since only the quotient scales, and $`d_M`$ is unchanged. Thus the two quantities are multiplied respectively by $`1/q`$ and $`q`$.

Since the two marginals have the same law, the exceptions have vanishing probability and $`q`$ tends to infinity, the first quantity vanishes almost surely by convergence to zero in probability. The second does as well by reversing the comparison. We have $`Mu_1=c u_2`$ with $`c\ne0`$, and $`L_2M`$ vanishes on the kernel of $`L_1`$. Evaluating at $`u_1`$ gives (1). All scalar multiples satisfy the same conclusion with the corresponding scaling of $`c`$. This proves Theorem 1 by absolute continuity of the pair component marginal.

## 2. Subspaces on a singular interaction

For [Theorem 2](README.md#2-results) use the event in the data where $`\alpha_S(z)=\tau_{S,z}(G_S)>0`$. It is preserved, and the measure $`\tau_{S,z}`$ transports under the changes by the phase scalings up to translations. In fact the conditional phases transform jointly by [the branch argument](../phase-joint/tests.md#1-transport-with-additional-observations). The argument there for positive rational ratios includes every single residue projection, by taking the enlargement factor equal to one. Apply uniqueness of the [joint decomposition](../phase-joint/mixture.md#3-uniqueness).

For each $`i\in S`$ any preserved rational subspace in $`U_i^*`$ is zero or full almost everywhere on this event. Here are details for using [the one-phase subspace result](../phase-spans/lattice.md#4-invariant-rational-subspaces) with conditioning. In the pair law disclose the phases with indices in $`S\setminus\{i\}`$. By [the smallest-set argument](../phase-joint/mixture.md#2-the-restricted-laws), on the interaction $`S`$ the conditional singular event for $`i`$ given those phases occurs. Indeed $`B_S`$ occurs and $`B_{S\setminus\{i\}}`$ does not. Work on the whole conditional singular event for this order.

In that proof the use of singularity was to transfer ordinary estimates at one prime to a prime sampled with its agreement weight. With the other phases disclosed, use the [conditional agreement test](../phase-joint/tests.md#2-the-agreement-test). Its bound (5) is uniform in the disclosed phases, so integrating against ordinary product Haar gives exactly the same cost in the [rare choices argument](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum). The joint law at residual first points is absolutely continuous over this product Haar with ordinary components and labels. Hence the mean conclusion there holds on the conditional singular event. The [weighted prime experiment](../phase-spans/lattice.md#2-the-pair-experiment) transports this event separately by the conditional kernel identity. The rest uses only the component lattices, the resulting good comparisons at both ends and the marginal controls. Thus a proper nonzero preserved subspace is excluded on that event. We can extend our choice by the zero space off $`\{\alpha_S>0\}`$. The conclusion on the interaction follows and hence holds on the indicated data by positivity of its conditional mass.

Now let $`V_z\subseteq\bigoplus_{i\in S}U_i^*`$ be a preserved rational subspace projecting onto every summand. We claim it is the whole direct sum. If this fails, restrict to a preserved event with one fixed smallest set of indices where its projection fails to be full. Such a set $`J`$ has at least two members. Take the annihilator of that projection inside $`\bigoplus_{i\in J} U_i`$. It is nonzero and projects injectively onto each $`U_i`$, since otherwise a nonzero member would witness failure already on a proper subset of $`J`$. Its image in each $`U_i`$ is full by the preceding subspace result applied to the annihilator of this image. Two of these projections now give a preserved rational isomorphism of distinct blocks, contradicting Theorem 1. This proves the claim.

## 3. The frequency neighborhoods

Take positive rational $`b`$ and an open box $`D\subset\mathbb R^S`$ with rational endpoints. Span over $`\mathbb Q`$ the rows with full support in $`S`$ satisfying

```math
|\widehat{\tau_{S,z}}(w)|>b,\qquad
(s w_i u_i)_{i\in S}\in D.
```

The resulting subspace is preserved. Under projection at $`p`$, the qualifying rows are multiplied by $`p`$ since the phase is divided by $`p`$ up to translation, the coefficient magnitudes stay the same and the real gap is divided by $`p`$. If the list is nonempty, the subspace projects nontrivially onto every summand, so those projections are full by §2 and the span itself is full. Apply this simultaneously to the countable family of choices.

Every nonconstant character of nonzero coefficient for $`\tau_{S,z}`$ has full support by its proper projections being multiples of product Haar. Also $`s\ne0`$ almost everywhere by the factorial pair law. For the indicated row in (2) take $`b`$ sufficiently close to its coefficient magnitude from below and a sufficiently small box about its vector of frequencies times $`s`$. Selecting a basis from the spanning list proves Theorem 2.
