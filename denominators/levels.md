# The denominator exponent

[Main results and proof index](README.md)

Assume the hypotheses of [Simultaneous peaks, Theorem 1](../peak-cubics/README.md#1-statement) with $`0<\alpha<1/2`$, $`\beta>1`$, relaxing its stronger lower bound on $`\beta`$. Write

```math
H=N^\alpha,\qquad n=1/\alpha>2,\qquad R=N H^\beta. \tag{7}
```

Suppose along a subsequence the total weight is $`\gtrsim N^2`$. We give necessary inequalities for a family of denominators supporting the simultaneous peak integral.

## 1. Input from the peak argument

First exclude planes as in [Refinement §1](../peak-cubics/refinement.md#1-excluding-low-planes-before-the-bridge), now with perpendicular height at most $`H^{1/2-o(1)}`$ where the loss exponent tends sufficiently slowly to zero. Indeed at each fixed $`\epsilon>0`$ the excluded weight is at most $`N^{2+o(1)} H^{-2\epsilon}`$ by that proof. A diagonal choice retains weight $`\gtrsim N^2`$. Then use the [bridge lemma](../peak-cubics/bridge.md) and [Centers §§1–3](../peak-cubics/centers.md#1-the-three-levels) up to the invocation of the two-list argument in the last sentence of §3. This part requires only $`\beta>1`$. Every list used has size $`\gtrsim N`$ since the weight at each pair of labels in two positions is $`\lesssim1`$.

Recall the restricted count $`E(t)`$ of triples of multipliers where all three Fourier sums are large. We have a set $`S`$ with

```math
\int_S E(t)\,dt\gtrsim H/N,\qquad
|S|\gtrsim H^{-2+\sum_i\gamma_i}/N, \tag{8}
```

and $`E(t)>0`$ there. On $`S`$ each position $`i`$ has $`\asymp_* H^{1-\gamma_i}`$ multipliers passing its single peak test. The exponents obey $`0\le\gamma_1\le\gamma_2\le\gamma_3\le1`$ and $`\gamma_1<1`$. Positive differences $`v`$ of labels in position $`i`$ have $`\gtrsim N H^{-\gamma_i}`$ hits, where a hit means $`\|vt\|\lesssim1/H`$ at the fixed radius of Centers §1. We keep the denominator $`q`$ of the selected reduced center $`b/q`$ in position 1, on a dyadic band. All choices are from finite sets at each $`N`$ and ties may be resolved in any fixed order. The label heights and denominators are polynomially bounded.

## 2. Two long sections suffice for every $`\beta>1`$

Consider the off-center alternative at the end of [Centers §3](../peak-cubics/centers.md#3-the-center-in-the-first-position). Relabeling the tied positions as 1 and 2, we have $`\gamma_1=\gamma_2=\gamma<1`$. On a set still giving (8) these two positions have

```math
L=N H^{-\gamma},\qquad
\|t-b/q\|\lesssim1/(q H L),\qquad
\#(V_i\cap q[1,C L])\gtrsim L \quad(i=1,2) \tag{9}
```

with a subpower $`C`$, and the third position has $`\gtrsim N H^{-\gamma_3}`$ hits away from $`b/q`$. Write $`H^{s+o(1)}`$ for the count of denominators here. Necessarily $`s\le\gamma`$ by divisors. At fixed denominator and fixed label of the third difference set, the integral of its off-center hits over the arcs in (9) is $`\lesssim 1/(H^2 L)`$ by [the unequal-fraction estimate (C4)](../peak-cubics/centers.md#3-the-center-in-the-first-position). Thus

```math
|S|\lesssim H^{s-2+\gamma_3}/L.
```

Comparing with (8) gives $`s\ge\gamma`$, so $`s=\gamma`$.

Use [Packing §§2–3](packing.md#2-choosing-a-common-divisor). The residual size exponent $`\theta`$ is at least $`s`$. With $`j=2`$ in (4) there, $`\theta\le-\gamma+2\gamma=\gamma`$. Consequently $`\theta=s=\gamma`$. By the union estimate in Packing §3, each of $`V_1,V_2`$ therefore has $`\gtrsim N`$ elements in $`G[1,T]`$ with $`T\asymp_* QL\asymp_*N`$. Apply [Strips §2](../peak-cubics/strips.md#2-two-lists-containing-long-sections) with the common step $`G`$ and its section exponent set to zero. Its final necessary bound

```math
1\lesssim H^{1-\beta}
(1+H^{(k-1-n)/2})
```

is impossible because $`k\le3`$, $`n>2`$ and $`\beta>1`$.

## 3. All three positions

We now have the common center of [Centers §4](../peak-cubics/centers.md#4-three-positions-at-one-center). Use its dyadic choice $`L=N H^\ell`$ up to subpower factors, so (2) of [Packing](packing.md) holds simultaneously in all three positions, and $`\|t-b/q\|\lesssim1/(qHL)`$. Assign times in $`S`$ to their selected denominators. Restrict to a common dyadic level of the integrals per denominator, retaining (8) throughout. There are only polynomially many denominators, so integrals smaller than a sufficiently small inverse power can first be discarded. Write $`H^{s+o(1)}`$ for the number of retained denominators. Any subsequent restriction to $`\asymp_* H^s`$ denominators preserves (8), and each individual denominator now has integral $`\gtrsim H^{1-s}/N`$.

We have

```math
s\le\gamma_1,\qquad |S|\lesssim H^{s-1-\ell}/N,\qquad
\beta-1-\gamma_1\le\ell\le 1+s-\sum_i\gamma_i. \tag{10}
```

Indeed the denominator count follows by divisors and the measure upper bound by summing the arcs over numerators and denominators. The upper bound on $`\ell`$ follows by (8). For its lower bound apply [the simultaneous strip bound (S1)](../peak-cubics/strips.md#1-a-common-step-and-length) with one fixed denominator and the three fixed-$`q`$ covers of [Packing §3](packing.md#3-many-differences-and-the-length-scale). The factors from the last two positions are bounded since $`n>2`$.

We also have

```math
\beta\le 1+s,\qquad
2\gamma_1\le 2+s-\beta. \tag{11}
```

The second bound follows from (10). For the first, use [Refinement §§2–4](../peak-cubics/refinement.md#2-turning-the-integral-into-congruences) with $`s`$ in place of the denominator loss $`\gamma_1`$. Its Fejér, translation and averaging steps apply unchanged. The parameter $`HL`$ grows by a fixed power since $`\ell\ge\beta-1-\gamma_1>-1`$. They produce $`\gtrsim H^{2+\ell-s}`$ distinct signed triples at one common witness. The rank-three upper bound $`H^{3+\ell-\beta+o(1)}`$ gives the claim. The rank-two bound $`H^{3/2+o(1)}`$ from the initial exclusion also suffices because

```math
2+\ell-s\ \ge\ \tfrac32(\beta-s)
```

by (10) and the second bound of (11). Rank one costs at most two triples. This proves (11) in all cases.

## 4. Additional constraints from the denominators

Take the retained denominator family from [Packing §2](packing.md#2-choosing-a-common-divisor), with $`q=Gd`$ and residual exponent $`\theta\ge s`$. We have

```math
\theta\le1,\qquad
(h-1)\theta\le\ell+h\gamma_1
  \quad(h\ge2\text{ an integer},\ h\gamma_1<n). \tag{12}
```

This uses (4) of Packing, and for the first assertion take $`h=2`$ and (10).

At each $`q=Gd`$ define $`\mathcal B_i(d)`$ to consist of the residues $`m_i b\bmod d`$ from all tuples contributing to $`E(t)`$ at any of its assigned times with center $`b/q`$. Keep common dyadic bands

```math
|\mathcal B_i(d)|\asymp_* H^{u_i}
```

retaining $`\asymp_* H^s`$ denominators. Write $`u=\sum_i u_i`$. These sets satisfy (5) of [Packing §4](packing.md#4-iterating-the-estimate). Indeed, for each occurring residue $`r=m_i b\bmod d`$ take $`z_r=m_i t`$ at a witnessing time. Since $`\|t-b/q\|\lesssim 1/(qHL)`$ and $`m_i\lesssim H`$, we have $`\|Gz_r-r/d\|\lesssim1/(QL)`$ as required.

By (6) there and (10), for every fixed positive integer $`j`$ with $`j\theta\le n+\ell+\theta`$,

```math
j u\le 3\theta+3\ell+\sum_i\gamma_i-3s
  \le 3\theta+2\ell+1-2s. \tag{13}
```

Here $`\theta\ge s\ge\beta-1>0`$ by (11). Choose $`j=1+\lfloor(n+\ell)/\theta\rfloor`$. This is a fixed integer since the limiting exponents have been taken. As $`n>2`$, it yields

```math
(2+\ell) u\le\theta(3\theta+2\ell+1-2s). \tag{14}
```
