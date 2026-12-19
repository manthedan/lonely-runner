# Approximate division of single-bit observations

[Statement and proof index](README.md)

## 1. A full and a projected integral

Work in the process of [Theorem 2](README.md#2-the-process). Independent additional root priorities preserve stationarity, all shears and dilations and both moment hypotheses by independent marking at distinct times. They do not change the announcement status. Indeed the original time compensator is unchanged on adding the earlier priorities, by conditioning on the original observations, since the independent marking kernel for the restricted past uses only that past. Test on elementary predictable intervals and then take the usual augmentation. Announcement can be read from the time marginal of the compensator.

Keep temporarily all ordinary roots in the band $`L`$ with full labels, priorities and finite coordinates, grouped into marks $`C`$ at equal times. Denote this process by $`\widehat Y`$ and its mark intensity by $`\widehat\tau`$. Its projection $`Y`$ has mark intensity $`\tau`$. Their common total rate $`m`$ satisfies $`m\le\sigma(L)`$ and we can assume $`m>0`$. Write $`\widehat K,\widehat R`$ for the measures in [the candidate integral (2)](../ordinary-erasure/README.md#2-reduced-observations-and-singularity) at lead zero, using $`\widehat Y`$. They concern a mark and a strict earlier history, with the actual recentered observation for $`\widehat K`$ and the independent product $`\widehat\tau\otimes\mathcal L(\widehat Y^-)`$ for $`\widehat R`$. Denote their projections to the single-bit observation by $`K,R`$ and put

```math
\widehat M=\widehat K+\widehat R,\qquad M=K+R,\qquad
f=dK/dM.
```

We also use $`f`$ and other functions of the projection on the full space by composition.

For $`q\in J`$ let $`A_q`$ indicate that at least one retained root is divisible at $`q`$, and $`B_q`$ that the chosen root is divisible. On $`A_q`$ the full division map $`\Psi_q`$ keeps only divisible roots, divides their coordinates and all times by $`q`$, and drops empty times. This acts both on the candidate and on its earlier history. Then

```math
(\Psi_q)_*(A_q\widehat K)=\widehat K/q,\qquad
(\Psi_q)_*(A_q\widehat R)=\widehat R/q. \tag{1}
```

Indeed full division gives the ordinary observation after the original dilation $`D_{1/q}`$ and the recentered candidate interval has length $`1/q`$. As in [ordinary division, §1](../ordinary-erasure/division.md#1-the-division-map), for finite sets $`\mathcal Q\subset J`$ with $`T=\sum_{q\in\mathcal Q}1/q\to\infty`$,

```math
\sum_{q\in\mathcal Q}\delta_q=O(\sqrt T),\qquad
\int\left|\sum_{q\in\mathcal Q} A_q-T\right|\,d\widehat\tau
  =O(\sqrt T),\qquad
\delta_q=\int(A_q-B_q)\,d\widehat\tau. \tag{2}
```

This uses $`B_q\le A_q`$, $`\int A_q\,d\widehat\tau=m/q`$ and domination of the chosen root by the raw intensity. The joint bits are thus dominated by $`\sigma(L)`$ times the product Bernoulli law of means $`1/q`$.

## 2. Reconstruction on a fixed test

Let $`h`$ be a test valued in $`[0,1]`$ on the projected marks and earlier observations, reading finitely many bits and finitely many counts on intervals strictly below zero within $`[-b,0)`$. For sufficiently large $`q`$, on $`B_q`$ form $`h_q`$ from the projection alone. Keep the candidate's bits at the finitely many tested primes. Select earlier points with bit one at $`q`$, divide their times by $`q`$ and again use their original bits at the tested primes. This gives exactly $`h\circ\Psi_q`$ unless some earlier point in $`[-bq,0)`$ has $`A_q-B_q=1`$. In fact when the chosen root survives, it is still the chosen root by its priority, and division leaves all other bits unchanged. Take zero as default off $`B_q`$. Under either of the full measures the mass of the possible earlier error on $`A_q`$ is at most

```math
\frac m q\, b q\,\delta_q.
```

For $`\widehat K`$ use the exact pair law at distinct times in the original process, restricted to the two mark sets. For $`\widehat R`$ use the product. Thus

```math
\sum_{q\in\mathcal Q}\int A_q |h_q-h\circ\Psi_q|
\,d\widehat M=o(T). \tag{3}
```

## 3. The bounded likelihood

We have

```math
\frac1T\sum_{q\in\mathcal Q}
\int A_q|f-f\circ\Psi_q|^2\,d\widehat M\to0. \tag{4}
```

First,

```math
\frac1T\sum_{q\in\mathcal Q}\int A_q f(h\circ\Psi_q)\,d\widehat M
  \longrightarrow \int h\,dK.
```

Indeed replace $`h\circ\Psi_q`$ by $`h_q`$ and $`A_q`$ by $`B_q`$, at cost $`o(1)`$ by (2)–(3). Since $`B_q h_q`$ is observable in the projection, replace integration against $`f\widehat M`$ by integration against $`\widehat K`$. Undo the replacements and apply (1). Approximate $`f`$ by these finite tests in $`L^2(M)`$. In the preceding sum this is allowed uniformly by (1) and Cauchy–Schwarz. The limit with $`h=f`$ is $`\int f^2\,dM`$. Both square terms in (4) have the same limit by (1)–(2), proving (4).

The same limit holds in (4) with $`f`$ replaced throughout by $`\mathbf1_{\{f<1\}}`$. Indeed approximate this indicator by continuous functions of $`f`$ in $`L^2(M)`$, use uniform continuity in (4) and again bound both approximation errors by (1)–(2). This step allows an atom at likelihood one.

On the product measure, $`f`$ is invariant under real shifts of the history. Use a full sample $`\widehat Y`$ and first recenter at zero or at a fixed real $`t`$, using the strict past in each case. Insert the two divided observations recentered at zero and at $`t/q`$. The outer differences have summed squared integrals $`o(T)`$ by (4) and stationarity. Under $`A_q\widehat R`$ the middle squared difference integrates to $`1/q`$ times the ordinary squared shift difference at $`t/q`$, by (1) on the product of the full sample and the candidate. This is $`o(1/q)`$ by shift continuity. Sum and use (2) as in [ordinary division, §3](../ordinary-erasure/division.md#3-invariance-of-the-density). This proves the invariance.

## 4. Consequences for the selections

The set $`f=1`$ is an $`R`$-null singular carrier for $`K`$. On $`f<1`$ the density relative to $`R`$ is $`f/(1-f)`$. Therefore the actual selection $`P`$ in $`Y`$ outside that carrier has compensator constant in time, measurable in its real-shift invariant field and bounded by $`ds\,\tau`$. Here the field is that of $`Y`$, since the density is a function of the projected observation. These conclusions and the completion to marginal Poisson $`Z=P+P'`$ follow exactly as in [ordinary division, §§2–4](../ordinary-erasure/division.md#2-an-absolutely-continuous-part) using the invariant density above. The process $`P`$ is a selection of actual points of $`Y`$ and the addition is conditionally independent given the original observations.

At candidate times with $`A_q=1`$, compare the old selection by $`f<1`$ with this same test applied after full division. The sum of the expected numbers of disagreements in the original unit interval over $`q\in\mathcal Q`$ is $`o(T)`$ by (4) for the indicator under $`\widehat K`$. This bound replaces exact inclusion of the two selections.
