# Cancelling the three residual factors

[Main results and proof index](README.md)

Use the heavy and light classification in [Alignment](alignment.md), with one ordinary window in each role. When all roles are heavy that chapter already gives the required saving. Otherwise choose one light position $`i`$ whose ordinary window $`\mathcal D`$ is much larger than the windows in the other two positions. We write $`j,k`$ for those positions and use $`K`$ for the designated divisor as in Alignment.

The auxiliary subtraction below is useful because a diagonal square in a light role may reach exponent one on the sector of Alignment. In that event the projection itself forces the same large prime to divide all the effective multipliers.

## 1. Parameter order and claim

Write $`\gamma`$ for the prime exponent of $`\mathcal D`$. For every $`\pi\in\mathcal D`$ assume each support contains fewer than $`N\pi^{-1/3}`$ labels divisible by $`\pi`$. Take $`\gamma`$ sufficiently small absolutely. Use a common tolerance $`s`$ for heavy roles, and take the other ordinary exponents $`\beta_j,\beta_k`$ sufficiently small, so

```math
s+\beta_j+\beta_k=o(\gamma)
```

in the outer-limit notation of Alignment. Thus each fixed choice has positive exponents, and the assertion is for all sufficiently small ratios. All windows and tolerances satisfy [Decomposition](decomposition.md) in its original range, including after the changes of tests below. In particular use the same central arcs and strip cutoff $`\eta`$ for all terms.

For independent uniform signs $`(\varepsilon_\pi,\zeta_\pi)`$ at the primes of $`\mathcal D`$, make a second triple of tests as follows.
* In position $`i`$, replace the ordinary test by an auxiliary test on $`\mathcal D`$ with signs $`\varepsilon_\pi`$.
* In position $`j`$ keep the ordinary test and multiply by the auxiliary one on $`\mathcal D`$ with signs $`\zeta_\pi`$.
* In position $`k`$ do the same with signs $`\varepsilon_\pi\zeta_\pi`$.

Use tildes for the second triple. Then for some $`c>0`$

```math
\big|\mathcal I(R_i R_j R_k)-
  \mathbb E\mathcal I(\widetilde R_i
\widetilde R_j\widetilde R_k)\big|\ll\mu H^{-c}. \tag{1}
```

This is a statement on the three residual factors. For the three **full** factors the second term alone costs $`\ll\mu H^{-c}`$ by [Common](common.md). Indeed taking expectation forces the same prime in the three auxiliary tests and all the other weights can be dominated by subpowers. We still have to keep the terms with at least two central factors in the expansion of that second term.

## 2. Designation and matching

For either triple write $`L`$ for the short part called $`L_0`$ in Decomposition. Expand the product of residual factors as the product of the good factors plus

```math
\sum_{\varnothing\ne A\subseteq\{i,j,k\}}(-1)^{|A|+1}
\prod_{a\in A} L_a\prod_{a\notin A} R_a.
```

The product of good factors costs a power saving by Hölder. This also holds after expectation, since the estimates hold for each marginal sign sequence outside a set of probability smaller than any fixed inverse power, and the unexceptional upper bounds needed on the discarded set are merely polynomial by the finite sums.

Fix a nonempty set $`A`$ giving a nonzero product. Only heavy roles can lie in $`A`$, so $`i\notin A`$. Designate one role in $`A`$, say $`j`$. This is without loss since all auxiliary signs will be averaged out. Split its short part by the divisor $`K`$ of Alignment (1), at a cost $`\lesssim H^{4s}`$, with amplitude $`\lesssim H^{-1+4s}`$. Use the corresponding sector. In particular

```math
\pi\nmid K\qquad(\pi\in\mathcal D), \tag{2}
```

because its mass is at least $`H^{-4s}`$.

In the original product we may discard the part of $`R_i`$ whose window primes do not divide $`q`$. Indeed this part, with its primes kept together, cannot reach the sector threshold of Alignment §2. If it did, the whole square would reach threshold, some projected summand or constant would do so, and the light assertion there would require $`\gamma=O(s)`$. The other factor is controlled by Alignment (2), so Cauchy gives a power saving. At the remaining points split $`R_i`$ into its summands for $`\pi\in\mathcal D`$ dividing $`q`$, with subpower multiplicity at that point.

In the second product use linearity in the tests and take the expectation **without** deleting any signs. By the definition of $`\widetilde L_j`$, its auxiliary prime divides $`q`$. The expectation forces the same $`\pi\in\mathcal D`$ in every position. Thus the factor at $`i`$ is now identical in the two products. The other positions have either $`L`$ or $`R`$, originally evaluated with their own ordinary tests, and in the second product with the additional requirement $`\pi\mid m_{\mathrm{mult}}`$ for the actual multiplier. This specified prime is inserted into $`D_0`$ in the second product.

## 3. Common component indices

At a fixed $`q,u,\pi`$ compare the two systems in each position other than $`i`$. Use notation $`k_*,d,r`$ for the components in this comparison, so $`q=k_*dr`$. Write $`D_0`$ for the original specified divisor, either one or a prime of the ordinary window dividing $`q`$. The other ordinary primes stay in the remaining test with all divisors of $`q`$ excluded. In the second product $`D_0`$ becomes $`\pi D_0`$. Consequently

```math
(D_0,\pi)=1,\qquad [D_0]\le\beta_j+\beta_k.
```

First remove from either system every component failing

```math
\frac{k_* r}{(K,k_* r)}\le H^{\gamma/10},\qquad
H^{1-\gamma/10}\le d\le H^{1+\gamma/10},\qquad
Q\le H^{\gamma/10}. \tag{3}
```

The designated component always satisfies (3) by Decomposition (2). For the other role, if its discarded whole components reach threshold, some constant or operator summand does so, contrary to Alignment (3). This procedure applies with the $`K`$-dependent restrictions for either system. The subpower multiplicity of $`\pi`$ at each $`q`$ is allowed in all the square estimates. Use the whole component bound for the factor at $`i`$.

For the retained indices, $`\pi\nmid k_*r`$ by (2)–(3) and therefore $`\pi\mid d`$. Since $`\pi D_0\mid d`$ and $`d/(\pi D_0)>1`$ for large $`H`$, no central terms are removed in either component. In the first product the condition $`k_*=(v,q/D_0)`$ already excludes $`\pi\mid v`$.
 In the second remove all labels divisible by $`\pi`$ in these components. In the designated role their absolute contribution is

```math
\lesssim H^{-1+4s}\pi^{-1/3}
```

by the first norm bound in Decomposition, defining the membership in $`L`$ before this removal. This gives the needed saving with Alignment (2) on the other factors. In the remaining role the last assertion of Alignment §2 excludes threshold for this label restriction.

Now the label condition $`k_*=(v,q/D_0)`$ and the condition $`k_*=(v,q/(\pi D_0))`$ are identical. For $`L`$ the remaining cuts also agree: the tests of Decomposition (2) concern the same scales, masses before any restrictions in this chapter, and indices $`k_*,d,r`$. The extra requirement on the auxiliary prime holds automatically. All comparisons therefore concern the same components on the same label sets.

Projection to exact conductor $`r`$ commutes with restriction of the original summation variables. Consequently the difference between the two components is exactly the original projection with

```math
\pi\nmid m_{\mathrm{mult}}. \tag{4}
```

We control it on two sets of indices.

## 4. Small conductor and offset

Write $`U_0=\max(1,|u'|)`$ in the role being compared. Assume first that

```math
rU_0\le H^{\gamma/10}.
```

This includes the designated role and all small-offset constants. Put $`m_{\mathrm{mult}}=D_0 n`$, $`v=k_* w`$ and $`E=dr/(\pi D_0)`$. Thus $`w`$ is a unit modulo $`\pi E`$ and $`r\mid E`$. For $`\pi\nmid n`$ we can average the rational phase $`e(nwa/(\pi E))`$ over all numerator lifts of a fixed unit residue modulo $`r`$ before projecting further to exact conductor.

If $`\pi\mid E`$, averaging the final digit modulo the $`\pi`$-part of $`\pi E`$ gives zero. Otherwise the Chinese remainder theorem gives

```math
-\frac1{\pi-1}\,e(nw\bar\pi a/E)
```

before the remaining unit average modulo $`E`$, with $`\bar\pi`$ the inverse modulo $`E`$. For $`\pi\mid n`$ the second exponential alone gives the original phase. Therefore the difference (4) is the second component divided by $`\pi-1`$, minus $`1/(\pi-1)`$ times the projected sum with the second exponential and **all** $`n`$. The real offset and smooth test are unchanged.

This last unrestricted sum is negligible to arbitrary order. If an ordinary prime remains active, fix it and put $`n=P_1 n'`$ with that prime $`P_1`$; otherwise take $`P_1=1`$. It is a unit modulo $`E`$. The rational phase has denominator $`E>1`$, while the smooth length relative to that denominator is

```math
\frac{H\pi}{Q d r P_1}\ge H^{\gamma/2}
```

eventually by (3) and the size separation. The entire real displacement over the smooth interval is $`O(U_0)`$, so smooth summation gives the assertion uniformly in numerators. There are just polynomially many terms, and exact conductor projection has at most a subpower cost in supremum norm.

We can thus use the factor $`1/(\pi-1)`$ in the designated position with the bound $`H^{-1+4s+o(1)}`$, or in the other position with the whole component square bound (2) of Alignment. In either case it gives a power saving.

## 5. Other operators

The remaining case occurs only in the nondesignated position other than $`i`$, and uses operator summands in Alignment. Apply [the conductor formula](../speed-energy/projection.md#2-a-projected-kernel) to the first component with restriction (4). A summand with projector divisor $`a'`$ already requires the actual multiplier to be divisible by $`d/a'`$. Since $`\pi\mid d`$, (4) eliminates it unless $`\pi\mid a'`$. For the latter summands impose (4) by subtraction on the new multiplier. The bounds of Alignment apply to the unrestricted operator and the further restricted one because $`\pi\nmid r`$. The whole family of differences has the height comparison of Alignment §3 whenever its square reaches threshold: it is a difference of two selections of whole components with the same restrictions (3). But at threshold some summand would require $`[a']=O(s+\beta_j+\beta_k)`$ by Alignment (3), impossible since $`[a']\ge\gamma`$.

This proves that each difference costs a power saving. More explicitly, telescope the two changed positions with the common factor at $`i`$ left in place. Bound the designated difference pointwise and the two whole factors by their squares. For the other difference use its small square and bound the designated factor pointwise. The costs of all choices of $`K`$ are covered by the threshold convention of Alignment §2. This proves (1).
