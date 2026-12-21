# A positive rectangle and the thresholds

[Statement](README.md) · [Inserting the tests](insert.md)

## 1. The common division

Suppose the theorem fails. It suffices to work at a fixed $`\alpha<1`$, since one can use a countable sequence increasing to one. Choose the failing sparse position, called $`y`$, and restrict its profile to the failure set where the series diverges at this exponent. There is a nonzero discrepancy kernel on a positive-measure part of the restricted product. Call the opposite position $`x`$.

Use [the rank restriction, medians and common division](../prime-moving/ranks.md#1-choosing-two-parts) through §3 there. This gives two new tests with nonzero discrepancy, retaining the labels' original profile records and dividing labels and progression coefficients by the same integer. In this step we may remove competitors from the election as in that argument, since the discrepancy change can be arbitrarily small. The original high bits are preserved at every fixed prime, as the common division subtracts identical valuation amounts and divides every coefficient. The law of the retained profiles on side $`y`$ is dominated by the original restriction, so the failure property persists.

Use the notation $`W,x,y,v_N`$ for the resulting election list, tested labels and progression, extracting new joint laws as needed. At every fixed $`p`$ the remaining common coefficient exponent can be taken eventually fixed, say $`k_p`$, or tending to infinity. In the latter case neither tested label is high, by the [valuation bound after division](../prime-moving/ranks.md#4-proof-of-theorem-2). The latter primes have finite reciprocal sum. Indeed use on just these primes the fixed thresholds $`2C_p+A_p+1`$ of that argument, missed by both labels there. A divergent sum would contradict the [fixed-power support condition](../prime-broad/README.md#2-the-support-condition). We use the [height-free inputs](../prime-moving/height.md) for this and throughout.

## 2. The rectangle

Recompute the kernel on the tests after division, including the original profiles and all the new clipped valuations $`\min(\nu_p(w),k_p)`$ at the primes with fixed $`k_p`$. Choose a sign and a rectangle of positive masses with signed row and column integrals bounded below by a fixed $`\gamma>0`$ almost everywhere. We can also require the signed kernel to be bounded below by a fixed positive number on at least $`80\%`$ of each row and column. In fact approximate a positive superlevel set by finite unions of cylinder rectangles and take one rectangle on which the relative error is arbitrarily small. Delete the rows and columns with more than a small fraction of error, using boundedness of the kernel. Realize these restrictions as sublists as in [the rank argument](../prime-moving/ranks.md#1-choosing-two-parts), without changing the election. Write $`\Delta`$ for discrepancy with this sign, and $`\mu_x,\mu_y`$ for the profile measures on the two parts.

By [the typical clipped exponent comparison](../prime-broad/support.md#1-the-rectangle), outside a set of primes of finite reciprocal sum both parts satisfy

```math
\mu_i\{\nu_p(w)<k_p\}\ll1/p,\qquad i=x,y. \tag{2}
```

Moreover for all sufficiently large primes with fixed $`k_p`$ omitted from (2) by that comparison, the mass of high labels on either part is $`O(1/p)`$. Indeed the preliminary majority estimate (17) in that proof holds at all sufficiently large primes with positive fixed threshold, and the exceptional primes have typical clipped exponent strictly lower than the threshold. Threshold zero needs no exception.

Keep the primes with (2), discarding also the divisors of $`m`$ and finitely many small primes, and call the resulting set $`\mathcal P`$. The contribution to (1) off $`\mathcal P`$ is almost surely finite because

```math
\sum_p p^{-2}\exp((\log p)^\alpha)<\infty.
```

Thus almost every $`y`$ profile must fail (1) on $`\mathcal P`$ alone. On this prime set write **high** for $`\nu_p(w)>k_p`$ and **equal** for $`\nu_p(w)=k_p`$. We use $`\nu_p`$ on limiting profiles only in tests of these bits and the below-threshold bit. All computations at a finite set of primes take place on the eventual tail in $`N`$.

On any selected tested role allow cylinder restrictions depending on the indicated primes and fixed numerator cutoffs. All the upper estimates below use a common enclosing bound on the two sparse windows and on $`J`$. On the ordinary column at the chosen layer write $`v'_p=v_N(j)/p^{k_p}`$ in local residues, interpreted in the limits. The condition $`p\nmid v'_p`$ misses at most $`1/p`$ of the horizontal box. This follows by the fixed-level horizontal law since at least one divided coefficient, including the offset, is a unit.
