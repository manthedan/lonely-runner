# Frequency spaces and conditional intensity

[Results](README.md) · [Local contraction](contraction.md) · [Coverage](cover.md)

## 1. Linear dependence

In [the ordered law](components.md#1-rates-and-ordering) all the spaces $`V_i=U_i^*u_i`$ are preserved. Each is rationally isomorphic to $`U_i^*`$ by evaluation. Suppose a finite list of cosets has a relation across blocks, with the sums contributed by the individual blocks not all zero, on a component event of positive probability. Use a list with a minimal number of terms in such a relation, and fix the block pattern and indices on an event of positive probability. Then every proper sublist forms a direct sum. Indeed, the relation space on a shorter sublist would have zero sums within blocks. Its projection at any index occurring nontrivially would be the full dual by [Lemma 2](contraction.md#2-no-proper-preserved-subspace), since this is a preserved subspace. One could thus subtract a relation there cancelling that entire coordinate while keeping the sums within blocks, contrary to minimality. Use the space of relations

```math
R=\{(a_i)\in\bigoplus_i U_i^*:\ \sum_i a_i u_i=0\}.
```

This space and its coordinate projections are measurable, by testing the equalities on countably many rational vectors in measurable bases. They are preserved. Each projection on $`R`$ is injective by minimality, with nonzero image. Thus [Lemma 2](contraction.md#2-no-proper-preserved-subspace) makes each projection an isomorphism onto the full corresponding dual.

We check the additional assertion of Theorem 1 separately. Suppose two of the spaces coincide. For such indices $`i,j`$ there is a unique rational isomorphism $`M:U_i\to U_j`$ with $`M u_i=u_j`$, obtained by transposing the identification $`U_j^*\to U_i^*`$ by equal frequencies. Take the local form

```math
B_p=\lambda_{j,p} M-\lambda_{i,p}.
```

This kills $`u_{i,p}`$. If nonzero, its restriction to $`\ker\lambda_{i,p}`$ is onto $`\mathbb Q_p`$ since $`\lambda_{i,p}u_{i,p}=1`$. Apply [Lemma 1](contraction.md#1-a-local-translation-test) to this form with $`e=1`$. It vanishes almost surely, simultaneously for all $`p`$. Therefore $`M`$ is the identity on the actual physical elements of $`U_i\subset F`$. This gives $`U_i=U_j`$ and $`u_i=u_j`$, as asserted.

Return to the minimal relation across blocks, choose index $`1`$ and transpose the maps from $`U_1^*`$ to $`U_i^*`$ specifying the other rows of a relation. This gives rational isomorphisms $`M_i:U_i\to U_1`$ with

```math
u_1+\sum_{i\ne1}M_i u_i=0. \tag{9}
```

We will use the following consequence of Lemma 1.

**Lemma 3.** Every preserved rational isomorphism $`M:U_i\to U_j`$ is multiplication by a finite idèle $`d`$ in physical coordinates and satisfies $`M u_i=d u_j`$.

In fact $`\lambda_{j,p} M`$ is a nonzero local form. By Lemma 1 with $`e=1`$ it must vanish on $`\ker\lambda_{i,p}`$. Hence

```math
\lambda_{j,p}M=d_p\lambda_{i,p},\qquad
d_p=\lambda_{j,p}M u_{i,p}\ne0.
```

The scalars give $`d=\lambda_j M u_i\in F`$, and the analogous formula with $`M^{-1}`$ gives $`d^{-1}\in F`$. In particular $`Mv=dv`$ for actual rational vectors. Finally $`e_p=M u_{i,p}-d_p u_{j,p}`$ belongs to $`\ker\lambda_{j,p}`$. If this preserved vector were nonzero on a set of positive probability, use Lemma 1 at coset $`j`$ with $`E=\ker\lambda_{j,p}`$, $`B=P_{j,p}`$ and $`e=e_p`$. The restriction of $`B`$ to $`E`$ is its identity, impossible. This proves Lemma 3.

In particular the block condition is measurable by enumeration of rational isomorphisms in bases and testing the equalities with $`d=\lambda_j M u_i`$. The isomorphisms in (9) are preserved by their uniqueness, so Lemma 3 puts all indices of the relation in one block. This is a contradiction, proving Theorem 1. Countable sums here mean the algebraic sums of the spaces.

## 2. A factor for a collection of blocks

We prove Theorem 2. Fix a block by the least index in it, restricting to its presence if needed. Call its point process $`A`$ and the rest of $`Y`$ the process $`D`$. Work throughout the ordered law. In each component let $`S`$ be the sum of the frequency spaces of all the cosets of $`D`$. Take as factor $`\mathcal B`$ the component and the eigenfunctions for $`F`$ with frequencies in $`S`$ in this component.

Here are details on the factor. The projection within each component is the spectral projection on the countable set $`S`$. The eigenfunctions span the corresponding factor space, since they can be taken of modulus one in an ergodic law, their products and conjugates keeping the frequencies in $`S`$. As in [the prediction argument](../prime-dual/prediction.md#1-the-residual-conditional-mean), the projections are measurable using averages of modulated tests over increasing compact open subgroups at enumerated frequencies in $`S`$. They commute with passage to further ergodic extensions of a component, since the original subspace reduces the translation action and therefore its spectral projections. Translations of $`G`$ retain these frequency spaces and dilations rescale frequencies by positive rationals, so the factor is invariant under all the actions. One may take the observation $`B`$ to be the conditional law of the entire ordered sample given $`\mathcal B`$. It generates this factor and transforms equivariantly.

The conditional first intensity of $`D`$ given $`B`$ is atomic on positions. Indeed, in the extension of [Components §2](components.md#2-the-lattice-of-one-coset) for any one of its cosets, the lattice translate belongs to the lifted factor by the frequency description. That coset lies in a countable list of full positions provided by the translate and [the time function](../prime-dual/coordinates.md#3-time-is-a-function-of-position). The conditional intensity given the lifted factor is therefore purely atomic. The factor projection commutes with the extension, so the same is true in the original component. Sum over the indices.

In contrast, the conditional first intensity of $`A`$ given $`B`$ has no atoms. For any coset of $`A`$, its lattice translate in the extension is independent of the factor within the component. Indeed every nontrivial character has a nonzero frequency outside $`S`$ by Theorem 1, so has conditional mean zero. The Haar translate gives no point on a prescribed countable list of finite coordinates, by the intensity formula for the lattice and compact exhaustion of hidden space. This also holds for any such list known from the independent factor, in particular for the finite coordinates of the atoms of the conditional intensity. This proves the assertion, and it persists for any additional test on the marks by domination.

## 3. From diffuse intensity to conditioning on all points

For a fixed extra mark test write $`A_0`$ for the corresponding measure on positions in $`A`$ and $`c_*`$ for its component rate. We justify

```math
\mathbb E[A_0\mid B]=c_*\,dg. \tag{10}
```

The proof is the [white covariance argument](../prime-weyl/visible.md#2-a-conditional-count-measure). By (3) the covariance of the counts centered around $`c_*\,dg`$ is bounded as a form on $`L^2(G)`$. This remains true after projection on $`B`$. The projected covariance is invariant under translations and positive rational dilations, hence a scalar multiple of the identity, by the [multiplier calculation](../prime-pairwise/recurrent.md#2-the-extended-setting). Indeed the translation-invariant operator is a bounded Fourier multiplier. Rational dilation invariance makes this multiplier constant on either real half-space by the invariant function lemma, and reality gives the same value on both.

The conditional intensity has no atoms, so this scalar is zero. To see this, the indicator tests give the second measure of the conditional intensity as $`\mathbb E[c_*^2]`$ times product Haar plus that scalar times diagonal Haar. The cross terms vanish by conditioning on the rate, known from the component. The second measure puts zero mass on the diagonal by diffuseness. This proves (10).

Now use as carriers $`C_n`$ the atoms of the conditional intensity of $`D`$ given $`B`$ of masses at least $`1/n`$. These simple lists are equivariant and determined by $`B`$. Their counts on any box are bounded by $`n`$ times the conditional count of $`X`$ there, with the latter meaning conditional expectation. Thus the first bound in [the carrier theorem](../mark-queries/README.md#2-a-carrier-theorem) follows by Jensen and the product pair law. The second bound for $`A_0`$ is (3). At each site of $`C_n`$ record presence in $`D`$ and, if present, a finite partition cell of the extra mark. The carrier theorem gives (10) also after giving these states. Exhaust the lists and refine the partitions along a countable generating sequence. These observations recover $`D`$ given $`B`$ by atomicity of its conditional intensity. Thus (10) still holds on giving the full process $`D`$ with marks. Project back to the component and $`D`$, and take a countable determining family of tests. This proves the assertion for a single block.

For $`Z`$ in place of $`A`$ take $`D=Y`$ and use the entire $`F`$-Kronecker factor, with the component included. Atomicity for $`Y`$ and diffuseness for $`Z`$ follow from [finite-coordinate prediction](../prime-dual/prediction.md#2-prediction-of-both-coordinates), also for extra mark tests by domination. These facts hold in the ordered extension by the same factor property. Repeat (10) and the carrier argument. This also gives the conclusion on the original law since the ordering can be omitted throughout for this assertion. This completes the proof.
