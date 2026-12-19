# Dilation averages after deletions

[Statements](README.md) · [Construction](construction.md)

We prove [Theorem 2](README.md#2-two-obstructions). Use the labels of [the second construction](construction.md#4-labels-for-the-second-theorem). Write $`s=s_N=o(N)`$, and delete any set $`\mathcal S`$ of at most $`s`$ directions.

## 1. Choice of scales

Put

```math
I=\left\lfloor \tfrac14\log_2\frac{N}{s+1}\right\rfloor,
  \qquad Z=\sum_{i=1}^I\frac1i,\qquad h_i=2^i.
```

Thus $`Z\to\infty`$ and $`h_I\le (N/(s+1))^{1/4}`$. Choose $`D\to\infty`$ with $`D=o(Z)`$ and $`D\le\sqrt{\log m}`$, for example $`\lfloor\sqrt Z\rfloor`$. For each $`i`$ use all integer dilations $`a`$ in $`[T_i,2T_i)`$ where

```math
T_i=\left\lfloor\frac{N}{12D h_i}\right\rfloor.
```

These lengths all grow by at least a fixed power of $`N`$.

Let $`F`$ be (5) in [Construction](construction.md). Define $`F_i`$ to be the mean of $`F(at)`$ over the indicated interval of $`a`$. Within each term remove the nonconstant Fourier terms arising from differences $`\pm r\alpha`$ if either $`\alpha\in\mathcal S`$ or $`r>h_i`$. Write $`E_i`$ for the sum of removed terms after averaging, and take

```math
P=\frac1Z\sum_{i=1}^I\frac{F_i-E_i}{i}.
```

This is real, has mean one and has the required spectrum, since the retained frequencies are $`\pm a r d_\alpha v_\alpha`$ with $`a r d_\alpha\le N/6<L`$.

Each direction $`\alpha`$ has $`R_\alpha\le m/J_\alpha`$ possible positive multipliers before dilation, each with a coefficient at most one by counting pairs in the box. There are $`O(j)`$ directions with $`J_\alpha=j`$. In particular

```math
\sum_{\alpha\in\mathcal S} R_\alpha\ll m\sqrt{s+1},\qquad
\sum_{R_\alpha>h_i}R_\alpha\ll m^2/h_i.
```

For the first bound split at $`J_\alpha=\sqrt{s+1}`$. Since the coefficients are nonnegative, these bounds give

```math
0\le m^2-P(0)\ll m\sqrt{s+1}+m^2/Z=o(N). \tag{6}
```

It remains to show that the weighted mean of the $`E_i`$ tends to zero in squared norm, since each $`F_i`$ is nonnegative.

## 2. Coincidences along a direction

Frequencies arising from different directions remain distinct even across two different scales. Indeed any equality up to sign of two nonzero frequencies implies

```math
a r\alpha=\pm a' r'\alpha'
```

since both vectors have coordinates $`O(Nm)`$ and $`\ell`$ is injective on that larger box by $`M\ge m^6`$. Primitivity and orientation now give $`\alpha=\alpha'`$.

Let $`E_{i,\alpha}`$ denote the part of $`E_i`$ from that direction, and write $`R=R_\alpha`$. Then

```math
\|E_{i,\alpha}\|_2^2
  \ll R\log(2R)/T_i. \tag{7}
```

In fact by Parseval and the coefficient bound, multiply the left side by $`T_i^2`$ and count solutions of

```math
a r=a' r',\qquad r,r'\le R,\quad
T_i\le a,a'<2T_i
```

in positive integers, with an extra factor two for signs. Write $`r/r'=u/v`$ in lowest terms and $`l=\max(u,v)`$. There are $`O(l)`$ choices of $`u,v`$ at that value. There are at most $`R/l`$ choices of the common factor of $`r,r'`$ and at most $`2T_i/l`$ choices of the common factor of $`a,a'`$. Summing proves (7).

## 3. Combining the scales

Two weighted variants of the direction counts in §1 are

```math
\begin{aligned}
  \sum_{R_\alpha>h}R_\alpha\log(2R_\alpha)
  &\ll \frac{m^2}h\log(2h) \qquad(1\le h\le m),\\
  \sum_{\alpha\in\mathcal S}R_\alpha\log(2R_\alpha)
  &\ll m\sqrt{s+1}\log(2m/\sqrt{s+1}).
\end{aligned} \tag{8}
```

For the first sum use $`J_\alpha\le m/h`$ and group these sizes into dyadic intervals ending at $`m/h`$. The bound follows by summing the geometric series with a linear factor in its index.

For the second sum use the first bound at $`h=m/\sqrt{s+1}`$ and otherwise the individual bound at that threshold.

At $`i\le j`$ a direction contributing to both $`E_i,E_j`$ must belong to $`\mathcal S`$ or have $`R_\alpha>h_j`$. The second bound in (8) is at most a constant times the first with $`h=h_j`$, since $`h_j\le (N/(s+1))^{1/4}=O(m/\sqrt{s+1})`$. By orthogonality across directions, Cauchy–Schwarz within each one and (7)–(8),

```math
|\langle E_i,E_j\rangle|
  \ll \frac{m^2\log(2h_j)}{h_j\sqrt{T_i T_j}}
  \ll D j\, 2^{-(j-i)/2}.
```

Consequently

```math
\|P_-\|_2^2\le
  \left\|\frac1Z\sum_{i=1}^I E_i/i\right\|_2^2
  \ll \frac D{Z^2}\sum_{i=1}^I\frac1i
\sum_{j=i}^I 2^{-(j-i)/2}
  \ll D/Z=o(1).
```

Together with (6) this proves (3).
