# Transferring the two estimates to scores

## 1. Two additional classes of products

Assume the hypotheses (1) of [the statement](README.md#1-setup-and-marked-estimates). We first prove the product upper bound on large triples in a subpower number of disjoint products when one of the following conditions holds on each product, with some fixed $`\eta>0`$.

1. The second list satisfies $`y\le b N^{1-\eta}`$.
2. We have $`y=b N^{1+o(1)}`$, and the two nongrid lists $`X,Y`$ each occupy a single residue class modulo $`b`$. These classes have no relation as in (2) of the statement with exponent $`\eta`$, meaning the implication in (2) holds for every such pair.

The estimate is the sum of products of marked means on the given products, as in (2) of [One grid](../one-grid/README.md#1-the-estimate). It suffices to consider each case separately and to fix the ordering of the roles. For the first case split the second labels into dyadic ranges omitting $`y<N/D`$ for a sufficiently large $`D=N^{o(1)}`$. This omission and any analogous small list omissions are negligible by the pair projection bound $`O(N^{-2})`$ and the subpower number of products, choosing $`D`$ sufficiently large. The bound follows from the pointwise cap and the [distinct-center pair estimate](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound).

Follow [One grid §§2–6](../one-grid/README.md#2-two-preliminary-cuts). In the first case interchange the first two roles for that proof, so the smaller one is now called the first. In both cases first impose its auxiliary restriction (3) on the first list, then remove it by the extraction and diagonalization there, using the two-grid result on the products extracted. To check the proof with (3) we give the precise changes below. In the following two sections the label symbols refer to the order of that proof, including the interchange in the first case.

## 2. Capping and divisor expansion

Take the same cuts in §§2–4 there, with $`H=b`$. The projections for $`(x,y)`$ large and the exclusions of large gcds with $`b z`$ do not require residue sparsity. In the first case the full-sized positions are now the second and third. Every pair still includes such a position, so its displacement parameter before the lower cut is at least $`H D^{-3-o(1)}`$ on the retained part, taking $`D`$ in that argument sufficiently large. The third numerator gcd is treated exactly as before. In particular the signs in the cross product after a permutation do not affect either gcd test (5) there.

The proof of the exact changes in §5 uses neither lower size nor residue sparsity. With the notation there the modified labels and step are

```math
w_1'=\frac{h x}{b_1 g'},\qquad
w_2'=\frac{h y}{b_2 g'},\qquad
w_3'=\frac{h b z}{b_3 g'},\qquad
b'=\frac{h b}{(h b,b_3 g')}.
```

The auxiliary grid restriction (3) persists after these divisions as shown there, also for the smaller label. We have $`b'\asymp_*H`$ with all scaling factors $`h,b_i,g'`$ subpower.

In the first case take any subsequence on which one is checking a tensor bound there. We can pass to limits of the exponents of $`N`$ and of the common dyadic range of $`x`$ on the chosen product, in base $`H`$. This gives

```math
N=H^{\nu+o(1)},\quad \nu>14/5,\qquad
w_1'\asymp_*N H^{1-\omega},\quad
w_2'\asymp_* N H,\qquad 0<\omega\le1.
```

In fact the fixed power gap bounds $`\omega`$ away from zero and the lower size cut gives $`\omega\le1`$. Hence the [smaller-speed variant](short.md#1-two-angular-scales) applies.

In the second case the two modified labels may be split into subpower many classes modulo $`b'`$. Indeed $`b_i g'w_i'`$ lies in a single class modulo $`h b`$ for each $`i=1,2`$. Any relation

```math
i w_1'+j w_2'\equiv0\bmod b'
```

would imply

```math
(h b/b') b_2 i x+(h b/b')b_1 j y\equiv0\bmod b
```

by multiplication and cancellation of $`h`$. Since $`h b/b'`$ is subpower, the original hypothesis therefore implies (1) of [the translated-list variant](translated.md#1-statement) with a fixed positive exponent, for example $`\eta/2`$ if $`\eta`$ is decreased to be below one. Use this variant after the additional splitting.

## 3. The geometric integration

Keep the same tensor cutoffs, both the smooth factors on nonzero multipliers and the exact two gcd restrictions (6) of One grid. The support and strip estimates of [§6 there](../one-grid/README.md#6-integration-and-errors) use the lower size bound on **two** coordinates of the normalized vector $`\mathbf x`$. Thus those estimates apply with coordinates two and three in the first case. In particular the projection of each coordinate vector onto the perpendicular plane has the required lower bound.

Use the variants of §2 in the tensor integrations there, for both the majorant and the signed approximation. The choices of smooth functions and divisibility parameters have uniform subpower bounds. The same choice of a sufficiently fast growing subpower $`T`$ works for the Fourier tails and absorbs all losses, including the residue splitting in the second case. Uniformity of the residual power savings follows by subsequence contradiction with the exponents just checked. After summing back the classes and the signed expansions the same Jacobian gives the products of the single means. This proves the assertions of §1.

## 4. Proof of Theorem 1

Return to the order of [the statement](README.md#1-setup-and-marked-estimates). Split each product at $`y=b N^{1-\eta}`$ for fixed $`0<\eta<\lambda`$. On the smaller side of this split use the first case of §1. Taking $`\eta`$ to zero sufficiently slowly keeps the total error there $`o(1)`$, by successively using fixed exponents with error thresholds tending to zero. The remaining products have $`y=b N^{1+o(1)}`$, and separation on this part requires the absence of a relation as in (2) with exponent $`\lambda`$.

Fix a new $`\kappa>0`$. In each remaining product split $`X`$ into two sublists. One is the union of all its residue classes modulo $`b`$ having more than $`N^{1-\kappa}`$ labels each. The other is its complement. Do the same on $`Y`$. On all products involving a complement, use the [one-grid theorem](../one-grid/README.md#1-the-estimate), putting that complement first. It gives the comparison for all large triples there. At this stage we have used at most four products per original, without yet splitting any unions by class.

Let $`\kappa`$ decrease sufficiently slowly to zero that the preceding total errors still vanish. Now split the remaining products by individual residue classes in both positions. This gives only $`N^{o(1)}`$ disjoint products in total. The test (2) is constant on each. Where it holds use the second case of §1 with the fixed exponent $`\lambda`$. Where it fails there is no score under consideration. The upper bounds add on disjoint products, proving (3) of the statement.
