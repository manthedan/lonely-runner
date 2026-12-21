# Independent copies and finite displacement lattices

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A stationary point process can have different components for translations in the finite adèles and for the full group of translations. Lattices describing recurrent finite displacements can sometimes be identified across an entire full component. For the remaining lattices we give a conditional product Haar law, even after observing the probabilities of encountering sites in all the identified cosets.

## 1. Which blocks are shared?

Use the [stationary process](../finite-blocks/README.md#1-stationary-process) on $`G=\mathbb R\times F`$ with $`F=\mathbb A_f`$, the finite adèles, and $`K=\widehat{\mathbb Z}`$ of volume one. The law is stationary under translations and invariant under simultaneous positive rational dilations $`D_q`$. The intensity is $`c\,ds\,dz`$ with $`0<c<\infty`$, and the factorial pair intensity is its product square. Extra marks are allowed. Work with the [ordered cosets](../finite-blocks/components.md#1-rates-and-ordering) for recurrent finite displacements. The components below are those of this extension, which can also carry other equivariant markings.

Write $`\omega`$ for the component for translations of $`F`$ and $`\xi`$ for the component for translations of $`G`$. Thus $`\xi`$ is a function of $`\omega`$. We use [the block convention](../finite-frames/README.md#1-a-product-law). At a positive index $`i`$ the coset has rate $`c_i`$, rational displacement space $`U_i\subset F`$ and drift $`u_i\in U_i\otimes F`$.

Two indices are linked when there are a rational linear isomorphism $`M:U_i\to U_j`$ and a finite idèle $`b`$ such that

```math
Mv=bv\quad(v\in U_i),\qquad M u_i=b u_j. \tag{1}
```

Here an idèle has its multiplicative inverse in $`F`$. Blocks are the equivalence classes of linkage.

Given $`\xi`$, take two independent copies of the ordered process. We can test (1) also between the copies. Call a block **shared** if an index of the block in the first copy is almost surely linked to the same index in the second copy. Call the other blocks **separate**. We prove the following facts in [Copies](copies.md).

* Membership in a block, its indices, dimensions and the shared or separate designation are fixed given $`\xi`$. Here membership refers to the partition of the indices. All linkage tests between independent copies have conditional probability zero or one.
* A shared index has exactly the same space and drift in both copies. Its space and drift admit measurable representatives given $`\xi`$, including a choice of basis. Separate blocks in one copy are almost surely unlinked to all blocks of the other.

## 2. Conditional laws

In component $`\omega`$ each coset has a [lattice of candidates](../finite-blocks/components.md#2-the-lattice-of-one-coset) with a uniform translation. A candidate has a prescribed finite position and, if assigned positive mass, a prescribed time. Its mass $`w_i\in[0,1]`$ is the conditional probability of use given this translate. We recall the formulas in [Probabilities](probabilities.md).

For a bounded interval $`I`$ and $`0<\tau\le1`$ write $`u_{F,i}(I,\tau)`$ for the probability, in this component, of any candidate of mass at least $`\tau`$ in $`I\times K`$. Write $`b_i(\tau)`$ for the rate per unit $`G`$ volume of actual points with mass below $`\tau`$. For any sublist of indices $`D`$ put

```math
U_{F,D}(I)=\sum_{i\in D}\inf_{n\ge1}
  \left(u_{F,i}(I,1/n)+|I|b_i(1/n)\right). \tag{2}
```

Use positive integers $`n`$ and take zero for absent indices. Write $`U_F`$ without a subscript list for the whole sum. Denote the shared and separate lists by $`S,T`$. Let $`\mathcal H`$ be the observation of $`\xi`$ and all $`u_{F,i}(I,1/n)`$ for shared indices, including every bounded interval with rational endpoints. Any prescribed countable family of other bounded intervals can be included.

**Theorem 1.** Choose a finite list of indices from distinct separate blocks, specified by the block pattern with dimensions fixed. For almost every width $`h>0`$ the normalized real lattices and finite splittings of [the frame theorem](../finite-frames/README.md#1-a-product-law) at that width have product Haar law conditional on $`\mathcal H`$. This allows any further positive restriction invariant under

```math
(\omega,h)\mapsto(D_q\omega,qh),
  \qquad q\in\mathbb Q_{>0}. \tag{3}
```

Here and below we use the centered windows $`[-h/2,h/2)`$ for the frames. We can alternatively use the windows $`[0,h)`$.

**Theorem 2.** For any fixed bounded interval $`I`$ included among the observations, almost surely

```math
\begin{aligned}
  \operatorname*{ess\,inf}\big(U_{F,T}(I)\mid\mathcal H\big)&=0,\\
  \operatorname*{ess\,inf}\big(U_F(I)\mid\xi\big)
  &=\operatorname*{ess\,inf}\big(U_{F,S}(I)\mid\xi\big).
\end{aligned} \tag{4}
```

In particular the first infimum in the second line vanishes within almost every full translation component having only separate blocks.

**Theorem 3.** On every positive-probability set of full translation components invariant under all positive rational dilations, for every $`\epsilon>0`$ there is a positive-probability subset on which

```math
\mathbb E[U_{F,S}(I)\mid\xi]<\epsilon. \tag{5}
```

The two results distinguish the order of conditioning. For the separate blocks one gets small values somewhere within almost every full component. For shared blocks one gets a small conditional **mean** in a positive set of full components.

## 3. Proof

1. [Copies](copies.md) proves the dichotomy in §1 and extends the frame theorem to lists from several copies.
2. [Probabilities](probabilities.md) recalls the formulas and records all observations of the shared blocks in coordinates supplied by one additional copy.
3. [Conditional distributions](conditional.md) uses two more copies and a second moment to prove Theorem 1.
4. [Small probabilities](small.md) uses simultaneous short vectors and obtains (4) and (5).

## 4. Checks

With Python 3.10 or later and assertions enabled run [the finite diagnostics](check.py).

~~~sh
python3 -IB check.py
~~~

The checks use 125 multipliers, 625 rational rescalings and 15,625 product tests with 25 constant cases. In 4,096 conditional tests there are 520 vanishing second moments and 488 cancellations hidden by unconditioned averaging. Uniform translate counts give 48,906 meetings with 67,716 sites in 11,988 tests. The short vector bound has 1,188 enlargements with 10,942 meetings and 111 sharp cases. The script also checks 192 conditional minima and 384 reference bounds. These are finite calculations independent of the proofs about conditional laws on lattices.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
