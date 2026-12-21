# Averaging a Poisson observation over many prime choices

[Main results and proof index](README.md)

## 1. A mark and an integral window

Use a Poisson process $`Z`$ of clusters in the [marked model](../poisson-separation/README.md#2-the-process-theorem), with intensity $`ds\,\tau(dC)`$, invariant under simultaneous rational dilations $`D_h`$ of time $`s`$ and the finite coordinates of all roots in $`C`$. The mark measure has

```math
\tau(hE)=\tau(E)/h,\qquad h\in\mathbb Q_{>0}.
```

Let $`U`$ be the set of marks containing a root with label in a fixed finite window and finite coordinate in $`d_0^{-1}\widehat{\mathbb Z}`$, where $`d_0`$ is a fixed positive integer. Suppose $`0<u=\tau(U)<\infty`$. We have $`nU\subset U`$ for positive integers $`n`$. At each $`C\in U`$ select a single witnessing root measurably. Its finite coordinate multiplied by $`d_0`$ has law under $`\tau|_U`$ bounded by a constant times Haar probability on $`\widehat{\mathbb Z}`$, by the raw root intensity bound.

Here and below, a test on $`Z`$ is restricted to a bounded real interval and reads the Poisson points there with marks in $`U`$, including the complete marks of the points read. Allow any such fixed test $`0\le F\le1`$ **nonincreasing under addition of points**, for example the indicator of no hit from a given root window. We will need a one-sided deviation bound, and use this monotonicity in [Concentration](concentration.md).

For a finite set of primes $`B`$ write

```math
K_B(C)=\sum_{r\in B}1_{rU}(C),\quad
H_B=\sum_{r\in B}1/r.
```

On $`U`$ each summand dominates the indicator of divisibility by $`r`$ of the selected coordinate. Call the sum of the latter indicators $`L_B`$.

For disjoint $`B`$ with $`\sum_B H_B=H`$ and each $`H_B\le 2`$, the CRT variance estimate for the divisibility sum gives

```math
\sum_B\int_U(K_B-L_B)\,d\tau=O_U(\sqrt H),\qquad
\int_U L_B^2\,d\tau\ll_U H_B.
```

Indeed combine the disjoint sets in the first estimate, using $`\int K_B\,d\tau=uH_B`$ and the Haar variance bound $`H`$. These are the [selected-root estimates](../poisson-separation/marks.md#1-one-selected-root). In particular for thresholds $`b_B`$ tending uniformly to infinity,

```math
\sum_B\int_U(K_B-b_B)_+\,d\tau=o(H) \tag{1}
```

as $`H\to\infty`$.

## 2. Choices from separated bands

Use bands indexed by positive integers $`j`$ in $`k<j\le 2k`$, where $`k\to\infty`$. A band consists of primes in

```math
6j\le \log\log p<6j+1.
```

We may restrict to a prescribed subset of primes. Partition each band into blocks $`B`$ lying in $`[P_B,(1+j^{-2})P_B]`$, taking consecutive such intervals. Omit blocks with $`b=|B|<P_B^{3/4}`$. These omissions have vanishing total reciprocal weight by geometric summation. The total weight of the retained blocks in each band is bounded by $`2`$ for large $`k`$ by the prime reciprocal estimate. We require total weight at least $`\delta k`$ for some fixed $`\delta>0`$.

A schedule chooses at most one block in each band, with at least $`\delta' k`$ bands used with probability tending to one, for some fixed $`\delta'>0`$. Require $`\Pr(B\text{ chosen})\le C H_B`$ for each block. No independence is needed for this choice. Given the schedule, choose independently a uniform prime $`q`$ in each of its blocks, forming the product $`Q`$.

For a schedule write

```math
g(C)=\mathbb E_Q 1_U(QC),\qquad
M=\int g\,d\tau=u\,\mathbb E_Q Q.
```

**Lemma.** For every fixed $`A>0`$,

```math
\mathbb E_{\mathrm{schedule}}
  \frac1M\int_{\{g>e^{-Ak}\}}g\,d\tau\longrightarrow0. \tag{2}
```

Thus very few single points have appreciable influence on the average of the tests, measured with the weight of the observations they can affect. A single root is not required to account for every affected observation.

## 3. One more block

Fix a schedule and expose its blocks in increasing order. Write $`f`$ for the function $`g`$ formed from the earlier blocks and $`m=\int f\,d\tau`$. Thus initially $`f=1_U`$. It is an equally weighted average of $`J`$ functions $`1_U(nC)`$ with $`n`$ products of earlier primes. In a new block $`B`$ write $`P=P_B`$ and $`b=|B|`$. Separation gives

```math
J\le P^{1/12}.
```

In fact $`J`$ is at most the largest possible earlier product, and the logarithm of the latter is at most $`\exp(6j-5)/(1-e^{-6})`$. Write

```math
f'(C)=\frac1b\sum_{q\in B} f(qC),\quad
H(C)=\sum_{r\in B}\frac{f(C/r)}{f(C)},\quad
H_0(C)=\#\{r\in B:f(C/r)>0\},
```

with a zero ratio at $`f=0`$. We have $`f(C/r)\le f(C)`$, and positive values of $`f`$ are at least $`1/J`$. Thus $`H_0\le JH`$.

Under $`f\,d\tau/m`$ the variable $`H`$ is a conditional expectation of $`K_B`$ evaluated at a mark of law $`\tau|_U/u`$. Indeed, given $`C`$ pick one of its contributing earlier products $`n`$ uniformly, and evaluate $`K_B(nC)`$. Conditional on $`n`$, the mark $`nC`$ has precisely this law by the scaling of $`\tau`$. Consequently

```math
\frac1m\int f(H-a)_+\,d\tau
  \le \frac1u\int_U(K_B-a)_+\,d\tau \qquad(a>0). \tag{3}
```

For an input mark $`C`$ of law $`f\,d\tau/m`$ choose $`q\in B`$ independently with probabilities proportional to $`q`$, and set $`C'=C/q`$. Its law is $`f'\,d\tau/\int f'\,d\tau`$. The conditional probabilities of $`q`$ given $`C'`$ are proportional to $`f(qC')`$, because division expands mark measure by $`q`$. Hence, by cancellation of these weights,

```math
\mathbb E\frac{f'(C')}{f(C)}
  =\mathbb E\frac1b\,\#\{r\in B:f(rC')>0\}\le1. \tag{4}
```

These ratios are positive almost surely.

Substitute $`D=rC`$ in the right side, using
$`\int h(rC)\,d\tau(C)=r\int h(D)\,d\tau(D)`$. The expectation is bounded by

```math
\frac{4P}{mb^2}\int f(D) H(D) H_0(D)\,d\tau(D).
```

Here the factor $`4`$ allows for the size bias in $`q`$ and for $`r\le 2P`$. On $`H\le 2P^{1/3}`$ use $`H_0\le 2JP^{1/3}`$ and $`\int fH\,d\tau=m H_B`$. On the remaining set use $`H_0\le b`$ and (3).
This gives

```math
\mathbb E\frac{f'(C')}{f(C)}
  \ll P^{-1/3}+
  \frac{1}{uH_B}\int_U(K_B-P^{1/3})_+\,d\tau. \tag{5}
```

In particular this estimate does not depend on which earlier blocks were used.

## 4. Multiplying the ratios

Run the transitions in §3, starting with law $`\tau|_U/u`$. The product of the ratios in (4) is the final $`g`$ evaluated at a random mark of law $`g\,d\tau/M`$. The expectation of the **sum** of these ratios, also averaged over the schedule, is $`o(k)`$ by (1), (5) and the bounds on the schedule probabilities. The arithmetic-geometric mean inequality proves (2). Indeed with probability tending to one the arithmetic mean is smaller than $`\exp(-2A/\delta')`$ and there are at least $`\delta' k`$ factors.

The use of probabilities proportional to $`q`$ was just a way of sampling from the measure with density $`g`$. The definition of $`g`$ itself uses uniform choices in the blocks.
