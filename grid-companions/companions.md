# Ordinary progression factors alongside marked grids

[Main results and proof index](README.md)

## 1. The system and conclusion

Allow a fixed finite system of the presentations in [the relative Haar law](../relative-lattices/mixing.md#1-the-relative-haar-law). Thus the horizontal lattice $`B`$ in dimension $`d`$ has covolume $`1/N`$ and a basis tending to zero, the speed on layer $`k`$ is $`a(b)+h\cdot k`$ with integral coefficients, and no nonzero relation of bounded size in $`(b,k)`$ persists. The linear step is $`g>0`$ with $`a(B)=g\mathbb Z`$. Presentations are pairwise noncomparable on every subsequence as in that law. We use the full ordinary observations including offsets, at all fixed principal levels.

In any one-dimensional factor we may mark the linear lattice by arbitrary horizontal marks as in [the grid separation theorem](../grid-independence/separate.md#1-phases-and-observations). That is, the marks refer to the zero layer, with no restriction on how many free offsets the same factor has. We take the generator of the horizontal lattice with speed $`g`$, reflecting the coordinates if necessary. The linear observation is then the grid with step $`g`$. We use time uniform modulo $`N!`$.

**Claim.** In any joint limit the observations have these laws.

* The linear lattices with all their marks in the designated factors have their individual grid laws, independently between factors.
* The remaining factors have their independent ordinary Haar laws. In a designated factor, conditionally on its linear observations, the extra offsets have their usual Haar law independently of its marks. This assertion includes the extra levels.

The same conclusion holds jointly independently of any bounded observation of $`Gt\bmod1`$, possibly changing with $`N`$, provided

```math
G/\gcd(G,g)\longrightarrow\infty \tag{1}
```

in every factor. We mean independence in any joint limiting law. One may omit $`G`$ altogether, with no condition (1).

We prove both assertions using the original system and a doubled system with second time $`t+j/G`$, where $`j`$ is deterministic and satisfies [the condition for separated copies](../relative-lattices/mixing.md#2-proof) at the chosen shrinking basis vectors in all factors. For the doubled system we assert the same product and conditional laws across **all** the copies, without a weight.

## 2. Structured marks

For bounded-complexity nilsequence marks use the convergence of [the coefficient observations](../nil-marks/coefficients.md#3-the-limiting-measure), after [the reduction](../nil-marks/reduction.md). At one time this is that lemma with marks in the designated factors only. For the two times, its ordinary projection is the full product by the proof of [the relative Haar law](../relative-lattices/mixing.md#2-proof). At the polynomial step we use the same tail Lie algebra proof as in [the shifted calculation](../grid-independence/rational.md#2-structured-marks), now allowing the ordinary offsets. Only the transport of a missing translation needs comment.

The shifted orbit has the same infinitesimal generator and integral time-one action in each orbit frame. In the abelianized coefficient module, missing translations would give the rational fixed point of [the polynomial argument](../polynomial-marks/polynomial.md#detecting-missing-translations) in one factor. For a pure polynomial combination evaluate at the image of $`(j_0,0,0)`$ in the frame at that factor's actual time, including its shift, exactly as in [transport of the fixed point](../polynomial-marks/polynomial.md#transport-of-the-fixed-point). The vertical coordinate again disappears by shear invariance. In dimension one a mixture with an offset vector is also possible. The orbit offsets are vertical at either time, as are the images of horizontal linear polynomial covectors under the determinant identification. Thus the transported point still has a bounded horizontal coordinate $`b`$, in the horizontal lattice up to a fixed denominator, and the fixed point equation gives $`a(b)+h\cdot k=0`$ for the nonzero fixed offset combination $`k`$. Clearing denominators contradicts the relation hypothesis. This verifies all changes in the abelianized argument. The lower central lifting is unchanged.

For structured marks of the zero layer the limiting law is independent of the offsets conditional on the linear observation. Indeed restricting the coefficient group to the zero layer sends its Haar fiber at an extended frame to the Haar fiber at the linear frame, independent of the offset coordinates. In the logarithm coordinates this simply discards the monomials using layer variables, preserving the integral periods on the retained monomials. All values at zero-layer columns use only this restriction.

## 3. Removing arbitrary marks

Use the expansion into terms $`V`$ in [the entropy argument](../grid-independence/entropy-shifts.md#1-reduction), now allowing a further bounded continuous compactly supported test of all ordinary observations. Within each designated grid use ordinary linear frame charts for the marked positions. The product case without a residual follows from §2 by taking limits of fixed structured approximations. It suffices to show that each term with a residual has zero mean. Use induction on the number of factors plus the number of offsets. A copy can be treated separately from its shifted copy. Every assertion of §2 persists on these subsystems and when using only a saturated submodule of offsets.

Use the divisions at [active positions](../three-marks/shifts.md#1-active-positions). At the chosen finite set of primes outside the fixed levels, divide every speed row, including offsets, by the common prime powers. The time change preserves the single-time joint law. In the doubled system take the shifted times multiplied by the same common divisor, leaving the original phase differences unchanged. More explicitly the new rows at the new shifted phases give exactly the original observations after the time substitution. Use subsequences fixing the divided activity at each prime, and make each finite division before the limit in $`N`$. Thus one can use the same original joint limiting law of the observations and their horizontal marks to read any of the induced finite shift arrays. For products of primes the divided row at each prime changes only by a unit.

Pass to primes of divergent reciprocal sum with a fixed set of factors having nonzero divided horizontal row modulo the prime. Call these factors active. If none of the active factors contains a residual, take shifts $`t\mapsto t+ms/p`$ in the divided system. They preserve the linear observations at the old levels and all the horizontal marks in every inactive factor. The latter assertion includes the conditional means $`G_e`$, by approximation with horizontal structured marks. In the active factors approximate each $`G_e`$ by a fixed structured mark, with arbitrarily small mean error uniform in the shift by time invariance. One may enlarge $`m`$ for the chosen approximations and omit its prime divisors. Leave all the $`G_e`$ and residuals in the inactive factors outside the average.

Apply the [product shift lemma](../marked-pairs/shifts.md#2-statement) to the ordinary test with the structured marks in the active factors. The test is approximable at fixed levels by continuous tests in $`L^2`$, and §2 gives the reference measures at all the finer levels needed for each fixed $`p`$. As in [the inactive case](../three-marks/shifts.md#2-primes-at-which-no-position-is-active), passing to a subsequence of primes, this average tends in reference $`L^2`$ to the conditional mean on a strictly smaller system. It integrates over every active factor, and in each inactive factor keeps only the linear observation and the saturated submodule of offsets where the divided row eventually vanishes modulo $`p`$. At least one factor or offset is removed since some divided entry is always a unit. The projection is thus a test of the smaller ordinary system. Its pairing with the untouched marks vanishes by induction, since all residuals are retained. Let the approximation errors tend to zero to conclude this case.

Otherwise choose a residual in an active grid as target. Use [the entropy argument](../grid-independence/entropy-shifts.md#2-a-cut-at-high-primes) on this target, imposing its cuts on **every** position including the ones contributing only $`G_e`$. All these positions are in linear grids. The ordinary product law required for the cuts follows from §2. The independence of the translated target bits given the structured data of their own linear grid uses only [the one-grid lemma](../grid-independence/separate.md#3-conditional-independence-on-one-grid), without conditioning on any offsets or other factors. All other marked positions, including the approximants to the $`G_e`$, are encoded by repetitions as in [the record construction](../grid-independence/entropy-shifts.md#4-recording-the-other-factors). We give details for the extra cost of observing the ordinary factors.

Let $`M`$ be the product of the block of primes and take the array of $`M`$ shifts. In each factor the shifted observation has the form

```math
Y C_s,\qquad C_s=I+(ms/M)e\,\alpha,
```

in the original frame convention, where $`e`$ is the vertical column and $`\alpha`$ the divided speed row with zero vertical entry. A choice of residues modulo $`M`$ suffices for $`\alpha`$ at level $`m`$. To describe the entire array of values of a fixed bounded continuous compactly supported ordinary test to fixed precision, $`O(1+\log M)`$ bits suffice outside an event of arbitrarily small fixed probability at the source. Indeed restrict the source frame to bounded representatives with bounded inverses. This restriction costs arbitrarily little by the fixed marginal laws. Its lift to a principal level $`m M^2`$ uses only $`O(1+\log M)`$ bits for the extra congruences. That level suffices for reading every shifted frame at level $`m`$ since conjugation by $`C_s`$ and its inverse loses at most two powers of $`M`$.

The source real representative requires only fixed accuracy. A small left translation of this representative acts by the very same left translation on every shifted observation with the same congruence data. Compactly supported continuous functions are uniformly continuous under small left translations, by restricting to a fixed compact neighborhood of the support. This proves the claimed description bound. It also applies on finitely many charts by partition of unity. The cost $`O(1+\log M)=o(M)`$ does not affect the entropy argument. Approximation errors in the bounded averaged tests are at most the prescribed tolerance and the discarded probability up to a fixed factor. Take these arbitrarily small.

The [information inequality](../grid-independence/entropy-shifts.md#5-the-information-inequality) now gives zero mean for every term with a residual. This completes the induction. Bounded approximations give the result in the full limiting systems.

## 4. The weight

For the extension by $`Gt\bmod1`$, use time uniform modulo $`N!`$ and $`j`$ uniform modulo $`GN!`$. Conditioned on $`Gt\bmod1`$, the times $`t,t+j/G`$ are independent uniform lifts. The deterministic separation in §1 holds in probability, by [the calculation at shrinking basis vectors](../relative-lattices/mixing.md#2-proof) and (1). The doubled result for those deterministic shifts therefore gives the product law of two independent copies after averaging over $`j`$, by the diagonal argument in [the projection proof](../grid-independence/core.md#1-the-projection). The conditional expectations of bounded continuous tests of the whole system converge in $`L^2`$ to their limiting means by expanding the square. This proves the last assertion of §1. The very same argument with the structured law of §2 gives independence of the full structured observations from the weight, including the coefficient frames at all fixed levels.

## 5. Extra shifted grids

The conclusion in §1 extends to any further finite family of marked linear grids with positive integral steps $`g_i`$ and arbitrary real phases $`\alpha_i`$. There are no offsets in these additional factors. For every pair involving an additional factor and another one-dimensional factor, including the original ones with phase zero, require

```math
\max(a,b)+N^2\|l(b\alpha_i-a\alpha_j)\|\longrightarrow\infty,
  \qquad a=\frac{g_i}{\gcd(g_i,g_j)},\quad
b=\frac{g_j}{\gcd(g_i,g_j)}
```

for every fixed positive integer $`l`$. In the presence of the weight require (1) also at all the added steps. The new marked grids have their separate laws independently of all the original data and the weight.

Indeed the only change for the single-time proof is the exclusion of graphs in the ordinary Lie algebra projection in §2. Between a new factor and another linear projection in horizontal dimension one this is [exactly the phase comparison](../grid-independence/separate.md#2-the-structured-case), whether or not the other factor carries offsets. Higher-dimensional factors have different dimensions. The transported fixed polynomial in a new factor uses its actual phase as in the same proof. The mark argument of §3 is unchanged, retaining the additive phases when dividing all speed rows.

For the projection use the same conditions on the doubled system at pairs involving a new factor. Within the shifted copy the added displacement cancels in the phase comparison. Between copies at any fixed comparison threshold, we need only bounded $`a,b`$, and then the phase difference gains a uniform cyclic contribution of order tending to infinity by (1). The estimate is [the translated subgroup count](../grid-independence/core.md#1-the-projection), with $`j`$ uniform modulo $`GN!`$. This gives all the required comparisons in probability, as needed in §4.
