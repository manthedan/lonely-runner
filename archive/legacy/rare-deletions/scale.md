# Transferring to a width chosen from the row lists

[Main results and proof index](README.md)

## 1. A projection preserving the row at one anchor

Use the two anchors from [Lists](lists.md). Retain (1) with the bound

```math
\sum_{\substack{r\mid u\\ r\ge P^\Delta}}
r^{-1/4}\le 1 \tag{15}
```

at all three pairs. This is permissible simultaneously in the three orientations by Theorem 1 at cutoff $`P_N^\Delta`$, since $`P^+(d)\ge P_N^\kappa`$. Use also [Common Factors, Theorem 1](../common-factors/README.md#1-the-estimates) simultaneously at all dyadic parameters at least $`\log\log P_N`$. Its single exceptional event has probability tending to zero. The remaining selections still have probability bounded below. Choose a dyadic $`P`$ such that selections with their witnessing prime in its band have probability at least $`(\log P)^{-2}`$, as in Keys §3. Keep this band for the rest of the proof. At each selection choose a prime $`R\mid d`$ with

```math
(P/2)^\kappa\le R\le Z=\exp((\log P)^{100}).
```

Indeed $`P^+(d)\ge (P/2)^\kappa`$. If the largest prime exceeds $`Z`$, apply the retained Common Factors conclusion at a dyadic parameter in $`[2\log\log P,4\log\log P)`$. Sixteen times this parameter is below $`\log\log Z=100\log\log P`$. The primes in the resulting block have log-log between $`2\log\log P`$ and $`8\log\log P`$, which suffices for each fixed $`\kappa`$.

Exclude simultaneous divisibility at $`R`$ of hits at two different centers. This costs $`O(P^{-\kappa})`$ summed over all these primes by the divided pair bound. At least one anchor is then not divisible in the sense of [Widths](widths.md), so its reduced denominator has full level at $`R`$. Restrict to at least half the retained probability with a fixed such choice of anchor, calling it $`x`$ by symmetry. Use its data $`m,\theta,\mathcal B`$ from Lists.

Project by (6) with $`l=R`$ from original measure $`T^{-2}dt`$ to $`s_0=T/R`$. Exclude divisible image hits at $`R`$ as in Widths §1, at total cost $`O(P^{-\kappa})`$ over the primes. All three ranks remain at most $`K`$ and the reduced denominator of $`x`$ is unchanged. We no longer need the chosen data of the $`y`$-rows.

The sum of $`1/R`$ over the range of primes is $`O(\log\log P)`$. Hence we can fix one $`R`$ so that the projected measure multiplied by $`R`$ has mass at least $`P^{-o(1)}`$, and keep this measure. On any selected pair it is bounded by the normalized individual pair measure at $`s_0`$. We carry the three labels and original data along, retaining (15).

## 2. Broadening by auxiliary primes

Set

```math
\tau=1-\theta+\Delta,\qquad
H_1=R P^{-\tau},\qquad s=T P^{-\tau}.
```

The following inequalities follow from (12), $`\theta=\min(1,2-2m)-\epsilon`$ and the choice of $`\Delta,\epsilon`$:

```math
\theta+\tau=1+\Delta,\qquad
m-\tau>2\Delta,\qquad \kappa-\tau>2\Delta,\qquad
m+2\theta-1> 3\Delta. \tag{16}
```

Indeed $`m+\theta-1\ge a-2\epsilon`$ and $`\tau\le 1-2a+3\epsilon+\Delta`$. In particular $`H_1\ge P^{2\Delta}`$ and $`\log H_1=P^{o(1)}`$.

For each prime $`H_1/2<h\le H_1`$ exclude any triple whose three levels at $`h`$ have a unique minimum. By (15) this excludes at most $`3H_1^{1/4}`$ primes per triple. Also exclude divisibility at $`h`$ of any projected hit of the triple. At fixed $`h`$ the latter costs $`O(1/h)`$ by the individual pair domination.

Apply (7) with $`l=h`$, retaining the stated denominator conditions. This gives the three hits at width $`s`$, since

```math
s/2<h s_0\le s.
```

Give each image measure weight $`1/h`$ and sum. The mass is still at least $`P^{-o(1)}`$ by the prime number theorem, since $`\sum_h 1/h\gg 1/\log H_1`$. A pair of labels of minimum level at $`h`$ retains both ranks at most $`K`$. Choose one such ordered pair by a fixed rule. On this pair the resulting measure is bounded by a constant times

```math
\omega_{H_1/2}(D_{ij})\, s^{-2}dt_1, \tag{17}
```

on its individual distinct-center event, where the count uses all primes in $`[H_1/2,H_1]`$. Here $`D_{ij}`$ is the displacement after broadening. To check (17), the density for a given pair of positions in the ordered triple at $`s_0`$ was bounded by $`s_0^{-2}`$ on each fixed pair of labels. A factor $`1/h`$ comes from the inverse count in Widths §2. With the additional weight $`1/h`$, this pays for $`(s/s_0)^2\le 4h^2`$. The displacement must be divisible by $`h`$.

The weight in (17) has bounded second moment on the normalized pair measure. Indeed for each fixed pair of speeds, imposing a nonzero displacement divisible by $`D`$ costs $`O(1/(DN^2))`$ on this measure by [the individual bound](../gcd-primes/narrow.md#1-probabilities-at-one-pair), without height restrictions. Expand the square with least common multiples and sum over labels.

## 3. An event at width $`s`$

We may impose $`R_s\le P^\epsilon`$ at cost negligible compared to the retained mass. Indeed by [Common Factors, Windows (2)](../common-factors/windows.md) we have $`\mathcal E_s R_s^{1/10}\ll (1+\log P)^{1/2}`$. On the pair in (17) ranks cost at most $`K^2`$ relative to the center-pair measure before weighting. Cauchy using the preceding second moment proves the deletion. By the same Cauchy bound, the time event supporting these remaining triples has normalized unweighted individual pair mass at least $`P^{-o(1)}`$. With at most $`P^{2\epsilon}`$ pairs per time it has ordinary probability at least

```math
P^{-2\tau-2\epsilon-o(1)}. \tag{18}
```

Choose one witnessing triple per time in this event. Its $`x`$ error has magnitude in $`[c_0 s/(2N),s/N]`$. From the primes in (13) retain all except $`R,h`$, leaving at least $`\tfrac14 P^{m-\epsilon}`$. For every such $`q`$ the hits are still nondivisible at $`q`$ and satisfy (13). Write $`c_1`$ for the current reduced denominator of $`x`$. We have

```math
(c_1/q,\lfloor\log_2(x/q)\rfloor)\in\mathcal B \tag{19}
```

for each retained $`q`$, by [the two rounds in Lists §3](lists.md#3-the-final-set-of-keys). Indeed only $`h`$ can have changed this denominator, by one division. All three ranks are at most $`P^\epsilon`$ at this time.
