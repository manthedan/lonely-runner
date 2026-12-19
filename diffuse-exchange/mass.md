# The mass outside the list

[Main theorems and proof index](README.md)

## 1. A comparison for a slow list

Let $`A=H\sqcup W`$ have at most $`N`$ labels, with $`H`$ as for $`S`$ in Theorem 2. We first prove

```math
p_N(A)\ge e^{-m(H)}(1-M_A(W))-o(1). \tag{10}
```

The election on $`A`$ matters when a speed in $`W`$ can lose centers to $`H`$. We give details for this reason. No almost-cover assumption is used in (10).

For one compact speed interval $`[B/K,KB]`$ suppose $`H`$ satisfies (3) and both $`H,W`$ are in the interval. Let $`E`$ be any event with $`o(NB)`$ boundary points. We claim

```math
\Pr(E,\ F_A=1)
\ \ge\ e^{-m(H)}\Pr(E)\big(1-[m(A)-m(H)]\big)-o(1). \tag{11}
```

The length gain $`m(A)-m(H)`$ is at most $`M_A(W)`$, by comparing the longest intervals at each center.

Use the [joint process argument in Poisson deletion](../poisson-deletion/bands.md#2-a-downward-induction) on this compact interval. We spell out how the extra expectation is read. Along further subsequences one may first delete at most $`O(\epsilon N)`$ labels as in §1 there, retaining the colors $`H,W`$. All three probabilities or masses in (11) change by $`O(\epsilon)`$, since any affected hit or length change is charged to the deleted labels. For the remaining list the limiting process splits into the Poisson process $`Z`$ of times carrying any $`H`$ root and the remaining process $`Y`$. They retain their full marks. They are independent by that argument, including the decomposition into finitely many valuation bands and dispersed pieces at the chosen tolerance.

Include $`1_E`$ in the limit. It is unchanged by each fixed real shift in process coordinates, since the corresponding shift on the circle is $`O(1/(NB))`$. Thus $`Z`$ is independent of $`(Y,1_E)`$ by the invariant-function argument in [§3 there](../poisson-deletion/bands.md#3-miss-probabilities), which only needs this shift property of the extra bit. Counts of distinct hit times for $`A`$ and $`H`$ converge on the full processes by the finite-window grouping in that proof. Their means, including means multiplied by bounded indicators of the joint tests, converge by the bounded second moments. In each case one counts a center once if at least one corresponding interval contains the time being tested.

Write $`X`$ for the limiting full count and $`X_H`$ for the count with an $`H`$ hit. All times counted by $`X_H`$ come from $`Z`$. Within $`Z`$ the points giving such hits are a restriction to a fixed measurable set of marked points. The other points of $`Z`$ are independent of this restriction. Consequently $`X_H`$ is Poisson of mean $`\lim m(H)`$ and is independent of $`(X-X_H,1_E)`$. The two mean limits against $`E`$ are

```math
\mathbb E[1_E X]=\lim\Pr(E)m(A),\qquad
\mathbb E[1_E X_H]=\lim\Pr(E)m(H)
```

by [single-count averaging](../diffuse-speeds/void.md#1-three-estimates) on the compact range with the respective internal elections. For bounded $`B`$ both counts are negligible, so we may take $`B\to\infty`$. Apply $`1_{\{X=0\}}\ge 1_{\{X_H=0\}}(1-(X-X_H))`$ and take expectations against $`1_E`$. This gives (11) after undoing the deletions and sending $`\epsilon`$ to zero.

## 2. Combining ranges

We may first assume a finite decomposition of $`H`$ as in the statement. Deleting $`r`$ labels from $`A`$, with consistent restriction of both colors, costs at most $`2r/N`$ in either miss probability or mass $`m`$. In $`M_A(W)`$ the same bound holds. At a center with changed election the old winner was deleted, and the new winning length is at most the old one. This also handles the approximation in Theorem 2.

Along a subsequence, up to $`\epsilon N`$ deletions, isolate each of the finitely many tight scales as in §1. For precision, take limits of the empirical measures divided by $`N`$ of both colors relative to each $`B_i`$ on the compactified half-line. Choose a fixed $`K`$ with continuity endpoints so that the total limiting mass in $`(0,\infty)`$ outside $`[1/K,K]`$ is small at all these scales. By taking $`R_N\to\infty`$ sufficiently slowly, the number of labels with relative speeds in $`[1/R_N,R_N]\setminus[1/K,K]`$ summed over the scales is at most $`\epsilon N`$, with the expanded ranges disjoint. We may allow a constant multiple of this cost to drop any remaining labels of the tight parts outside their own compact intervals, by tightness. Diffuse labels within the compact intervals cost $`o(N)`$ by definition. We now have separated compact ranges as in §1, with the remaining ranges on either side having only diffuse labels of $`H`$.

In each of these remaining ranges split in speed order into consecutive pieces of at most $`N/J+1`$ labels of $`H`$, using all of the range if it contains fewer such labels. Here $`J`$ is a large fixed integer. The cuts can be made with gaps tending to infinity in speed ratio for the **whole** list after $`o_J(N)`$ further deletions. Indeed choose $`L_N\to\infty`$ slowly so that each multiplicative neighborhood of radius $`\exp(L_N^2)`$ about a proposed cut contains $`o_J(N)`$ diffuse labels. In that neighborhood take one of $`\lfloor L_N/2\rfloor`$ disjoint subintervals of logarithmic width $`L_N`$ carrying the fewest labels of $`W`$. It contains $`o_J(N)`$ of them. Use it as the gap, deleting the diffuse labels of the whole neighborhood as well. The cuts can be taken between full consecutive groups of $`\lceil N/J\rceil`$ diffuse labels, so their neighborhoods are disjoint for large $`N`$. At a final short piece or an outer boundary, use the gap on the full-group side of the cut. No gap is needed where the whole list already has one. Equivalently, always take these disjoint subintervals on that full-group side. This keeps each piece within the stated size bound.

Write $`A_i=H_i\sqcup W_i`$ for the resulting pieces in order, including the compact intervals. Set $`h_i=m(H_i)`$ and $`w_i=M_{A_i}(W_i)`$. With the lists understood after the deletions,

```math
\sum_i h_i=m(H)+o_J(1),\qquad \sum_i w_i=M_A(W)+o_J(1).
```

Indeed the losses at shared centers of different pieces are bounded by the sum of the shorter lengths as in [Shifts §2](shifts.md#2-diffuse-lists). The winner from the earliest piece always remains the winner at such a center.

Let $`p_i`$ be the miss probability after the first $`i`$ pieces, $`p_0=1`$. The previous miss has at most $`2N`$ times the maximum earlier speed in boundary points. For the compact pieces, (11) gives

```math
p_i\ge p_{i-1}e^{-h_i}(1-w_i)-o_J(1).
```

For each other piece its internal winning count has mean at most $`h_i+w_i`$. A union bound and the same single-count averaging against the earlier miss give

```math
\begin{aligned}
  p_i&\ge p_{i-1}(1-h_i-w_i)-o_J(1)\\
  &\ge p_{i-1} e^{-h_i}(1-w_i)-O(h_i^2+h_iw_i)-o_J(1).
\end{aligned}
```

For the first piece no averaging is necessary. On the noncompact pieces $`h_i\le2/J+2/N`$ and $`\sum_i(h_i+w_i)\le2`$, so the total explicit error is $`O(1/J)+o_J(1)`$.

We have $`p_{i-1}\le\exp(-\sum_{j<i} h_j)+o_J(1)`$ by dropping all previous $`W`$ and using (7). Thus after multiplying by $`\exp(\sum_{j\le i}h_j)`$, the loss at step $`i`$ from the term in $`w_i`$ is at most $`w_i+o_J(1)`$, even if this is greater than one. Sum, take $`N\to\infty`$, $`J\to\infty`$ and finally remove the fixed deletion tolerance. This proves (10).

## 3. The last range to give coverage

We prove (4), first without the $`\epsilon N`$ approximation. By [the reduction to large reduced ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), (1) allows us to restrict to $`U\subseteq V`$ satisfying (5), deleting original winning mass $`o(1)`$. Re-elect within $`U`$. At centers whose winner changes, the new length is at most the deleted one, so $`U`$ still almost covers and its new mass on any sublist differs from the original by $`o(1)`$. The assumptions on $`S`$ pass to $`S\cap U`$.

Start with an arbitrary subsequence. Take a weighted median $`B`$ in $`U`$ by the winning lengths. As in [the last speed range](../diffuse-speeds/pressure.md#1-choosing-the-speed-range-before-conditioning), after further extraction we can choose $`R_N\to\infty`$ slowly and discard $`o(N)`$ labels leaving

```math
A:\ v<B/R_N^2,\qquad X:\ B/R_N\le v\le B R_N,\qquad
A_+:\ v>B R_N^2.
```

Here $`X`$ is tight on $`B`$. We can take the intersection of $`S`$ with $`X`$ to lie entirely in one tight part $`T_i`$, or be empty. Indeed the diffuse labels in that range are negligible for slowly increasing $`R_N`$. On passing to limits of $`B_i/B`$, at most one ratio has a finite positive limit. All other parts have $`o(N)`$ labels there by tightness and the choice of $`R_N`$. Make consistent deletions and re-elect, continuing to use $`U`$ for the remaining list.

Take limits of all the masses and probabilities in use along further subsequences. Both $`A`$ and $`A_+`$ have limiting winning mass at most one. The [span estimate](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) gives the following implication, as detailed in [the median argument](../diffuse-speeds/pressure.md#1-choosing-the-speed-range-before-conditioning). If the previous parts miss a set of limiting probability $`p>0`$ and the next part covers all but $`o(1)`$ of that miss, then its limiting mass is at least $`1+p/2`$. The boundary bound for this implication follows from the gaps. Thus

```math
p:=\lim p_N(A)>0,\qquad p_N(A\cup X)\to0.
```

An election on an initial segment in speed order agrees there with the full election.

Put $`Y=X\setminus S`$. Apply [Poisson deletion, Theorem 1](../poisson-deletion/README.md#1-statement) to $`A\cup X`$ with deleted part $`S\cap X`$. Its assumptions hold by (3), tightness and $`\max A=o(B)`$. Thus the **original** winners on $`Y`$ cover all but $`o(1)`$ of the ordinary miss of $`A`$. This includes the case of an empty deleted part.

## 4. Conditional mass and the strict margin

Write $`H=A\cap S`$, $`W=A\setminus S`$ and set

```math
p_*=\lim p_N(H)\ge e^{-2},\qquad
w=\lim M_U(W),\qquad m_*=\lim M_U(Y).
```

By (10) and (7),

```math
p_*(1-w)\le p\le p_*. \tag{12}
```

The clipped span argument in [§§3–4 of the last speed range](../diffuse-speeds/pressure.md#3-charging-spans-conditional-on-the-miss) gives

```math
m_*\ge1+\frac{p}{2p_*}. \tag{13}
```

Here are the inputs explicitly. Use $`F=\{F_A=1\}`$, contained in $`\{F_H=1\}`$. Its boundary size is $`o(N\min Y)`$. The winners on $`Y`$ are one of the allowed assignments, and $`Y`$ is tight on $`B`$ and satisfies (5). For the end portions of overlapping spans use the single-count estimate against $`F`$. For the remaining portions use the pair upper comparison (6) against $`F_H`$, applicable since $`\max H=o(\min Y)`$. For compact speed ratios the polygons there permit outer rectangular approximation, with uniformly vanishing area loss at a fine mesh. The remaining pairs cost arbitrarily little after averaging the expansion parameter, by tightness and the unrestricted displacement estimate in that proof. This gives, for common clipping to any mass $`0\le b\le m_*`$, after the expansion parameter decreases to one,

```math
p\le p(m_*-b)+p_* b^2/2.
```

At $`b=0`$ this gives $`m_*\ge1`$. Take $`b=p/p_*\le1`$ to obtain (13).

In particular the limiting mass outside $`S`$ is at least

```math
w+m_*\ge 3/2+w/2. \tag{14}
```

To see that the margin can be made absolute, suppose there are examples with the limiting mass outside $`S`$ tending to $`3/2`$. In these examples $`w\to0`$ and $`m_*\to3/2`$. In each example the winners on $`Y`$ miss at most $`w+o(1)`$ of $`\{F_H=1\}`$ in absolute measure. Indeed the extra part missed by $`H`$ but hit by $`A`$ requires a winning hit of $`W`$. Use (6) at $`H`$ and $`Y`$ to get the conditional pair bound (4) of [Faster gap, Theorem 2](../faster-gap/README.md#2-a-conditional-criterion) on this event. Its measure is eventually at least $`1/10`$, and it has $`o(N\min Y)`$ boundary points.

Choose one sufficiently large $`N`$ from each example in increasing order, making the error in that conditional bound at box size $`j`$ at most $`1/j`$ in the $`j`$-th example, uniformly in the tests. This follows from (6) since the tests may vary with $`N`$. Also make the boundary ratio, the pair fraction in (5) at $`L=j`$, and the errors in the limits of masses and missed portions at most $`1/j`$. The resulting sequence has mass tending to $`3/2`$ and missed portion tending to zero. This contradicts [the conditional criterion](../faster-gap/README.md#2-a-conditional-criterion). Hence (4) holds for some absolute $`\eta>0`$. Approximation of $`S`$ by sublists follows by first applying the result to each such sublist and then letting its tolerance go to zero, since $`M_V`$ changes by at most twice that tolerance.

## 5. Finitely many ranges

If no uniform $`l`$ in (2) works, for each $`j`$ take an arbitrarily large failure with $`l=j`$, along a sequence satisfying (1) and almost coverage. Choose the failures with increasing $`N`$, $`p_N(V)<1/j`$ and grid fraction at length $`jN`$ at most $`1/j`$. In each, take the $`j`$ most populated dyadic intervals $`[2^a,2^{a+1})`$, or all nonempty ones if fewer. Their complement $`S`$ in $`V`$ is diffuse, since each remaining dyadic interval contains at most $`N/(j+1)`$ labels and $`[B,2B]`$ meets at most two such intervals. Now (4) contradicts the failure of the mass bound (2). The size bound follows from $`M_V(W)\le2|W|/N`$.
