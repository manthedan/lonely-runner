# Conditioning on the ordinary observation

[Main results and proof index](README.md)

We finish [the theorem](README.md#2-result) in the model with two independent phases. Keep the notation $`J,J_p`$ of [the lifting comparison](residues.md#2-the-general-one-sided-bound). At any fixed common principal level $`m_0`$ we already know that tests of primary position and original residue have the desired answer, by [the residue calculation](residues.md#3-identifying-the-numerator-residue).

## 1. Centered tests

Use the centered product $`F`$ of [the shift calculation](shifts.md), with at least one active factor. Let $`D_p`$ be the complement of $`B_p`$, so that $`G`$ contains the span $`\mathcal R`$ of the columns in all active factors. Use primes $`p\equiv1\bmod m_0`$. At this restriction, the whole transformed test $`F'_p`$ can be read at the ordinary prime operation on the source data. Include the convention that loss of primitivity gives value zero, using the ordinary prime operation on the primary factor for this purpose even when it is inactive. The actual translation and the ordinary operation agree on all required data when $`j\not\equiv0\bmod p`$. The cost of the other indices in the sum of narrowed terms with factors $`p^2`$ is bounded by a convergent series by [the lift](lifts.md#1-dual-translations).

Let $`\phi(y)`$ be a nonnegative continuous majorant of $`|F|`$ with compact position support. For $`S_P=\sum_{p\le P}1/p`$ on the indicated progression,

```math
\sum_{p\le P}p^2 J_p(\phi'_p;D_p)
  =\sum_{p\le P}\frac1p J(\phi;D_p)+O_\phi(1). \tag{1}
```

Indeed replace $`D_p`$ by the corresponding union of sparse rectangles from [the shift calculation §1](shifts.md#1-reducing-to-restrictions-on-the-two-sparse-labels) and omit the exceptional primitivity condition in $`\phi'_p`$.
 The area errors including the indicated multipliers are $`O_\phi(1/p^2)`$ at each prime. At fixed prime the remaining equality is exact on every rectangle by [the primitive mixed identity (2)](reference.md#1-the-model) at scales $`p`$ and $`1`$.

We will show

```math
\sum_{p\le P} p^2 J_p(F'_p;D_p)=o_F(S_P). \tag{2}
```

This suffices. Apply [the one-sided comparison (2)](residues.md#2-the-general-one-sided-bound) to $`\phi+F`$ and $`\phi-F`$ and use (1). It gives

```math
\sum_{p\le P}\frac1p J(F;D_p)=o_F(S_P),
```

since $`S_P\to\infty`$. The [shift estimate](shifts.md) allows removal of $`D_p`$ here at the same error. Thus $`J(F)=0`$.

## 2. Conditional prime means

Write $`T_p F`$ for the conditional expectation of $`F'_p`$ over the new prime choices at a given primary point and the old levels in the unmarked Haar law. Indeed in the source frame $`M(s)`$ the actual passage to $`p s`$ is exactly the [prime operation](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step), since

```math
M(p s)=\operatorname{diag}(I_d,p)M(s)\operatorname{diag}(I_d,1/p).
```

It uses only the additional line in each factor at $`p`$, independent across factors and primes conditionally on the old data. Marking the unweighted primary point does not change these laws, since in a local old frame the point is specified by the integral column in that frame. All these operations at fixed primes are continuous in local charts of the corresponding finite covers, with the point and old residues specified.

The absolute integral of $`T_p F`$ in the Haar incidence law is $`o_F(1/p)`$. For each fixed target position and old residue the transformed test has conditional mean tending in $`L^2`$ on the source fiber to its target fiber integral, which is zero. This is [mixing at one primitive incidence](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber), with the ordinary product operators on the other factors. The dimension $`d\ge2`$ is used here. Bounded convergence in target position gives the assertion by changing from target height $`p z`$ to source height $`z`$. Therefore the absolute contribution of $`T_p F`$ to (2) is $`o_F(1/p)`$ per prime. In fact drop $`D_p`$ and the horizontal mark after taking the absolute value. Use [the unmarked conditional pair identity](reference.md#1-the-model) at scale $`p`$ against the sum of $`|T_p F|`$. The factor $`1/p^2`$ in that identity cancels $`p^2`$ in (2).

## 3. Centered prime differences

Consider any block $`Q\le p<2Q`$, including any partial block, and put $`R_p=F'_p-T_p F`$. Replace the restrictions $`D_p`$ by sparse rectangles as in §1, at total cost $`O_F(1/Q)`$ with the multipliers included. Partition each list using all its rectangle sides for all these primes. For each pair of resulting sublists the prime subset for which these restrictions pass is fixed. The partitions are finite at fixed $`Q`$, with sizes bounded independently of $`N`$. We may extract for that block to fix the subset tables and all required limits of the sublists.

Fix one pair of sublists, and sum over its designated prime subset. For each primary incidence sum at each sparse pair before taking absolute values. With these labels and errors fixed, the primes passing the two narrowing tests belong to an interval, since the requirements are $`p\xi_i\in E_i`$. The winner tests are independent of $`p`$. Thus we can bound the absolute sum by twice the largest absolute partial sum of $`p^2R_p`$ on the ordered subset at this primary point.
 Only the sparse pairs in enlarged symmetric windows $`[-C/Q,C/Q]`$ and primary points in a fixed horizontal ball with $`|z|\le C/Q`$ can contribute. Drop the horizontal mark. This bound can first be applied on a compact primary cutoff before passing to the limit. Its right side uses only the unmarked product of the enlarged sparse counts with an ordinary incidence test at finitely many levels.

Use the unmarked conditional identity again, followed by compact exhaustion. On the fixed pair of sublists the enlarged sparse term has conditional expectation at most

```math
\frac{C'}{Q^2}\,\rho_1\rho_2,
```

where $`\rho_i`$ denotes the limiting sum of the winning fractions on the indicated sublist divided by $`N`$. The primary incidence window has Haar measure $`O_F(1/Q)`$. Conditionally on its old data, the $`R_p`$ in the unmarked law are independent, centered and bounded by $`2\|F\|_\infty`$. Hence the expected largest absolute partial sum is $`O_F(Q^{5/2})`$ by the $`L^2`$ martingale maximal inequality. This gives a cost $`O_F(\rho_1\rho_2/\sqrt Q)`$. The products $`\rho_1\rho_2`$ sum to at most one across the whole partition, with no dependence on its complexity.

Summing over dyadic blocks and using §2 proves (2).

## 4. Identification

Take a compact chart test on the whole incidence space at a fixed level. Finite sums of products of a primary test and tests in the other factors suffice by approximation. Subtract the Haar mean in each other factor and subtract the primary fiber mean at fixed position and original residue. The latter mean is continuous on position charts by choosing continuous reference frames and integrating over a fixed invariant probability, as in [ordinary incidence](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence). We may keep position supports away from zero before exhaustion.

All products with at least one centered factor have vanishing $`J`$ by §1. They also have zero integral against the ordinary marked primitive incidence, by the [ordinary first moment](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence) with [additional factors](../progressions/incidence.md#6-other-independent-observation-factors), transferred to the torus by [the same large generator coupling](reference.md#1-the-model). The remaining position and residue term is covered by the residue calculation. Thus for every such test,

```math
J(F)=\mu_1\mu_2\,\mathbb E\sum_{\mathrm{prim}} r F. \tag{3}
```

The unmarked dominating measures on both sides are finite on every bounded position window by ordinary intensity and the conditional pair identity. Increasing the levels therefore gives (3) on the full incidence space by exhaustion. This is (1) of [the theorem](README.md#2-result) in the torus model.
