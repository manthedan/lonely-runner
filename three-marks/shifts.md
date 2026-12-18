# Rational shifts

[Main results and proof index](README.md)

We reduce [the cancellation (4)](centering.md#2-the-cancellation-to-prove) to the case of a unit among the two anchors at the primes used for comparison. Fix the principal level $`m`$ of the test. Use primes $`p\equiv1\bmod m`$, whose reciprocal sum diverges as in [the pair comparison](../pair-incidence/lifts.md#3-a-simultaneous-lift).

## 1. Active positions

Let $`e_p`$ be the minimum $`p`$-adic valuation of the speed coefficients of all observed factors, including every offset, for a given $`N`$. Pass to a subsequence on which the coefficients divided by $`p^{e_p}`$ modulo $`p`$ stabilize for every fixed $`p`$. A position is **active** at $`p`$ if in its layer $`k`$ the divided speed

```math
(aBj+h^Tk)/p^{e_p}
```

is a nonzero affine polynomial in $`j`$ over $`\mathbb F_p`$. The valuations themselves need not stabilize.

At an active position, divisibility of the divided speed by $`p`$ costs $`O(1/p)`$ in the limiting count of columns in any fixed bounded window. In fact the test is either impossible or picks out a fraction $`1/p`$ of the horizontal residue classes. Each residue class has its ordinary asymptotic size by the shrinking horizontal mesh at fixed $`p`$, and the first moment gives the bound. In a compact chart with bounded test this also bounds the cost of omitting the corresponding times.

For any fixed finite set of primes, all speed rows may be divided simultaneously by the product of the corresponding $`p^{e_p}`$. This gives integral rows with unchanged activity at those primes, still with no bounded relations. The law at every fixed level is unchanged since the original time becomes multiplied by this integer, a covering of the time circle. The columns correspond with the same original horizontal indices and the coefficient observations in physical variables are unchanged. The centering condition [(2)](centering.md#1-the-residual-on-the-third-line) is independent of the speed rows. Use this division separately at each finite prime cutoff before taking $`N\to\infty`$.

## 2. Primes at which no position is active

We use induction on the number of observed factors plus the total number of offsets. Suppose infinitely many primes in the progression have all three positions inactive. Take

```math
t_s=t+s m/p,\qquad 0\le s<p
```

after the common division for this single prime. These shifts are the rational transvections of [the shift lemma](../marked-pairs/shifts.md#2-statement), with the speed rows after division. For fixed $`p`$ the divided rows modulo $`p`$ are fixed for large $`N`$. Thus the shifted tests can be read at the source on a finer fixed level.

Apply the product shift lemma, passing to a subsequence of the primes as there. The average of a bounded continuous compactly supported observation test over the shifts converges in reference $`L^2`$ to its projection onto a strictly smaller observation. More precisely, a factor with a nonzero divided horizontal row modulo $`p`$ along the subsequence is averaged out. In a remaining factor retain the linear observation and the offsets on the saturated submodule of layers on which the divided offset row eventually vanishes modulo $`p`$. Retain the coefficient restricted to these variables. Some factor or offset is removed because some divided entry is always a unit, passing to a subsequence if necessary. All factors and layers needed by our three positions are retained. The retained layers can be put first by a fixed integral unimodular basis change. All the assertions here concern the level $`m`$ with the finer levels used to read the shifts. The retained observation is fixed by all shifts for sufficiently large primes in the subsequence.

We detail why we may make this projection in (4). In each retained factor, every lattice column on a retained layer appears already in the retained lattice. Cover the projection of the compact test support by finitely many local charts. On these charts each of our three columns has a bounded list of possible indices in the retained lattice. Partition the test using these choices, with a partition of unity on the projected cover. The relevant indices are locally constant in compatible charts since the columns vary continuously in discrete lattice coordinates. Thus it suffices to test fixed triples on retained charts, multiplied by continuous full observation tests supported above those charts.

In this description the two weights in (4) are unchanged under the shifts. The vertical integers of the fixed retained columns change by integral multiples of $`m`$ and the horizontal indices remain unchanged. Replace the test by its shift average by time invariance. Replacing that average by the projected test costs at most the $`L^2`$ error, since the two weights are bounded by one. For fixed $`p`$ the norm passes to the reference observation by convergence on the finer level. The prime subsequence then makes this error tend to zero. The projected test can be approximated in $`L^2`$ by continuous chart tests on the retained observation. Each such integral against the original weights vanishes in the limit by induction. The restricted coefficient has the same horizontal polynomials on the retained layers, so (2) is preserved. This proves (4) in this case. If no observation can be removed, the case is impossible.

## 3. When only the third position is active

Suppose now that infinitely many primes have inactive anchors and active third position. Fix one such $`p`$ after common division. Exclude nonunit third speeds modulo $`p`$ at limiting cost $`O(1/p)`$ by §1. We may also omit coincident anchor centers at limiting cost zero by [the pair estimate](../pair-incidence/positions.md#1-uniform-integrability), since the test uses a compact chart and independent anchors. Use the same shifts $`t_s=t+s m/p`$.

At each shifted observation a chosen anchor has a source column at time $`t`$ with the same extended position and horizontal index. Indeed its speed is divisible by $`p`$ after the common division, so the required source vertical integer $`n+s m v/p`$ is integral. Both anchor centers shift by the same amount. At the third position use instead the integral **source** column with original coordinates

```math
c_s=(p j_c,\; p n_c+s m v_c,\;p k_c). \tag{5}
```

Here $`n_c`$ is the vertical integer at $`t_s`$ using that real lift. Its physical source position is $`p`$ times the entire extended position of the third column at $`t_s`$. The residual in the shifted test equals $`r_N^{[p]}`$ at (5).

For $`s\ne s'`$ the two source columns (5), when both tests contribute, are independent. In fact their linear speed values are $`p v_c`$ at the respective indices. Their ratio of vertical integer to speed is

```math
n_c/v_c + s m/p.
```

Since $`p\nmid v_c`$, the first term has denominator prime to $`p`$. Equality of these ratios for different $`s`$ is impossible since $`p\nmid m`$. Proportional columns would force equality.

Average (4) over the $`p`$ shifts. At source time $`t`$ sum over all possible ordered anchor pairs $`B`$ at their prescribed layers, in a common fixed bounded window, at distinct centers. Use counting measure on these pairs times the time measure, denoted $`\sigma_N`$. Its mass is $`O(1)`$ by [the distinct-center bound](../pair-incidence/positions.md#1-uniform-integrability). In the summand for $`B`$, keep a shifted test only when its two chosen anchors pull back to $`B`$. The arbitrary joint weight $`W_N`$ then factors out of the average over $`s`$. Cauchy–Schwarz bounds the squared absolute integral by a fixed constant times

```math
\int\left|\frac1p\sum_{s=0}^{p-1}
A_s(t,B)\, r_N^{[p]}(j(c_s))\right|^2d\sigma_N.
\tag{6}
```

Here $`A_s`$ includes the shifted observation test, anchor choice and unit restriction, bounded by one. At each fixed shift there is at most one contributing pair $`B`$ at any time.

All information in $`A_s`$ and the identity of (5) is available in the source observations at suitable fixed levels. In particular, the column is the integral source point at the displayed physical position. Its horizontal divisibility and the unit test only involve horizontal and layer residues. The shifted observations are read by the transvections, using the fixed divided rows modulo $`p`$. Distinct-center restrictions on source anchors can be omitted in computing limits of (6) since the support at fixed $`p`$ is compact and the selected anchors are independent.

For each $`s\ne s'`$ the limiting cross integral in (6) is therefore zero by [the pair input for dilated residuals](centering.md#1-the-residual-on-the-third-line). The diagonal contributes $`O(1/p)`$. Letting $`p`$ grow proves (4).

It remains to prove (4) when for all sufficiently large primes in the progression at least one anchor is active. This is the subject of [Simultaneous lifts](lifts.md).
