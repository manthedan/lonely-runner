# High degree

[Main results and proof index](README.md)

Use the [initial ranges (5)–(6)](groups.md#1-initial-ranges) with $`0\le t\le2\beta-1/2`$. Here $`\beta-2t\ge1-3\beta>0`$.

## 1. Reaching the common setting

Follow [Finer Rows, High degree §§1–2](../finer-rows/dense.md#1-systems-of-paired-rows). The paired row counts give (FR 18) with

```math
s\le k,\quad j\ge1-2t,\quad
\rho\ge1-\beta+2t>.68,\qquad J=j+\rho\ge2-\beta.
```

Both graphs in [the common setting](groups.md#2-the-common-candidate-problem) are this one graph. The return from (FR 19) to the original contradiction works with $`.68`$ as large class threshold in place of $`.70`$. Indeed in the [projected class count](../active-lifts/dense.md#3-class-sizes-at-the-second-bins), $`1+t<1.36`$ allows $`\lesssim P^{.32+t}`$ such classes per bin. The ambiguity cost is $`\lesssim R P^{.64+2t}P^2`$, negligible against $`R P^3`$, and $`3t<1`$ suffices for the remaining deletion. At $`t=0`$ the final assignment contradiction still uses the original fixed power hypothesis. All bounds within a system can be made uniform by taking a sequence of systems with worst loss.

Use the first four-step count with $`g=2J-s\ge4-2\beta-k`$. This exceeds both $`0`$ and $`3+\beta-k`$ by (5) and $`\beta_0<1/3`$. Also $`P^4/T`$ saves a power. The candidate size comparison becomes

```math
W^2/T\lesssim P^{5-k+\beta-2g}
  \lesssim P^{k-3+5\beta}\lesssim P^{1+\omega}.
```

This permits the use of [Candidates §§1–2](../active-lifts/candidates.md#1-the-records) since $`1+\omega<2`$, as explained in [Finer Rows, Ranges §3](../finer-rows/ranges.md#3-the-candidate-parameter). One candidate at each of $`\gtrsim P^s`$ middle vertices matching $`\gtrsim P^J`$ legs there gives (FR 19) by [Candidates §4](../active-lifts/candidates.md#4-corresponding-right-values). Thus the paths with matching candidates are available as in the common setting, and [the group argument](groups.md#3-matching-on-both-sides) gives $`J-1<a\le j`$.

## 2. A further lift

Use [Lifting §§1–4](../finer-rows/lift.md#1-the-finer-rows) with these groups. The lifted rows have resolution $`T'=P T`$. If $`\Delta`$ is the exponent of the number of groups per occupied cell after selection, the new left count exponent is

```math
s'=s+J-a-\Delta.
```

At the chosen multiplicity exponent $`0\le b\le\min(j,\Delta)`$ the two graphs there have degree exponents

```math
(j_Q,\rho_Q)=(a+\Delta-b,J-b),\qquad
(j_B,\rho_B)=(\Delta,J-a).
```

All fixed-label bounds persist. In particular both right degree exponents are at least $`\rho>.68`$, and $`j_Q\ge a>J-1>0`$.

Take the larger $`g'`$ of $`g_F=2(j_F+\rho_F)-s'`$ for $`F=Q,B`$. Its left degree exponent is positive, since for $`\Delta=0`$ we have $`g_Q>g_B`$. Using (FR 23) up to its weighted average gives

```math
\begin{aligned}
  g'&\ge2a+3(\Delta-b)+J-s\\
  &>3J-2-s\ge4-3\beta-k.
\end{aligned}
```

This exceeds zero by (5), and $`g'-(2+\beta-k)>2-4\beta>0`$. Thus $`P^4/T'`$ and $`P^6/(T'P^{g'})`$ save powers. Also

```math
(W')^2/T'\lesssim P^{4-k+\beta-2g'}
  \lesssim P^{k-4+7\beta}\lesssim P^{7\beta_0-1}\lesssim P^{1.20}.
```

Since $`\rho>2(.20)`$, the second use of [Candidates §§1–4](../active-lifts/candidates.md) gives the assignments of [Lifting §4](../finer-rows/lift.md#4-choosing-the-graph-for-a-second-count). The [return to the first graph](../finer-rows/lift.md#5-restoring-the-assignments) gives precisely (FR 19), finishing this case.
