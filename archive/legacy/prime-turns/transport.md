# Simultaneous changes of lattice

[Results](README.md) · [Coincidences](coincidences.md)

## 1. Intrinsic lattices

Use the all-prime process with a marked coset of a positive-rate class for recurring real gaps as in [the hidden location construction](../tight-erosion/pairs.md#1-selecting-cosets). Marking uses summation over eligible choices with fixed positive rate thresholds. Fix the dimension $`r`$. Write $`U\subset\mathbb R`$ for the rational direction space. In its real scalar extension we have the physical evaluation $`L:U_\mathbb R\to\mathbb R`$ and the drift $`u`$, with $`Lu=1`$. Write $`\bar v=v+\mathbb R u`$. In a real ergodic component a typical point of the coset has hidden position

```math
Y\in (U_\mathbb R/\mathbb R u)\times(U\otimes\mathbb A_f)
```

of absolutely continuous law $`\mu`$. Its finite mark $`F(Y)\in\widehat{\mathbb Z}`$ is Haar distributed in that component. Projection to $`F\equiv j\bmod d`$ means conditioning on this residue, then dividing all hidden coordinates by $`d`$, up to common translation. Marking and the choice of dimension preserve the projection laws. The data $`U,L,u`$ are unchanged under the identification using physical evaluation.

Take [the local sets from the hidden distributions](../tight-erosion/windows.md#1-local-shapes). These are the compact symmetric convex body $`K_\infty`$ of full dimension in the real quotient and the compact open submodules $`K_\ell`$ at finite primes. Recall that they use the characters on each marginal with Fourier coefficient of modulus greater than $`1/2`$. At a finite place $`K_\ell`$ is their common kernel. In any rational coordinates, $`K_\ell=\mathbb Z_\ell^r`$ for all sufficiently large $`\ell`$ almost surely. The sets are unchanged by translating the marginal and transform by the linear map under linear isomorphisms.

Put

```math
\Gamma=\{v\in U:v_\ell\in K_\ell
\text{ at all }\ell\}.
```

This is a rank-$`r`$ lattice in $`U_\mathbb R`$. Its $`\ell`$-adic completion is $`K_\ell`$ by CRT, since only finitely many places need modification from a given rational basis. Use the norm

```math
\|v\|=\max(|Lv|,\|\bar v\|_{K_\infty})
```

with the Minkowski functional of the indicated body. Its dual norm on rows is

```math
\|b\|_* = |bu|+\sup_{\bar v\in K_\infty}|(b-(bu)L)v|.
```

All sets and norms are intrinsic. Measurable choices of integral bases of $`\Gamma`$ can be made by countable search in measurable rational bases.

For projection to one residue at a large prime $`p`$ we will use an index-$`p`$ sublattice given by a hyperplane $`H_p\le\Gamma/p\Gamma`$. In the reverse direction at $`q`$ we will use an overlattice given by a line $`T_q\le\Gamma/q\Gamma`$. All lines and hyperplanes here are linear.

## 2. A forward change

For an integer $`J`$ tending to infinity choose $`i\in\{2,\ldots,J\}`$ with probability proportional to $`1/i`$. Use the primes in $`[P,2P)`$ where $`P=2^i`$. Uniform samples of bounded size from this list use distinct primes, omitting initial blocks if necessary. The block index tends to infinity in probability. By the lower bound $`\gg P/\log P`$ on the number of primes, the marginal probability of any given prime $`p`$ is $`O(1/(p\log J))`$. In particular a set of finite reciprocal sum independent of the draw, even one depending on the source component, has vanishing probability.

For a product $`d`$ of any fixed number of these random primes choose a uniform residue. Use primes and residue independent of the component. With probability tending to one the projected local bodies, expressed in the original coordinates and multiplied by $`d`$, are exactly

```math
K_\infty,\qquad K_\ell\quad(\ell\nmid d),\qquad
\{v\in K_p:v\bmod pK_p\in H_p\}\quad(p\mid d). \tag{1}
```

Here the hyperplanes may be chosen from the source component before drawing the primes or residue.

Indeed apply [linearity of the first digit](../prime-channels/README.md#1-result) in measurable rational coordinates and some choice of hidden origins. Outside a set of finite reciprocal sum the label modulo $`p`$ is given at almost every position by a permutation of a nonzero linear form on the integral first digit, with only finitely many exceptions at that position. On the primes where $`K_p=\mathbb Z_p^r`$ take the kernel of this form as $`H_p`$, and fill all remaining cases arbitrarily. The chance that any selected rule fails, in a draw of the position from $`\mu`$ and the primes as above, tends to zero by bounded convergence.

Fix a large finite cutoff $`B`$. The joint law of the coordinates at primes above $`B`$ is close in total variation to product Haar on their integral modules. Its error tends to zero in expectation as $`B\to\infty`$ by absolute continuity and approximation of the density in $`L^1`$ by functions involving finitely many places times the indicator of the integral tail. Include the label modulo $`d`$ in this comparison. On the model side take the permuted linear rules on the digits at $`p\mid d`$, requiring these primes above $`B`$. Coupling with the original positions shows that the joint error is at most the tail error plus the failure probability of the rules. The two residue marginals are uniform, so this joint error equals the average of the conditional total variation errors. In the model the conditioned tail is product Haar, with an affine hyperplane restriction at each $`p\mid d`$.

If the conditional error is below $`1/5`$, every individual tail marginal has exactly the required subgroup by the Fourier threshold. Indeed absolute character means on a uniform coset are zero or one. Take $`B`$ also large enough that the original tail modules are integral except on an event of arbitrarily small probability. At the finitely many remaining places, including infinity, use [the finite-dimensional visibility theorem](../prime-rank/README.md#1-the-theorem). In any given component, apart from boundedly many primes a single residue conditioning leaves the joint marginal at these places exactly unchanged. One can project successively through the sampled primes. The intermediate components always have the original law for every prescribed sequence of primes and residues, and each next prime is uniform in the remaining block. Thus with probability tending to one the joint marginal at these places is unchanged before the common division by $`d`$, up to allowed translations. This first takes the limit for fixed $`B`$, then lets $`B`$ increase. It proves (1).

## 3. A common family of extensions

Draw a whole block as in §2. Let $`Q_0`$ be the product of all its primes. Start with a parent process of the given marked law, and choose $`b\bmod Q_0`$ uniformly and independently. Write $`X_Q`$ for projection of the parent to $`b\bmod (Q_0/Q)`$ where $`Q\mid Q_0`$. The source $`X=X_1`$ has the prescribed law. In this source take the lattice and hyperplanes of §§1–2.

For a prime $`q`$ of the block define $`T_q`$ by the module of $`X_q`$ at $`q`$. Call that module $`K_q^+`$. If

```math
K_q\subset q^{-1}K_q^+\subset q^{-1}K_q,
  \qquad [q^{-1}K_q^+:K_q]=q,
```

use the line $`K_q^+/qK_q`$ in $`K_q/qK_q`$, identified with $`\Gamma/q\Gamma`$. Otherwise use an arbitrary line. This construction makes the choices simultaneously before the next sample of primes.

Take disjoint lists of primes from the block, of fixed sizes, by uniform sampling without replacement. Call the respective products $`D,Q`$. Choose a further uniform residue $`j\bmod D`$ independently. With $`b_Q`$ the representative of $`b\bmod(Q_0/Q)`$ between zero and $`Q_0/Q-1`$, put

```math
e=(b-b_Q)/(Q_0/Q).
```

From $`X_Q`$ project to $`e+Qj\bmod D`$. Call this process $`X(D,Q)`$. Its component data will be denoted with primes. For any fixed draws of integers the resulting process has the prescribed law. Projection from $`X_Q`$ to $`e\bmod Q`$ gives $`X`$, so $`X(D,Q)`$ and $`X`$ have the common further projection from $`X_Q`$ to $`e+Qj\bmod DQ`$.

**Transfer lemma.** With probability tending to one,

```math
\begin{split}
K'_\infty&=(Q/D)K_\infty,\\
\Gamma'&=(Q/D)\Lambda(D,Q),\\
\Lambda(D,Q)&=\{v\in Q^{-1}\Gamma:
v\bmod p\in H_p\ (p\mid D),\
qv\bmod q\in T_q\ (q\mid Q)\}.
\end{split} \tag{2}
```

The congruences are local, using reduction in the corresponding $`K_\ell`$. In particular the real norm in the target of the element $`(Q/D)v`$ is

```math
\max\big((Q/D)|Lv|,\|\bar v\|_{K_\infty}\big).
```

To prove (2), apply (1) to the maps from $`X_Q`$ to $`X`$, $`X(D,Q)`$ and their common projection, and from $`X`$ to its projection at $`j\bmod D`$. Use also (1) from $`X_Q`$ to every $`X_q`$ for $`q\mid Q`$ and from each $`X_q`$ to $`X`$. There are boundedly many applications. The required uniform digits follow from the uniform choice of $`b`$ and the independent choice of $`j`$. For example, $`e\bmod Q`$ is uniform even given $`b_Q`$, and $`e+Qj\bmod DQ`$ is uniform by the ordinary expansion in mixed bases. In each application the starting process has the prescribed law conditional on the primes and the corresponding starting residues. All the selected sublists of primes are uniform at their given sizes.

For the real body this proves the assertion directly. At a finite place outside $`DQ`$ the modules are unchanged up to the displayed scalars, which are local units. At $`p\mid D`$ the common projection identifies the change in the source module as the hyperplane restriction at $`p`$ followed by division by $`D`$. Indeed (1) from $`X_Q`$ to the two targets at $`D`$ and $`DQ`$ uses the same source hyperplane at $`p`$ and the two scaling factors differ by a local unit. At each $`q\mid Q`$ the module in $`X(D,Q)`$ is that of $`X_Q`$ there, hence that of $`X_q`$, up to units. The projection from $`X_q`$ to $`X`$ imposes an index-$`q`$ hyperplane followed by division by $`q`$. This is exactly the inclusion and index used in the definition of $`T_q`$. Dividing the target modules by $`Q/D`$ and imposing all local memberships now gives (2).
