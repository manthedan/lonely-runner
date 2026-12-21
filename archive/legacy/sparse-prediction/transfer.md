# Finite forecasts and original winners

[Main results and proof index](README.md)

We prove [the theorem](README.md#3-the-conclusion). Use $`W=R_H`$ throughout. In particular $`M_V(W)\to m_H>0`$, and $`E_+(W)=o(N^3)`$ by the choice of partition. The scale and process are those of [the joint limit](support.md).

## 1. Announcing a certain hit

By [the proposition](cover.md), with positive probability there is a certain hit in the natural filtration of $`R`$. Choose a positive integer $`D_0`$ so this still holds on $`[-D_0,D_0]`$, and $`c>0`$ so the latter probability and $`m_H`$ both exceed $`4c`$. Neither choice uses the confidence or accuracy requested.

Let $`S`$ be the first time with $`a_s=1`$ in this interval, with fallback $`D_0+1`$ if none exists. This is a predictable stopping time in the natural sparse filtration. Indeed the atoms in question are finite in number almost surely, and their cumulative count through time $`t`$ is a predictable integral against $`A`$ restricted to $`B_*`$, with integrand $`\mathbf1_{\{a_s=1\}}`$ and the time restriction. The indicator of a first occurrence by $`t`$ is therefore predictable, and one may add the deterministic fallback. Almost surely $`R`$ has an ordinary hit at $`S`$ on $`\{S\le D_0\}`$.

For any $`\epsilon,\delta`$ in the theorem, the [announcing argument of Forecast §§3–4](../forecast/forecast.md#3-a-predictable-stopping-time) gives finite decisions using $`R`$ only. We recall the details. Restrict witnessing roots to a compact speed interval $`J_0=[b_0,b_1]`$ with positive rational endpoints, losing arbitrarily little probability by exhaustion. Choose $`0<\rho<\delta/b_1`$. After shifting the time origin to the left of $`-D_0`$, announce $`S`$ by stopping times $`S_n<S`$ increasing to $`S`$ almost surely. For a sufficiently large fixed $`n`$ and then a sufficiently fine rational grid, issue at the first grid value $`q`$ strictly above $`S_n`$, ignoring outputs beyond $`D_0+1/2`$. With arbitrarily small probability of error this issues exactly on $`\{S\le D_0\}`$ and satisfies $`0<S-q<\rho`$ there. Indeed $`S-S_n`$ is positive and can first be made small with high probability, then the chance of rounding past $`S`$ can be made small. On the fallback event $`S_n>D_0+1/2`$ with probability tending to one relative to that event when it has positive probability.

At a given grid value $`q`$, the test $`\{S_n<q\}`$ uses only the strict past up to completion, by taking a union of tests $`\{S_n\le r\}`$ for rational $`r<q`$. Approximate the finitely many decisions in probability by finite histories of [the specified kind](README.md#2-the-experiment). These histories generate the strict past by refining speed bins and finite residues, using bounded rational time intervals ending strictly before the decision time, and increasing caps. Refine to common bins, caps, speed interval and modulus. No property of the structured pieces or of the slow flag is used in these decisions.

Pass the fixed observations and ordinary witness tests to $`W`$ by grouped finite-window convergence as in [Return history §3.3](../return-history/README.md#33-passing-to-a-limit). The scoring boundaries $`|s|=1/x`$, $`s=q`$ and $`s=q+\delta/x`$ have zero intensity in the limit by the Lebesgue factor in time. The rational speed endpoints have no atoms by construction. Use total error small enough that eventually the issue probability exceeds $`3c`$, while the probability of issue without a witnessing ordinary root of $`W`$ with

```math
x\in J_0,\qquad |s|\le1/x,\qquad 0<s-q<\delta/x
```

is less than $`c\epsilon/4`$.

## 2. Keeping the original election

Such a witness has $`|s|\le 1/b_0`$. The original winner $`w`$ at its center has $`w\le v`$. Both inequalities in the score persist when $`x`$ is replaced by $`w/B`$. We show that, up to arbitrarily small probability, the winner belongs to $`W`$ and a fixed compact interval of speed ratios.

First, among all original speeds with $`w/B<\beta`$ for a fixed $`\beta>0`$, the probability of any ordinary center with $`|s|\le 1/b_0`$ is at most $`2\beta/b_0`$, by their total center intensity. Choose $`\beta<b_0`$ sufficiently small. The score can use the enlarged compact interval containing $`[\beta,b_1]`$ by refining the observed bins and ignoring extra observations.

Second, the median construction in [Principal scale, Bands §1](../principal-sparse/bands.md#1-the-scale-in-theorem-a) uses a retained sublist with the omitted original winning mass $`o(1)`$. A dropped winner at a witness center contributes an original winning hit at $`T`$, at cost $`o(1)`$ in probability. Among retained labels, the slow list lies below $`\beta B`$ eventually, the faster list lies above $`b_1B`$, and the intervening omitted labels have size $`o(N)`$ and hence winning mass $`o(1)`$. Thus it suffices to consider $`w\in H`$.

Third, a fixed structured piece of $`H`$ shares an ordinary center in the bounded time and compact speed windows with $`W`$ at probability $`o(1)`$ by [the coincidence estimate](support.md#4-avoidance-by-the-sparse-list). A finite prefix suffices at arbitrarily small additional cost since a winner in its tail gives an original hit and the total tail density can be made arbitrarily small. Consequently, with total error eventually below $`c\epsilon/4`$ in these three reductions, a witness center has its original winner in $`W`$ with $`w/B\in[\beta,b_1]`$.

Finally the original winning intervals of **all** labels with $`\omega_w<\alpha`$ have total length at most $`2\alpha`$. Take $`\alpha=c\epsilon/8`$. Enlarge the common compact speed interval using rational endpoints if needed. Ignoring extra entries in a refined history is legitimate by taking the original bins as unions of refined bins, summing capped counts to the original caps, and discarding points that become empty. Internal cuts and outer endpoints can be handled by the same half-open convention, or by the null-boundary convergence already used.

The probability of issue without a successful original winner is now below $`c\epsilon`$ for all sufficiently large $`N`$, with issue probability greater than $`3c`$. This proves both required bounds. The sublist, its low energy and its limiting winning mass were fixed before the experiment's precision was chosen.
