# Four near-full projected stocks force a zero sum

[Main results and proof index](README.md)

**Theorem.** There exist absolute $`\varepsilon>0`$ and $`p_0`$ such that for every odd prime $`p>p_0`$ a tuple of $`4p-2`$ elements of $`\mathbb F_p^3\oplus C_2`$ contains a nonempty zero sum if four distinct projected vectors each occur at least $`(1-\varepsilon)p`$ times. The marks are arbitrary, including among repeated copies. No effective constants are claimed.

We use the [mixed-order flag lemma](tools.md#2-cancellation-along-mixed-rows) in one elementary case. The main proof is independent of any asymptotic stability theorem. Its two main steps are in [Four almost full stocks](four-stocks.md) and [The symmetric case](symmetric.md). They use exact integer identities for alternating sums on two overlapping families of corrections.

## 1. Fourier comparison

Write $`\phi_p(x)=[x]_p/p-1/2`$ for a scalar in the field. We use this observation about lists of bounded length, allowing repetitions. If fixed real coefficients $`b_i`$ and nonzero $`\lambda_i\in\mathbb F_p`$ varying with $`p`$ satisfy

```math
\sum_i b_i\phi_p(\lambda_i r)=o(1)
```

for all but $`o(p)`$ residues $`r`$, then for large $`p`$ the coefficient sum at each value $`\lambda`$ equals the one at $`-\lambda`$.

Indeed, suppose otherwise along a sequence. Pass to a subsequence where each fixed integral ratio relation among each pair is either always true eventually or always false eventually, by diagonal extraction. Partition into classes under fixed nonzero rational ratios. In one class express $`\lambda_i=n_i t`$ with nonzero fixed integers $`n_i`$ and common varying $`t\ne0`$ by clearing denominators. Test the Fourier identity at frequency $`ht`$ for a fixed positive integer $`h`$, using the factor $`\exp(-2\pi iht r/p)`$ and averaging in $`r`$. The nonzero frequency coefficient of $`\phi_p`$ at $`k`$ is $`-1/(p(1-\exp(-2\pi ik/p)))`$ by geometric summation. It tends to zero if the signed frequency grows in magnitude and to $`-1/(2\pi i k)`$ at a fixed nonzero integer $`k`$. In the term indexed by $`i`$ the tested frequency after changing variables is $`ht/\lambda_i`$. This has bounded signed representative only for members of this class with $`n_i\mid h`$, when the integer frequency is $`h/n_i`$. Otherwise any bounded subsequence would yield a fixed ratio relation. We get

```math
\sum_{i:n_i\mid h} b_i n_i=0
```

inside the class. Induction on $`h`$ gives equality of the sums at $`n_i=h,-h`$. Applying this in every class contradicts the alleged failure.

## 2. Reduction from arbitrary marks

If the theorem fails, take a sequence of counterexamples with $`p\to\infty`$ and four distinct projected vectors $`X_j`$ each of multiplicity $`p-o(p)`$. Every nonempty projected zero has mark one and length in $`[p+1,3p-2]`$, as in the first paragraph of [Theorem A](four-stocks.md). Thus no line through zero contains $`p`$ positions, by cyclic partial sums. In particular any two of the $`X_j`$ are independent. They span dimension three, since a plane through zero contains at most $`3p-3`$ positions by [the length test](tools.md#1-length-lines-and-planes).

Let $`(\lambda_j)`$ be the unique projected linear relation up to scaling. Its support has size three or four. For every nonzero $`r`$, the counts $`[\lambda_j r]_p`$ give a nonempty projected zero whenever available. For all but $`o(p)`$ such $`r`$ they are available and strictly interior on the support. Exchanging copies shows that every stock on the support is homogeneous in its mark. Comparing $`r`$ and $`-r`$ with available counts, the number of odd stocks in the support is even, and cannot be zero.

**Two odd stocks.** If their relation coefficients sum to a nonzero value, scale them to have sum two. For almost every $`r`$ the two counts sum to an odd integer in $`(0,2p)`$ with residue $`2r`$. Hence their sum equals $`p+2[r]_p`$ below $`r=p/2`$ and $`2[r]_p-p`$ above. After centering and dividing by $`p`$ this gives

```math
\phi_p(\lambda_1 r)+\phi_p(\lambda_2 r)=2\phi_p(2r)-2\phi_p(r)
```

for almost every $`r`$, numbering the two odd stocks first. This contradicts Section 1. Indeed the required signed multiplicities on the two pairs $`\{\pm2\}`$ and $`\{\pm1\}`$ need at least four terms on the left.

Thus the two relation coefficients are opposite. For support four, take the two even projected vectors as the first two order-$`p`$ generators, and the first odd as the final order-$`2p`$ generator. These form a basis in projection, since all four relation coefficients are nonzero. The last row contains both odd stocks by the relation. For support three take the single even vector on the support as the first generator, an odd vector as the second and the fourth vector with mark zero as the third. The first and third generators have order $`p`$, the second order $`2p`$. Again both odd stocks belong to the order-$`2p`$ row. The final row contains every copy of the fourth projection, with either mark, since the earlier span contains $`C_2`$. Both cases give capped total deficit $`o(p)<p`$, contrary to the mixed-order flag lemma.

**Four odd stocks.** If the sum of all four relation coefficients were zero, the available projected zeros would all have lengths divisible by $`p`$ in the indicated interval. The only such length is $`2p`$, inconsistent with odd mark. Scale the relation to have sum two. The odd length in the interval with residue $`2r`$ is $`p+2[r]_p`$. Thus

```math
\sum_{j=1}^4\phi_p(\lambda_j r)=2\phi_p(r)
```

for almost every $`r`$. By Section 1 the relation coefficients are $`1,1,m,-m`$ up to permutation. Since any three are independent, this is precisely $`D=-C+m(A-B)`$ after relabeling. [Theorem A](four-stocks.md) excludes $`m\ne\pm1`$ and [Theorem B](symmetric.md) excludes $`m=\pm1`$.

This completes the proof.
