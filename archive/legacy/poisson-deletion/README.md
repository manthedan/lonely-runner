# Removing a Poisson part at the largest speed scale

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take an almost cover and a sublist of comparable speeds near the top of the list. We give a condition on this sublist alone under which it can be removed. No condition on the other speeds' pair heights, energy or valuations is needed. The argument also gives a formula for missed measure without assuming almost coverage.

## 1. Statement

Use a sequence of sets $`V`$ of at most $`N`$ distinct positive integers, $`N\to\infty`$. Time is uniform modulo one. Write

```math
p_N(W)=\Pr(\|vt\|>1/N\text{ for all }v\in W),\qquad W\subseteq V.
```

At each distinct center $`n/v`$ of $`W`$, keep the interval of the smallest speed giving that center. Let $`m_N(W)`$ be the sum of the lengths of the kept intervals of $`W`$, using length $`2/(Nv)`$ at speed $`v`$. Thus $`m_N(W)`$ is nondecreasing in $`W`$ and at most $`2|W|/N`$. Also let $`p_N^{\mathrm{old}}(W)`$ use only intervals on $`W`$ kept in the election on $`V`$.

Take $`H\subseteq V`$, $`L=V\setminus H`$ and a scale $`B=B_N>0`$. Suppose

```math
\lim_{K\to\infty}\limsup_{N\to\infty}
  \frac{|V\cap(KB,\infty)|+|H\cap(0,B/K)|}{N}=0. \tag{1}
```

In particular $`H`$ is tight in the coordinate $`v/B`$ on $`(0,\infty)`$. The complement can include arbitrarily slow speeds.

For some positive integer $`G=G_N\le N^C`$ with $`C`$ fixed, assume

```math
\begin{aligned}
  d_v&=G/\gcd(G,v)\le N^{o(1)}\qquad(v\in H),\\
  \#\{v\in H:d_v\mid D_N\}&=o(N)
    \qquad\text{for every positive integer sequence }D_N=N^{o(1)}.
\end{aligned}\tag{2}
```

**Theorem 1.** Under (1) and (2),

```math
\begin{aligned}
  p_N(V)&=p_N(L)\exp\!\big(-[m_N(V)-m_N(L)]\big)+o(1),\\
  p_N^{\mathrm{old}}(L)&\le e^2 p_N(V)+o(1).
\end{aligned}\tag{3}
```

In particular if $`V`$ almost covers, then $`L`$ still almost covers with the original winning intervals. The change in the mean in (3) includes the effect of shared centers. The speeds may be arbitrarily large. The upper bound on $`G`$ concerns only the scale for the denominators.

The [one-prime argument](../shared-shear/README.md) applies when the valuations in the tested part are tight about a common level and the other labels have valuations tight from below there. We remove both restrictions. The key observation is that labels dispersed over many valuations give independent Poisson returns when tested against all labels of much higher valuation. The proof uses a conditional first moment and an unconditional pair bound. Between such dispersed pieces there may be arbitrarily many groups in bounded valuation ranges.

## 2. Consequences

* If (1) holds for a part $`R`$ in place of $`H`$ and $`d_v\le N^{o(1)}`$ on $`R`$, there is, after taking a subsequence, a divisor $`G'\mid G`$ with $`G/G'=N^{o(1)}`$ such that (3) holds for $`H=R\setminus G'\mathbb Z`$. Use the [maximal choice of a subpower loss](../poisson-separation/selection.md#2-extracting-one-divisor).
* Suppose all speeds are tight at $`B`$ and have polynomial height. If no positive proportion is on one grid of length $`N^{1+o(1)}`$, one can delete all the parts with short pair relations and retain an almost cover whenever the original set almost covers. This gives an [integer grid at reduced exponent four thirds](grids.md), under tightness of the speeds.

We use the reference parameter $`N`$ throughout. The grid consequence allows a subsequence-dependent positive fraction. An independent [Fourier proof](../single-grid/README.md) gives the integer grid conclusion without the tightness assumption. The tightness assumption in that application may fail if a positive fraction of speeds is much smaller than $`B`$. Theorem 1 itself permits those speeds on the remaining side.

## 3. Proof map and checks

1. [Dispersed valuations](dispersed.md) proves a Poisson process limit independent of all the higher bands, including for the marked process needed for entropy estimates.
2. [Combining the bands](bands.md) uses a single prime, the separation by shears and a limiting argument for infinitely many valuation levels. This proves (3).
3. [The application to grids](grids.md) uses (3) and the near-linear pair theorem.

The [finite checks](check.py) can be run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks cover numerator shifts at the boundary in (5) of [the valuation calculation](dispersed.md), common centers, the cost of the adjacent levels, the test-function comparison and the change of length at centers shared with slow speeds. They do not check convergence of the point processes.
