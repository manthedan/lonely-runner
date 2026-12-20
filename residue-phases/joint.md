# Using both directions

[Results](README.md) · [Residue classes](siblings.md)

## 1. The observation

Continue to average over the random prime of [the estimates (6)](siblings.md#1-the-estimates). For any bounded $`\mathcal A`$-measurable $`B`$,

```math
\mathbb E\|P_p B-B\|_2^2\longrightarrow0, \tag{11}
```

where here the outer expectation just averages the prime. For each real generator this follows from boundedness and (6). It is exact for $`\mathcal I_F`$. The squared norm equals half the mean square change under a uniform translation by a member of $`p^{-1}K`$, by orthogonal projection. Thus the property is preserved under products of bounded variables by telescoping. Take linear combinations and use density in $`L^2`$.

It follows for any fixed $`L^2`$ variable $`H`$ that if $`P_p H`$ tends in mean absolute error to an $`\mathcal A`$-measurable $`V`$, then

```math
\mathbb E[H\mid\mathcal A]=V. \tag{12}
```

Indeed the error from replacing $`H`$ by $`P_p H`$ against any such $`B`$ tends to zero by self-adjointness and (11).

Take $`H`$ to be a count in $`W`$ testing a bounded time interval, a compact open finite cell and a mark set. Its average converges in mean square to the right side of (2) on this test. First use finite cell $`K`$ and [the variance estimate](components.md#1-ordering) on the enlarged cell of volume $`p`$, dividing the count by $`p`$. For a translate of an open subgroup of $`K`$, the same argument holds with the enlarged cell translated and the result multiplied by the volume of the original subgroup. These tests suffice by a countable determining family. This proves (2), in particular for the low-mass selections of [Components](components.md).

## 2. A single phase at a time

For the large-site indicator in a real coset, (6) and (12) give $`\mathbb E[g_i\mid\mathcal A]=u_{R,i}`$. The corresponding formula on the finite side follows by the spectrum of that coset alone. Work in an ergodic extension of the finite component with its lattice translate. The indicator is a function of this translate. Its nonconstant characters have nonzero frequencies $`\xi`$ in the [frequency space of the coset](../finite-blocks/components.md#2-the-lattice-of-one-coset). Each is preserved by $`P_p`$ if $`\xi\in pK`$, and killed otherwise.

Almost surely every nonzero element of this space has

```math
\sum_{p:\xi\in pK}1/p<\infty.
```

Indeed this holds for Haar almost every element by integration on $`K`$ and $`\sum_p p^{-2}<\infty`$. Apply [the null set theorem](../finite-siegel/README.md#1-the-two-rational-spaces). Thus every such nonconstant character is killed with probability tending to one. Approximate in $`L^2`$ on the compact quotient by sums of characters, and use bounded convergence on the component laws. This gives $`P_p g_i\to u_{F,i}`$ in mean square, also on the base since $`g_i`$ is intrinsic. Use (12) again.

An actual point in the interval in a given coset either has small mass or forces this indicator. Apply (2) to the small masses and take the countable infimum of the resulting upper bounds. Sum over indices to obtain (3). This proves Theorem 1.

## 3. A necessary inequality

Every covering interval at zero with finite label in $`K`$ has center in $`I\times K`$. Use the expected number from $`Z`$ on its precise covering test and the probabilities in (3) for the rest. Thus

```math
1\le z+U_R(I)+U_F(I)\qquad\text{almost surely}. \tag{13}
```

Now $`U_R(I)`$ is $`\mathcal I_R`$-measurable and $`U_F(I)`$ is $`\mathcal I_F`$-measurable. These fields are conditionally independent over $`\mathcal I_G`$. Indeed the orthogonal projection onto $`\mathcal I_R`$ commutes with finite translations, so carries $`\mathcal I_F`$ into the intersection, which equals $`\mathcal I_G`$. Thus in almost every full translation component the two variables are independent. Take separate essential infima in (13), using that $`z`$ is known in the component. This proves (4).

## 4. Cases of small predictions

Both (3) and (4) work for subsets of the cosets specified by their indices and invariant data. In (4) replace $`Z`$ by the complement of the two selected parts. Indeed multiply each individual bound by its selection indicator, which belongs to $`\mathcal I_G`$. All invariance conditions in the rest of this section include positive rational dilations as well as translations.

On **every** positive invariant event, for a fixed bounded interval $`I`$, we have

```math
\operatorname*{ess\,inf} U_F(I)=0,\qquad
\operatorname*{ess\,inf} U_{R,B}(I)=0 \tag{14}
```

separately. Here $`B`$ is any one specified [block of linked real classes](../prime-ratios/README.md#1-the-results), with $`U_{R,B}`$ the sum in (1) restricted to this block. One can use the first coset index in the block to specify it. Allow the empty choice.

To prove these statements, in either direction write $`p_i`$ for the probability of an actual point of the coset in $`I\times K`$ given the corresponding component. Then

```math
\tau u_{D,i}(I,\tau)\le p_i.
```

Indeed on a translate with a large site, choose one measurably. The conditional probability it is used is at least $`\tau`$. Fix any target error. On a positive invariant subevent one can truncate the list at a fixed number with total tail rate times $`|I|`$ below one third of the error. Then take a fixed $`\tau=1/n`$ so the sum of $`|I| b_i(\tau)`$ in the finite list is below another third on a further positive invariant subevent. These choices use the rate properties in [Components](components.md). Thus it suffices to make all the finitely many $`p_i`$ arbitrarily small at once there.

For the finite side this is [the simultaneous empty window theorem](../finite-frames/README.md#2-consequences). For the real side use the [common short vector argument](../prime-ratios/coverage.md#4-a-common-short-vector) on the cosets in the one block. More explicitly, cut to a fixed list of present indices, fixed pattern of classes, lower rate thresholds and fixed dimension, on a set of positive probability. The linked argument chooses hidden boxes capturing all but a prescribed typical-point probability $`\gamma`$ for each coset. On a positive set a common short vector yields, for any fixed $`J`$, at least $`J`$ candidates in a uniformly bounded enlargement whenever there is an actual point in the original box with time in $`I`$. Hence $`p_i\le |I|c_i\gamma+C/J`$, with $`C`$ independent of $`J`$. Take $`\gamma`$ small, then $`J`$ large.

For clarity on the added restrictions, the pair identity used there allows an additional invariant event. Its indicator is unchanged on each retained pair under projection. The upper bounds on densities and on second moments still hold up to the conditioning constant. The broad counts identifying the density have the original prescribed rates after conditioning, by the component rate formula. This also works on the full ordered extension, where the projections use dilations and finite translations. Alternatively condition first on the invariant event, using the [conditional product pair calculation](../independent-inputs/location.md#2-the-atoms), and run the argument on the resulting marked law. The short vector construction uses no covering assumption.

For example, suppose $`U_F`$ has conditional essential infimum zero given $`\mathcal I_G`$ almost surely. For each block $`B`$, the weight of $`X\setminus(B\cup Y_F)`$ is then at least one almost surely. Indeed if this weight were at most $`1-\epsilon`$ on a positive invariant event, the restricted (4) would imply $`U_{R,B}\ge\epsilon`$ there, contrary to (14). In particular $`z\ge1`$ when there is just one real block under this hypothesis. Interchanging the directions shows that $`z\ge1`$ whenever $`U_R`$ has conditional essential infimum zero given $`\mathcal I_G`$. Neither conditional vanishing follows just from (14).
