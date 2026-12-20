# Prime coordinates with varying probabilities of activation

[Main results and proof index](README.md)

## 1. The pair space

We give two modifications of [GCD Digits](../gcd-digits/README.md). Use its [narrow setup (2)–(4)](../gcd-digits/narrow.md), with the following parameters. For $`B\to\infty`$ put $`H=B/20`$ and let

```math
\mathcal P_b=\{l:b\le\log\log l<2b,\ l\text{ prime}\},\qquad
h=\sum_{l\in\mathcal P_H}1/l=H+o(1).
```

Take a prime $`Q\in\mathcal P_B`$ and the width $`s=T/Q`$. Use the measure $`\nu`$ on ordered pairs of individual hits $`x,y`$ at different centers at this width, integrating against $`s^{-2}dt`$. Use $`\mathcal E_s`$ for the measure defined the same way with individual hits replaced by their centers. Both have bounded mass. The rank of a hit at $`x`$ with reduced denominator $`c`$ is the position of $`x`$ among all labels divisible by $`c`$, in increasing order. All lower ranks are hits at this center as well. Thus restricting $`\nu`$ to pairs of ranks at most $`K`$ gives at most $`K^2`$ times $`\mathcal E_s`$ on time events. Let $`R_s`$ be the total number of individual hits.

Suppose $`\mathcal E_s R_s^{1/10}\ll1`$. Select one third hit $`z`$ on a set of pair mass bounded below, at a third center, satisfying

```math
R_s\le K,\qquad
\omega(d)\ge h-2H^{9/10},\qquad
\omega(D_{xy})\le h+2H^{9/10}, \tag{4}
```

where $`K`$ is fixed and $`\omega`$ counts primes in $`\mathcal P_H`$. Additional data or tests in the selection need not persist in subsequent changes. We use measurable selections throughout.

Use any finite set $`\mathcal A`$ of primes above both blocks. For fixed $`x,y`$, write $`j_p=\min(\nu_p(x),\nu_p(y))`$. Translation of time by multiples of $`1/p^{j_p}`$ gives independent uniform digits on these orbits in the pair space as in [Prime Coordinates §1](../gcd-digits/coordinates.md#1-the-product-measure). We may restrict the digit set at each pair to a subset of $`\mathcal A`$ determined before reading the digits, conditioning also on all omitted digits. Denote the retained set by $`\mathcal A_0`$. Put

```math
I_z=\{p\in\mathcal A_0:\nu_p(z)<j_p\},
  \qquad \lambda=Q^{-1/2}.
```

A selected hit at $`z`$ persists upon changing any digits outside $`I_z`$ in the retained product. Let $`\Pi_p`$ denote averaging in digit $`p`$, and $`F_p`$ the indicator of a selection with $`p\in I_z`$.

We claim no such positive-mass selections exist in either of the following cases. In both, take $`L_0\to\infty`$ and choose $`B`$ so slowly that every $`Q\in\mathcal P_B`$ is $`L_0^{o(1)}`$.

1. The first label always belongs to the sparse class $`X_p`$ in (2) for every retained coordinate $`p\in\mathcal A_0`$, and all those primes are at least $`P_N`$. Use $`L_0=P_N^a`$. At every selection require only $`I_z\ne\varnothing`$ and $`\Pi_p F_p\le\lambda`$ for each $`p\in I_z`$.
2. For fixed $`\rho>0`$ we have $`\sum_{p\in I_z}p^{-\rho}\ge L_0`$ at every selection. No bound on the number of primes or on the reciprocal sum is used.

## 2. Coupling

Use weights $`w_p=1`$ in the first case and $`w_p=p^{-\rho}`$ in the second. In [the coupling](../gcd-digits/coupling.md), group selections by

```math
2^m\le\sum_{p\in I_z}w_p<2^{m+1}.
```

For a parameter $`m`$ activate each coordinate with probability $`2^{-m}w_p`$ using independent uniform numbers and the same numbers for all bands. The sum of $`2^{-m}`$ over possible bands is at most two in case 1, and at most $`4/L_0`$ in case 2. Require exactly one active element of $`I_z`$. In case 1 with $`m=0`$ this is automatic, as there is just one element of $`I_z`$ and the whole retained set is active. Otherwise the sum of activation probabilities on $`I_z`$ is in $`[1,2)`$ and each is at most $`1/2`$ for large $`N`$. The singleton event therefore has probability bounded below, by summing the probabilities for each choice of singleton.

The same-color lower bound and square-integrable output density, [there (9)–(10)](../gcd-digits/coupling.md#1-a-nested-family-of-averages), are unchanged. To check this, for $`m\le n`$ the active set at $`n`$ is contained in the active set at $`m`$. Given the latter set, each of its elements survives to $`n`$ with probability $`2^{m-n}`$, as required in the density estimate. All these statements hold conditionally on the pair labels and orbit, and the proofs integrate the inequalities against their original base measures.

Recall that the first selection is at band $`m`$ with singleton $`p`$ and the second at band $`n\ge m`$. The two samples are conditionally independent on the active digits at $`m`$, sharing all other data in the pair product. The output takes digit $`p`$ from the first sample and the remaining digits from the second. We verify the discarded mass in [Coupling §3](../gcd-digits/coupling.md#3-retaining-four-distinct-centers) is

```math
O\big(\lambda+Q^2/L_0\big). \tag{5}
```

First discard the cases of $`p\in I_z`$ at the second sample. In case 1 fix the first sample and the additional random sets. The indicator for this second sample, summed over possible $`n`$, is at most $`F_p`$ at the second point. Its average over that digit is at most $`\lambda`$ wherever it can be nonzero, by constancy of the average along the digit. Hence this costs $`O(\lambda)`$.

In case 2 use the bad-prime test of [Coordinates §2](../gcd-digits/coordinates.md#2-rare-large-conditional-counts), at level $`j_p`$. A prime is bad if the projected count of all lower hits of rank at most $`K`$ exceeds $`\lambda`$. On good cases use the same argument as in case 1 with the lower-hit count times the good indicator. On bad cases drop the first selection, paying $`2^{-m}w_p`$ for inclusion of $`p`$ in its active set. The second sample has $`R_s\le K`$, and the cited variance estimate gives

```math
\nu\{p\text{ bad},\ R_s\le K\}
  \ll_\eta Q^2p^{-1+2\eta}
```

for any fixed $`0<\eta<1/10`$. Take $`2\eta<\rho`$ and sum with those weights to obtain $`O(Q^2/L_0)`$.

The rest of Coupling §3 discards divisible hits and coincidences. In case 2 the cost is

```math
O\left(\sum_m 2^{-m}\sum_{p\in\mathcal A}w_p/p\right)=O(1/L_0).
```

Indeed each use of the singleton costs its membership probability, and the remaining test on the first or second sample, or the fraction of possible inverse digits, costs $`O(1/p)`$.

For case 1 we have the crucial extra factor $`p^{-a}`$ in each of these remaining tests. The first label $`x`$ is shared by both samples and belongs to $`X_p`$ whenever $`p`$ is the chosen coordinate. Having either anchor divisible at $`p`$ in the first sample therefore costs $`O(p^{-1-a})`$ by the divided pair bound summed only over such $`x`$ and arbitrary $`y`$. For a divisible extension at the second sample use the pair $`x,z`$, with at most $`K`$ possibilities for $`y`$ by (4). In the coincidence test with the second extension at level $`j_p`$ the fraction $`1/p`$ of first digits is multiplied by the second marginal pair mass with $`x\in X_p`$, which is $`O(p^{-a})`$. The required inclusions of $`p`$ in the active sets still cost $`2^{-m}`$. Hence the total for these deletions in case 1 is

```math
O\left(\sum_{p\ge P_N}p^{-1-a}\right)=O(1/L_0).
```

This is where we can handle a single prime across an unbounded number of bands.

The retained output has four distinct centers with the anchor ranks at most $`K`$.

Now [the agreement argument](../gcd-digits/coincidences.md) applies. In detail (5) is $`o(1/l)`$ uniformly for $`l\in\mathcal P_H`$, so the same-color test costs less than its lower bound. Two higher extensions or a lower one at $`l`$ are rare by the same irregularity test, using the output density for two higher extensions. The paired selections therefore give expected new agreements $`\gg h`$, in addition to at least $`h-6H^{9/10}`$ inherited agreements off a negligible deletion. Both errors from (4) are absorbed by the same exponential tail there, since the output density has bounded second moment. This is the contradiction in [Counting §4](../gcd-digits/coincidences.md#4-excess-prime-factors-are-rare).

## 3. Theorem 1

Suppose (1) fails, with lower bound $`c>0`$ on an event of positive limiting probability along a subsequence. Use case 2 with $`\rho=\eta/2`$, $`L_0=cP_N^{\eta/2}`$ and all primes $`\ge P_N`$ through the largest label, so the weighted lower bound holds. Choose $`B`$ as in §1, slowly enough also that $`\log\log H_N\ge16B`$. Apply [GCD Digits, Narrow windows §1](../gcd-digits/narrow.md#1-choosing-a-narrower-window), replacing its label test by this weighted lower bound. It depends only on the three labels and is unchanged in the projection. The hypothesis on $`H_N`$ permits the use of Common Factors at $`B,H`$, and the radius is $`s=T/Q`$ as above. The resulting selections satisfy (4) and the moment assumption of §1. This contradicts case 2, proving Theorem 1.
