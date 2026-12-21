# Sampling and removal

[Statements](README.md) · [Conditional intensities](observations.md) · [Exchanges](exchange.md)

## 1. Changing the sampling law

Fix the event, box $`W_0=[-D,D]\times K`$, error and tests in [Aligned Pairs, Theorem 1](../aligned-pairs/README.md#1-finite-tests). Use the lists $`Y,Z`$ of the present theorem. First take a finite set of observations and a fixed compact bound on their witnesses, omitting so little of $`Y`$ that the expected omitted count in the box given the event is less than a quarter of the prescribed error. This is possible by exhaustion. Record all memberships as invariant point marks. Split the conditional law into finitely many positive pieces according to the horizontal cases and link partition of these observations. Use one representative of each nonhorizontal class. We always keep the full sample when changing variables.

On a piece with $`n`$ representatives use the width $`H`$ and the lattices of [Exchanges](exchange.md). Set

```math
\delta=e^{-\lambda/2},\qquad w=\frac{\pi\delta^2}{2\zeta(2)},\qquad B=w^n.
```

For $`\delta<1/8`$ require in each such lattice a primitive vector of length below $`\delta`$ reducing into $`\mathcal H_l`$. Denote this joint test by $`E_l`$, or by $`F_l`$ when nonzero multiples are allowed. In the first test the vector is automatically unique up to sign even among primitive vectors shorter than $`2\delta`$, by the determinant. Given any positive real-translation-invariant event within the piece,

```math
\Pr(E_l)=\frac{B}{(l+1)^n},\qquad
\Pr(F_l)\le (1+1/l)^n B/l^n. \tag{7}
```

Indeed [Frames §3](frames.md#3-independent-frames) applies also after the determinant-one real normalization. Use the [primitive mean formula](../prime-branches/README.md#2-a-marked-lattice) and the uniform directions. For the second test a missed primitive direction requires the primitive length to be below $`\delta/l`$. This adds at most $`w/l^2`$ per factor to $`w/(l+1)`$ before multiplication.

Use [the three averages (3) of Aligned Pairs](../aligned-pairs/means.md#2-three-logarithmic-averages) with $`H`$ for its width. Explicitly take uniform averages on

```math
3R\le\log H\le4R,\qquad R\le\log V\le2R,\qquad J\le\lambda\le2J,
```

use prime weights $`1/(lA_N)`$ on $`\mathcal P_N`$, multiply the piece law by $`(l^n/B)1_{E_l}`$ and **then** subtract a uniform real time in $`[-V,V]`$. Combine pieces with the original conditional weights. Use $`N\to\infty`$ along the subsequence of [Exchanges (6)](exchange.md#2-pair-measures-and-agreements), then $`J\to\infty`$, then $`R\to\infty`$. Empty tuples use empty products.

By (7) mass tends to one, with the distribution on the invariant data dominated before normalization by the original conditional distribution. First intensities given these data are unchanged, by [Observations §1](observations.md#1-point-counts) before the time shift and translation invariance of the intensity itself. This also controls the omitted part of $`Y`$. The chosen part disappears in probability from the box. Indeed at fixed $`R`$ the unshifted time window needed lies within $`[-D-e^{2R},D+e^{2R}]`$. Cut the link constants at a large fixed value at arbitrarily small cost by their real-translation invariance and (7). Apply [Observations §3](observations.md#3-missing-a-fixed-box) on the remaining event given the linear lattices and invariant data. The bound is uniform in $`l`$ and vanishes as $`J\to\infty`$.

## 2. The two pair comparisons

We verify the transfer of the proofs of [the two bounds (4)](../aligned-pairs/means.md#3-completion-from-two-bounds). Their previous application used lattices attached to recurrence. The tests now use the slope observations. Real shifts need not fix a tested lattice. All lattice comparisons take place **before** the uniform time shift, which enters only the point tests.

For a pair in a common residue at $`l`$, use [the proof for common residues](../aligned-pairs/common.md). The gap to the $`j`$th later point of $`Z`$ in this residue is scaled exactly by $`t=k/l`$ on exchange with $`k\in[Cl,2Cl]`$ for fixed $`C\ge2`$. Every short vector in the source test survives into the target test $`F_k`$ by [Exchanges §1](exchange.md#1-the-rule-in-one-factor). There are no failed residue conditions for sufficiently large $`N`$. The new parameters are

```math
H'=tH,\qquad V'=tV,\qquad \lambda'=\lambda-\log t,\qquad
k^n/B(\lambda')=l^n/B(\lambda).
```

The root multiplier $`1/t`$ changes the time-window bound $`D/V`$ to $`D/V'`$. These are exactly the change of variables and normalization in that proof. Its bound (7) on total root weight follows here from our (7) and the conditional first intensity, with $`c=\alpha(S)`$. Thus the same enlargement of the logarithmic ranges costs $`O_C(1/R+1/J)`$ for fixed box and rate. The comparison with disjoint scaled intervals of the gap gives zero limiting weight in every fixed compact subinterval of $`(0,\infty)`$ for each fixed $`j`$. Its clipping argument uses only the first intensity and positive separation of the times and gives vanishing contribution.

For different residues we give the inputs to [the comparison (9) of Aligned Pairs](../aligned-pairs/distinct.md#1-the-desired-comparison), in order.

* Use the current $`\nu`$ with the full observations and the current $`H_l,G_N,D_N,\rho`$. Its required (8) is [Exchanges (6)](exchange.md#2-pair-measures-and-agreements). At fixed $`l`$ use its §2 with much larger primes $`p<q\le(1+\xi)p`$ congruent to each other modulo the fixed testing modulus. The multiplier on pairs is $`p/q`$, the displacement densities are bounded on all indicated boxes, and the mark and residue tests are preserved. This gives its (11) and the same simple-function majorant.
* Its §3 uses the exchange rule (12), which is exactly [our (5)](exchange.md#1-the-rule-in-one-factor) in rank two, with hyperplane membership at $`l`$ transported and no omissions. For [the empirical fraction estimates](../aligned-neighbors/fresh.md#1-a-single-factor) condition on the ordinary lattices of the retained representatives, width and their direction pairs at $`p,l`$ under the piece law. The new lines at the different $`q`$ are independent uniform across primes and factors. Thus the primitive count and concentration proof applies with $`w_i=w`$ and $`\delta_i=\delta`$. Its almost sure estimates in sample and width transfer to bounded pair boxes by absolute continuity. No conditioning on the point pair is used for independence.
* If all $`\lambda_1(L_p)`$ are at least $`\delta`$, the fraction of successful choices is bounded by $`(1+\epsilon') B/l^n`$ for any fixed $`\epsilon'>0`$ and sufficiently large $`p`$, with the exception (14) there, where the bound is $`4B/l^n`$. Thus its §4 applies. The exception costs at most a constant times the integral, over the fixed enlarged pair box, of the sum of $`\rho_v`$ for lines of primitive length at least $`1/(2\delta)`$. This tends to zero by (6).
* Otherwise the factor with $`\lambda_1(L_p)<\delta`$ is eventually unique. The bound is $`2B/(w l^{n-1})`$ and a primitive line shorter than $`\delta`$ in that factor must qualify at both $`p,l`$. In its §5 the estimate (18) follows directly from independent directions, variance $`O(1/A_N)`$ for each normalized count and the integrable number of short lines. The discard tests there are functions of the linear frames and width, so the use of the first intensity for the clipped bound per root is valid by [Observations §1](observations.md#1-point-counts). On the retained event that argument integrates a bounded truncation of the sum of $`\rho_v(G_N(v)-D_N(v))`$ over a bounded number of initial lines. This tends to zero by (6).

This gives its (9), including the extension to Borel tests by approximation on bounded pair boxes at fixed $`N,\lambda`$ as in its §6. Integrate over the shifts and parameters as there using (7) and clipping. The remaining term is the original pair integral, giving the asserted product bound by conditional product pairs and summing over pieces. Combining both residue estimates, taking parameters in the stated limit order and normalizing proves Theorem 2.

## 3. Passing to a covering law

Theorem 2 has the full finite-test conclusion used in [Joint Removal, Sampling §§1–3](../joint-removal/sampling.md#1-a-sampling-lemma). It applies also with a finite multiset as one mark, since this is a standard Borel mark space. The proof there uses the finite tests after pulling back by finitely many affine maps, on positive invariant events. Such events were arbitrary in §1. Thus both versions of its Lemma 4 hold here by the same averaging and [limit argument](../joint-removal/limits.md#1-weak-convergence), with the present surviving rate.

Minimize the individual mark rate as in [Joint Removal, Minimum](../joint-removal/minimum.md). In a conditional law of the minimizer with positive probability of a located position, one observation suffices to locate points with positive expected rate. Use the second version of Lemma 4 just obtained to get a replacement with a positive gain in individual rate and both bounds in §2 there. For positive probability of recurrence in any admissible measurable chart the same gain is available by [the removal for such charts](../free-charts/README.md#1-charts). The [outer measure argument](../joint-removal/minimum.md#3-replacing-enough-laws-at-once) rules out any such gain for almost every conditional law, without choosing observations across laws. The two mixture bounds follow as there. Finally [the covering inequalities](../joint-removal/bounds.md) use just those bounds and the properties of the output laws, giving Theorem 1.
