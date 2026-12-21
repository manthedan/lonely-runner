# Conditioning on the shared blocks

[Results](README.md) · [Probabilities](probabilities.md) · [Short vectors](small.md)

Fix a pattern of blocks to the extent needed to specify a finite tuple from distinct separate blocks of given dimensions. The conditions are fixed given $`\xi`$ and invariant under dilations. It suffices to work on any such positive event. Allow the further invariant restriction $`E(\omega,h)`$ from [Theorem 1](README.md#2-conditional-laws).

Let $`\Phi`$ be a bounded real test on the tuple of normalized real lattices and their splittings, with mean zero for the product Haar law. Use a countable determining family of such tests, subtracting their Haar means. The normalized lattices include independent orthogonal frame choices as in [the frame theorem](../finite-frames/README.md#1-a-product-law). Write $`\Phi_h`$ for the resulting random variable.

Take the reference $`a`$ and measures $`\mathcal R`$ from [the preceding construction](probabilities.md#2-using-a-reference-copy). Let $`B`$ be any Borel set in a countable generating algebra for these measures, including the absent-index convention. We claim that for almost every width,

```math
\mathbb E\big[\Phi_h 1_E 1_{\{\mathcal R\in B\}}
\mid \xi,a\big]=0. \tag{11}
```

Here expectation includes the random choices for (10) as well as the orthogonal frame choices. The reference need not satisfy $`E`$.

Use two samples $`\omega_1,\omega_2`$ independent given $`\xi,a`$, both obtained from independent copies over $`\xi`$, using the same reference but independent position choices in (10). In each use its own independent orthogonal frames. The mean square in (11) is the expectation of $`\Phi_{h,1}\Phi_{h,2}`$ times the weight

```math
1_{E(\omega_1,h)}1_{E(\omega_2,h)}
\Pr\{\mathcal R^{(1)},\mathcal R^{(2)}\in B
\mid \omega_0,\omega_1,\omega_2,\xi\}. \tag{12}
```

The probability integrates out the common auxiliary reference frames and the independent hidden positions, all independent of the frames used for $`\Phi`$ given the components. Thus (12) is invariant under (3) on the three copies by (9)–(10).

The two chosen tuples together belong to pairwise unlinked blocks almost surely by [conditional zero or one](copies.md#1-conditional-zero-or-one). By the [joint frame law](copies.md#2-the-frame-law-on-several-copies) with (12) as weight, the expectation vanishes for almost every width since the product Haar law makes the two centered tests independent. This proves (11).

Take a common full-measure set of widths for the countable tests. A monotone class argument gives zero conditional mean for $`\Phi_h1_E`$ given $`\xi,a,\mathcal R`$. By [recovery from (10)](probabilities.md#2-using-a-reference-copy) this gives zero conditional mean given $`\mathcal H`$. Restrict to $`E`$ and use the determining family to finish [Theorem 1](README.md#2-conditional-laws).
