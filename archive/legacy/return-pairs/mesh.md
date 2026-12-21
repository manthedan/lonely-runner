# No common interval at two times

[Main results and proof index](README.md)

Under the [two-time hypotheses](barrier.md#1-variables), write $`A=H+D`$ for the number of winning intervals common to the two times. The expected number of departures is $`s=b+u`$. Then

```math
\Pr(A=0)\le \frac{s^2}{2}. \tag{1}
```

This holds for the total elected list, including elections made separately on its parts. It only uses first and second moments at intermediate times.

## 1. The last departure on a partition

Fix a positive integer $`J`$. For each finite list let $`h`$ denote the chosen terminal displacement. Write $`s_N`$ for the expected total number of departures by $`h`$, so $`s_N\to s`$. We can insert displacements

```math
0=h_0\le h_1\le\cdots\le h_J=h
```

where the expected numbers of departures are $`j s_N/J`$ for $`0\le j\le J`$. Indeed each winning interval of length $`l`$ contributes $`\min(x,l)`$ to the mean at displacement $`0\le x\le h`$. This uses $`h\le 2/N`$ and $`l\le2/N`$ for large $`N`$.

Work on the periodic lift to the real line, with one copy of each winning interval per period. Take a uniform initial time modulo one. Let $`L_j`$ count its intervals that have ceased to cover by displacement $`h_j`$. Let $`R_j`$ count intervals covering at that displacement but absent at the initial time. Then $`L_0=0`$ and $`L_j`$ is nondecreasing, since an initial interval can be left only once. Put $`M_j=1`$ if the displaced time is uncovered and zero otherwise. With $`A_N`$ the common count, we have

```math
1_{\{A_N=0\}}\le \sum_{j=0}^J M_j+
  \sum_{j=1}^J (L_j-L_{j-1}) R_j. \tag{2}
```

Indeed if no time in the partition misses and $`A_N=0`$, choose the first $`j`$ by which **all** original intervals have departed. Then $`j\ge1`$, the departure increment is positive and coverage at that time requires $`R_j\ge1`$.

Take a joint limiting law passing to a further subsequence. Almost coverage and stationarity give zero probability of any miss on this fixed partition. Inequality (2) continues to hold for the limiting integer counts. For each $`j`$ we have

```math
\mathbb E[(L_j-L_{j-1})R_j]
  =\frac{s}{J}\frac{js}{J}. \tag{3}
```

To see this, apply the [interval calculation](../coupled-mass/shift.md#3-the-six-counts) to the two disjoint tests on a winning interval. The first test requires initial coverage and departure between consecutive partition points. The second requires absence initially and coverage at the later point. They have the indicated means, using stationarity for the second. On a fixed velocity cutoff each test uses one bounded error interval, since all displacements are bounded by $`h`$. Thus the same pair formula applies, with no diagonal contribution. In the exhaustion by finite mergers and velocity cutoffs the counts are bounded by the endpoint counts, with integrable squares in the limiting law. Each test uses only finitely many endpoint decisions. The probability of a change on exhaustion tends to zero by the sum of the omitted raw means at those times, as in the [separate elections](barrier.md#1-variables). This gives (3).

Summing (3) bounds the probability in (1) by $`s^2(J+1)/(2J)`$. The terminal law is unchanged under the further extraction for each $`J`$, so letting $`J`$ grow proves (1).

## 2. Inserting the price

Append $`1_{\{H+D=0\}}`$ to the two-time list $`P(R)`$ in [the pricing inequalities](price.md#2-integral-prices-at-two-endpoints) and $`s^2/2`$ to $`P_0`$. Require its coefficient to be nonpositive. Then (1) gives $`\mathbb E[w\cdot P(R)]\ge w\cdot P_0`$ as needed in the proof. The same finite difference check applies to the new coordinate. Increasing a count already at least three cannot change whether $`H+D=0`$.
