# From the two elections to the fixed grid

[Main results and proof index](README.md)

Use the notation of [the two elections](elections.md).

## 1. The far count

Use the retained count of $`W_f`$ with winners elected in $`U`$. Under $`t\mapsto c t`$ it is the pullback of the count on the divided list $`U'=U/c`$, with election in $`U'`$. The same holds at translated times $`t+m'\vartheta`$ with new angle $`c\vartheta`$, and for any choice of phase radii at individual speeds. Thus the squared integral of a rational-frequency average, as in [the far estimate (2)](../height-grid/far.md#1-the-estimate), is unchanged on passing to the divided list.

That estimate applies for every sublist of $`W_f`$ with the retained masks held fixed and for $`N\le N'=O(N)`$ in place of $`N`$ in the interval radius. Indeed the height and two witnesses are supplied by [the reduction §3](cut.md#3-two-reference-rationals), with $`\log\log(3\max(2,U_*/N^2))=o(\log Y)`$. An assignment $`r'`$ made with $`(N')^{1/20}`$ on the divided list gives an assignment $`r'/c`$ at $`N^{1/16}`$ on the original list. Denominators and errors are preserved. Thus an assigned far label has error exceeding $`Y/(N'H)`$, or error at most $`1/(N'YH)`$ with denominator greater than $`Y`$, by [the gaps](elections.md#1-classifying-the-speeds).

It follows that [narrowing with fixed masks](../weighted-returns/far.md#4-narrowing-with-fixed-masks) holds on the original time circle. In detail the required frequency estimate holds there by pullback at every cutoff $`A^k`$ with $`k`$ fixed, since $`\log A=o(\log Y)`$. Apply the interval sieve on the original circle, and then the finite mesh in that proof. This order allows decisions depending on all the core labels, including $`T`$, without requiring the decisions themselves to be pullbacks.

## 2. Almost coverage by the core

We use [the comparison at two times](../weighted-returns/comparison.md) with $`H^*=H`$. Here is a verification of its inputs in the present setting.

* Take $`t`$ uniform on the circle and $`m'`$ independent uniform in $`[0,H)\cap\mathbb Z`$. On the event that $`C`$ misses $`t`$, an original winner in $`U`$ from $`W_f\cup W_r`$ hits at $`t+m'\vartheta`$ except with probability $`o(1)`$. Indeed $`U`$ almost covers, its discarded labels cost $`o(1)`$ and every hit from its core at the shifted time gives an ordinary core hit up to the shift error. This is the reason to use the election in $`U`$.
* The [heavy-center avoidance](../weighted-returns/comparison.md#1-excluding-large-weights) uses the raw tests of $`W_r`$. Their total expected reciprocal weight is at most two. The prime conditions are exactly those in [the classification](elections.md#1-classifying-the-speeds). Compatibility, the exceptional set of projected centers and the shift error are given by [the shifted union](elections.md#4-the-shifted-union). The [tests removed because of core speeds](../weighted-returns/comparison.md#2-the-tests-removed-because-of-core-speeds) cost $`O(b\lambda)+o(1)`$ on the avoidance event with clipping threshold $`\lambda`$. This argument uses all of $`C`$ in (3) of the elections chapter, and their enlarged intervals have summed length at most $`2b`$.
* For the [two-time upper bound (7)](../weighted-returns/comparison.md#3-the-comparison-at-two-times), the resonant contribution uses (5) of the elections chapter and the clipping estimate there. The far contribution is given by §1 at the midpoint, with $`c_v=(1-Nvh/2)_+`$ at displacement $`h`$. Therefore, with the same avoidance conditions at both times, the coefficient of the two-time probability is bounded by

```math
M-\sum_{v\in W_f\cup W_r}\beta_v\min(vh,2/N),
```

up to errors tending to zero with slowly vanishing clipping threshold. Here $`M`$ is the retained outside length of (4) in the elections chapter.

* By (4) there $`M\le1+\delta_0+o(1)`$. The retained masks are nonincreasing in the numerator gcd and give at most one interval per center. Thus [the departure comparison](../weighted-returns/comparison.md#4-the-comparison-forces-core-coverage) applies and $`C`$ almost covers for a sufficiently small absolute $`\delta_0`$. Its absolute hole bound when the outside has at least $`(1/2-o(1))N`$ labels holds since $`C,W_f,W_r`$ are disjoint sublists of $`W`$ and $`|W|\le N`$.

This proves the core assertion. For $`v\in C`$ the integer $`a'_v=v r_v`$ satisfies $`|v\vartheta-a'_v|\le1/(NHY^2)=o(1/N)`$. Thus [the two-torus argument](../weighted-returns/comparison.md#5-passing-to-the-line) gives a rational $`r`$ with

```math
vD r\in\mathbb Z,\qquad |vD(\theta-r)|\le1/N \tag{6}
```

on at least $`m`$ speeds of $`W`$.

## 3. Lifting the near speeds

Recall that $`Q`$ is the lcm of all integers dividing at least $`m`$ speeds of $`V`$. The [uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios) give $`Q/G=O(1)`$ integral. From (6) we have $`B D|\theta-r|\le1/N`$ and $`\operatorname{den}(D r)\mid Q`$. Every $`w\in W`$ has $`w\le bLB`$ and $`e_w\le J=N^{o(1)}`$. Consequently

```math
\operatorname{den}(w r)\le D(Q/G)e_w=N^{o(1)},\qquad
|w(\theta-r)|\le bL/(ND)=N^{-1+o(1)}.
```

For each near $`w\in W`$ this forces $`w r=n_w`$ by spacing, and in particular $`|w(\theta-r)|\le\rho`$.

## 4. Obtaining the fixed grid

Take $`\tau>0`$ at most the absolute mass gain of [the fixed-constant argument](../height-credit/grid.md#2-fixed-constants), and at most the corresponding $`\tau`$ for [the earlier shared-credit theorem](../weighted-returns/README.md#2-a-fixed-grid). Take $`\delta>0`$ sufficiently small for both of these arguments, with $`\delta<\delta_0/2`$.

If the asserted upper grid and success bounds fail for a fixed $`b`$, take counterexamples with $`K=i!`$, $`\eta=1/i`$, $`N>K^3`$, and let

```math
X=\min\big(K(\log(3F))^K,\ \exp(\sqrt{\log N})\big).
```

Here $`F=\max(2,B/(G N^2))`$. We have $`X\to\infty`$, $`X=N^{o(1)}`$, $`\rho\le1/(NX)`$ and $`\log\log(3F)=o(\log X)`$, using the polynomial bound $`B/G\le N^{C_0}`$ recorded in [the height estimate](../height-credit/grid.md). Zero tolerance is covered by the earlier shared-credit theorem. Also, on any subsequence where $`\log\log N=o(\log X)`$ that theorem applies directly. Indeed its fixed tolerance $`1/(N(\log N)^{K'})`$ eventually suffices, $`K'\mid K`$ eventually and its grid point remains nearest on the finer grid since $`B/G>N/50`$ and $`N>K^3`$.

It remains, by subsequence selection, to take positive tolerance with $`\log X=O(\log\log N)`$. Apply [the reduction](cut.md). Its bound (2) gives (1) of the elections chapter, and $`W`$ almost covers. If its near speeds do not already lie on one line from that reduction, §§1–3 above place them on one. In either case $`T(r)`$ of the theorem contains every near speed in $`W`$.

Now $`C_b(W,W\cap T(r))\le1+\delta+o(1)`$ by that same bound. Apply [the fixed-constant argument](../height-credit/grid.md#2-fixed-constants) on $`W`$, using $`W\cap T(r)`$ there. Its mass is at least $`\tau/(2b)`$, and so is $`M(T(r))`$ by inclusion. The size and divisor restrictions on $`W`$ give

```math
B|\theta-r|\le i\rho,\qquad
\operatorname{den}(r)\mid \lfloor\sqrt i\rfloor! Q
\mid KG
```

eventually. This gives the upper inclusion, nearest point and success count, a contradiction.
