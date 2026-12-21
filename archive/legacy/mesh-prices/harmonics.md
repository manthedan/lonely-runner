# The least possible prime

[Main results and proof index](README.md)

Assume [the list hypotheses](README.md#1-statement). Write $`[u]`$ for a uniform limit of $`\log_N|u|`$. Use the [critical families](../height-spectrum/README.md#1-the-minimum-height) on these lists. Namely, take primitive equations on distinct labels

```math
a x+b y+c z=0,\quad abc\ne0,\quad M=\max(|a|,|b|,|c|),
  \qquad [M]=h\le1.
```

Criticality means there are $`N^{2+h+o(1)}`$ equations counting ordered triples and taking one sign. We allow subsequences.

## 1. A lower bound at minimum height

Write $`\mathcal P`$ for the compact set of largest prime exponents occurring on any coefficient in any such critical family, as in [the mixed moment theorem](../spectral-cover/README.md#3-a-mixed-moment-with-two-full-counts). We show

```math
\mathcal P\subset(\alpha,1],\qquad
\alpha=179/200. \tag{2}
```

Suppose $`\mathcal P`$ is nonempty. By the [minimum-height theorem](../height-spectrum/README.md#1-the-minimum-height), its least element $`h`$ is the least height exponent of a critical family. We have $`h\ge(\mu-1)/2>0`$. On a restriction of the same count exponent at this height, each coefficient has absolute value $`N^{h+o(1)}`$, and at fixed $`x,y,c`$ there are at most $`N^{o(1)}`$ completing labels, also in both other positions.

Give the equations weight $`1/M`$. This is a family on ordered triples since two independent relations would force

```math
\max(x,y,z)/(x,y,z)\le 2N^{2h+o(1)}
```

by the cross product, impossible under (1). The total weight is $`N^{2+o(1)}`$. At fixed $`x,y`$ the number of possible signed values of $`c`$ divisible by $`n`$ is at most $`2N^{h+o(1)}/n`$. Thus the corresponding total weight is at most $`N^{o(1)}/n`$, also for the other pairs. This verifies all [weighted assumptions](../three-omissions/README.md#1-weighted-triples).

Put $`c_6=611844975235/205569990094`$. We must have $`\mu/h\le c_6`$. Indeed otherwise the last row of the [large-ratio comparison](../three-omissions/recovery.md#5-larger-ratios-of-exponents) gives

```math
1\le 6(1-h)+3(1+2h-\mu)=9-3\mu<1.
```

As in the [schedule derivation](../pair-spectrum/schedule.md#1-the-first-ratio), only $`\mu>5/2`$ and this ratio condition are needed to invoke that row. Its cumulative exponent $`1+2h-\mu`$ is nonnegative, and one takes a positive margin before passing to the displayed comparison. Consequently

```math
h\ge\mu/c_6>8/(3c_6)>\alpha.
```

This proves (2).

## 2. Filtering two disjoint tests

For $`i=1,2`$ give $`v`$ tests $`A_{i,v}`$ each consisting of at most two arcs, each of length at most $`N^{-1+o(1)}`$, with bounded total measure over $`v`$. Assume the two tests disjoint at each speed, up to null sets. Use

```math
X_i=\sum_v\mathbf1_{A_{i,v}}(vt),\qquad d_i=\mathbb E X_i.
```

These counts include their means. Let $`Z_i`$ be the centered field obtained by keeping just the nonzero harmonics whose largest prime factor is below $`N^\alpha`$ (keeping $`\pm1`$), then dividing by $`1+\log\alpha`$. This forbids $`[\alpha,1]`$ in the notation of [the mixed moment theorem](../spectral-cover/README.md#3-a-mixed-moment-with-two-full-counts).

By (2) the theorem applies. With

```math
r=\frac1{1+\log\alpha}<\frac98
```

it gives

```math
\begin{aligned}
  \operatorname{Cov}(X_i,X_j)
  &=\mathbb E X_i Z_j+o(1)=\delta_{ij}d_i+o(1),\\
  \mathbb E Z_i Z_j&=\delta_{ij}r d_i+o(1),\\
  \mathbb E(X_i-d_i)Z_j Z_k&=\mathbf1_{i=j=k}d_i+o(1).
\end{aligned} \tag{3}
```

For the numerical estimate use $`\log(1+x)\le x-x^2/2+x^3/3`$ at $`x=21/179`$.
