# Choosing and preserving directions

[Theorem](README.md) · [Iteration](iteration.md)

## 1. Observations and changes of coordinates

Fix a finite set of places $`A`$ and the space $`V`$ of [Theorem 1](README.md#1-the-theorem). An observation is a list of local matrices $`B=(B_v)_{v\in A}`$ with the same number of rows, acting by

```math
Z_B=(B_v X_v)_{v\in A}.
```

Zero rows are allowed. Its total rank is $`\sum_v\operatorname{rank} B_v`$. Under the changes of coordinates of the theorem the transported matrices are $`B_vG_v^{-1}`$. Thus the observation changes only by a translation. We always compare families of observations in common source coordinates.

Fix $`M\ge1`$ and write $`L=Y_M`$. More generally, keep the ordered tuple of residues on any fixed pairwise coprime factors of $`M`$ with product $`M`$. A restriction to $`Y_d=j`$ will be called external when $`(d,M)=1`$. In the projected environment, $`L`$ has undergone the known permutation $`l\mapsto(l-j)/d\bmod M`$, acting separately on its entries by CRT.

Call a nonempty compact family of matrices in each environment **persistent** for these labels if it is measurable, is transported as above by coordinate changes, is unaffected by separate permutations of the labels, and has the following property. Almost surely for every external restriction each of the old matrices belongs to the family computed in the conditional law. The comparison uses the old label names. Require the family to be computed using only the law of $`(X,L)`$, with the list of label sets understood. In particular persistence under a restriction compares intrinsic maximization problems on the source and the projected environment. The row count may vary with the environment and is required to be unchanged by external restrictions.

The measurability details for the compact families used here are given in [§3 of the iteration](iteration.md#3-measurability). All constructions are on full-measure sets. Conditions on each fixed finite sequence of restrictions suffice, since moduli and residues are countable and projections preserve the law of intrinsic statistics.

## 2. A maximization principle

Suppose a persistent family carries a bounded continuous score on its members, measurable in the environment. Scores are unchanged by coordinate changes and permutations as above, and satisfy

```math
s_\mu(B)\le\frac1d\sum_{j\bmod d}s_{\mu_j}(B),\qquad
\mu_j=\mu(\,\cdot\mid Y_d=j), \tag{2}
```

for every external restriction. Continuity is needed only in $`B`$ and the subscripts on scores refer to the laws involving $`X,L`$ only. Then keeping just the maximizers gives a persistent family. Indeed the maximum on the left is bounded by the mean of maxima on the right. Both have the same expectation by the projection hypothesis. Equality forces (2) to be an equality **at every original maximizer** and each such maximizer to attain every conditional maximum. All these statements follow in each environment from the one equality of the averaged maxima.

We will also use this argument for an enlargement by one row, over an unbounded set of possible rows, once existence of a maximum and compactness of the optimizing family have been established.

## 3. Preserving the joint distribution

We can thin any persistent family so that the law of $`(Z_B,L)`$ for every retained member is unchanged by all external restrictions, in the original coordinates. In addition we can arrange that the local ranks of the observation matrices are constant over the family in each environment.

Use additive characters given by dot products at each place and multiplication of their values across places, with $`t\mapsto e^{2\pi i t}`$ at infinity and $`t\mapsto e^{2\pi i\{t\}_p}`$ at $`p`$, using the finite negative-power part of the $`p`$-adic expansion. Denote a character of the observation space by $`\chi_\xi`$ with local frequency vectors $`\xi`$. Choose a countable dense sequence $`\xi_n`$ of these vectors for each row count. Maximize

```math
\sum_{n\ge1}2^{-n}\sum_l
  \left|\mathbb E_\mu 1_{\{L=l\}}\chi_{\xi_n}(Z_B)\right|^2.
\tag{3}
```

This score is bounded and continuous by uniform convergence, and is invariant under translations and relabeling. Inequality (2) is Jensen's inequality. Equality at a maximizer implies equality of all the complex expectations before and after each conditioning, by strict convexity of the squared norm. Continuity in $`\xi`$ and Fourier uniqueness give the asserted identity in distribution.

Now maximize $`|\mathbb E_\mu\chi_{\xi_1}(Z_B)|^2`$ among the retained choices, then the analogous score at $`\xi_2`$ among the remaining choices, and so on. Each step again satisfies (2). The intersection of the nested compact families is nonempty and persistent. For any two members the unconditioned observation characteristic functions have the same modulus at every frequency. Hence the differences of two independent copies of their observations have the same law. At each place the smallest linear subspace of full measure for this difference is exactly the image of the local matrix. Indeed $`X_v`$ has a density and every proper linear subspace in its image has null preimage. This gives equal local ranks as desired.

For completeness, the elementary Fourier facts used here and in [the iteration](iteration.md) can be seen on products of real boxes and compact open local balls. Indicators of balls at finite places are averages of the indicated characters over a compact dual ball with a phase for the center. This follows by summing the finite geometric sums at each congruence level. Thus uniqueness for finite measures reduces by these tests to ordinary Euclidean Fourier uniqueness. The Fourier transform of an integrable density tends to zero off compact sets, first for products of box and ball indicators by direct integration and then for all densities by $`L^1`$ approximation. The decay is uniform on compact families of densities in $`L^1`$ by a finite net.
