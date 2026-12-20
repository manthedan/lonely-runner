# Two blocks of earlier primes

[Main results and proof index](README.md)

Assume a counterexample to [Theorem 1](README.md#1-a-count-at-any-height) on a subsequence, with $`0<\epsilon<1/4`$. Thus with probability bounded below we have a triple with the indicated ordered labels, prime factor of $`d`$ and at least $`P^\epsilon`$ primes in (1).

## 1. Choosing a narrower window

Take

```math
B=(\log\log P)/100,\qquad H=B/20,\qquad
\mathcal P_b=\{q\text{ prime}:b\le\log\log q<2b\}.
```

Use $`\mathcal Q=\mathcal P_H`$, $`h=\sum_{q\in\mathcal Q}1/q=H+o(1)`$, and write $`\omega(a)`$ for the number of distinct factors of $`|a|`$ in $`\mathcal Q`$ when $`a\ne0`$.

By [Common prime factors, Theorem 1](../common-factors/README.md#1-the-estimates), we may suppose on the retained event that every chosen triple satisfies

```math
\omega(d)\ge h-H^{9/10},\qquad
\omega(D_{xy})\le h+H^{9/10},\qquad
\#\{Q\in\mathcal P_B:Q\mid d\}\ge B/2. \tag{2}
```

Indeed the original large prime has log-log at least $`16B`$. We may also exclude any two different centers having hits with both numerator and speed divisible by the same $`Q\in\mathcal P_B`$. The cost is $`O(\sum_{Q\in\mathcal P_B}Q^{-2})`$ by [the pair estimate for divisible returns](../common-factors/projection.md#1-windows-and-pair-integrals).

For $`0<s\le T`$ let $`R_s,X_s`$ count individual hits and distinct centers at radius $`s/N`$. Use the center-pair integral

```math
\mathcal E_s F=s^{-2}\int_0^1
\sum_{\xi\ne\zeta} F(t,\xi,\zeta)\,dt,
```

summing over ordered distinct centers at that radius. Its mass is bounded by a constant depending only on $`C,T`$ by the same pair estimate.

For each $`Q`$ in (2), project using the two centers of $`x,y`$ as distinguished centers in [Common prime factors, Projection §§2–3](../common-factors/projection.md#2-the-choice-at-a-prime). The three labels survive the selection since $`Q\mid d`$ and no two centers have divisible returns. At radius $`T/(QN)`$ all three pair displacements are divided by $`Q`$, so the two tests on $`\omega`$ in (2) persist. Say a distinguished pair is successful at the new radius if it admits three hits giving these tests, the first two hits at the distinguished centers, and with at least $`P^\epsilon`$ factors in (1). This is a test only of labels, centers and agreements at other primes. It is invariant under the translations required in [the exact identity (5)](../common-factors/projection.md#3-exact-change-of-variables), and success for the restricted configuration implies success for the full one.

Summing that identity over $`Q\in\mathcal P_B`$ gives

```math
\sum_{Q\in\mathcal P_B}\frac1Q
\mathcal E_{T/Q} 1_{\{\mathrm{success}\}}\gg B.
```

By [the averaged window estimate (5)](../common-factors/windows.md#2-averaging-over-the-later-primes),

```math
\sum_{Q\in\mathcal P_B}\frac1Q
\mathcal E_{T/Q} R_{T/Q}^{1/10}\ll B.
```

Since $`\sum_Q1/Q=B+o(1)`$ and the center-pair masses are bounded, we can choose one $`Q\in\mathcal P_B`$ such that

```math
\mathcal E_s R_s^{1/10}\ll1,\qquad
\mathcal E_s 1_{\{\mathrm{success},\ R_s\le K\}}\gg1,
  \qquad s=T/Q \tag{3}
```

with $`K`$ sufficiently large and fixed. In detail, first remove primes with the first integral above a large constant, then choose a prime with positive success mass bounded below and use Markov.

## 2. Pair measure and irregularity

Use this $`s`$ throughout. Put the measure $`\nu`$ on triples $`(x,y,t)`$ of ordered individual hits at distinct centers by giving each pair the measure $`s^{-2}\,dt`$ on its event. Then $`\nu(1)\ll1`$ by the [ordered pair count](../common-factors/projection.md#1-windows-and-pair-integrals). At a center $`n/v`$ the rank of a label is its position in increasing order among the full list of multiples of the reduced denominator of that center. Any smaller label in that order hits too. On a restriction to the first $`K`$ ranks at $`x,y`$, $`\nu`$ on a time event is therefore at most $`K^2`$ times the corresponding center-pair integral.

For each $`q\in\mathcal Q`$, call a configuration irregular if some center has hits at different $`q`$-valuations, or among some three distinct centers the least of their maximal valuations occurs only once. By [the narrow window bound (3)](../common-factors/windows.md#1-rare-level-patterns),

```math
\mathcal E_s 1_{\{\mathrm{irregular\ at\ }q\}}
  \ll q^{-1/100}. \tag{4}
```

Indeed $`q s\le T`$ and $`1+\log^+(1/(q s))\ll 1+\log Q\le 1+\exp(2B)`$, smaller than $`q^{1/1000}`$ eventually.

By (3) we may now choose, on a set of $`\nu`$-measure bounded below, one extension label $`z`$ giving success, using the pair $`x,y`$ itself, with $`R_s\le K`$. This follows by summing over the possible labels at the two successful centers. Use a measurable choice, for example the first permitted label. All three selected ranks are at most $`K`$.
