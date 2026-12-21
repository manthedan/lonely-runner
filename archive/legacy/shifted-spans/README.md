# Small speeds in an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If almost all pairs of speeds have large reduced height, almost coverage requires a positive proportion of speeds at every fixed fraction of the maximum. In particular the ratio of maximum to minimum must diverge. The result allows arbitrary heights and arbitrary coincidences of rational centers.

## 1. The theorem

Let $`V`$ consist of at most $`N`$ distinct positive integers. At uniform time $`\theta`$ modulo one write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w),
```

where $`\|\cdot\|`$ denotes distance to the nearest integer. Fix $`\mu>b_*`$ for the [five-prime threshold](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. In particular $`\mu=2.7042`$ works.

**Theorem.** Suppose along $`N\to\infty`$ that

```math
p_N(V)\to0,\qquad
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
  \quad\text{for some }\eta_N\to0. \tag{1}
```

Take any $`B=B_N>0`$ with all but $`o(N)`$ speeds at most $`B`$. For every fixed $`0<x\le1`$,

```math
\boxed{\displaystyle\liminf_N\frac1N\#\{v\in V:v<xB\}
  >\frac{13x}{558+234x}.} \tag{2}
```

**Corollary.** Fix $`K\ge1`$ and $`\mu>b_*`$. There are $`\delta>0`$ and $`N_0`$ such that if $`N\ge N_0`$, $`p_N(V)<\delta`$ and $`\max V\le K\min V`$, then

```math
\#\{(v,w)\in V^2:H(v,w)\le N^{\mu-\delta}\}\ge\delta N^2.
```

Indeed otherwise take counterexamples with $`\delta\downarrow0`$ and $`N\to\infty`$. These satisfy (1), contradicting (2) for $`B=\max V`$ and $`x=1/K`$.

The proof shifts an entire time interval away from the possible hits of the faster structural speeds. In the limiting test law their scaled errors lie near multiples of a large spacing. A shift puts them strictly between two successive multiples. The sparse speeds on the shifted interval are controlled by their first two moments conditional on ordinary lattice observations. This avoids any conditioning on the arbitrary selections of structural speeds.

## 2. Reduction and shifted inequality

Take a subsequence realizing the lower limit for fixed $`x`$. Discard the $`o(N)`$ speeds above $`B`$ at cost $`o(1)`$ in covered measure. By [fixed height](../fixed-height/README.md) take a sublist still almost covering, and divide its speeds and $`B`$ by the common gcd of this sublist. This preserves the pair heights, ratios to $`B`$ and avoidance probability on the sublist. Proving the bound for the resulting speeds suffices. Thus assume $`\max V\le B`$ and $`\max V\le N^A`$ for fixed $`A`$.

Use the [energy decomposition](../progressions/README.md#1-separating-the-speeds) after further extraction. Write $`V=S\sqcup W`$ with

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

For any fixed $`\epsilon>0`$, all but at most $`\epsilon N`$ of $`S`$ lie in a bounded number of generalized arithmetic progressions of bounded rank and volume $`O(N)`$, with bounds depending on $`\epsilon`$. The selections may be arbitrary.

At each rational center $`n/v\bmod1`$ of $`W`$, keep the interval belonging to the least speed in $`W`$ having that center. This speed wins there. Let $`\omega_v`$ be the fraction of its numerators modulo $`v`$ at which $`v`$ wins. Take a further subsequence with the following limits, using weak convergence of measures on $`[0,1]`$,

```math
\begin{aligned}
  \nu&=\lim_N\frac2N\sum_{v\in W}\omega_v\delta_{v/B},&
  m&=\int d\nu,& b(\lambda)&=\int\min(1,\lambda u)\,d\nu(u),\\
  \sigma_x&=\lim_N\frac1N\#\{v\in S:v<xB\},&
  \tau_x&=\lim_N\frac1N\#\{v\in W:v<xB\}.
\end{aligned}
```

No continuity assumption on $`x`$ is needed. The [strict sparse mass bound](../dilation-mean/README.md#1-the-theorem) and [two-shift structural bound](../coupled-mass/README.md#2-the-mass-bound) give

```math
1<m<13/9. \tag{3}
```

Indeed (1) rules out a positive density on any $`g[1,O(N)]`$ by the heights of pairs there. Also the structural list has limiting density greater than $`5/18`$ and each sparse speed contributes at most $`2/N`$.

The [shifted interval argument](shift.md) gives, for every fixed $`\lambda>0`$,

```math
1\le (1+1/x+2\lambda)\sigma_x
  +m-b(\lambda)+b(\lambda)^2/2. \tag{4}
```

Only the first term pays for structural hits. In particular if the structural speeds are all at least $`xB`$, then $`b(\lambda)`$ cannot reach one. This already excludes the case where all speeds are at least $`xB`$.

## 3. The quantitative bound

For $`v\ge xB`$ the value of $`\min(1,v/(mxB))`$ is at least $`1/m`$. Thus $`b(1/(mx))\ge 1-2\tau_x/m`$ by taking the limit of the finite sums. By continuity choose $`0<\lambda\le 1/(mx)`$ with $`1-2\tau_x/m\le b(\lambda)\le1`$. Substitution in (4) yields

```math
\begin{aligned}
  3/2-m
  &\le \left(1+\frac{1+2/m}{x}\right)\sigma_x
    +2\tau_x^2/m^2\\
  &\le \left(1+\frac{1+2/m}{x}\right)(\sigma_x+\tau_x).
\end{aligned}
```

The last step uses $`m>1`$, $`\tau_x\le1`$ and $`x\le1`$. The resulting lower bound

```math
\frac{(3/2-m)x}{x+1+2/m}
```

is strictly decreasing for $`1<m<13/9`$, since the derivative of $`(3m/2-m^2)/(m(x+1)+2)`$ has numerator $`3-4m-(x+1)m^2`$. Setting $`m=13/9`$ gives the right side of (2) and proves the theorem.

## 4. Exact finite checks

Run `python3 -IB check_shift.py` with Python 3.10 or later and assertions enabled. It checks the interval shift on a grid of rational parameters, the overlap area and the final mass bounds.
