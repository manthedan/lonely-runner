# Proof at selected resolutions

[Main results and proof index](README.md)

Use the [main statement](README.md#1-the-condition-on-heights). Suppose that for some $`\epsilon\in(0,1)`$ at least $`\epsilon N`$ additions in $`[1,NT_N]`$ are necessary along a subsequence. Truncate $`V_N`$ to this range. By tightness this loses $`o(N)`$ labels and preserves almost coverage and the limiting profiles. Pass to a subsequence giving $`F`$ as in the statement and fix the sets $`E_j`$. Put $`E=\bigcup_j E_j`$. We can use Borel representatives throughout.

## 1. Additional labels

Use the two initial intervals of labels in the [missed-time construction](../moment-repair/input.md), with $`\delta=\epsilon/16`$. Also include the labels [excluding horizontal vectors](../remote-repair/remote.md#1-excluding-exactly-horizontal-vectors), at cost at most $`\epsilon N/8`$. We now specify further additions depending **only** on the horizontal label divided by $`N`$. These too will cost at most $`\epsilon N/8`$ in total.

First choose $`J_0\ge2`$ and bounded open sets $`O_j\supseteq E_j`$ for $`j\ge J_0`$, with

```math
\sum_{j\ge J_0}|O_j|<\epsilon/64.
```

This is possible by (1) and outer regularity. Include all labels with normalized position in these open sets, in the sense of a growing finite exhaustion described below.

Use the [adaptive weight](../moment-repair/weighted.md#1-the-weight-and-the-primitive-columns) $`w`$ there for the profile

```math
F_0=F\,1_{(0,\infty)\setminus E}.
```

Condition (2) gives exactly the summability required to define this weight. In particular it is bounded on each compact horizontal range.

Choose integers $`J_n\ge J_0`$ tending to infinity and strictly increasing resolutions $`k_n\ge J_n`$ for $`n\ge1`$ such that

```math
\begin{split}
\sum_{J_n\le j\le k_n} C_{j k_n}
&<(\epsilon/1024)2^{-n},\\
\sum_{J_0\le j<J_n}\int_{E_j}
1_{\{\operatorname{dist}(t,O_j^c)\le 2^{j-k_n}\}}w(t)\,dt
&<2^{-n}.
\end{split} \tag{4}
```

Here $`O_j^c`$ denotes the complement in the real line. First take $`J_n`$ by (1) so the first inequality holds for arbitrarily large $`k_n`$. At this fixed $`J_n`$ the second sum tends to zero as the resolution increases, by openness and dominated convergence.

At resolution $`k_n`$, in shells $`J_n\le j\le k_n`$, take every cell $`I`$ with $`u_{j k_n}\le |I\cap E_j|/u_{j k_n}`$. Include all normalized labels within distance strictly below $`2u_{j k_n}`$ of such a cell. The added open intervals have total length bounded by five times the first sum in (4), also before taking their union.

Over all $`n`$ and $`j`$ the two types of open sets have total length less than $`\epsilon/16`$. Use a countable cover of their union by bounded open intervals with this same strict bound, for instance its connected components. For the first $`h`$ intervals the label count is at most $`\epsilon N/16+2h`$. Use a sufficiently slowly growing $`h=h_N`$ to respect the promised size and cutoff, exhausting every fixed interval. Denote the resulting open union to be avoided in the limit by $`O`$. More than $`\epsilon N/2`$ additions are still required on the subsequence for large $`N`$.

## 2. The marked input

Apply the [weighted input law](../moment-repair/weighted.md#2-a-weighted-input-law) to missed times after the additions of §1. We recall the properties used here, adopting the notation of [the input chapter](../moment-repair/input.md). The selections giving the limiting functions $`H_D`$ and $`G=1-H_{\{1\}}`$ always use the truncated $`V_N`$ **before** additions. In particular the horizontal mean of $`G`$ is $`F`$. The price argument uses the adaptive weight $`w`$ chosen in §1. The finite sum of weighted primitive incidences divided by $`w`$ is bounded on each of the original bases, just as for the adaptive input. This bound is uniform in the height cutoff by (2).

Write $`(x_c,y_c)=Bc`$ for a column in the resulting random unimodular frame, $`J_c`$ for its profinite index and $`Z_c`$ for its one-variable coefficient restriction. A column is active if $`x_c>0`$ and $`|y_c|<1`$. Almost surely all active columns have $`x_c\ge\delta`$ and $`x_c\notin O`$. Indeed the extra exclusions on active columns are open and apply at all sufficiently late stages for each fixed interval of the exhaustion. No nonzero column has $`y_c=0`$ almost surely.

For each primitive active $`c`$ put $`D_c=\{m\ge1:|m y_c|<1\}`$. Then

```math
H_{D_c}(x_c,J_c,Z_c)>0
```

almost surely, by input (7) and the weighted construction. The functions $`H_D`$ are the conditional probabilities of missing the indicated multiples in the ordinary lattice process. Its bits on distinct primitive lines are conditionally independent given the frame and marks, and the hit probability for the $`m`$th multiple is

```math
G(m x_c,m J_c,T_m Z_c)
```

in the notation of [input (4)](../moment-repair/input.md#2-the-marking-input). The active horizontal data have absolutely continuous marginals for these identities. The ordinary process almost surely has a selected point in its active strip, using almost coverage and tightness as in the input chapter.

## 3. Perturbing the frame

At resolution $`k=k_n`$ set $`P=2^k`$ and $`\eta=1/(100P)`$. Use the [profinite and coefficient changes](../moment-repair/perturb.md) at stage $`P`$ and the real change

```math
x'=a x+b y,\qquad y'=y/a+u x'
```

with independent uniform parameters given the input,

```math
1-2\eta\le a\le1-\eta,\qquad |b|\le\eta\delta/8,\qquad
|u|\le\tau.
```

Here the real shear parameter $`u`$ is distinct from a cell length $`u_{jk}`$. Choose $`\tau>0`$ measurably from the input frame as in the [large-return estimate](../remote-repair/remote.md#2-a-choice-of-scale), with an arbitrarily small prescribed upper bound. Use a bound at most $`1/P`$ and small enough that the expected number of selected points with $`x'>0`$, $`|y'|\le1`$ and $`|y|\ge1`$ is at most $`1/P`$.

This use of [the estimate for new hits](../remote-repair/remote.md#3-the-new-hits) requires only $`\int F<\infty`$. Its density constants are allowed to depend on $`P`$ and $`\eta`$, since the upper bound on $`\tau`$ is chosen last. The new law is absolutely continuous with respect to the ordinary one because the shear has positive width at every admitted frame. The selections are sampled from the ordinary process given the new data alone. For $`|y|<1`$, positivity of $`x'`$ implies positivity of $`x`$ by the gap in [input (1)](../moment-repair/input.md#1-controlling-individual-labels). Thus with probability at least $`1-1/P`$ a selected position lies among the originally active columns.

The bound [weighted (9)](../moment-repair/weighted.md#2-a-weighted-input-law) holds uniformly, since the shear does not enter the new horizontal data. Its [active multiple estimate](../moment-repair/weighted.md#3-summing-only-active-multiples) applies with $`G`$ replaced by any measurable $`g`$ with $`0\le g\le G`$. In particular, writing $`\bar g`$ for its mean in the profinite and coefficient variables, we have for $`T\ge2`$

```math
\mathbb E\sum_{\substack{c\ {\mathrm{active}}\\x_c>T}}
g(x'_c,J'_c,Z'_c)
\ \ll\ \int_{T/2}^\infty w(t)\bar g(t)\,dt. \tag{5}
```

Here all columns are included. Indeed each is a multiple of one primitive active column, and the substitution in that estimate uses precisely the corresponding multiple of all three coordinates. Only the weight properties from (2) and the density bound are needed for this inequality, before asking for integrability on the right. It also holds without the perturbation.

## 4. The selected resolutions

Apply (5) to $`g=G1_{\{x\notin E\}}`$. Its right side tends to zero as $`T\to\infty`$ by the definition of the weight. We claim for the full $`G`$ that

```math
\lim_{T\to\infty}\limsup_{n\to\infty}
\mathbb E\sum_{\substack{c\ {\mathrm{active}}\\ x_c>T}}
G(x'_c,J'_c,Z'_c)=0. \tag{6}
```

In the original law this holds directly, since active positions avoid $`E_j`$ for all $`j\ge J_0`$.

For the remaining perturbed contribution suppose $`x'_c\in E_j`$ and $`c`$ is active. We have

```math
(1-3\eta)x_c\le x'_c\le x_c,\qquad
|x_c-x'_c|<2^{j-k}=u_{jk},
```

using the same expression for $`u_{jk}`$ even for $`j>k`$. We may take $`T>2^{J_0+2}`$, so only $`j\ge J_0`$ arise.

For $`j<J_n`$, since $`x_c\notin O_j`$, the position $`x'_c`$ belongs to the set under the integral in (4). Apply (5) with $`g`$ restricted to the union of these sets and use $`\bar g\le1`$ there. This part costs $`O(2^{-n})`$.

For $`j\ge J_n`$ use the density of the real perturbation alone. Given the input, at a position $`t\in S_j`$ the sum of the densities of $`x'_c`$ over all original active columns is

```math
O_\delta(1+1/u_{jk}).
```

Indeed the possible original points have $`|x_c-t|<u_{jk}`$ and $`|y_c|<1`$, giving $`O_\delta(1+u_{jk})`$ choices by unit-square counting on the compact family. For each point the parameter $`a`$ bounds the density by $`1/(\eta x_c)\le100/u_{jk}`$. This argument imposes no smoothness on the marks.

For $`J_n\le j\le k`$, none of the cells taken in §1 is possible, since then $`x_c`$ would be in $`O`$. On every other cell $`I`$ the expected number with $`x'_c\in E_j\cap I`$ is $`O(|E_j\cap I|/u_{jk})`$, bounded by a constant times the minimum in (1). Summing costs $`O(2^{-n})`$ by (4). For $`j>k`$ the cost is $`O(\sum_{j>k}|E_j|)=o(1)`$. This proves (6).

## 5. Conclusion

Use the [conditional product comparison](../moment-repair/comparison.md#2-the-product) on the original active primitive columns with their original sets $`D_c`$. At the perturbed data the product of the corresponding $`H_{D_c}`$ has expectation at most $`1/P`$ by §3. At the original data it is positive almost surely. In fact each factor is positive by §2 and the sum of the deficits from one is integrable by the unperturbed version of (6), bounded-window counting and the union bound over multiples.

These expectations have to converge. Cut off both products at horizontal position $`T`$ of the **original** multiple, using exactly the same finite multiplier sets on both sides. The limsup of the expected errors tends to zero by (6). At fixed $`T`$ the comparison of the two finite products tends to equality by continuous approximation of the finitely many $`H_D`$ involved, since [weighted (9)](../moment-repair/weighted.md#2-a-weighted-input-law) dominates the active primitive marginals on every compact window uniformly, and the changes of variables vanish in all fixed coordinates. This gives the same contradiction as in the product comparison and completes the proof.
