# Sparse pairs outside polynomial enlargements of progressions

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove a conditional second moment formula for a sparse list with no restriction on the growth of its speeds relative to the sizes of the observed progressions. Instead, we require few speeds to lie in polynomial enlargements of their rational spans, in the precise sense below. In particular a counterexample to the unrestricted formula would yield a counterexample on one such enlargement.

## 1. Conditional pairs

Use [the ordinary observations and counts](../cusp-pairs/README.md#1-statement) without the tail assumption. Thus $`W_N`$ consists of at most $`N`$ distinct positive integer speeds and meets every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ terms uniformly at fixed bounds. Equivalently its [additive energy](../progressions/README.md#1-separating-the-speeds) is $`o(N^3)`$.

At each center $`m/v`$ elect the least speed having it, possibly in a containing list. Keep the election when taking sublists. For uniform time $`t`$ modulo $`N!`$ count ordered pairs of winning hits on distinct centers from $`W_N`$, with errors $`N(vt-m)`$ in the respective intervals $`I_v,J_v`$ in a fixed bounded range. Take a joint limit with the ordinary lattice observations $`Z`$ of the cited statement, including offsets, principal levels and finite or countable products. Write $`Y_{I,J}`$ for the limiting pair count, and $`m_I,m_J`$ for the limiting single means. These expectations pass to the limit by [uniform integrability](../cluster-pairs/README.md#1-the-theorems).

For each factor separately, write its linear lattice as

```math
L_N(t)=\{(B j,N((b j)t+n)):
j\in\mathbb Z^d,\ n\in\mathbb Z\},
  \qquad b=aB\in\mathbb Z^{1\times d}.
```

Here $`B`$ shrinks with determinant $`1/N`$ and the dimensions $`d\ge2`$ are bounded. The usual noncomparability and absence of bounded relations are assumed. Define

```math
\mathcal P_D(b)=\{v\in\mathbb N:qv=bj
\text{ for some }1\le q\le N^D,\
j\in\mathbb Z^d,\ \|j\|\le N^D\}, \tag{1}
```

with $`q`$ integral. Equivalently one can use $`\|Bj\|`$ in the definition when quantifying over all fixed $`D`$, since $`\|B^{-1}\|\ll_d N`$ by cofactors.

**Theorem.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{2}
```

fails, there are one factor, fixed $`C,D`$ and a scale $`M_N\ge\|a\|`$ such that on a subsequence

```math
W'_N=W_N\cap[M_N/C,CM_N]\cap\mathcal P_D(b) \tag{3}
```

has positive limiting winning mean at radius $`1/N`$. Formula (2) fails even on this sublist with both intervals $`[-1,1]`$, given just the limiting linear lattice of this factor at level one.

In particular (2) holds if for every factor and fixed $`D`$ the set $`W_N\cap\mathcal P_D(b)`$ has size $`o(N)`$. One may also combine the theorem with [the shape estimate](../slope-kakeya/README.md#2-conditional-sparse-pairs). It suffices that for every choice in (3) with positive limiting winning mean one has

```math
(M_N/N)^{11/6-\theta_d}\|B\|\ll1
```

on that subsequence, with the exponent there. Indeed the shape estimate applies to the single factor and that sublist with its original election. The ratio $`M_N/N`$ tends to infinity by sparsity.

For example, take $`d=2`$, $`B=N^{-1/2}\operatorname{Id}`$, $`Q=2^{N^2}`$, $`b=(Q,Q^2+1)`$ and

```math
W_N=\{\lfloor\sqrt N\rfloor (Q^2+1)+2^i:1\le i\le N\}.
```

This satisfies the no-bounded-relation condition since a nonzero integer relation has length at least $`Q`$. The energy is at most $`2N^2`$ by binary expansion. All speeds are comparable to $`\|a\|`$, yet none belongs to (1) for any fixed $`D`$ once $`N`$ is large enough. Indeed comparison of the $`Q^2`$ terms forces $`j_2=q\lfloor\sqrt N\rfloor`$ and then $`Q j_1=q2^i`$, impossible by size. This gives (2) in a range of superpolynomial growth. The theorem leaves open the case of general speeds in (1).

## 2. Proof

By [the comparable-speed reduction](../cusp-extra/README.md#1-statement), failure gives a single factor and a band $`U=W_N\cap[M_N/C,CM_N]`$ as in (3) on which the conditional pair formula fails for the ordinary linear lattice at level one and the interval $`[-1,1]`$. Work on this subsequence. The lattices at this level and the counts are periodic in $`t`$ modulo one.

### Pairs outside the enlargements

Let $`E\subset U`$ satisfy $`|E\cap\mathcal P_D(b)|=o(N)`$ for every fixed $`D`$. Then the pair formula for $`E`$ with its original election holds given that lattice. This follows from [the lifting argument](lifting.md) applied to tests of a lattice. We verify the details.

Take a continuous compactly supported test $`\Phi`$ on the space of unimodular lattices. As a function of $`\alpha\in\mathbb T^d`$ consider

```math
\Phi\big(\{(B j,N(\alpha j+n)): j,n\}\big).
```

A perturbation of $`\alpha`$ by at most $`N^{-3}`$ changes this by $`o(1)`$ uniformly. Indeed the lattices differ by the shear with bottom row change $`(N\Delta\alpha B^{-1},0)`$ of size $`O(1/N)`$. The left action is uniformly continuous on the test under such perturbations by compact support. Convolution with the product Fejér kernels of order $`N^4`$ therefore approximates the test uniformly, since the mass outside coordinate widths $`N^{-3}`$ is $`O_d(1/N)`$ by the elementary bound $`\ll 1/(N^4\|x\|_{\mathbb T}^2)`$ on each kernel.

Set $`\alpha=bt`$. Subtract the time average and normalize by a fixed bound. The resulting trigonometric polynomial has at most $`O_d(N^{4d})`$ frequencies, all of the form $`bj`$ with $`\|j\|\ll_d N^4`$. Their magnitudes are $`\ll_d M_N N^4`$. Every fixed $`P_k(\Omega)`$ of [the lifting argument](lifting.md#1-statement), restricted to positive integers, lies in (1) for some fixed $`D`$ by clearing the finitely many denominators. The additive energy hypothesis holds for this sublist. The two winner masks are functions of the numerator gcds since they test divisibility of the speeds by the reduced denominator of the center. Distinct labels cannot both win at equal centers.

Thus the weighted pair count has covariance $`o(1)`$ with $`\Phi(L_N(t))`$, since the uniform test error costs $`o(1)`$ by the bounded pair expectation. Its unconditioned limit is the square of its first mean by [the one-line calculation](../conditional-pairs/moments.md#2-the-one-line-estimate) with the original masks. Passing to the joint limit and varying $`\Phi`$ proves the assertion.

### Returning to one fixed enlargement

Take a further subsequence on which

```math
N^{-1}|U\cap\mathcal P_D(b)|\longrightarrow p_D
```

for each positive integer $`D`$. Put $`p=\lim_{D\to\infty}p_D`$. Choose $`D_N\to\infty`$ sufficiently slowly that $`V=U\cap\mathcal P_{D_N}(b)`$ has size $`(p+o(1))N`$, and set $`E=U\setminus V`$. Extract all needed joint limits with the original masks. The preceding argument gives the pair formula for $`E`$.

Apply [positivity for the two counts](../cusp-extra/scales.md#1-positivity-for-a-finite-family-of-counts). Their conditional first moments are constant. The diagonal primitive density of $`E`$ for $`[-1,1]`$ vanishes since the conditional factorial second moment is constant, by [the primitive incidence test](../cusp-extra/scales.md#3-selecting-a-band). Hence its dual density vanishes. Positivity and inversion give the vanishing mixed density of $`E,V`$ as well. Since the two lists are disjoint their conditional covariance is zero. The pair formula for $`U`$ therefore fails by exactly the discrepancy for $`V`$.

For fixed $`D`$ the difference from $`V`$ to $`U\cap\mathcal P_D(b)`$ has limiting cardinality fraction $`p-p_D`$. Its effect on the first mean, the pair integral against any fixed bounded test, and the predicted product is $`O(p-p_D)`$ with test-dependent constant. Indeed each omitted pair costs $`O(1/N^2)`$ as in [the lifting proof](lifting.md#1-statement). Taking a test detecting the failure and then $`D`$ large enough proves failure on (3). Its winning mean is positive by the unconditional pair formula and nonnegativity. This proves the theorem.

## 3. The Fourier argument

The [comparison at a single pair](displacements.md) keeps the two numerator gcds. It bounds the contribution of a character on the common part of the speeds and approximates the displacement weights by short periodic sums. At superpolynomial reduced ratios only one relevant frequency can remain. Its continuous integral is exactly the contribution on a two-dimensional torus when the associated rational relation survives there.

The [simultaneous construction](lifting.md) chooses one integral row per speed on that torus. An inconsistent cycle of bounded length would put a speed in a polynomial enlargement. Removing a negligible set of pairs permits consistency at all required relations. The [pair estimate off a subspace](../conditional-pairs/README.md#1-the-estimate) then gives the claimed cancellation.

## 4. Finite checks

Run with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_exterior.py
```

[The checks](check_exterior.py) examine 2,792 local character cases and 60 valuation increments. They verify 325,584 signed Fourier identities on 27,132 pairs of centers, then 660 consistent and 15,180 inconsistent cycles of length three. These illustrate the finite identities. The asymptotic comparison is proved separately.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
