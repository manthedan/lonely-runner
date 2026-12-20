# Removing many lower levels on a small set

[Main results and proof index](README.md)

## 1. Narrow selection

Assume a counterexample to (1), exchanging the first two labels to put $`x\ge y`$. Use [the scales of Lost prime agreements](../late-primes/scales.md), taking $`\epsilon=1/2`$ for the block lengths only. Thus the selected prime is in $`\mathcal I=[P,P^{9/8})`$, with $`P\to\infty`$ and $`H=\log\log P`$. Write

```math
\gamma=(x,y),\qquad X=x/\gamma,\qquad Y_0=y/\gamma,\qquad
u=\gamma/(x,y,z).
```

The condition (1) gives either $`p\mid X`$ or $`p\mid Y_0`$. Keep a common choice throughout, losing at most a factor two in probability.

Use all the reductions through [the narrow selection](../late-primes/scales.md#2-projection-to-a-narrower-window), omitting (5) there, which was only carried as a label condition. In particular choose $`Y,Q`$ as there with $`\log\log Y\le64H`$ and $`Q\in\mathcal B`$. Use the individual-pair measure $`\nu_s`$ at radius $`s/N`$, $`s=T/Q`$, with $`K=\lceil H^{50}\rceil`$, at most $`K`$ hits, and the controls on $`J=D_{xy}`$, $`R`$ and the earlier prime block $`\mathcal A`$ there. The probability costs through the choice of $`Q`$ allow us also to require

```math
\mathcal E_s R_s^{1/10}\le H^{10}. \tag{2}
```

Indeed the reciprocal mass discarded in the sum over $`Q`$ is $`O(b H^{-10})`$ by the same averaged estimate, and each center-pair measure has bounded mass.

We obtain a set of $`\nu_s`$-measure $`\gg H^{-3}`$ carrying a selected extension $`z`$ and prime $`p`$ as specified. We claim that for this choice of extension we may remove a set of measure $`o(H^{-3})`$ to impose

```math
|I_z|<P^{1/2},\qquad
I_z=\{p'\in\mathcal I : p'\text{ prime},\ p'\mid u\}. \tag{3}
```

We give the details of this version since there may be no prime as large as $`P`$ in the remaining common displacement.

## 2. A coupling

Suppose the contrary on a subsequence. Use [Gcd digits, Coordinates](../gcd-digits/coordinates.md) and [the coupling](../gcd-digits/coupling.md) on a restriction of measure $`\gg H^{-3}`$ with $`|I_z|\ge P^{1/2}`$. The set of coordinates is now the prime set in $`\mathcal I`$. Recall the parameters. At a pair $`x,y`$ the digit at $`p'`$ is the translation by a uniform multiple of $`1/(p')^{e_{p'}}`$ modulo one, where $`e_{p'}=\nu_{p'}(\gamma)`$. The digits are independent conditional on $`x,y`$ and a fundamental interval coordinate. In band $`m`$ given by $`2^m\le|I_z|<2^{m+1}`$ activate each prime with probability $`2^{-m}`$ using common independent uniform numbers across bands. Call the active set $`S_m`$ and let $`P_m`$ be the average over its digits. Write $`F_m`$ for the indicator of a selected input in band $`m`$ with $`I_z\cap S_m`$ a singleton. Include the randomness of the active sets throughout.

For $`m\le n`$ pair two independent samples of the active digits in $`S_m`$ with the rest held fixed, using $`F_m`$ on the first sample and $`F_n`$ on the second. Sum over $`m,n`$. The resulting measure has mass

```math
M_0=\tfrac12\left(\left\|\sum_m P_m F_m\right\|_2^2+
  \sum_m\|P_m F_m\|_2^2\right)
  \gg H^{-6}. \tag{4}
```

This is the exact expansion in [Coupling (9)](../gcd-digits/coupling.md#1-a-nested-family-of-averages) using $`P_mP_n=P_m`$. The lower bound uses $`\nu_s(1)\ll1`$ and the positive uniform probability of a singleton. We have $`M_0\ll1`$. For a subcollection of selections, use its indicators in (4) to get the mass of pairs both in it. For colors with at most $`q`$ values the mass of such pairs with equal colors is at least $`1/q`$ times this last mass, by Cauchy in both squared norms.

Copy the singleton digit from the first sample to the second. As in [Coupling §§2–3](../gcd-digits/coupling.md#2-the-output-density), the output density against $`\nu_s`$ has bounded $`L^2`$ norm. After deleting mass at most

```math
O\big(H^{O(1)}(Q^{-1/2}+P^{-1/5})\big) \tag{5}
```

both extensions survive at four distinct centers, the two anchor ranks at their respective centers are at most $`K`$, and the pair displacements in each triangle are preserved.

To check (5), use $`\eta=1/100`$ and $`\lambda=Q^{-1/2}`$ in [the conditional variance estimates (6)–(7)](../gcd-digits/coordinates.md#2-rare-large-conditional-counts). All factors from $`K`$ there are polynomial by [the projection variance proof](../gcd-primes/levels.md#2-the-conditional-variance). Summing over $`p'\le P^{9/8}`$ gives at most

```math
H^{O(1)} Q^2 P^{9\eta/4}\le P^{1/10}
```

in the bad-prime integral, since $`Q=P^{o(1)}`$. The sum of the activation probabilities over the bands is $`O(P^{-1/2})`$. These bounds give (5) through the collision and rank deletions of Coupling §3, since the primes in $`\mathcal I`$ have bounded reciprocal sum. In particular (5) is $`o(H^{-D}/q)`$ for every fixed $`D`$ uniformly over $`q\in\mathcal A`$.

## 3. Counting colors at the earlier primes

Use [Gcd digits, Coincidences](../gcd-digits/coincidences.md). We spell out why the smaller mass in (4) is sufficient. For fixed $`q\in\mathcal A`$ let $`\alpha=\nu_q(\gamma)`$. Selections with $`\nu_q(z)<\alpha`$ have $`\nu_s`$-mass $`O(K^2 q^{-1/100})`$ by [the irregularity estimate (6)](../late-primes/scales.md#2-projection-to-a-narrower-window) and the rank cutoff. Here and below we retain the original cap $`R_s\le K`$ whenever measuring a single selection. The cost for $`q\mid J`$ is $`O(1/q)`$ by the pair bound.

If the $`\nu_s`$-mass of selections with $`\nu_q(z)>\alpha`$ is $`b_q`$, the pairs with both levels higher have mass $`\gg b_q^2`$ by (4). After (5) this forces irregularity at the output. Hence

```math
b_q^2\ll K q^{-1/200}+H^{O(1)}(Q^{-1/2}+P^{-1/5})
```

by Cauchy on the output density. These estimates are smaller than every fixed inverse power of $`H`$. This remains true of the paired mass having either selection in these exceptions. For the first marginal use $`\sum_nF_n\le1`$, and for the second use the bounded $`L^2`$ norm of $`\sum_m P_mF_m`$ in (4).

Thus pairs whose two extensions have exact level $`\alpha`$ with $`q\nmid J`$ have mass $`(1-o(1))M_0`$ uniformly in $`q`$. Color as in [Coincidences §2](../gcd-digits/coincidences.md#2-new-agreements), using the digit difference with one fixed anchor of level $`\alpha`$. After (5), equal colors give agreement at $`q`$ between the two extension hits, at distinct centers. By (4), with $`D^+`$ the number of such agreements at primes of $`\mathcal A`$ not dividing $`J`$, we obtain

```math
\int D^+\ge (1-o(1))h M_0. \tag{6}
```

Here $`h`$ is the earlier block parameter as in Lost prime agreements.

Off the exception of two divisible anchor hits at one earlier prime, [Coincidences §3](../gcd-digits/coincidences.md#3-inherited-agreements) gives at least $`h-6h^{9/10}`$ further agreements between these extensions from the earlier primes already dividing $`J`$. The exception costs less than every fixed inverse power of $`H`$ by Cauchy and the two-divisible bound. Finally let $`V`$ be the maximum number of prime divisors from $`\mathcal A`$ in any displacement of a pair at distinct centers at this narrow time. By [Coincidences §4](../gcd-digits/coincidences.md#4-excess-prime-factors-are-rare), with (2) for the moment there, the integral of $`V`$ over $`V\ge 3h/2`$ on the surviving coupling decays exponentially in $`h`$. The polynomial factors from (2) and $`K`$ are absorbed. Since $`D^+\le V`$, (6) is impossible. This proves (3).
