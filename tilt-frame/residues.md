# A vertical residue at one selected return

[Main results and proof index](README.md)

## 1. Statement

Use the hypotheses of [the single-selection theorem](../level-pairs/README.md#1-statements), with the [four-omission threshold](../four-omissions/README.md#1-weighted-triples) and [its moment applications](../four-branches/README.md#2-applications). Write $`Y=Y_{I,J}`$ for the ordered pair of distinct sparse winning hits. On a fixed layer of a presentation take an arbitrary selection of positive speeds $`z`$ in a bounded window. For a fixed modulus $`m\ge1`$ retain a raw hit at $`z`$ when

```math
N(zt-n_z)\in L_z,\qquad n_z\equiv r\bmod m
```

for one fixed residue $`r`$ and prescribed intervals $`L_z\subset[-K,K]`$. Call the count $`T_r`$. Use uniform time modulo $`N!`$.

**Theorem.** In every joint weak limit with converging means,

```math
\mathbb E[Y T_r]=m_I m_J\lim_N
  \frac1{mN}\sum_{z\ {\mathrm{selected}}} |L_z|. \tag{1}
```

By partitioning the labels, the allowed set of residues may depend arbitrarily on the label, with the fraction allowed in place of $`1/m`$.

Here the selected coordinate is the third one. It needs no pair height assumption involving its own labels. We prove the result by giving the changes to [the proof for a single selection](../level-pairs/application.md). The main additional point is symmetry of the two signs of a numerator level. We obtain it by changing a prime to one with the opposite residue modulo $`m`$.

## 2. Compact estimates and the early cuts

On ordinary compact exhaustion all upper and truncation estimates that drop the selection and residue are unchanged. We use only the existing unmarked identities without the residue, splitting off each residue by upper bounds and positivity. In particular the compact tails and pair height restrictions of [the initial calculation](../level-pairs/application.md#1-the-compact-calculation-before-marking) still apply.

The [two early upper bounds](../level-pairs/cuts.md) hold with the extra factor $`1/m`$ on the product side. For the arithmetic estimates only, put $`t=mt'`$ with $`t'`$ uniform modulo one. Keep all cuts and caps on the original speeds. For the selected position use the speed $`z`$ in the new time variable, its interval scaled by $`1/m`$ and translated to phase $`r/m`$. For a sparse position at speed $`v`$ the divisor expansion uses speeds $`mv/d`$ with $`d\mid v`$ and interval scaled by $`1/d`$. All shifted interval overlaps still have the same variation bounds at the indicated lengths. Thus the two-speed product estimate, sliding interval estimate for one fast speed, and slow endpoint cost are unchanged up to fixed factors. At fixed divisor the transformed speeds at one position are distinct.

For the cut where two positions have common divisor $`g`$ large relative to the triple gcd, use the same projection as there with time $`t'`$. The raw core hits used for the cap are at speeds $`mv`$ and are visible at $`gt'`$. For the two core divisor terms $`d,e`$ the tests are visible at $`g't'`$ with $`g'=g/\gcd(g,de)`$, taking divisor one for the selected position if it is in the core. Indeed $`g'`$ divides both transformed core speeds. For the remaining position at transformed speed $`w`$ the denominator $`g'/\gcd(g',w)`$ loses at most a fixed factor beyond the original estimates. Translation of an interval merely translates the mesh in the conditional overlap estimate, so the norm bound and summation there persist. The earlier-pair expansions involve only the original labels. Recombination gives the stated bound since the selected single mean is divided by $`m`$.

For constant error boxes sum these upper bounds over the residues and complementary selections. They add up to the original unmarked equality on these cuts, so give equality separately, including after the indicated sparse sublist restrictions. The [zero-level deletions](../level-pairs/application.md#3-removing-the-zero-levels) still apply by domination.

## 3. Arithmetic on the levels

Return to the original speeds. In [the single-triple calculation](../level-pairs/transfer.md#1-a-measure-for-one-triple) average time over a period $`m`$, keeping the condition on $`n_z`$. In the plane density at $`\mathbf a\cdot\mathbf n=\ell`$ include this congruence by taking a common multiple of $`m`$ and the previous moduli. In the line summation modulo the speed vector $`\mathbf v`$, sum shifts modulo $`mG`$ instead of $`G`$, with $`G=\gcd(\mathbf v)`$. The factor $`m`$ cancels the period normalization. There is still at most one coset per divisor tuple, and the same statement holds with each character specified in [the compact cutoff calculation](../level-pairs/cutoff.md#3-a-decision-on-each-level). For the high relation heights of formula (2) of the single-triple calculation use third divisor $`m`$ with residue $`r`$. The Fourier coefficients have the extra phases of modulus one and the constant term has factor $`1/m`$. Thus [the sparse blocks](../level-pairs/separation.md) can again be used. Outside the blocks the upper estimates split the known unmarked answer, giving the product formula with the residue for arbitrary label restrictions.

Inside the blocks denote the restricted density at third residue $`r`$ by $`\rho_{b,r}(\ell)`$ with cutoff $`\lambda_*\ge b`$. We have

```math
\rho_{b,r}(-\ell)=\rho_{b,-r}(\ell).
```

All compact tail estimates are dominated by the original estimates. In particular replacing $`b`$ by a smaller positive threshold costs vanishing mass as $`b\downarrow0`$, in the order of limits in [the cutoff proof](../level-pairs/cutoff.md#5-the-prime-comparison-on-compact-exhaustion).

The real scaling comparison in that proof holds separately at each residue. Use only primes $`1\bmod m`$ in the bins there. The counts in each bin remain comparable up to constants depending on the fixed modulus, by the prime number theorem in fixed arithmetic progressions.
 On the prime parts away from the two chosen primes, multiplication of numerators by their ratio preserves the specified residue. All loss estimates can drop the residue.

## 4. Reversing the residue

Write $`L=|\mathbf a|_2/N`$ as in [the level comparison](../level-pairs/transfer.md#2-averaging-over-comparable-primes), and use its notation $`D_{\mathbf v,b,r}`$ for the sum against $`\psi(\ell/L)/L`$ on nonzero levels with density $`\rho_{b,r}`$. On any remaining represented family with $`\min L\to\infty`$ we claim

```math
\lim_{b\downarrow0}\limsup_N
  \frac1{N^3}\sum_{\mathbf v}
|D_{\mathbf v,b,r}(\psi)-D_{\mathbf v,b,-r}(\psi)|=0 \tag{2}
```

for every continuous compactly supported $`\psi`$. It suffices to use nonnegative tests and $`m>2`$.

Fix $`0<\eta<1/10`$. Use the prime bins $`[2^n,2^{n+\eta})`$, $`n_0\le n\le M`$, with $`n_0`$ sufficiently large. In each bin $`\mathcal P_n`$ choose independently a prime $`1\bmod m`$ and a prime $`-1\bmod m`$, uniformly within their respective classes. Give the bin weight $`1/(nH)`$ where $`H=\sum_{n=n_0}^M1/n`$. As in the level comparison, a prime has color $`i`$ if just the $`i`$th coefficient of $`\mathbf a`$ is a unit there, and color zero if at least two are units. Order each prime pair as $`(p,q)`$ with the color-zero prime at the target $`q`$ whenever there is just one such prime. Use any fixed rule otherwise. The order may depend on the triple.

The resulting weights $`\pi(p,q)`$ have marginals $`\ll1/(Hp)`$ at each prime $`p`$ and satisfy

```math
p\pi(p,q)\ll\frac1{H|\mathcal P_n|}
```

on bin $`n`$. Constants may depend on $`\eta,m`$. Thus one can insert the source prime weight $`\sum_{p,q}p\pi(p,q)1_{p\mid\ell}`$ and remove its target counterpart as in (5) of the cited comparison. Compare $`\ell=pj`$ to $`qj`$ for $`j\ne0`$ with $`p,q\nmid j`$. The discarded divisibilities have the same negligible cost. The ratio $`q/p`$ changes $`r`$ into $`-r`$ and lies between $`2^{-\eta}`$ and $`2^\eta`$. Hence the change from $`p\psi(pj/L)`$ to $`q\psi(qj/L)`$ costs $`o_{\eta\to0}(1)`$ after summation and normalization, by bounded support and uniform continuity.

The [coupling with the compact cutoff](../level-pairs/cutoff.md#4-changing-primes-with-the-extra-restriction) applies unchanged, since it requires no agreement of the colors and the two primes avoid $`m`$. For equal colors the original mask comparison applies. For different colors the following details verify the only new loss.

* At a prime of color zero every individual numerator is uniform on that prime part. At a prime of color $`i`$ the other two numerators are both uniform and unrestricted. Thus a new rejection due to divisibility of any unforced target coordinate costs $`O(1/p+1/q)`$. On the target level $`qj`$, a forced coordinate at $`p`$ is a unit. Therefore if the target prime has color zero or the color of the raw third position there is no remaining loss.
* Suppose $`q`$ has a sparse color $`i'`$ and $`p`$ has another nonzero color $`i`$. Then $`p\mid n_i`$ at the source. Here $`q\mid v_{i'}`$ by the relation on speeds. Except for cost $`O(1/q)`$ the target $`q`$-valuation in the gcd of the forced coordinate $`i'`$ is one, as in [the change of prime](../level-pairs/transfer.md#changing-the-prime). We may also discard $`q\mid n_{i'}`$ at the source, at cost $`O(1/q)`$. In addition the $`p`$-part of the target coordinate $`i'`$ may be taken to be a unit, at cost $`O(1/p)`$. With $`f_{i'}`$ its winner mask the remaining source loss is bounded by inserting

```math
1_{p\mid n_i} E_{i',q}(n_{i'}),\qquad
E_{i',q}(n)=f_{i'}(n)-f_{i'}(qn)\ge0. \tag{3}
```

Indeed on a passing source the new gcd at $`i'`$ divides the gcd after multiplying its source numerator by $`q`$.

This insertion can be carried back to the actual integral exactly as in [the cutoff comparison](../level-pairs/cutoff.md#5-the-prime-comparison-on-compact-exhaustion). The first factor is a gcd test since $`p\mid v_i`$, and the second also uses only divisors. On the small mass discarded for truncation the same second moment of the prime weight suffices. On the remaining part the number of completions of any pair is bounded since all sparse winners and all raw third hits in the fixed test box have been bounded. Thus we can charge (3) using only the two indicated labels.

More explicitly, use the bound on $`p\pi(p,q)`$ and drop the level restriction, counting each pair with the fixed completion cap. For a fixed bin and given primes sum over all label pairs with these individual divisibilities and pair height at least $`N^{1.2}`$. At each such pair the raw joint integral with (3) on the enlarged box is at most

```math
O\left(\frac{D_{i',q}(v_{i'})}{pN^2}\right)
  +O(N^{-2.2+o(1)}),\qquad
D_{i',q}(v_{i'})=\mathbb E_{n\bmod v_{i'}}E_{i',q}(n).
```

Use the shifted two-speed overlap estimate from [the early bounds](../level-pairs/cuts.md#1-setup-and-a-nonnegative-sieve), expanding every divisor term. For divisors $`d,e`$ on the two numerators the interval time lengths stay unchanged, so the variation error is bounded by a constant times

```math
\frac{\gcd(v_i/d,v_{i'}/e)}{N\max(v_i,v_{i'})}.
```

The second term thus vanishes in the sum at fixed $`M`$ on taking the limit in $`N`$. In the first term summing $`1/p`$ in the bin and dividing by $`|\mathcal P_n|`$ gives $`O(1/q)`$. After the label sums and the factor $`1/H`$, the result is $`O(H^{-1/2})`$, up to the fixed truncation constants, by

```math
\sum_q D_{i',q}(v_{i'})/q\ll\sqrt H
```

for each fixed label. This is the usual Cauchy–Schwarz bound for the covariance of a winner with the sum of prime divisibility indicators over $`q\mid v_{i'}`$. The sum of the reciprocal primes in the bins is $`O(H)`$.

To bound the positive part of the difference in (2), take the same order of limits as in the cutoff proof. Fix the truncations, compare the two cutoff radii at fixed $`M`$ and arbitrarily small coupling error on taking the upper limit in $`N`$, exhaust the cutoffs, then send the coupling error to zero. Send $`M`$ to infinity, remove the truncation losses and finally let $`\eta`$ tend to zero. To bound the negative part change the starting residue to $`-r`$, **keeping the same orientation of each prime pair**. This proves (2).

Consequently we may use evenness in the limiting real scaling comparison for each residue. Indeed on every fixed test the level measure differs from its reflection by a quantity tending to zero in the averaged absolute norm, by (2) and the initial sign relation. The [constant-density argument](../level-pairs/application.md#4-rigidity-on-the-remaining-triples) applies separately for each residue. For the bounded $`L`$ range use the old unmarked negligibility. Thus the marked law for one residue and any label sublists has constant density in the three errors.

## 5. Identifying the constant

We give the change to [the broadening argument](../level-pairs/application.md#5-broadening-the-third-interval). For third interval $`[-R,R]`$ and the given residue, let $`T_{r,R}`$ be the selected count in the limit. If $`\tau`$ is the limiting selected size divided by $`N`$ then

```math
T_{r,R}/(2R)\longrightarrow \tau/m
  \quad\text{in }L^1,\qquad R\to\infty
```

along positive integers. Its limiting mean before division is $`2R\tau/m`$ by single means and unmarked domination. Equal-center terms use the same unmarked bounds after deleting content above $`J`$ in the homogeneous case. Thus the expected cost of deletion is $`O(R/J)`$ and equal-center terms for the retained count, including the diagonal, are $`O(JR)`$.

For distinct centers at labels $`v,w`$, put $`x=H(v,w)/N`$. There are no such pairs if $`x<1/(2R)`$, by the nonzero integral displacement after division by the gcd. Otherwise the shifted two-speed comparison in time $`t'=t/m`$ gives the upper bound

```math
(2R/(mN))^2+O_m(R/(N^2 x)).
```

Here we include all centers in the upper estimate. The extra term after summation is $`o(R^2)`$ in the successive limits. Indeed extract the pair distribution of $`x`$ in units $`N^{-2}`$ on $`[0,\infty]`$. In the normalized error use a bounded continuous majorant of $`1_{\{x\ge1/(2R)\}}/(Rx)`$, vanishing for $`x\le 1/(4R)`$ and tending to zero pointwise including at zero and infinity. Dominated convergence applies to the limiting distribution.

Thus the truncated normalized second moment is at most $`(\tau/m)^2+O(J/R)+o_{R\to\infty}(1)`$. Taking $`R`$ large then $`J`$ large proves the asserted $`L^1`$ convergence. As in the cited proof the full raw unmarked count supplies uniform integrability on broadening after multiplication by $`Y`$, by conditioning on ordinary data. This identifies the constant for each fixed choice of label sublists. Finite meshes for the intervals give (1) in full.
