# Two weights and a thinned list

[Main results and proof index](README.md)

Use [the hypotheses and notation](README.md#3-proof), with $`0<d<1/4`$. Set $`R=3/4`$,

```math
\begin{aligned}
  h_i &= p_i(4p_i-3)_+, & l_i&=p_i-h_i,\\
  H &=\sum_i h_i, & L&=d+\sum_i l_i,\qquad s=H+L.
\end{aligned}
```

In particular $`0\le h_i\le1`$, $`0\le l_i\le R`$. For $`p_i\ge R`$ the second bound follows from $`l_i=4p_i(1-p_i)`$. Put $`u=\mathbb E H`$, $`v=\mathbb E L`$, so

```math
\tau=u+v=t+d=1-\Delta,\qquad 5/9+d<\tau\le1.
```

## 1. Product identities

Use the weighted second moment in [the law of the lines](../line-probabilities/README.md#2-the-law) with the functions $`(4p-3)_+`$ and $`1-(4p-3)_+`$. Adding the constant $`d`$ in the second sum gives

```math
\begin{aligned}
  Q_H&=H^2-\sum_i h_i^2,& \mathbb E Q_H&=u^2,\\
  Q_L&=L^2-\sum_i l_i^2,& \mathbb E Q_L&=v^2,\\
  Q_{HL}&=HL-\sum_i h_i l_i,& \mathbb E Q_{HL}&=uv.
\end{aligned}
```

All three variables are nonnegative and integrable. We will use both the exact identities and the elementary bounds

```math
Q_H\ge (H^2-H)_+,\qquad Q_L\ge (L^2-RL)_+,\qquad
Q_{HL}\le HL.
```

## 2. Thinning

Given all limiting variables, keep each of the $`X`$ hits independently with probability $`d/m`$ and call the new count $`X'`$. Put $`J=X'+T`$ and define

```math
D=\mathbb E[(J-1)_+\mid Z].
```

We claim

```math
\mathbb E D\ge(\tau-R)/2,\qquad
D\le \min\left\{\frac{s^2-\sum_i p_i^2}{2},\
s-\frac{s}{1+s}\right\}. \tag{3}
```

For the lower bound keep every structural label in the original lists. Independently sample each sparse label with probability $`d/m`$, keeping its full sparse winner mask. At any time each sparse speed gives at most one hit, so in the limiting law the joint distribution of the counts agrees with the thinning just described. More explicitly, given the finite counts, the sampled sparse count is binomial with parameters the sparse count and $`d/m`$. This passes to the limit on the discrete counts.

Conditional on the sampled list, its mean including the structural labels converges in probability to $`\tau`$. Its expectation converges to that number, and the variance from the sampling is $`O(1/N)`$ since each label contributes at most $`2/N`$. The [displacement estimate](misses.md) applies to every deterministic sequence of samples with these converging means. Thus the averaged limiting miss probability is at least $`(1-\tau+1/4)/2`$. For instance, on any subsequence take a further one on which the conditional means converge almost surely and use Fatou. Since $`\mathbb E J=\tau`$, this proves the first inequality.

For the upper bounds, the conditional first and second moment laws give

```math
\mathbb E[J\mid Z]=s,\qquad
\mathbb E[(J)_2\mid Z]=s^2-\sum_i p_i^2.
```

Indeed the sparse first and second factorial moments after thinning are $`d,d^2`$, and the conditional mixed product is $`d\sum_i p_i`$. Use $`(J-1)_+\le (J)_2/2`$ for the first upper bound. For the second, conditional Cauchy–Schwarz gives $`\Pr(J>0\mid Z)\ge s/(1+s)`$, since $`\mathbb E[J^2\mid Z]\le s^2+s`$. This proves (3).
