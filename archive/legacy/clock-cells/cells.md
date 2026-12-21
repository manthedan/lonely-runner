# Arithmetic of the center patterns

[Main results and proof index](README.md)

## 1. Reduction to intersections

We prove (1) of [the statement](README.md#1-counts). For a fixed finite list of tests take a common denominator $`D`$ of the clocks, replace $`t`$ by $`Dt'`$ and read all counts at the integer clocks $`Dq`$ at $`t'`$. Centers divide by $`D`$ as well. The uniform interval of length $`N!/D`$ still covers a whole number of periods for each fixed level. Ordinary data at $`Dt'`$ are recovered from all levels at $`t'`$ by [the lifted operation](../nil-marks/prime.md#2-changing-time-by-a-prime), iterated over the prime factors of $`D`$. Thus the integer-clock result implies the stated one.

By inclusion-exclusion each cell indicator is an integral linear combination of nonempty intersections of tests. Counts at distinct centers are bilinear in the two indicators. Take further limits of all needed means, bounded by single means up to fixed factors. Hence take $`A,B`$ each to require a nonempty tuple of winning hits with identical center within that tuple. Use one designated hit of each tuple as its anchor and call the others companions. All clocks are fixed positive integers. We call $`a=jv`$ the scaled label at clock $`j`$. At its center $`n/a`$ a hit uses the mask

```math
R_v^*(n)=1_{\{\forall w\in W,\ w<v:\ v\nmid nw\}}.
```

This mask tests the divisors of $`v`$ dividing $`n`$. Enlarge the common principal level $`M`$ to be divisible by all tested moduli. The conditional single means already follow from [the shared-center assertion](../affine-gram/README.md) at zero shifts.

For $`r>0`$ divide all the prescribed intervals by $`r`$. The pair count $`Y_r`$ of the two tuples with different centers then satisfies, for fixed $`r`$,

```math
\mathbb E Y_r
  =r^{-2}\mathbb E X_A\,\mathbb E X_B +o(1), \tag{4}
```

where the single counts on the right have their original intervals. The formula holds also with the anchor labels restricted separately to arbitrary sublists, keeping all masks. In fact one can restrict each tuple by any condition on its list of participating labels.

To see this, fix an anchor $`a`$ of the first tuple. At numerator $`n`$, write $`d=\gcd(n,a)`$ and $`n=d l`$. A scaled label $`u`$ in any other clock is eligible precisely if $`a/d\mid u`$, and then has numerator $`(ud/a)l`$. Thus $`d`$ determines all the participating labels if present, and their residue tests are determined by $`d,l\bmod M`$. In the anchor error coordinate $`N(at-n)`$ the tuple has one interval, the intersection of the anchor interval and the companion intervals each multiplied by $`a/u`$. It stays in $`[-K,K]`$ at $`r=1`$. The condition on $`l`$ includes $`\gcd(l,a/d)=1`$. Expand the latter by Möbius inversion. This expresses each anchor test by at most $`M\tau_0(a)^2=N^{o(1)}`$ terms, where $`\tau_0`$ counts divisors, each with a residue class for $`n`$ modulo a divisor of $`Ma`$ and an interval divided by $`r`$. Single means scale exactly as $`1/r`$.

Apply [the trapezoid comparison](../affine-gram/README.md#2-distinct-pulled-back-centers) on the period $`M`$ to the terms at one pair of anchors $`a,b'`$. Removing equal centers is included. Each term costs $`O_{r,M,K}(1/(N H(a,b')))`$ in the error, summable over the high pairs even with the subpower expansion.
 Fixed scaling factors change heights only by fixed factors. For the exceptional pairs use the elementary distinct-center upper bound $`O_{r,K}(N^{-2})`$ on the raw anchor pair before expansion, and the same bound on the product of the individual means. This proves (4). The same proof allows an arbitrary extra anchor restriction depending only on $`\gcd(n,a)`$ by inserting it before the expansion. Boolean combinations of a fixed number of rectangles in the two anchor labels are handled by linearity.

Here and below, in an upper bound one can keep **any** hit of each tuple as anchor and drop all other conditions. There is at most one completion of that pair at the same two centers, by election within each clock. In particular for fixed prime $`p`$, at $`r=1`$ the total pair contribution on which a specified participating numerator is divisible by $`p`$ is $`O_K(1/p)`$ in upper limit. This follows either by (4) with the corresponding anchor and residue restriction at modulus $`pM`$, or by the unweighted single product on two clocks. Requiring divisibility of a specified numerator by $`p`$ at $`r=p`$ similarly costs $`O_K(p^{-3})`$ in upper limit. We always take $`N\to\infty`$ at fixed primes first.

## 2. Domination

As in [the two-clock proof](../affine-gram/README.md#2-distinct-pulled-back-centers), subdivide both anchor lists into a bounded number of sublists of size at most $`N/2`$ and argue separately on each pair. Denote by $`A_s`$ the centered count of least-speed winners on the union of the two scaled anchor sublists, at phase radius $`1/(Ns)`$. Then

```math
Y_r\le (A_{r/K})_2. \tag{5}
```

Indeed each contributing center gives an interval of the least label of that union, and the two anchor hits determine the tuple pair.
 The union satisfies the sparse hypotheses by the Fourier $`L^4`$ triangle inequality and the fixed scaling of heights. Thus we retain the uniform integrability, factorial tails and additional-window estimates from [the sparse third moment](../joint-moments/triples.md#2-uniform-integrability) with [the current threshold](README.md#1-counts).

## 3. Greater common divisibility

We apply [prime averaging with coefficient observations](../marked-pairs/pairs.md) as in [the conditional pair proof](../joint-moments/prime.md). Use the same induction on the number of presentations plus the total number of offsets, with base case (4). Take any of its bounded centered observation tests $`\beta(t)`$ at fixed level $`M`$. For $`p\equiv1\bmod M`$ larger than all clocks use the minimum observed valuation $`e`$ of that proof, after the same reductions. Write $`J_p`$ for pairs of anchors $`a,b'`$ with $`\nu_p(\gcd(a,b'))>e`$ and $`I_p`$ for the remaining pairs. The first step of the proof gives

```math
\lim_{p\to\infty}\limsup_N
  \sup_{\mathcal R_N}
|\mathbb E Y_1^{J_p\cap\mathcal R_N}\beta(t)|=0, \tag{6}
```

where $`\mathcal R_N`$ ranges over Boolean combinations of at most a fixed number of rectangles on the anchor pair.

Here is the verification of the needed translation property. At $`t\mapsto t+s M/p^{e+1}`$ the anchors in $`J_p`$ keep the same errors after translating numerators integrally. Discard tuples with a companion of valuation below $`e+1`$ in its scaled label. Its anchor numerator has to be divisible by $`p`$, since the two share a center. This costs $`O_K(1/p)`$ by §1. All remaining companion numerators translate integrally as well, and every residue test and every divisibility test away from $`p`$ is preserved.
 A change of election requires divisibility by $`p`$ of an old or new numerator. For this error keep just that participant and an opposite anchor as raw hits with distinct centers. At either time even the raw pair with one numerator divisible by $`p`$ costs $`O_K(1/p)`$ by the same trapezoid comparison in §1, without masks. Translation of the centers preserves their difference. This charges the losses, using uniqueness on the original side. Interchanging the two times charges gains. The number of clocks is fixed.

Thus the $`L^1`$ cost of translating the restricted count is $`O(1/p)`$ in upper limit. The [projection argument](../marked-pairs/pairs.md) now applies without change, using (5) for uniform integrability. The shift average of $`\beta`$ can be replaced up to a vanishing error in this calculation by its mean-zero projection to a smaller fixed observation on each suitable subsequence. That projection removes at least one presentation or offset. For each fixed prime the remaining anchor pairs split into a bounded number of rectangles, so the induction hypothesis applies to each product test with those sublists. This proves (6).
