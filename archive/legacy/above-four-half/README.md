# More than $`0.752N`$ speeds for almost coverage on a grid of length $`9N/2`$

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A_N`$ be sets of at most $`N`$ distinct positive integers. Write $`\|\cdot\|`$ for distance to the nearest integer. At uniform time $`\theta`$ modulo one suppose

```math
|A_N\setminus[1,CN]|=o(N),\qquad C=9/2,\qquad
\Pr_\theta(\exists w\in A_N:\|w\theta\|\le1/N)\to1.
```

**Theorem.** We have

```math
\rho=\liminf_N |A_N|/N>R,\qquad R=94/125.
```

A common positive integral dilation preserves the hypothesis on hit probability, so the conclusion also holds on any single grid of this length with positive integer step. There are no hypotheses on individual or joint membership in residue classes.

We extend the [height-four argument](../wider-grid/README.md). Near a reduced fraction of denominator $`j`$, the absence of the first few multiples of $`j`$ requires many other labels. The number of available labels depends on how many small speeds were chosen and how many are coprime to each of two, three and six. We retain these unknown counts across many tests and minimize the resulting lower bound by a short dynamic program.

## 1. Selection counts

Dropping the outliers costs $`o(1)`$ in hit probability by the union bound. Retain the name $`A_N`$ for the remaining labels. Pass to a subsequence attaining $`\rho`$ and suppose $`\rho\le R`$. Write

```math
L=188,\qquad B=CL=846.
```

For $`d\mid72`$ put $`\pi_d=72^{-1}\#\{0\le j<72:\gcd(j,72)=d\}`$. Pass to a further subsequence on which the following finitely many limits exist, for $`0\le i<B`$ and $`d\mid72`$.

```math
X_{i,d}=\lim_N\frac L{N\pi_d}
\#\{w\in A_N: i<Lw/N<i+1,\ \gcd(w,72)=d\}.
```

Then

```math
0\le X_{i,d}\le1,\qquad
\sum_{i,d}\pi_d X_{i,d}=L\rho,\qquad
Y_{a,m,d}=\frac1m\sum_{am\le i<\min((a+1)m,B)} X_{i,d}.
```

The last expression defines the quantities for use in the tests. Empty sums are zero. The finitely many endpoints have no effect.

Use the cumulative masses and normalized coprime masses

```math
\begin{aligned}
  x_i&=i/4,\qquad
  P_i=\lim_N N^{-1}\#\{w\in A_N:w\le x_iN\} && (1\le i\le17),\\
  \gamma_c&=\varphi(c)/c,\qquad
  U_c=\lim_N(N\gamma_c)^{-1}\#\{w\in A_N:\gcd(w,c)=1\} &&(c=2,3,6).
\end{aligned}
```

These are linear forms in $`X`$ since $`4\mid L`$ and $`6\mid72`$. In each case count the relevant cells with weights $`\pi_d/L`$ and divide by $`\gamma_c`$ for $`U_c`$.

## 2. Proof and checks

* [Shifted sampling](sampling.md) gives estimates for selected multiples and for small labels coprime to a denominator. It also gives the diagonal rows used in the calculation.
* [Reduced fractions](fractions.md) gives five families of inequalities, including ones depending on a single $`P_i`$ or $`U_c`$ each.
* [The certificate](certificate.md) combines these inequalities and proves the theorem. The numerical search for prices is separate from the proof. The checks use integer and rational arithmetic only.

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_45groups.py
python3 -IB check_45.py
```
