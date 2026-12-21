# Compact transport and the old numerator residue

[Main results and proof index](README.md)

## 1. A compact source suffices

At each fixed prime in [the lifting argument](lifts.md), let the primary source lattice have shortest length at least $`\delta>0`$. Even without requiring $`C_0\mathbb Z_p^d\subseteq G`$, we may restrict the target to an ordinary compact set of the primary lattice at arbitrarily small total cost on the nonzero levels. The set may depend on the prime. We give the details since this permits the use of target tests which do not inspect that lattice.

Write $`T=[b_1\ b_2]`$ and use the normalized determinant lower bound from [the raw estimates](reference.md#3-nonzero-numerator-levels). Denote by $`n_{12},\xi_{12}`$ the first two numerators and errors. Put $`r(i)=T^{-1}C_0 i`$, and use the central shortest length

```math
\lambda_C=\min_{\substack{i\in\mathbb Z^d\setminus\{0\}\\
n_{12}^T r(i)\in\mathbb Z}}
|(P i,\xi_{12}^T r(i))|.
```

This bounds the ordinary primary shortest length from above by the same inclusion as in [the planar compact cutoff](../planar-moments/compact.md#1-the-horizontal-character). At the target, the central length uses the real map

```math
i\longmapsto (P i,p\,\xi_{12}^T r(i))
```

and the integrality condition on

```math
p n_{12}^T r(i)+ m_0 u^T C_0 i. \tag{1}
```

At $`u=0`$ its minimum is at least $`\delta/p`$, since each allowed $`i`$ then has $`p i`$ allowed in the source.

Away from $`p`$ the condition in (1) is fixed, since the translating term is $`p`$-integral away from $`p`$ in the sense that its denominator is a power of $`p`$. Impose these other congruences first, leaving a full-rank sublattice of the index space. At $`p`$, (1) is a linear functional of $`i`$ parametrized affinely by two coordinates of $`u`$ in a basis of $`G^*`$. Take the precision $`D`$ in the lift large enough that $`p^D G^*\subseteq\mathbb Z_p^2`$. The $`p`$-integrality test then has exactly the Haar law of those two coordinates. Apply the [congruence form of the nondivergence estimate](../level-pairs/cutoff.md#1-an-elementary-nondivergence-estimate). The proportion of choices giving target central minimum below $`\eta`$ is $`O_{p,\delta}(\eta)`$, uniformly in every source triple. Integrating and summing on nonzero levels keeps this error $`O_{p,\delta}(\eta)`$ after the lifting multiplier.

For the other choices, target ordinary minimum below $`\eta`$ costs $`o(1)`$ in the successive limits $`N\to\infty`$, $`\eta\downarrow0`$. Indeed [the two-cutoff argument](../planar-moments/compact.md#4-returning-to-an-ordinary-compact-set) applies directly to the torus. Its only arithmetic input is the bound $`O(\eta'/N^3)`$ for a prescribed nonzero-level triple with third error at most $`\eta'`$ and first two errors in a fixed box. This follows from the area formula there, with zero quadrature error, and still holds when just the first two rows are independent. For clarity, keep their determinant lower bound throughout. If a target shortest vector has length below $`\eta`$ while the central minimum is at least $`\eta`$, the vector has nonzero horizontal character since alternatives to an integral central numerator would change the scaled error by $`N`$ while the predicted error is subpower.
 The $`T_0`$ possible third hits at this pair yield $`T_0`$ distinct linear points by differences from one of them. They are bounded and span at most $`d`$ dimensions by unimodularity and the short vector for small $`\eta`$. Packing at any larger fixed scale $`\eta'>4\eta`$, taking differences within the most populated cell of diameter at most $`\eta'/2`$ and adding the shortest vector where needed gives $`\gg(\eta')^d T_0`$ distinct nonzero-character points of length at most $`\eta'`$. There are $`O((\eta')^d N)`$ candidate indices by the shrinking mesh at fixed $`\eta'`$. Summing the preceding area bound over them and all pairs gives an upper limiting cost $`O(\eta')`$ after division by $`(\eta')^d`$. Send $`\eta'`$ to zero. In using this estimate after lifting, the averaged number of target branches after the Jacobian and multiplier is at most one. This proves compact transport.

## 2. The general one-sided bound

Use a nonnegative bounded test $`F`$ with compact primary position support, on congruence level $`m_0`$. It may use other linear observations. Let $`J(F)`$ denote the limiting integral

```math
\mathbb E\left[Y_1\sum_{\mathrm{prim}} r F\right].
```

At a prime let $`D_p`$ be a label restriction on triples. Use either of these two conventions.

* Suppose $`p\equiv1\bmod m_0`$, and $`D_p`$ requires $`G`$ to contain the $`\mathbb Z_p`$-span of the tested columns, as in [the lift](lifts.md#4-preserving-compact-exhaustion-when-observations-are-unchanged). Write $`F'_p`$ for $`F`$ evaluated at the prime transform of the observations and designated point, with value zero if the point ceases to be primitive.
* If $`F`$ uses only position and residue, take all triples and allow arbitrary $`p\nmid m_0`$. Then $`F'_p`$ uses position $`(x,pz)`$ and original point coordinates $`(j,-p n_3)`$ modulo $`m_0`$. Again give zero value for loss of primitivity.

Write $`J(F;D_p)`$ for the restricted integral and $`J_p(F'_p;D_p)`$ for its source version with $`Y_p`$ in place of $`Y_1`$, using the same source horizontal mark $`r`$. With any label restrictions, define the integrals by extraction with fixed compact cutoffs on the primary factor followed by exhaustion. The dominating limiting integrals are finite by [the unmarked identity](reference.md#1-the-model). Full observations, old residues and prime transforms can be used in compact continuous tests or with null boundaries. The transform is read at a fixed additional level for each fixed prime.

For a finite set of primes $`\mathscr P`$ with weights $`0\le w_p\le C_0`$ and $`S=\sum_{p\in\mathscr P}1/p`$, the lifting comparison is

```math
\sum_{p\in\mathscr P} w_p p^2 J_p(F'_p;D_p)
\ \le\ \sum_{p\in\mathscr P}\frac{w_p}p J(F;D_p)
  +O_{F,C_0}(1+\sqrt S). \tag{2}
```

To verify it, start at each source with the same fixed compact restriction on the primary lattice. By [the nonzero-level reduction](reference.md#3-nonzero-numerator-levels) the computation may be restricted to independent row pairs on nonzero numerator levels and the indicated first-pair determinant bound. Average the translations of the lift, which preserve the desired test under the relevant convention. Drop the costs from the exceptional primary indices and changes to the winner masks by [the mask estimate](lifts.md#2-loss-in-the-sparse-masks). The surviving target has the desired winners, the same horizontal mark and a primitive point. Restrict its primary lattice to a fixed compact set with arbitrarily small cost by §1, taking the largest required compact set over the finite prime range.
 The complete averaged branch count at the target is $`\mathbf1_{p\mid\ell}`$ after accounting for $`p^2`$. Apply [the one-sided level estimate](lifts.md#3-a-one-sided-estimate-at-the-target) with the subset of primes at each triple specified by $`D_p`$. This costs $`O_{F,C_0}(\sqrt S)`$. The remaining positive terms are bounded by their compact-exhaustion values. Let the original source compact cutoff tend to one after the $`N`$ limits. These are exactly the claimed bounds.

## 3. Identifying the numerator residue

Take a fixed continuous nonnegative position test $`\phi(x,z)`$ of compact support and a class $`c\bmod m_0`$. Any restriction on $`j\bmod m_0`$ can be included in the mark. Denote by $`A_c(q)`$ the integral

```math
q^3 \mathbb E\left[Y_q
  \sum_{\mathrm{prim}} r \phi(x,qz)
\mathbf1_{n_3\equiv c\bmod m_0}\right]
```

in the limiting law. These real numbers are uniformly bounded by [the raw mixed formula with primitive truncation](reference.md#1-the-model). By the same formula their sum over $`c`$ is independent of $`q`$. There is no loss in (2) from including primitivity in the source transform here. More precisely, the exceptional $`j\equiv0\bmod p`$ have total cost $`O(1)`$ after summing the weighted narrowed terms, as in [the lift](lifts.md#1-dual-translations).

Apply (2) at primes $`p\equiv b\bmod m_0`$ for a fixed unit $`b`$. Along any such choices with $`\sum w_p/p\asymp S\to\infty`$, we obtain

```math
A_c(1)=
  \frac{\sum_{p\in\mathscr P}(w_p/p)A_{b^{-1}c}(p)}
{\sum_{p\in\mathscr P} w_p/p}+o(1). \tag{3}
```

Indeed (2) gives the lower bound and the totals agree by summing over residues.

The quantities $`A_c(q)`$ at two arguments of ratio in $`[1,1+\eta]`$ differ by $`o_{\eta\downarrow0}(1)`$ uniformly. Indeed for each fixed pair of arguments compare the two intervals at each sparse position, bounding their difference by a bounded number of intervals of total length $`O(\eta/q)`$ when $`q`$ is the smaller argument. The third height range is $`O(1/q)`$ and the scaled variation in the argument of $`\phi`$ is $`O(\eta)`$. Drop the residue condition and use the same mixed identity for these majorants, together with the known change in the factor $`q^3`$. Constants after taking the limits are independent of the two arguments.

For fixed $`\eta>0`$ use bins $`[(1+\eta)^l,(1+\eta)^{l+1})`$ for $`l_0\le l\le M`$. Within the chosen reduced residue class there are $`\asymp_{\eta,m_0}(1+\eta)^l/l`$ primes per bin for sufficiently large $`l_0`$, by the prime number theorem in arithmetic progressions at fixed modulus. Distribute total weight $`\sum w_p/p=1/l`$ uniformly among them in each bin. Thus $`w_p`$ are bounded and the divergence condition of (3) holds. Compare this estimate with the estimate for $`b=1`$ at target class $`b^{-1}c`$, matching the bins. Sending $`M`$ to infinity and then $`\eta`$ to zero gives

```math
A_c(1)=A_{b^{-1}c}(1). \tag{4}
```

Consequently $`A_c(1)`$ is determined by $`\gcd(c,m_0)`$.

For any $`h\mid m_0`$, the sum over $`c`$ with $`h\mid c`$ agrees with the ordinary marked primitive expectation times $`\mu_1\mu_2`$. To see this first omit primitivity. Use $`s=h s_0`$, with the period enlarged if needed. Replace the sparse rows and their containing rows by $`h`$ times the original ones, retaining the same masks since velocities have unchanged ratios. The primary hit with $`h\mid n_3`$ becomes a raw hit at $`s_0`$ with the original primary row and height argument multiplied by $`h`$. This is the same raw mixed calculation. For an additional test $`d\mid (j,n_3)`$, impose $`d\mid j`$ in the horizontal mark and replace $`h`$ by $`\operatorname{lcm}(d,h)`$. Finite inclusion-exclusion and the same primitive exhaustion as for (2) of [the reference calculation](reference.md#1-the-model) therefore prove the claim. All changes of periods are by fixed integers, allowed under the time convention.

The ordinary marked primitive expectation itself depends only on $`\gcd(c,m_0)`$, since before the prime restrictions on the content of the column the numerator is uniform at fixed congruence precision. The same finite inclusion-exclusion and exhaustion apply. Inverting the divisor sums and using (4) now gives

```math
J(F)=\mu_1\mu_2\,\mathbb E\sum_{\mathrm{prim}} r F \tag{5}
```

for all tests of position and old residue. This also holds on arbitrary pairs of sparse sublists, by the same proof.
