# A summable bound for unequal anchor levels

[Main results and proof index](README.md)

We prove the following quantitative form of [Split Anchors, Theorem 1](../split-anchors/README.md#1-result).

**Lemma 1.** Use the hypotheses there with fixed $`0<\delta<1`$. For every fixed $`A>0`$ the probability of (1) there, with $`p\ge P`$, is

```math
O_{A,C,T,\delta}((\log\log P)^{-A}) \tag{1}
```

uniformly in $`P\ge16`$.

## 1. The weaker earlier agreement test

Fix a large $`h`$. Outside an event of probability $`O_{C,T}(\exp(-ch))`$, every triple with a prime factor of $`d`$ of log-log at least $`16h`$ satisfies

```math
\omega_{\mathcal P_h}(d)\ge c_* h,\qquad
\omega_{\mathcal P_h}(D_{xy})\le2h,
  \qquad \mathcal P_h=\{q\text{ prime}: h\le\log\log q<2h\} \tag{2}
```

for absolute $`c_*>0`$. Indeed the upper estimate follows by [the individual-pair bound](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair), using the exponential moment at a sufficiently small constant. For the lower estimate use [Common Factors, Theorem 2](../common-factors/README.md#1-the-estimates). Apply that result from each block with parameter $`2^j h`$, $`j\ge2`$, down to the block at one fourth of its parameter if $`j`$ is even, one eighth if $`j`$ is odd. The resulting chain ends at $`h`$, and the exponential error bounds sum geometrically.

We record how (2) suffices in both paired measures of Split Anchors. Call one sample $`i`$ and let $`A_i`$ be the set of primes of $`\mathcal P_h`$ dividing its common displacement. In both measures the two samples share a set $`E`$ of at most $`2h`$ primes containing $`A_i\cup A_j`$. In [Truncation §2](../split-anchors/truncation.md#2-a-coupling) it is the set of primes of this block dividing the common anchor displacement $`J`$. In [Recovery §1](../split-anchors/recovery.md#1-pairing-two-inputs) use $`S`$ since the factors removed from $`J`$ are all larger than the primes of $`\mathcal P_h`$.

Write $`\Pi`$ for the pairing **before** output deletions and $`M=\Pi(1)`$. It satisfies

```math
\int |A_i\cap A_j|\,d\Pi\ \ge\ c_*^2 h M/2. \tag{3}
```

For the independent pairing apply Cauchy at fixed state to the weighted sum of the vectors $`1_{A_i}`$, using their common support $`E`$ and $`\ell^1`$ norms at least $`c_* h`$. The weight of $`i`$ can be split over all underlying inputs if needed. For Truncation use formula (4) there, restricting both samples to $`q\in A_i`$ and summing the identity over $`q`$. In both squares each vector before squaring is supported on $`E`$ since all digit averages preserve $`J`$. Its coordinate sum is at least $`c_* h`$ times the corresponding scalar function before squaring. Thus Cauchy applies termwise including the diagonal terms.

## 2. The power losses in the proof

We detail the parameter changes so that the rate in (1) does not depend on any qualitative little-oh estimates. It suffices for every $`a>1`$ to rule out probability at least $`H^{-a}`$ on a single interval $`[P,P^{9/8})`$ along any sequence with $`H=\log\log P\to\infty`$. Sum over successive intervals with $`a>A+1`$.

Use [Lost Prime Agreements, Scales](../late-primes/scales.md) and [Split Anchors, Truncation](../split-anchors/truncation.md), with the same blocks $`\mathcal A,\mathcal B,\mathcal C`$ at parameters $`h,b,4H_0`$, and set

```math
D=100(a+2),\qquad
\lambda=H^{-D},\qquad B=P^{1/H^D},\qquad K=\lceil H^D\rceil.
```

* The small displacement and small-prime logarithm cuts now cost $`O(H^{-D})`$, and square and divisible-pair cuts save more than any fixed power of $`H`$. Since $`\log\log B=H-D\log H`$, the same comparisons among the blocks apply. Use (2) on all three blocks whenever the corresponding later prime is available. This costs $`O(e^{-c'H})`$. At $`\mathcal C`$ it supplies existence for the second type of $`R`$, at $`\mathcal B`$ at least $`c_* b`$ choices $`Q`$, and at $`\mathcal A`$ precisely the test needed in §1.
* There are still $`O(H)`$ choices of scale and type for $`R`$. After projection the successful set has $`\nu_s`$-measure $`\gg H^{-a-1}`$ for a choice of $`Q`$ with $`\mathcal E_s R_s^{1/10}\le H^D`$. Indeed the two moment cuts in the averaged selection cost $`O(H^{-D/10}+H^{-D})`$ as fractions of reciprocal mass, using the bounded center-pair mass for the second cut. Keep the two block tests at $`\mathcal A`$, the displacement cutoff with the new $`\lambda`$ and $`R_s\le K`$ as before.
* To obtain (3) of Truncation, it suffices to rule out selections with $`|I_z|\ge P^{1/2}`$ of measure $`\gg H^{-a-1}`$. The coupling then gives $`M\gg H^{-2a-2}`$ by (4) there. All losses in (5) there are still polynomial in $`H`$ times $`Q^{-1/2}+P^{-1/5}`$, since $`K=O(H^D)`$ and the prime ranges are unchanged. Thus (6) there holds with this $`M`$, the same new agreements and $`h=\sum_{q\in\mathcal A}1/q+o(1)`$.

* After this truncation take the independent pairing of [Recovery](../split-anchors/recovery.md). Its input mass remains $`\gg H^{-a-1}`$ by the stated pair deletions. In [the weight computation](../late-primes/pairing.md#1-independent-extensions) the reference measure now has mass $`O(H^D)`$ per label pair by its $`v`$-range. The rough count uses $`H^{2D}`$ in place of $`H^{20}`$. Hence still $`H^{-O(1)}\ll M\ll H^{O(1)}`$. In formula (14) there, replacing the fixed cutoff by $`\lambda`$ introduces at most $`O(H^{2D})`$ since $`s'/s\asymp J'/(\lambda_0 W_s)`$, and the bound $`sY^{-12}\le s'\le s`$ persists. All recovery estimates, including the two-divisible-center cut $`O(P^{-1/8})`$, absorb these fixed powers. The window bound (9) of Recovery therefore holds, and [the new agreements (21)](../late-primes/finish.md#2-additional-agreements) contribute at least $`(1-o(1))hM`$ in this pairing too.

## 3. The shared contradiction

For each of the preceding two arguments apply (3). The output deletions have total mass $`o(M)`$ and the lost integrand is at most $`2h`$. The exception of two divisible anchor hits at a prime from $`\mathcal A`$ also costs $`o(M)`$, by [Truncation §3](../split-anchors/truncation.md#3-counting-colors-at-the-earlier-primes) or [the output window estimates](../late-primes/windows.md#3-consequences-for-the-output). At every other surviving output the least-level expansion of [inherited agreements](../late-primes/finish.md#3-inherited-agreements) gives every prime of $`A_i\cap A_j`$ on the extension pair, disjoint from the new agreements.

Thus the integrated prime count on that pair is at least $`(1+c_*^2/2-o(1))hM`$. The tail estimate for the coupling, [Coincidences §4](../gcd-digits/coincidences.md#4-excess-prime-factors-are-rare), and for the independent pairing, [Windows (18)](../late-primes/windows.md#3-consequences-for-the-output), applies above $`(1+c_*^2/4)h`$ with exponential decay in $`h`$. All extra factors in those estimates are fixed powers of $`H`$, including $`K`$ and the altered moment bound in the coupling. This contradicts the integrated lower bound in either argument, first proving the truncation and then Lemma 1.
