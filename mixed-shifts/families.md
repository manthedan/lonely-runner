# A remainder tested against several families

[Main results and proof index](README.md)

## 1. Families and conclusion

We give a second application. This one applies when the misses of the individual families can themselves be read from the observations. It extends the [grid alternative](../grid-remainder/README.md#1-the-grid-alternative) to a mixture of different kinds of families. No bound on their number or the complexity of their descriptions is used in the final constant.

Use the [almost cover convention](affine.md), partitioning the speeds as

```math
V=W\sqcup\bigsqcup_i U_i
```

with finitely or countably many $`U_i`$. Each $`\rho_i=\lim |U_i|/N`$ exists and

```math
\lim_{J\to\infty}\limsup_N
\sum_{i>J}|U_i|/N=0.
```

Give each $`U_i`$ its own [presentation](README.md#1-setup), with every fixed finite family satisfying the hypotheses there. Assume the following.

1. At the presentation of each $`U_i`$ the list $`W`$ satisfies [relative sparsity](consequences.md#1-a-relative-sparsity-condition). In particular $`W`$ can be any list of additive energy $`o(N^3)`$, by the bounded-volume box covering there and Cauchy–Schwarz.
2. The indicator of missing $`U_i`$ at time $`t`$ can be approximated in $`L^1`$ to each fixed tolerance by a $`[0,1]`$-valued observation test of its own presentation at the original time. More precisely use a bounded continuous test of finitely many ordinary data at fixed levels, allowing also finitely many bounded horizontal marks on a one-dimensional linear lattice as in [the setup](README.md#1-setup). One may use local charts, at continuity sets in the limiting law. The test is fixed through the limit in $`N`$ and the horizontal marks are allowed to vary with $`N`$. It suffices to have the approximations on a further subsequence of every subsequence.

Optionally include **one** additional part $`U_i`$ consisting of arbitrary multiples of $`G`$. This part needs no presentation or approximation. Require the [weight hypothesis](README.md#1-setup) at every other part and the [projected center bound](../projection-cuts/README.md#1-the-projection-theorem) $`w=o(1)`$ on $`W`$ with this modulus, for the winners elected in all of $`V`$. The limit and tightness hypotheses on the parts still apply.

At a center $`n/v`$ count only the smallest speed in $`V`$ with this center. Let $`\omega_v`$ be the winning fraction for $`v`$ and put $`M_V(W)=2\sum_{v\in W}\omega_v/N`$.

**Theorem.** There is an absolute $`\Delta>0`$ such that at least one of the following holds.

* Some $`i`$ satisfies $`\rho_i>.51`$ and $`p_N(U_i)\to0`$.
* $`\liminf_N M_V(W)\ge1+\Delta`$, so $`\liminf_N |W|/N\ge(1+\Delta)/2`$.

Examples of the approximation hypothesis are arbitrary selections on a linear grid of length $`O(N)`$, and entire sets of positive speeds in fixed bounded layer windows using fixed congruences and windows with boundary of measure zero. For the latter, take the window in horizontal coordinates and require positivity separately if needed. After extraction the normalized linear functional specifying positivity has a limit on the layer. More explicitly normalize the coefficients of $`b\mapsto a(b)+hk`$ by their Euclidean norm together, which is nonzero. The limiting affine functional is nonzero, so its zero set has measure zero. The same holds after fixed rational denominators are cleared. A hit is detected by an ordinary point count, excluding the origin, with vertical coordinate and residues tested at fixed bounds and levels. Boundary points have probability zero by the corresponding Haar laws. Restrict to compact charts and approximate continuously there. This proves the approximation for these examples. One may take finite unions or make changes costing $`o(N)`$ speeds, and take limits up to arbitrarily small normalized symmetric differences. For arbitrary selections inside translated progression windows [the earlier application](affine.md) uses a different argument and needs no such approximation.

## 2. Proof

At the original time, for every fixed finite family of parts,

```math
\Pr(\text{miss every part in the family})
  =\prod_i p_N(U_i)+o(1), \tag{1}
```

where the product is on that family. Indeed suppose the difference stayed bounded away from zero on some subsequence. Approximate the indicators to a sufficiently small fixed tolerance and extract a joint limiting law. The approximants are independent there by the [joint observation law](../grid-companions/companions.md#1-the-system-and-conclusion), using the miss of the optional extra part as a weight. Since the error in a product costs at most the sum of the errors, this rules out the proposed subsequence.

Let $`F`$ be the event of missing every $`U_i`$. For $`u\ge0`$ put $`F_u=F\cap(F-u)`$ and let $`Z_u`$ count winning intervals of $`W`$ containing $`t,t+u`$ with the same real center lift. Write $`M=M_V(W)`$ and $`S(u)=\sum_{v\in W}\omega_v\min(vu,2/N)`$. Then uniformly in $`u`$,

```math
\mathbb E 1_{F_u} Z_u
  =(M-S(u))\Pr(F_u)+o(1). \tag{2}
```

As [in the fixed-window calculation](affine.md#3-the-second-time), use the interval test $`[-1,1-Nvu]`$, taken empty for $`Nvu>2`$. Truncate to a fixed prefix with arbitrarily small tail density. This costs at most four times the normalized tail size in the probability of $`F_u`$. Approximate the retained indicators at the two times by the same tests translated with time. The errors remain small in $`L^1`$ by translation invariance. All changes cost at most a constant times the square root of the total probability error in the left side by the uniform second moment bound. At fixed truncation and approximation, [the relative first moment](consequences.md#1-a-relative-sparsity-condition) gives (2) in any joint limit. For the optional part use the **pair** of its miss indicators at the two times as weight data. Both are functions of $`Gt\bmod1`$ and the projected center bound gives the same constant mean. Sending the approximation errors to zero proves (2) for every sequence of shifts, as claimed.

Use $`p_*`$ from the [common-start measure estimate](../uniform-turnover/transfer.md#1-a-common-comparison). If every $`\rho_i\le .51`$, each part has limiting lower miss probability at least $`p_*`$, deleting $`o(N)`$ possible excess terms first. At most four parts have $`\rho_i\ge1/4`$. For the others the limiting lower bound $`1-2\rho_i`$ is at least $`\exp(-4\rho_i)`$. Thus (1) and tightness of the tail give $`\liminf\Pr(F)\ge p_*^4 e^{-4}`$. At $`F`$ a winner in $`W`$ hits except with probability $`o(1)`$ by almost coverage. The [two-time comparison after its equation (1)](../grid-remainder/comparison.md#2-two-times) now applies directly using (2). This gives the second conclusion with an absolute positive gain.

If instead some $`\rho_i>.51`$, then $`\limsup M<1`$. Formula (2) at zero and coverage by winners on $`F`$ force $`\Pr(F)\to0`$. Every other part has density less than $`1/2`$ and the product of their miss probabilities on every fixed finite prefix has an absolute positive limiting lower bound by the same argument. Using (1) and tightness again, any subsequence on which $`p_N(U_i)`$ stayed bounded below would give a positive limiting lower bound on $`\Pr(F)`$. Thus $`p_N(U_i)\to0`$ as required.
