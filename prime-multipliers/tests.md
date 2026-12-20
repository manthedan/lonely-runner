# Absolute sums of harmonics

[Main results and proof index](README.md)

Use the assumptions of [Theorem 2](README.md#2-absolute-harmonic-tests), with the notation

```math
Y=Nh,\quad X=YP,\quad K=hP^2,\qquad
F(t)=\frac1N\sum_{v\in V} b_v e(vt).
```

The measure of $`S`$ is at most $`\lesssim P/N`$. We first work without the assignment or energy conditions. The positive multipliers suffice, treating the negative ones by conjugating the weights. Let $`\mathcal M`$ be any subset of the positive multipliers in a common range $`p\le N^{o(1)}P`$.

## 1. Counting the large values

Dyadically restrict $`p\asymp M`$ and $`1/L\le |F(pt)|<2/L`$ with $`L\ge1`$. We may assume $`L\le P N^2`$ at negligible cost even for power savings. There are $`\lesssim h L^2`$ cells from an equal partition at resolution $`Y`$ on which $`\sup |F|\ge1/L`$. Indeed by the one-dimensional Sobolev estimate on each cell $`I`$,

```math
\sum_I \sup_I |F|^2
  \ll Y\int |F|^2+Y^{-1}\int|F'|^2\ll h
```

using Parseval and $`|v|\le Y`$.

If the integral of the absolute sum over $`S`$ is $`\gtrsim P/N`$, retain one such band and a set $`S'`$ of times with a common dyadic count $`[\ell,2\ell)`$ of the contributing labels, so that, with $`\theta=N |S'|/P`$,

```math
\theta\lesssim 1,\qquad
\theta\ell/L\gtrsim1. \tag{3}
```

Use as rows the midpoints of all cells of width comparable to $`1/(YM)`$ meeting $`S'`$. Write $`J`$ for their number, so $`J\gtrsim\theta h P M`$. Each has at least $`\ell`$ labels $`p`$ taking it to the large cells above or to a bounded number of neighbors. Thus [the centered projection bound](../dense-completion/completion.md#1-a-centered-estimate) gives

```math
J\ell\lesssim J h L^2 M/Y +M\sqrt{J h L^2}.
```

Since $`L\lesssim\ell\lesssim M`$ by (3), the first term loses a power by $`M^2/N\lesssim P^2/N`$. It follows that

```math
\theta h P M\lesssim J\lesssim h M^2 L^2/\ell^2,\qquad
1\lesssim\theta\ell/L
  \lesssim\sqrt{\theta M/P}\lesssim1.
```

In particular the integral is always $`\lesssim P/N`$, since a larger integral by a fixed power would have made $`\theta\ell/L`$ grow by a fixed power.

## 2. A graph at the original scale

If the integral is $`\gtrsim P/N`$, we have proved

```math
M\asymp_*P,\quad J\asymp_* K,\quad
\theta\asymp_*1,\quad \ell\asymp_*L.
```

Now assume the energy and assignment conditions. We have

```math
\frac{\ell}{L^4}\frac P N
  \lesssim\int_{S'}\sum_{p\asymp M}|F(pt)|^4\,dt
  \lesssim P\,E(V)/N^4.
```

The first inequality uses the actual contributing labels at times in $`S'`$, and the second uses Haar invariance and expansion. Thus $`[\ell]>0`$ by the energy saving.

Retain $`\gtrsim K`$ rows whose cells contain $`\gtrsim1/X`$ measure of $`S'`$, possible by $`|S'|\gtrsim P/N=K/X`$ and the cell widths. A family of arcs covering any of these rows covers the corresponding whole cells on enlarging all radii by a sufficiently large subpower. The assignment bound for $`S`$ therefore implies the assignment bound on these rows. The large cells and their neighbors number at most $`\lesssim h\ell^2`$, so [Theorem 1](README.md#1-a-multiplier-graph) applies. Hence if every $`p\in\mathcal M`$ has all its prime factors at most $`N^{\alpha_m+o(1)}`$, (3) is impossible. This proves the asserted power saving.
