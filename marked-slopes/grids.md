# Broad pairs and affine maps

[Results](README.md) · [Rich maps](rich.md) · [Fixed ratios](gaps.md)

## 1. A uniform lower bound

Consider the observed pairs $`x,y`$ admitting a third point $`z`$ satisfying (1). Such a point is unique since even a single coordinate distinguishes points. The choice is equivariant under translations and positive rational dilations. By [the finite selection argument](../ratio-root/palm.md) the full coordinatewise ratio

```math
r=(z-x)/(y-x)
```

is an adèle almost surely on such pairs. For clarity, condition in the ordered pair measure on the two positions, keeping a failure symbol when no such $`z`$ exists. The law of the ratio on the unrestricted product of fields, jointly with the first mark and any equivariant selection bits at the points, is independent of the positions except for the sign of the real gap. Indeed use translation invariance and then [one-variable dilation ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) on the difference.

Consequently $`r`$ cannot have negative valuation at infinitely many primes. Conditional on any such value, integral Haar finite differences would have unit coordinate at infinitely many of those primes almost surely by independence. Multiplying by $`r`$ would take them outside $`F`$, impossible for $`z-x`$. All successful triples are therefore collinear by [Finite Poles](../finite-poles/README.md#1-statement). In particular $`r,1-r`$ are idèles.

This reasoning permits requiring the predicted value to lie in any given Borel set and any of the points to lie in any given equivariant selection. If such a triple occurs with positive probability, the pair measure of success is nonzero by countable exhaustion. Fix one sign of the real gap and an integer $`D\ge2`$ so that for this sign the constant probability of success including

```math
|r_\infty|\le D,\qquad r_f\in D^{-1}K \tag{2}
```

is positive.

Write $`B_n`$ for the box $`[-n,n]\times(n!)^{-1}K`$ in $`G`$, and use $`B_n^U,B_n^H`$ for its projections. Put $`V_n=|B_n^U|\to\infty`$ and use as endpoint box

```math
Q_n=B_n^U\times B_1^H.
```

In the trivial group use volume one. By product pair intensity and the probability just obtained, the expected number of ordered pairs in $`Q_n`$ satisfying the specified requirements is $`\gg V_n^2`$. Their third points lie in an enlarged box $`Q_n'`$ of volume $`O_D(V_n)`$. Take the same shape in every coordinate, multiplying the real radius by $`1+2D`$ and multiplying the finite group by $`D^{-1}`$. This follows directly from $`z=x+r(y-x)`$. These enlargements also work with the roles permuted on increasing $`D`$ first to bound the finitely many transformed ratios in (2).

For each of $`Q_n,Q_n'`$ the count divided by $`V_n`$ converges in mean square to its normalized mean since the variance of a count equals its mean. In particular its square is uniformly integrable. Thus on an event of probability bounded below the indicated pair count is $`\gg V_n^2`$ and the total count in $`Q_n'`$ is $`\asymp V_n`$, for all large $`n`$. Constants are allowed to depend on the positive success probability, the rate and $`D`$.

## 2. Limiting distributions at fixed places

Suppose there is positive probability of a successful triple with slope outside the atoms of $`a_*\alpha`$. Include this condition in §1. For each place $`v\in S`$ let $`t_v(x)`$ be the local coordinate normalized by dividing the real coordinate by $`n`$ and multiplying any finite coordinate by $`n!`$. Thus each coordinate of a point of $`Q_n`$ is normalized into the corresponding compact set $`I_v=[-1,1]`$ or $`\mathbb Z_v`$.

For all points $`x`$ of $`Q_n`$ having predictions outside the atoms, form the empirical measure on

```math
\left((t_v(x))_{v\in S},\ a(b_x)\right)
  \quad\text{with weight }V_n^{-1}\text{ at each point}.
```

Its limit in probability for weak convergence is

```math
|B_1^H|\,\bigotimes_{v\in S}\operatorname{Unif}(I_v)
\ \otimes \nu, \tag{3}
```

with $`\nu`$ the restriction of $`a_*\alpha`$ off its atoms. Indeed for every bounded test the expectation is the asserted value and variance is $`O(1/V_n)`$ by product pairs. Use a countable convergence-determining family on the countable product of the Polish spaces. We can require the same convergence simultaneously for the restrictions obtained by excluding any one atom of any single-coordinate marginal of $`\nu`$. There are only countably many such restrictions.

By §1 and convergence in probability, choose a deterministic sequence of realizations, along $`n\to\infty`$, with all these convergences and both count bounds of §1. All tuples of distinct points may be assumed distinct at every place.

## 3. Excluding concurrency

Let $`P`$ be the set of normalized $`U`$ positions in $`Q_n'`$. For each contributing first point $`x`$ use the coordinatewise affine map

```math
t\longmapsto a(b_x)t+\big(1-a(b_x)\big)t(x).
```

All its slopes differ from zero and one by success, and different $`x`$ give different maps at each individual place, by their distinct fixed points. Each successful pair with this first point gives a distinct input in $`P`$ going to a point of $`P`$. By §1 and averaging there are $`\gg V_n`$ maps rich at some fixed positive level. Apply [Lemma 3](rich.md) with $`N\asymp V_n`$. Pass to the subfamily it supplies and form its empirical measure as in §2. It has mass bounded below. Along a further subsequence it has a weak limit of positive mass dominated by (3), by tightness and subsequence compactness.

At any fixed place $`v`$ write $`a_v`$ for the projected slope and $`t_v`$ for the corresponding fixed point. Suppose the graphs are concurrent for infinitely many $`n`$ of this sequence. The parameter pairs

```math
(a_v,(1-a_v)t_v)
```

then belong to a nonvertical affine line in the local plane. Pass to a subsequence on which the projective coefficients of these lines converge. This uses compactness, or directly normalizing the largest absolute coefficient to one. The projected limiting distribution is supported on the limiting line by continuity, since on any compact set outside it the limiting equation is bounded away from zero. The case of a nonzero constant equation is thus impossible.

The subfamily has at most one member of any specified slope at $`v`$ by concurrency and distinct fixed points. Thus its limit gives no mass to any atom of the slope marginal of $`\nu`$ at this place. Indeed it is dominated even by (3) with that atom excluded, by the extra convergences of §2. A vertical limiting line is impossible. A nonvertical limiting line also has mass zero, since $`a_v=1`$ has zero limiting mass and for every other $`a_v`$ the equation fixes $`t_v`$ uniquely. Here we used the independent nonatomic position coordinate in (3).

For each fixed place, the subfamily must therefore eventually have all slopes equal there. The limiting distribution of the slopes has each marginal supported on one point, by weak convergence of point masses after normalization. Hence it is supported on one tuple, by countability. This contradicts its domination by a multiple of the nonatomic $`\nu`$. The first assertion of Theorem 1 follows.
