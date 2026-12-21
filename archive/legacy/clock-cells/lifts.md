# Simultaneous prime lifts of the occupied centers

[Main results and proof index](README.md)

Use the notation of [the arithmetic calculation](cells.md). For any fixed $`\delta>0`$ perform [the finite deletion](../marked-pairs/pairs.md#2-the-lift-and-the-centered-terms) with (6) there, taking the bound on the number of rectangles at least $`\lceil1/\delta\rceil+1`$. More explicitly, extract limiting sizes in units $`N^2`$ of all finite Boolean combinations of the $`J_p`$. Above a threshold giving upper limit at most $`\delta^2`$ in (6), remove the remaining part of a $`J_p`$ whenever its limiting size exceeds $`\delta`$. This requires at most $`1/\delta`$ steps and changes the original expectation against $`\beta`$ by at most $`\delta`$ in upper limit. Write $`D_r`$ for $`Y_r`$ restricted to the remaining pairs, and $`H_P`$ for the sum of $`1/p`$ on the indicated progression above that threshold through $`P`$.

We need the same comparison

```math
\limsup_{P\to\infty}\limsup_N
  \left|\mathbb E D_1(t)\beta(t)-
  \frac1{H_P}\sum_{p\le P}p\,\mathbb E D_p(t)\beta(pt)\right|
  \ll \delta. \tag{7}
```

Normalize $`\|\beta\|_\infty\le1`$. It suffices to bound the source sum from above for any $`0\le F\le1`$ of the observations at the fixed level. Indeed the totals with $`F=1`$ agree in the limit at fixed $`P`$ by (4) and finite inclusion-exclusion. Then use complementation and linearity. In the upper bound one can restrict both sides to $`I_p`$ at this prime. The omitted terms cost $`O_K(\delta)`$ in the normalized average by the elementary distinct-center estimate at radius parameter $`r=p,1`$ on at most $`(\delta+o(1))N^2`$ anchor pairs.

## 1. Losses at the source

A source winner at label $`a=jv`$ with numerator $`n`$ can cease to win when its numerator becomes $`pn`$ modulo $`a`$. For all clocks together this issue can be removed at small averaged cost. Put

```math
\Delta_p=\frac1N\sum_{v\in W}\mathbb E_{n\bmod v}
[R_v^*(n)-R_v^*(pn)]\ge0.
```

For any finite prime set of reciprocal sum $`H`$,

```math
\sum_p\Delta_p/p\le \sqrt H. \tag{8}
```

Indeed this is [the divisor discrepancy bound](../pair-sparse/dilations.md#1-removing-a-set-of-primes-of-finite-reciprocal-sum). For each $`v`$ the sum in its contribution is the expectation of $`R_v^*(n)`$ times $`\sum_{p\mid v}(1/p-1_{\{p\mid n\}})`$ over the chosen primes. Use Cauchy–Schwarz and the Chinese remainder theorem.

Discard source tuples with a participating winner that loses after multiplying by $`p`$. The paired error before multiplying the expectation by $`p`$ is

```math
O(\Delta_p/p^2)+o_{N\to\infty}(1)
```

for each fixed $`p`$. Use just this participant and the opposite anchor. The extra mask of the participant depends on $`\gcd(n,jv)`$, and its single mean at radius parameter $`p`$ is at most $`2K\Delta_p/p`$. Use the two-clock product comparison in [§1](cells.md#1-reduction-to-intersections). Thus (8) gives a vanishing cost after averaging. Also discard any source tuples with a companion having lower $`p`$-adic valuation in the scaled label than its own anchor. This requires $`p`$ to divide the anchor numerator and so costs $`O(p^{-3})`$ in upper limit before multiplying by $`p`$.

## 2. Averaging the target translations

Use $`t'=pt\bmod M`$, with lifts $`t=(t'+sM)/p`$, $`0\le s<p`$. The target numerator for each participant with scaled label $`u`$ is

```math
n'=pn-sMu.
```

The error is multiplied by $`p`$, residues modulo $`M`$ are preserved, and the retained winner tests still hold. The two source centers are sent by the same affine map to distinct target centers. Thus the surviving source pairs map to counted target pairs. At each target pair and choice of $`s`$ there is at most one source pair, since every numerator is prescribed. The factor $`p`$ in (7) cancels the lift Jacobian.

For the anchor labels $`a,b'`$ with their target numerators $`n_1,n_2`$ put

```math
g=\gcd(a,b'),\qquad
d=|a n_2-b'n_1|/g>0,\qquad h=\nu_p(g)\le e.
```

If $`h=0`$ the two required congruences

```math
n_1+sMa\equiv n_2+sMb'\equiv0\bmod p
```

have at most $`1_{\{p\mid d\}}`$ solutions. For $`h>0`$ the number of lifts is at most $`p\,1_{\{p\mid n_1,\ p\mid n_2\}}`$. For this last bound keep only target tuples with the companion valuation condition retained in §1.

Fix these target labels, including the companions. Consider the translations

```math
t'\mapsto t'+lM/p^h,\quad 0\le l<p^h.
```

They preserve $`F`$ because every observed row is divisible by $`p^h`$ and the physical coefficient polynomials ignore the vertical coordinate. Every participating numerator changes integrally by $`l M u/p^h`$. Errors, residues and the center difference are unchanged, and the prime-to-$`p`$ parts of all winning tests agree.

Take a translation orbit with some counted pair satisfying $`p\mid n_1,n_2`$, recording the actual numerators along with time. Work modulo simultaneous translation by period $`M`$, with the corresponding changes of the numerators. Among the $`p^h`$ translates at most $`p^{h-1}`$ satisfy $`p\mid n_1,n_2`$ because one of $`a/p^h,b'/p^h`$ is a unit. Relative to that counted pair, each participant of label valuation $`h_u=\nu_p(u)`$ can lose only by increasing its numerator valuation truncated at $`h_u`$. This happens for at most $`1/p`$ of the translates. In fact the step has valuation $`h_u-h`$. A smaller initial valuation cannot change, and at a larger or equal one an increase, if possible, forces a particular residue of $`l\bmod p`$. All other translates preserve that winner because its tested divisibilities can only decrease.

If the total number of participants is $`k`$, at least $`(1-k/p)p^h`$ translates retain the whole pair. The orbit has $`p\mid d`$ throughout. Consequently the source sum at each sufficiently large prime after discards is at most

```math
(1-k/p)^{-1}\,
\mathbb E\!\left[F(t')\sum_{\mathrm{target\ pairs}}
  1_{\{p\mid d\}}\right], \tag{9}
```

using the remaining $`I_p`$ pairs at the target. One can integrate orbit by orbit for each fixed tuple of labels since the translations preserve the raw counting measure. The bound also covers $`h=0`$. For a fixed set of participants counted at a given pair of centers there is just one tuple. Thus dropping the extra valuation restriction in (9) creates no multiplicities.

## 3. Completion of prime averaging

Use [the displacement estimate and CRT averaging](../joint-moments/prime.md#3-simultaneous-prime-lifts) for the two scaled anchors. For clarity let $`R=H(a,b')/N`$. The high pairs have $`R\to\infty`$ uniformly. Each positive $`d`$ up to $`2KR`$ costs $`O_K(1/(N^2 R))`$ per label pair, and larger $`d`$ do not occur. At fixed $`P`$, for any subset of its primes used on one anchor pair, the centered sum

```math
\sum_p (1-k/p)^{-1}(1_{\{p\mid d\}}-1/p)
```

has mean square $`O(H_P)+o_P(1)`$ over this range of $`d`$ as $`R\to\infty`$, by CRT. Drop all tuple restrictions in bounding the absolute error and apply Cauchy–Schwarz. Exceptional anchor pairs are negligible at each fixed $`P`$. The extra contribution from replacing $`(1-k/p)^{-1}/p`$ by $`1/p`$ is summable. Thus the normalized discrepancy in (9) tends to zero and (7) follows.

Now follow [the centered and prime-mean estimates](../marked-pairs/pairs.md#2-the-lift-and-the-centered-terms) and [their unmarked counterparts](../joint-moments/prime.md#4-the-centered-prime-terms). On $`Q\le p<2Q`$ the contributing pairs at fixed time are among $`(A_{Q/K})_2`$ by (5). Each such pair of centers has unique anchor and companion winners if present, fixed independently of $`p`$. Its set of contributing primes is given by an interval condition on $`p`$ since each of the finitely many errors multiplied by $`p`$ must lie in one interval. Thus the same summation by parts applies, with the $`6/5`$ norm bound after truncation and subsequent tail removal from (5). The centered estimate is $`O(Q^{-1/6})`$ per dyadic block in upper limit.

For the prime means one needs $`\limsup_N\mathbb E D_p|T_p\beta|=o(p^{-2})`$ on the tests in the cited proofs. This follows by domination by $`(A_{p/K})_2`$. Specifically a nonzero central mode in the coefficient observations uses the additional-window bound for this count. At the ordinary level the [clipping and escape calculation](../joint-moments/prime.md#5-the-prime-means) applies to the same full count. Clipping to $`A_{p/K}\le2`$ costs $`O_K(p^{-3})`$, and the conditional first moment of $`A_{p/K}`$ is $`O_K(1/p)`$. The additional-window and transformed-test bounds used there have the same tolerance change by $`K`$. No first moment involving companion data is needed for this step.

Hence (7) and then $`\delta\downarrow0`$ give vanishing against the centered tests, finishing the induction from [§3](cells.md#3-greater-common-divisibility). Uniform integrability by (5) gives the assertion in every joint limit. Increase finite observations and levels to obtain (1).
