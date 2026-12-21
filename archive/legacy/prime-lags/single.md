# Reading one prime at a time

[Statement](README.md) · [Two roots and a random divisor](transport.md)

Continue with the notation of [the two-root estimate](transport.md#1-palm-samples). In a component let $`a(h)`$ be the typical point probability of observing gap $`h`$. All sums here are over its countably many positive real atoms $`h\in W`$. These vary measurably with the component, by positive threshold enumeration. Write $`B_h`$ for observing this gap. On the Haar space of root marks, put

```math
g_h(Y)=\Pr_\omega^*(B_h\mid Y),
  \qquad f_{p,h}(Y)=\Pr_\omega^*(B_h,\ p\in E_h\mid Y).
```

Let $`P_R`$ denote conditional expectation on just the residues at primes in $`R`$, with $`P_p=P_{\{p\}}`$. Inner products below are on real-valued functions of the Haar mark.

## 1. Removing extra shared residues

Write $`\mathbb E_\omega`$ for the component average. For a random subset $`R`$ of $`\mathcal P`$ with independent inclusion probability $`\theta`$, [equation (1)](transport.md#2-the-estimate) says exactly

```math
\mathbb E_R^{\mathrm{set}}\mathbb E_\omega
\sum_h\sum_{p\in R}
\langle f_{p,h},P_R(g_h-f_{p,h})\rangle
  =o_\theta(H). \tag{4}
```

Indeed the conditional law of the second root is the original one restricted to matching the indicated residues. The two-root probability is a sum over the atoms because the events at a given first gap have zero probability for the second sample if that gap is a nonatom, even after conditioning on finitely many residues.

For any $`g`$ on the Haar space we have

```math
\mathbb E_R^{\mathrm{set}}\|P_Rg-\textstyle\int g\|_2^2
  \le\theta\|g\|_2^2.
```

One may first project to all residues in $`\mathcal P`$, and expand in their product characters. A nonconstant term survives with probability at most $`\theta`$. Similarly,

```math
\mathbb E_R^{\mathrm{set}}\left[\langle f,(P_R-P_p)f\rangle
  \mid p\in R\right]\le\theta\|f\|_2^2.
```

Replacing $`P_Rf_{p,h}`$ in (4) by $`P_pf_{p,h}`$ therefore costs at most $`\theta^2 c|W|H`$, since $`\|f_{p,h}\|_2^2\le\int f_{p,h}`$ and by the product pair law

```math
\mathbb E_\omega\sum_h\sum_{p\in\mathcal P}
\int f_{p,h}\le c|W|H.
```

We replace $`P_Rg_h`$ in (4) by its mean $`a(h)`$. The error is bounded by

```math
c|W|\sqrt{\theta\big((\theta H)^2+\theta H\big)}. \tag{5}
```

Indeed sum first over $`p\in R`$. The squared norm of $`\sum_{p\in R} f_{p,h}`$ is bounded by the expected square of $`1_{B_h}\#(E_h\cap R)`$ in this component. After summing over gaps and averaging over components and the random set, the bound is $`c|W|((\theta H)^2+\theta H)`$ by the independent prime tests on a Haar difference and the independent choice of $`R`$. The total mean squared norm of $`P_Rg_h-a(h)`$ is at most $`\theta c|W|`$ by the character estimate. Cauchy–Schwarz proves (5).

After both replacements we can average the choice of the set simply by multiplying each term by $`\theta`$. Thus dividing by $`\theta H`$, taking $`P\to\infty`$ and then $`\theta\downarrow0`$ gives

```math
\lim_{P\to\infty}\frac1H\mathbb E_\omega
\sum_h\sum_{p\in\mathcal P}
\langle f_{p,h},a(h)-P_pf_{p,h}\rangle=0. \tag{6}
```

## 2. Absolute error

At a surviving pair with $`p\in E_h`$ the real frequency at gap $`h/p`$ in the projection to its root residue is

```math
a'_p=(P_p f_{p,h})(Y).
```

This is the [typical point projection](transport.md#1-palm-samples). With the usual convention of zero real frequencies at nonatoms it holds at almost all pairs including nonatoms, since the projected gap measure pulls back to a measure bounded by $`p`$ times the original gap measure.
Equation (6) controls the signed error. On the positive side,

```math
(a'_p-a(h))_+\le|P_pg_h-a(h)|.
```

For each fixed component and positive atom,

```math
\sum_p\|P_pg_h-a(h)\|_2^2\le1
```

by orthogonality. The mean absolute error at an ordinary root for this gap therefore tends to zero as $`p\to\infty`$. We need more care when summing over agreeing primes of the pair, which can favor exceptional residues. In fact Cauchy gives in this component at this atom

```math
\sum_{p\in\mathcal P}\int f_{p,h}|P_pg_h-a(h)|
  \le \left(\sum_{p\in\mathcal P}
  \int f_{p,h}\right)^{1/2}.
```

To see the required assertion in mean without needing uniform constants, first retain only at most $`M`$ atoms per component. Cauchy gives a total bound $`\sqrt{M c|W|H}`$ in mean for these. All other occurrences in $`W`$ with positive real frequency have arbitrarily small total mass as $`M\to\infty`$, after enumerating the atoms in decreasing order of frequency with measurable tie breaking. On their part use the bounded mean square of $`\#(E_h\cap\mathcal P)/H`$ under the full pair measure.

It follows that

```math
\lim_{P\to\infty}\frac1H
\mathbb E_\omega\mathbb E^*_\omega
\sum_{h\in W}\sum_{p\in E_h\cap\mathcal P}
|a'_p-a(h)|=0. \tag{7}
```

Here the outer gap sum again uses every observed gap of the first root.
