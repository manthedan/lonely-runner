# Return to marked scores

## 1. The products

Use the products of [the statement](README.md#1-theorem) with

```math
N^\epsilon\le b\le N^{1/2-\epsilon}
```

and put $`H=b`$ on each. We need the following three applications of the tensor estimate.

* The first list $`X`$ has the residue bound of [One grid (1)](../one-grid/README.md#1-the-estimate).
* Both $`X,Y`$ have full-sized labels, each in a specified residue class and with no short congruence between these two residues as in [the second case of the offset transfer](../grid-offsets/transfer.md#1-two-additional-classes-of-products).
* The second list has smaller labels as in the first case of that transfer.

The third case uses [the smaller-speed tensor](tensor.md#1-estimate) unchanged in [that transfer §§1–3](../grid-offsets/transfer.md#1-two-additional-classes-of-products). In particular one interchanges the two nongrid lists in this application and uses dyadic scales after the negligible small-label omission, giving $`D_0`$ growing as a fixed power. No new prime weighting is needed in this case.

For the first two cases follow [One grid §§2–6](../one-grid/README.md#2-two-preliminary-cuts), including [the offset transfer changes](../grid-offsets/transfer.md#2-capping-and-divisor-expansion) in the second case. The original reduction imposing the auxiliary grid exclusion still uses the [two-grid comparison](../two-grids/README.md#1-the-estimate) for the extracted products. We work at fixed structural gaps before its diagonal choice. All exponents $`\log_H N`$ lie in a compact subinterval of $`(2,\infty)`$.

## 2. A common choice of primes

Carry out the preliminary cuts and the separate estimate of pairs with large $`(x,y)`$ as there, fixing the order of the positions. Keep the original scores and pair caps on the remaining part.

Use the labels $`G x,G y,G b z`$. For their first and third positions put

```math
L=\frac{\max(x,bz)}{N(x,bz)},\qquad
D_{13}=\frac{|x n_3-bz n_1|}{(x,bz)}
```

on the original hits with numerators $`n_i`$. On retained triples $`L\gtrsim H`$, since $`x\asymp_*N H`$ and $`(x,bz)`$ is subpower.

Fix an arbitrarily large constant $`C>1`$. Choose $`\kappa'>0`$ sufficiently small for this $`C`$ and the other fixed gaps, and put $`\kappa=\kappa'/C`$. Use all primes

```math
N^\kappa\le\pi\le N^{\kappa'}
```

except the divisors of any $`b`$ in the given products. Their reciprocal sum $`\mathscr H`$ tends to $`\log C`$ by the [prime weighting calculation](../triangle-lifts/hits.md#2-prime-weighting-on-one-opposite-pair), since only subpower many primes are omitted. Take $`2\kappa'<\epsilon`$. With $`\Omega`$ as in [the tensor estimate](tensor.md#1-estimate), insert $`\Omega(D_{13})`$ on the retained scores. The resulting total positive deficit in expectation is at most

```math
O((\log C)^{-1/2})+o(1), \tag{1}
```

with constant independent of $`C`$.

Indeed $`N^{2\kappa'}/L=o(1)`$, so [that calculation](../triangle-lifts/hits.md#2-prime-weighting-on-one-opposite-pair) gives a bound $`O(N^{-2}/\sqrt{\log C})+o(N^{-2})`$ per pair. The displacement is intrinsically the normalized determinant of the two original speeds and numerators. Thus the same weight is used on that pair throughout the products, and the global pair cap gives (1). At fixed $`\kappa,C`$ this weight is uniformly bounded on the positive displacements, by polynomial label heights. All subsequent negligible omissions are therefore still negligible.

## 3. Exact multipliers

Keep the displacement cuts, numerator removals, projection and divisor expansion of One grid §§4–5. The change $`G=G_0 h`$ to projected labels $`v_1=h x,v_2=h y,v_3=h b z`$ preserves $`D_{13}`$, since all numerators change by multiples of their projected labels with the same multiplier. Thus the prime weight can be kept in the projection. With $`g=\gcd(v_1,v_2,v_3)`$ and projected numerator vector $`\mathbf r`$, put $`\mathbf A^0=(\mathbf v/g)\times\mathbf r`$. Then

```math
|A_2^0|=\frac{(v_1,v_3)}{g}D_{13}.
```

Write $`b_i`$ for the divisors used on the three positions, $`g'`$ for the common gcd of the divided labels, and $`\mathbf m`$ for the final multiplier vector. The exact change is

```math
(g/g')A_2^0=b_1 b_3 m_2.
```

Every factor in these changes of scale is subpower, hence a unit at every chosen prime for large $`N`$. In particular the weight is exactly $`\Omega(m_2)`$. We may give it value zero at zero, since the smooth displacement cutoffs exclude zero multipliers.

All gcd tests of (6) of [One grid §5](../one-grid/README.md#5-exact-changes-in-the-multiplier-tests) remain as given there. In particular the modulus $`b_*`$ of the second cutoff in the stable tensor divides $`(g/g') h b`$, so no chosen prime divides it. The effective step after division is $`\asymp_* H`$. Use $`H`$ itself for multiplier scaling in that estimate. The chosen prime set lies inside

```math
[H^\kappa,H^{\kappa'/\epsilon}].
```

This enclosing range has fixed ratio of its exponents $`C/\epsilon`$, so taking $`\kappa'`$ sufficiently small ensures the hypotheses of [the tensor proposition](tensor.md#1-estimate). We used only the allowed choices of sublists, including the residue decomposition in the translated case. The fixed gaps for the divided labels hold by the same residue and grid calculations as in the cited transfers.

## 4. Conclusion

Use that tensor proposition in [the integration argument](../one-grid/README.md#6-integration-and-errors) for the partition approximation and its majorant, both with the added weight on the discrete side. The latter use is valid by nonnegativity. The main terms are the unweighted plane integrals with the original normalization, and the errors still have size $`O(T^{-1/20})`$ for a common sufficiently fast growing subpower $`T`$. Thus the geometric strip calculation, Jacobian, signed coefficient sums and single means are unchanged.

This gives the desired bound after restoring (1), taking $`N\to\infty`$ at each fixed $`C`$ and then $`C\to\infty`$. Thus all three product estimates of §1 hold. The [disjoint combination for missing residue bounds](../grid-offsets/transfer.md#4-proof-of-theorem-1) and [packing](../grid-offsets/packing.md) apply without further changes, since both use the product estimates at each fixed gap before their own successive choices.
