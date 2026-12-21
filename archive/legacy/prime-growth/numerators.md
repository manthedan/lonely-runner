# Reading the initial multiplier on numerators

[Statement](README.md) · [The pairing](comparison.md#3-returning-to-the-initial-pairing) · [Conclusion](conclusion.md)

## 1. The local action

Return to (5) and write $`w`$ for a sparse label. Use $`\eta=(x,u,z,\ell)`$ for the base of the incidence and $`n`$ for the sparse numerator. For $`p\in\mathcal E`$ define

```math
J_p(w,n;\eta)=1_{\{p\in U,\ \nu_p(w)=k_p,
n\equiv (w/p^{k_p})\ell_p/v'_p\bmod p\}}.
```

Test the congruence only if the first two requirements hold. On the right sparse input introduce the weight

```math
K_\lambda(w,n;\eta)=
  \prod_{p\in\mathcal E}\frac{1+\lambda J_p(w,n;\eta)}
{1+\lambda/p}. \tag{36}
```

Write $`f_\lambda`$ for (5) with this additional weight on each label, using $`n=wa`$ in the finite variables. This is a finite residue test at fixed $`B`$.

We specify the action of (20) in the original coordinates. For each $`p`$ in the product we use a factor $`I+\lambda H_p^*`$, before division by $`b(\lambda)`$, where $`H_p^*`$ denotes the following operation. Use zero if $`p\notin U`$. Otherwise project by $`E_p`$, pass to the conjugated coordinates in [Reduction §2](reduction.md#2-local-spaces), use $`r_p Z_p^*`$ and return to the original coordinates. This sums exactly the piece actions in (20). Indeed on $`1-E_p`$ the prime is inactive, and the extra real phase in (20) cancels that in $`U_p^*`$. The unit rotations at other primes preserve (5) and all these operations on the tests. They multiply $`a'_q,\ell_q`$ simultaneously by units, commuting with the projections and conjugated dilations. This also verifies independence of the extra pieces used later in $`L`$.

On integral $`\ell`$ and a sparse function independent of $`\ell_p`$ before application, the action for $`p\in U`$ on the sparse part is

```math
F(a'_p)\longmapsto
\int_{\mathbb Z_p} F((a'_p-\ell_p/v'_p)/p+c)\,dc, \tag{37}
```

suppressing the other coordinates. In fact $`r_p Z_p^*`$ substitutes $`a'_p/p`$. The shift $`\ell_p/v'_p`$ inside the integral average can be absorbed in $`c`$.

For a subset $`Q\subseteq\mathcal E`$ put $`q=\prod_{p\in Q}p`$. On its unit event the product of operations (37) gives positive averages of affine copies in the [incidence space](../marked-annuli/incidence.md#2-an-abstract-hilbert-space), with unchanged real arguments and finite volume divided by $`q`$. To see this, use the scalar multiplier $`1/q`$ on the finite variable, adjusting the translations by units at $`p\mid q`$. The omitted rotations preserve the original masks, which depend only on the gcd at each place. The affine copy with this scalar uses the real test rescaled in advance by $`q`$, giving precisely the unchanged real argument. The translations at all fixed places can be realized simultaneously by rational shifts, since the masks on integral numerators have period the label and the denominators in the shifts are fixed for this block. Equivalently use the open stabilizers from the cited incidence construction.

## 2. Cost in the incidence

Expand both $`A_\lambda f`$ and $`f_\lambda`$ by subsets $`Q`$, at $`a\le\lambda\le 2a`$. We compare their finite factors on the right of (35). Measure the error by the sum of absolute majorant means for sparse tests of error width one, integrated in the horizontal and integral vertical finite variables. Thus one unrestricted label contributes $`1/N`$ before a restriction on the numerator. We permit positive averages of tests, and differences of nested masks with the mean of their nonnegative difference. We claim the error is

```math
O_K(R^{-1/2}). \tag{38}
```

All statements concern limits at fixed $`B`$.

If $`\nu_p(w)\ne k_p`$ at any $`p\in Q`$, the term in the expansion of (36) vanishes on that label. For (37) with these labels use the volume factor $`1/q`$ from §1. Group by entire sublists with the indicated property. After summing the coefficients $`\lambda^{|Q|}/b(\lambda)`$, their cost is at most

```math
\limsup_N \frac1N\sum_w
\sum_{\substack{p\in\mathcal E\\\nu_p(w)\ne k_p}}
  \frac{\lambda}{p}.
```

Indeed the weights $`\lambda^{|Q|}/(q b(\lambda))`$ are a probability law with inclusion probabilities $`\lambda/(p+\lambda)`$. The last display is $`O_K(e^{2\epsilon B}/R)`$ by (3) for high labels, by [the second bullet of the reduction](reduction.md#1-starting-with-a-discrepancy) and $`\sum_{p>R}1/p^2\ll1/R`$ for low labels.

On the remaining sublist with $`\nu_p(w)=k_p`$ throughout $`Q`$, the action (37) at all these primes gives exactly the product of the congruence indicators in (36), with the retaining mask replaced by its average on independent uniform numerator coordinates at $`Q`$. Indeed integrality of the changed numerator requires $`a'_p\equiv\ell_p/v'_p\bmod p`$ and then the changed numerator is uniform at that prime. Both the old mask and the average are bounded above by the mask with all numerators made units at $`Q`$. This follows by the decreasing property in the gcd. Their differences from this upper mask are bounded by the indicator that some numerator there is divisible by its prime, with the corresponding average for the averaged mask.

These comparisons can be made on legitimate tests. Fixing the numerator gcds at $`Q`$ to any allowed values gives a decreasing mask on this sublist. At any one center where two of these labels are available, each is still an available competitor of the other after resetting those gcds, since their valuations coincide throughout $`Q`$. Thus at most one is retained. This proves the required uniqueness for the reset and upper masks, which still have period the label. We take finite mixtures for the average and then use the prescribed residue restrictions. These tests and their affine copies may all be included as in [the height-free inputs](../prime-moving/height.md#1-a-single-conditional-mean).

Integrating the product of the congruence indicators in $`\ell`$ now costs at most $`1/q`$ at any original numerator. The initial primes do not divide $`m`$. Hence each such label contributes to the difference at most

```math
\frac2{qN}\sum_{p\in Q}\frac1p
```

before the subset coefficients. Summing as before costs $`O(\sum_{p>R}p^{-2})`$. This proves (38).

In using mean errors, the [physical incidence bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables) applies with these majorants. Indeed for each base point the distinct-center expectation before marking is the product of the means. This is valid also for affine copies, nested differences and finite mixtures by the conditional moment formula and linearity. The single terms have the same bound in absolute value after marking. With nested masks one can take the actual nonnegative difference as the majorant, by the same expansion at distinct centers.

## 3. Moment bounds on the numerator weights

For real $`\lambda\in[a,2a]`$, at every fixed base the unrestricted uniform sparse numerator at each label satisfies

```math
\mathbb E_n K_\lambda\le1,\qquad
\mathbb E_n K_\lambda^2\le e^{O(B)}. \tag{39}
```

For a complex parameter $`t`$ with $`|t|\le8a`$ we have

```math
\|f_t\|\ll_f e^{200 a^2 B}. \tag{40}
```

To verify both assertions use the Chinese remainder theorem. At each prime where the congruence in (36) is tested, the expected multiplier is one and its absolute second moment is

```math
1+\frac{|t|^2(1-1/p)}{p|1+t/p|^2}.
```

At omitted primes the multiplier is $`(1+t/p)^{-1}`$. This gives (39) and bounds the second moment for complex $`t`$ by

```math
\exp\left(128a^2(B+O(1))+32a\,\rho\right),
  \quad \rho=\sum_{\substack{p\in\mathcal E:\\p\notin U
\mathrm{or}\ \nu_p(w)\ne k_p}}\frac1p.
```

The integrated sum of $`\rho`$ in the horizontal data and over the sublist with mass $`1/N`$ per label is $`O_K(e^{2\epsilon B}/R)`$ as in §2, since $`p\notin U`$ costs at most $`1/p`$. Use also $`\rho\le B+O(1)`$. Thus the integrated cost of $`e^{32a\rho}`$ is bounded. The squared norm in the sparse variables can be computed label by label by uniqueness of the winner. Dropping the mask after squaring gives the uniform numerator average by the same real and finite volume cancellation as in [the elected norm bound](../marked-annuli/incidence.md#2-an-abstract-hilbert-space). This proves (40).

## 4. A single point with residues on a plane

We spell out one conditioning input for [the concentration step](conclusion.md). In the [height-free single mean](../prime-moving/height.md#1-a-single-conditional-mean), with arbitrary joint observations on a rational plane, we may impose a fixed residue condition on the sparse numerator, depending on its label. The modulus $`b`$ can be any fixed integer before the limit in $`N`$.

Indeed include $`b`$ as a divisor of the common principal level $`M'`$ in [the one-digit shifts](../pair-sparse/shifts.md). Use the lifting primes $`p\equiv1\bmod M'`$. The low-label replacement $`n'=pn-s M' u`$ preserves the prescribed residue modulo $`b`$. The threshold and high-label shifts add multiples of $`M'`$. All the conditional unmarked first and covariance formulas used for such subcounts are provided by [the affine theorem](../slope-colors/affine.md#1-statement). In particular the conditional variance and one-digit discrepancies use the actual restricted subcounts, including disjoint residue classes and any additional threshold tests. At the batch comparison the shared-center upper bounds remain valid by dropping the extra restrictions there, so the centered second moment bound uses the corresponding restricted means. In [the simultaneous lift](../pair-sparse/comparison.md#3-back-to-the-source) all target translates by multiples of $`M'`$ preserve the extra test, and the comparison from the source simply uses the same restricted count at $`pt`$. All period averages can be taken at these fixed levels. Hence the proof of the single mean is unchanged including the use of a basis of the plane for arbitrary collections of marks there. The auxiliary primes in this argument are separate from those in the fixed numerator test.
