# Returning to the signed comparison

[Main results and proof index](README.md)

## 1. Preliminary estimates

Use the setting and proof of [the general pair theorem at exponent two](../slope-common/README.md#2-proof-and-dependence-of-the-estimates) with $`X=M/N`$. We show that

```math
\|B\|\ll X^{-2+\theta}
```

suffices for a small fixed $`\theta>0`$ depending only on the horizontal dimension $`d`$. Take $`\theta<1/10`$ throughout. We give all changes to that proof. The orientation, masks, cofactor restriction and normalization are as in [its setup](../slope-common/setup.md).

In [the local divisor estimates](../slope-radial/local.md#2-divisors-near-this-length) put $`R_0=X`$ and denote the variable there by $`Y`$. Use $`r\le X^{3/2}`$ in (2), since $`r\|B\|=o(1)`$. In the moment argument use this range if $`Y^{a_1 k}\le X^{3/2}`$. Otherwise $`X\le Y^{2a_1 k/3}`$, so an arbitrarily large further fixed moment with the ambient count $`O(M/r)`$ suffices as there. The large-prime tail above $`X^{3/2}`$ costs $`O(M\sum_{n>X^{3/2}}n^{-2})=o(N)`$. This gives all the required local cuts. The [separated divisor classes](../slope-common/orbits.md) only require $`\|B\|=o(1)`$.

In [the cofactor argument §2](../slope-common/cofactors.md#2-typical-short-vectors) we still have the counts $`O_R(N/l)`$ for $`l\mid b'j`$ and $`O_R(N/l^d)`$ for $`l\mid j`$ for $`l\ll X`$, including bounded prime powers. For the simultaneous large-prime cut $`p^2\mid b'j`$ with $`p\ll X`$ use instead

```math
\#\{j:|Bj|\le R,\ p^2\mid b'j\}
  \ll_R N/p^2+N\|B\|.
```

Slice in a coordinate whose coefficient in $`b'`$ is a unit modulo $`p`$. Along each integer fiber meeting the box the congruence selects a single residue modulo $`p^2`$, so the count is at most the original count divided by $`p^2`$ plus one. There are $`O_R(N\|B\|)`$ occupied fibers, since each contributes $`\gg1/\|B\|`$ integer points after increasing $`R`$ by two and the enlarged count is $`O_R(N)`$ by tiling. The residue estimate concerns candidate indices independently of the first numerator. Thus after the equal-spacing bound and the fixed count cap, the extra normalized error summed over $`p\ll X`$ is $`O(X\|B\|)=o(1)`$. This proves the same cut (3). In [§6 there](../slope-common/cofactors.md#6-localizing-before-orienting-the-pair) only powers $`\ll X`$ are used. The subsequent restrictions remain

```math
\max(\delta,\delta')\le X^\lambda,\qquad
J_0\mid\beta,\qquad \beta\le \min(L_v,L_w)^{o(1)}
```

for a small fixed $`\lambda>0`$. The restricted dual kernel has minimum length $`\gg X^{2-\theta}/J_0`$ since multiplication by $`J_0`$ takes it into $`B^{-\top}\mathbb Z^d`$.

## 2. Small and middle heights

Take $`\lambda<1/(1000d)`$ and $`0<\rho<1/100`$ sufficiently small as in §3 below, then $`\mu,\sigma`$ as in [the setup §4](../slope-common/setup.md#4-masks). The cleared vectors in [small heights](../slope-common/low.md) and [middle heights](../slope-common/middle.md) have lengths respectively

```math
O(X^{4(\sigma+\lambda)+\rho+o(1)}),\qquad
O(X^{1/4+4(1/10+\lambda)+\rho+o(1)}).
```

These remain below the kernel minimum, so the exact equations and resulting moment estimates apply.

For the [transverse rotation estimate](../slope-radial/transverse.md#4-averaging-transverse-rotations) keep $`0<|\xi|\le X`$ and $`1\le |k|\le 8H`$ as there. The transverse part $`k\xi`$ has size $`O(X^{1+\sigma})`$ since $`H<L^\sigma\ll X^\sigma`$. Thus on subtracting the nearest-integer remainder times $`a^\top/b_0`$ the resulting nonzero element of $`B^{-\top}\mathbb Z^d`$ has normal part of size $`\gg X^{2-\theta}`$. In the notation of that estimate this gives

```math
\|k\theta_\xi\|_{\mathbb R/\mathbb Z}
  \gg X^{2-\theta}/(NK).
```

The off-diagonal cost $`O(m_0^2 NK/X^{2-\theta})`$ is absorbed by $`m_0 NK j_1/P_1`$ since $`m_0,P_1\ll H`$ and $`j_1\ge1`$. This proves the same transverse bound (6). No change is needed to the comparison of the original and restricted lattices at small heights.

## 3. High ratios

Use [the high-ratio argument](../slope-common/beta-high.md) through equation (9), without concluding that $`j_*=0`$ for two frequencies. Retain its estimates for the case $`j_*=0`$ in §§4–5. In particular the signed sieve for $`r=0`$ in §4 is unchanged. For fixed characters and fractions at $`r=0`$ the test $`j_*=0`$ is exactly the vanishing of the rational vector sum, independent of the sieve term. Thus the full signed reciprocal weight remains available in that case.

We prove a fixed power saving for the terms with $`j_*\ne0`$, **averaged over first labels** with measure $`1/N`$ per label. The two-frequency terms have the same saving even pointwise. As in [the power errors there](../slope-common/beta-high.md#5-power-errors-and-three-nonzero-frequencies), argue by contradiction along sequences with $`\theta,\lambda,\rho\to0`$. Take $`X`$ sufficiently large after fixing each set of parameters, each $`q`$, the test functions and all fixed cutoffs. Hence fixed constants may be absorbed in subpowers and the local subpower restrictions apply. Failure of any uniform positive saving for all sufficiently small parameters gives such a sequence with no positive limiting margin.

Each frequency costs at most $`X^{o(1)}/(U H_0)`$ by (5) there, the completion costs $`U X^{o(1)}`$, and the numbers of auxiliary choices are subpower. In particular at a given anchor this includes all $`g_w\mid b_0\ll X`$, admissible $`\beta`$ and $`D`$, repetition bands $`K`$, sieve terms, prescribed classes, divisor indices in the truncated masks, shifts and character expansions of the class indicators. Repetitions within a band use the **summed** coefficient bound (5). We need savings against $`H_0^2 U`$ and $`H_0^3 U^2`$ respectively in the counts of pairs and triples. Multiplication by the positive zero-frequency factor in (7) costs at most $`X^{o(1)}H_0/U\ll X^{o(1)}`$.

Split into dyadic ranges for $`U,H_0`$ and pass to converging logarithmic exponents in base $`X`$. Here $`X^{1/12}\le U\ll X`$ and $`X^{1/10}\ll H_0\ll U`$. If the limiting exponent of $`U`$ is below one, then $`\|B'\|\ll U^{-2-\epsilon}`$ for some fixed $`\epsilon>0`$, since $`\|B'\|\ll J_0\|B\|`$ and $`J_0=X^{o(1)}`$. The pointwise argument at [equations (9) and (12)](../slope-common/beta-high.md#3-averaging-on-a-progression) excludes two frequencies with nonzero $`j_*`$ and gives a fixed power saving for three, now in base $`U`$ and hence in base $`X`$.

It remains to take $`U=X^{1+o(1)}`$. Multiply (9) by $`J_0`$ and write it in the **original** dual basis in the form

```math
(J_0 g)\sum_i(m_*/c_i)a_i x_i
  =Pj+(\beta r)m_* y.
```

Here $`B^{-\top}j=J_0 (B')^{-\top}j_*`$ with $`j`$ integral and nonzero, $`P`$ represents $`B^{-\top}`$ and $`y`$ represents $`\nu=a^\top/v`$. The dual lattice $`\Lambda_v^*`$ and the first axis are unchanged. Also $`(c_i,C)\le J_0 D_i\beta'=X^{o(1)}`$ by (3) there, and $`J_0g,\beta |r|\le X^{o(1)}`$. Thus all the equations at all retained labels use the same $`B,b`$ regardless of the sublattice. Take $`H`$ equal to the upper dyadic endpoint for $`H_0`$. Below $`H=X^{1/4}`$ there is no contribution since $`|j|\ll X^{-2+o(1)} H^3`$. Otherwise [the counting lemma](reduction.md#1-a-counting-statement) applies. The two signed slots are off the first axis. We get at most $`H^2 X^{1/2+o(1)}`$ pairs per label and at most $`N H^3 X^{2-c}`$ triples in total. Even if auxiliary choices vary with the label, the lemma counts all permitted coefficients and fractions. Repeated uses of an equation for the same label cost only the subpower multiplicities above. These bounds contradict the absence of a positive margin in both cases.

## 4. Completion

Consequently [the cubic estimate (13)](../slope-common/beta-high.md#6-summing-the-moments) holds with its original main term and an error bounded in absolute value by $`E_v\ge0`$ where

```math
N^{-1}\sum_v E_v\ll_q X^{-c_1}
```

for a fixed $`c_1>0`$. One can sum the absolute power errors over all auxiliary choices there in defining $`E_v`$. Indeed the previous proof gives a fixed margin before summing the truncated mask indices, which cost at most $`O(X^{6\lambda+o(1)})`$, and we may decrease $`\lambda,\rho,\theta`$ sufficiently. All other power errors of §§4–5 there at $`j_*=0`$ still have fixed margins. Applying the third norm triangle inequality and Hölder as there gives a total error at most

```math
X^{o(1)}\,N^{-1}\sum_v E_v^{1/3}
  \ll_q X^{-c_1/3+o(1)}.
```

Here only subpower many repetition bands, cofactor and partner classes occur at each first label. The main term sums as before by the orientation and the weighted least-common-multiple bound. This proves the same high-ratio estimate $`O(q^{-1/3})+o_q(1)`$, with the latter term vanishing at fixed $`q`$.

Finally use the [signed comparison and witness deduction](../slope-common/README.md#2-proof-and-dependence-of-the-estimates) unchanged. For a desired error first choose the cofactor cutoff for the original window, then the bounded height and denominator ranges from the positive estimates, and then the small-prime and valuation cutoffs. These choices precede the translation distance $`T`$. The new power errors vanish for fixed $`q,T`$, before taking the prime block limit and then $`T\to\infty`$. Hence the negative translates have the same vanishing cost and the witness mass tends to zero. The passage to all observations and the local version uses exactly the same comparable-range reduction.
