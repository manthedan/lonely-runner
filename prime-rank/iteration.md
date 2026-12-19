# Extracting independent linear observations

[Theorem](README.md) · [Selection principle](selection.md)

## 1. A further row

Use the [notation of the selection principle](selection.md#1-observations-and-changes-of-coordinates). Suppose the current persistent family has the two conclusions of [the joint distribution argument](selection.md#3-preserving-the-joint-distribution). For $`B`$ in the family set

```math
r_l(B)=\mathbb E_\mu(1_{\{L=l\}}\mid Z_B).
```

This is a random variable in the source sample. For a row $`a=(a_v)_{v\in A}`$ of linear forms on the local spaces, let $`\chi_a(X)`$ denote the corresponding character. Maximize the score

```math
s_\mu(B,a)=\sum_l
  \left|\mathbb E_\mu\big[(1_{\{L=l\}}-r_l(B))\chi_a(X)\big]\right|^2
\tag{4}
```

over $`B`$ in the family and all rows $`a`$.

Under a change of coordinates, $`a_v`$ is transported by right multiplication by $`G_v^{-1}`$ as for the other rows. The character acquires only a constant phase, leaving (4) unchanged. An external restriction preserves the joint law of $`Z_B,L`$, so it uses exactly the same functions of $`Z_B`$ for $`r_l(B)`$. Consequently (4) satisfies [the convexity condition (2)](selection.md#2-a-maximization-principle).

We verify continuity in both matrix and row, and uniform decay off compact row sets. At fixed $`\mu`$ the variables $`r_l(B)`$ vary continuously in $`L^1(\mu)`$ over the family. In fact if $`B_n\to B`$ with fixed local ranks, choose at each place an independent set of rows of $`B_v`$ spanning its row space. The corresponding rows of $`B_{n,v}`$ still span for large $`n`$. Complete the chosen rows at each place to an invertible matrix, using fixed added rows in a neighborhood. The observations are equivalent for conditioning to the selected coordinates after this change of variables. In those coordinates the densities of $`X`$, also with an indicator of any given label, vary continuously in $`L^1`$. This follows by approximating a density by compactly supported continuous functions and using continuity of the matrices and their absolute determinants. The same holds after taking marginals on the observed coordinates. Write the marginal densities with and without the label indicator as $`a_n,b_n`$ and their limits as $`a,b`$. With ratios zero at zero denominators,

```math
\int |a_n/b_n-a/b|b_n
  \le\|a_n-a\|_1+\|b_n-b\|_1.
```

Finally evaluating the fixed ratio $`a/b`$ on the moving coordinates gives $`L^1`$ convergence by approximating it by a bounded continuous function in $`L^1(b)`$ and using the convergence of the $`b_n`$. This proves the assertion about $`r_l`$.

It follows that the densities of the finite signed measures on $`X`$ with weights $`1_{\{L=l\}}-r_l(B)`$ form compact families in $`L^1`$. This gives the desired continuity and uniform decay by [the Fourier facts](selection.md#3-preserving-the-joint-distribution).

When the maximum is positive, the maximizing pairs therefore form a nonempty compact family and each added row increases total rank. If a maximizing pair failed to increase rank, all $`a_v`$ would be in the row spaces of $`B_v`$, so the character would be measurable in $`Z_B`$ and the score zero. When the maximum is zero, append the zero row to every member. In this case for every $`B`$ Fourier uniqueness gives

```math
\mathbb E_\mu(1_{\{L=l\}}\mid X)=r_l(B)
  \quad\text{for every }l. \tag{5}
```

The maximization principle applies to (4) including both cases. The maximum is the mean of the conditional maxima, and is zero precisely when all conditional maxima vanish, almost surely. More explicitly its square is at most the mean of their squares and expectations agree, so **each** conditional maximum equals the original one. Thus the zero-row rule is preserved as well. The resulting family is persistent. Apply [the joint distribution argument](selection.md#3-preserving-the-joint-distribution) again to obtain its two conclusions on a nonempty compact subfamily.

## 2. Iteration over the labels

Begin with empty matrices. For $`i=1,\ldots,k`$ use $`L=(Y_{m_1},\ldots,Y_{m_i})`$. At the start of each such stage the existing family is persistent for the new labels and every member has its observation jointly with those labels unchanged under external restrictions. Indeed for $`i>1`$ the preceding guarantee included conditioning on any label $`Y_{d m_i}`$ with $`(d,M_i)=1`$. Given the two residue coordinates $`Y_d,Y_{m_i}`$, the law of the observation jointly with the preceding labels is exactly its unconditional law. The two residue coordinates themselves are independent by the Chinese remainder theorem. This proves the required start, including independence of $`Y_{m_i}`$ from the preceding observations. For $`i=1`$ this follows directly from uniformity of the labels.

Use §1 a total of $`D+1`$ times in the stage. At least one maximum is zero since every positive step increases total rank and this rank is at most $`D`$. The corresponding guarantee (5) continues to hold on passing to additional rows, since the observed information only increases. Hence it holds at the end of the stage. In any final tuple the prefixes through the successive stages give exactly the observations (1) of [Theorem 1](README.md#1-the-theorem). This finishes the proof.

## 3. Measurability

Here are details allowing a random environment without any hypothesis on the occurrence probabilities of individual matrix families. Use the Borel space of probability measures on the indicated product. For a fixed row count the ambient matrix space is locally compact, separable and metrizable with a complete metric. A compact family is measurable when its hits on open sets are measurable. The initial singleton has this property.

The scores in the proof are Borel in the law and the matrices. For (4) take the conditional probabilities first on increasing finite partitions of the observed space generating its Borel sets. These are ratios of integrals with the zero-denominator convention. The resulting expectations converge by martingale convergence for each law and each matrix. The other scores use integrals of bounded Borel functions and countable operations. They also have the stated continuity on the compact families in use.

For clarity, the maximum of a measurable score continuous on each input compact family is measurable. One may select countably many measurable points dense in the family by taking for each hit on a basic open set a sequence of smaller open balls with nested closures inside it, meeting the family and with diameters tending to zero. Take first eligible balls in a countable base. Their limiting points give the desired selections. Intersection with a fixed closed set still gives a measurable compact family, possibly empty. Indeed hits on a closed set are tested by shrinking open neighborhoods using compactness, and an open set is a countable union of closed sets. To test whether the maximizing family hits an open set, exhaust that open set by closed subsets and test equality of the maximum there to the full maximum, requiring a nonempty intersection. The unbounded row search uses a countable compact exhaustion for the row variable and the supremum of the resulting maxima. When positive it has a compact family of maximizers as proved above. When zero the specified rule is directly measurable.

Finally a decreasing sequence of nonempty compact families has measurable intersection by testing hits on closed sets. Local matrix rank is Borel and all the conditions involving a common rank can be tested by hits on countable unions of closed sets. This gives the required measurable constructions throughout.
