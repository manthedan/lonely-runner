# Summing the narrow output windows

[Main results and proof index](README.md)

Use the output widths of [the recovery estimate (15)](pairing.md#3-recovery) and write

```math
\mathcal L B_*=\frac1{\log Y}\sum_m\mathcal E_{s'} B_*,
  \qquad s'=s2^{-m}.
```

This positive measure has bounded total mass by the pair estimate.

## 1. Averaging

We have

```math
\mathcal L R_{s'}^{1/10}\ll H. \tag{16}
```

To see this associate to each $`m`$ the disjoint interval of primes

```math
Q2^{m-1}\le l<Q2^m.
```

Its reciprocal sum is $`\gg 1/\log Y`$ by the prime number theorem, since $`\log Q\ll\log Y`$ and $`m\ll\log Y`$. Here $`s'\le T/l\le2s'`$, so

```math
\mathcal E_{s'} R_{s'}^{1/10}
  \le 4\mathcal E_{T/l} R_{T/l}^{1/10}
```

by monotonicity of the counts at each time. All these primes satisfy $`\log\log l\ll H`$ by (4), with the minimum tending to infinity. Therefore (16) follows by summing [the averaged window estimate (5)](../common-factors/windows.md#2-averaging-over-the-later-primes) over dyadic log-log blocks and bounding the geometric sum.

## 2. Maxima on pairs

Let $`V_{s'}`$ be the maximum of $`\omega_{\mathcal A}(D)`$ on all individual hit pairs at different centers, with zero as before if there is no pair. For every fixed $`\alpha>0`$,

```math
\begin{aligned}
  \mathcal L\{V_{s'}\ge w\}&\ll_\alpha (1+H)\exp(-c_\alpha w)
  &&(w\ge (1+\alpha)h),\\
  \mathcal L\{U_{s'}\ge w\}&\ll (1+H)\exp(-c w)
  &&(w\ge1)
\end{aligned} \tag{17}
```

for positive constants $`c_\alpha,c`$.

In fact at each width the unweighted time probability divided by $`(s')^2`$ of the first event is $`\ll_\alpha\exp(-c'_\alpha w)`$. Sum [the exponential moment (1)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair) over ordered label pairs, bounding a maximum of counts by testing every pair. The bound for the event using parameter $`a>0`$ is

```math
\ll \exp((e^a-1)(h+o(1))-aw).
```

Take $`a`$ sufficiently small in terms of $`\alpha`$. The second event has the same type of bound with $`a=1`$ since $`\mathcal I`$ has bounded reciprocal mass. To transfer these probability estimates to $`\mathcal L`$, first restrict to $`R_{s'}\le\exp(\kappa w)`$ with small fixed $`\kappa>0`$ and bound the number of ordered center pairs by $`\exp(2\kappa w)`$. On the complement (16) gives the bound $`O(H\exp(-\kappa w/10))`$. This proves (17).

## 3. Consequences for the output

By (17) the integral under $`\mathcal L`$ of $`U_{s'}^4`$ is $`O(1+H)`$. The integral of $`V_{s'}^2`$ on $`V_{s'}\ge(1+\alpha)h`$ decays exponentially in $`h`$ for fixed $`\alpha>0`$. Hence (15) and Cauchy give

```math
\int V_{s'}1_{\{V_{s'}\ge (1+\alpha)h\}}\,d\Pi_*
  \ll_\alpha \exp(-c''_\alpha h). \tag{18}
```

Likewise by (6),

```math
\Pi_*\{\text{irregular at }q\}
  \ll H^{O(1)}q^{-1/200}\qquad(q\in\mathcal A).
\tag{19}
```

The $`\mathcal L`$-mass of an output having some two hits at distinct centers with both labels and both numerators divisible by the same $`q\in\mathcal A`$ is smaller than every fixed inverse power of $`H`$. Indeed the time probability divided by $`(s')^2`$ at each width is $`O(\sum_{q\in\mathcal A}q^{-2})`$ by the divided pair bound. Split at $`R_{s'}=H^D`$ with arbitrarily large fixed $`D`$ using (16), as in the proof of (17). The same conclusion holds under $`\Pi_*`$ by (15) and Cauchy. Its contribution even with weight $`V_{s'}`$ is smaller than every fixed inverse power of $`H`$ by (18).
