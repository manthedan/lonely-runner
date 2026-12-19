# Local translations and the conditional incidence statement

[Main results and proof index](README.md)

## 1. Observations

Fix any finite system as in [the presentations](bands.md#3-lattice-presentations-and-sizes-of-coefficients), including (7). Pairwise noncomparability is required on all further subsequences. Each class uses the matrix

```math
M_N(t)=
  \begin{pmatrix}
A&0&0\\
Nt a A&N&Nt b^T\\
0&0&I_r
\end{pmatrix}.
```

At principal level $`m`$ we observe its coset in $`G/\Gamma(m)`$, where

```math
G=\mathrm{SL}_D(\mathbb R)\ltimes\mathbb R^{D\times r},\qquad
\Gamma=\mathrm{SL}_D(\mathbb Z)\ltimes\mathbb Z^{D\times r},
```

and $`\Gamma(m)`$ is the subgroup of integral matrices equal to the identity modulo $`m`$. Use uniform time on $`[0,T_N)`$ with $`T_N=N!`$. This gives the original circle probabilities for every integer speed list. For fixed $`m`$ the observations are periodic with period $`m`$.

Retain all levels, using joint limits on the countable system. Write $`\mathcal O`$ for all these uncolored observations. Their law is the product Haar law of [Bases §2](../progressions/bases.md#2-joint-haar-law). At level $`m`$ each factor includes the linear lattice $`\Lambda`$ with its level frame and the $`r`$ offset points $`Y_i`$ in $`\mathbb R^D/(m\Lambda)`$. Given the linear frame, these columns are independent uniform torus points. We may omit any offsets from the observation, in particular observing only the linear lattice with levels in dimension one.

## 2. The conditional statement

Let $`F_N`$ be a union of arcs on the time circle with

```math
\#\partial F_N=o(N B).
```

Use its periodic indicator, denoted by $`f_N`$. In one observed factor with $`d\ge2`$, take any part of the form used in [Incidence §1](../progressions/incidence.md#1-conditional-counts). That is, use arbitrary deterministic selections of indices $`(j,k)`$ of bounded denominator and bounded $`|A j|+|k|`$. Suppose the corresponding labels are distinct positive integers in $`[B/C,CB]`$ for fixed $`C`$, with at most $`N`$ labels, satisfying (4). Let $`X_N`$ be the raw count of hits of those labels at radius $`1/N`$. Write $`X,f`$ for the corresponding variables in a joint limit with the observations.

**Theorem C.** In every such limit,

```math
\boxed{\displaystyle
  \mathbb E[X f\mid\mathcal O]
  =\mathbb E[X\mid\mathcal O]\,\mathbb E[f\mid\mathcal O].} \tag{8}
```

No covering hypothesis is used. Counts for the two signs of the labels can be added by applying the assertion to each sign separately, using the signed indices or negating them. The identity extends to countably many classes and offsets on taking increasing finite systems containing the given part. Indeed (8) holds on each system and conditional expectations converge in $`L^1`$, with the factors involving $`f`$ bounded by one.

## 3. The static coordinates

Pass to limits of $`a/B`$ and $`b/B`$ for each class, calling them $`\lambda`$ and $`\kappa`$. We distinguish two cases.

* **Moving horizontal directions** have $`\lambda\ne0`$.
* **Static horizontal directions** have $`\lambda=0`$. In each such factor use a fixed unimodular change of basis among the offsets so the nonzero coordinates of $`\kappa`$ are linearly independent over $`\mathbb Q`$. Indeed the kernel of $`k\mapsto\kappa^T k`$ on $`\mathbb Z^r`$ is saturated, hence has a basis extendible to one of $`\mathbb Z^r`$. We call the columns of nonzero limiting coefficient active and the others inactive.

For the static factors let $`\mathcal D`$ consist of the linear observations with all their levels and all inactive columns. There is no contribution to $`\mathcal D`$ from moving factors. At any finite stage we may take further fixed unimodular changes among active columns.

Along the subsequence include in the joint limit the indicators

```math
f_N(qt)\ \longrightarrow\ f_q
```

in distribution for every positive integer $`q`$. Here $`f_1=f`$. Conditional on $`\mathcal D`$ and all $`f_q`$, the law of the moving observations and the active columns is the usual conditional Haar law given $`\mathcal D`$. In particular

```math
\mathbb E[f\mid\mathcal O]=\mathbb E[f\mid\mathcal D]. \tag{9}
```

## 4. Proof of the conditional Haar law

A change of time by $`u/(NB)`$ for fixed real $`u`$ changes $`f_N(qt)`$ on a set of probability at most $`O(q|u|\#\partial F_N/(NB))=o(1)`$. It acts on the limiting observation of each factor by left multiplication by

```math
\left(I_D+u e_D(\lambda,0),\ u e_D\kappa^T\right), \tag{10}
```

using the last coordinate vector $`e_D`$. This follows directly from the matrices. Thus the joint law of all the observations and the indicators is invariant under this action, with the indicators and $`\mathcal D`$ fixed.

At any finite level we show ergodicity on the remaining coordinates for almost every value of the static data. First consider the moving factors. In each, conjugating by a fixed translation removes the offset translation in (10), since one can solve $`(\lambda,0)Y=\kappa^T`$. The resulting product flow is weakly mixing. Here are details.

In each moving factor embed $`\mathrm{SL}_2(\mathbb R)`$ using the plane spanned by $`e_D`$ and a vector on which $`(\lambda,0)`$ takes value one, fixing a complement in the kernel. Use these embeddings simultaneously so (10) after conjugation is one elementary flow of the diagonal copy. If a function in $`L^2`$ is invariant under the flow, it is invariant under this whole copy by [the elementary unitary invariance argument in Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). In particular it is invariant under the simultaneous diagonal matrices. Any element conjugated to the identity in the limit by these matrices also fixes the function, by strong continuity. This gives invariance under an elementary unipotent flow acting in just one factor, for each factor separately. The same elementary argument gives invariance under its entire linear group. Contraction of translations in one coordinate, followed by the linear action, gives invariance under every offset translation. Thus every factor group fixes the function and the function is constant by transitivity. The argument works unchanged with the product taken twice. This proves weak mixing, or directly the absence of nonconstant eigenfunctions by considering a function times its conjugate in the second copy.

For the static factors and given linear lattices, the active columns move by a joint torus translation. Its nonconstant characters have nonzero speed almost surely. Indeed in a fixed factor a character uses dual vectors $`\nu_i\in\Lambda^*`$, with speeds proportional to

```math
\left\langle e_D,\sum_i\kappa_i\nu_i\right\rangle.
```

Writing $`\Lambda=G_0\mathbb Z^D`$ and $`\nu_i=G_0^{-T}n_i`$, the integer columns $`n_i`$ have nonzero weighted sum for any nontrivial tuple by the rational independence of the active $`\kappa_i`$. The last component of $`G_0^{-T}\sum_i\kappa_i n_i`$ has no atoms in Haar charts. This follows from the transitive smooth action on nonzero vectors, or directly by varying an elementary matrix. Independent linear lattices in different classes therefore give nonzero total speed for every nontrivial tuple, by countability. The factor $`1/m`$ from the level periods does not affect this assertion.

Expanding in the torus characters, the absence of nonconstant eigenfunctions on the moving product proves ergodicity on the joint fiber. This includes the cases when either group of coordinates is empty. Under the original Haar product law the fiber law given $`\mathcal D`$ is the product just studied. Invariance of the joint law with any event of the indicators implies that its conditional probability given the observations is constant on almost every such fiber. One can first use rational flow times, then strong continuity to obtain invariance in $`L^2`$ for all times. This reasoning works at every finite level, also retaining the corresponding static data there. Exhausting the levels proves the conditional Haar law and (9).
