# Exact shape of the smallest simultaneous returns

[Main results and proof index](README.md)

Let $`V`$ have $`N-1`$ distinct positive integer speeds, $`g_*=\gcd V`$ and $`B_*=\max V`$. Assume the ordinary conjecture at every smaller size, and suppose

```math
\max_t\min_{v\in V}\|vt\|\le1/N.
```

There is an absolute $`c>0`$ such that for all sufficiently large $`N`$ and every $`0\le\rho\le c/N`$,

```math
\boxed{\displaystyle
  \{\theta\in\mathbb R:\max_{v\in V}\|v\theta\|\le\rho\}
  =\frac1{g_*}\mathbb Z+[-\rho/B_*,\rho/B_*].} \tag{1}
```

In particular this gives the full-list answer at a constant times $`1/N`$, with no height factor or logarithmic loss.

## 1. The exact arcs

The inclusion from right to left is immediate. For the converse fix $`\theta`$ in the set on the left and let $`n_v`$ be the nearest integer to $`v\theta`$. Consider the forms $`vt+n_v x`$ on the two-torus. They have nonzero integer covectors and zero phases. At each fixed $`x\in[0,1)`$ replace them by $`v(t+\theta x)`$. This changes the probability of a miss at radius $`1/N`$ by at most $`2N\rho\le2c`$, by the symmetric difference of the arcs. Here a miss means that all the distances to the nearest integer are strictly greater than the radius. The replacement forms miss with probability zero. The arc boundaries have measure zero. By [the common-start corollary](../torus-lines/README.md#the-direction-that-almost-covers) there is a set $`T`$ of more than $`.51N`$ labels with one slope $`n_v/v=\beta`$, upon taking $`c`$ sufficiently small.

Take the entire group of that slope. Write $`B=\max T`$, $`g=\gcd T`$, so that $`g\beta`$ is integral and $`|\theta-\beta|\le\rho/B`$. If $`T\ne V`$, choose $`w\notin T`$ by [the one-step inequality](order.md#1-one-step), with $`d=g/\gcd(g,w)`$. Then $`d(n_w-w\beta)`$ is a nonzero integer whereas

```math
d|n_w-w\beta|
  \le(d+d w/B)\rho\le150c<1
```

for small enough $`c`$. This contradiction shows that $`T=V`$, proving (1).

## 2. An inequality for almost covers

There is a quantitative form requiring no smaller-size hypothesis. For $`U\subseteq V`$ let $`P_a(U)`$ denote its miss probability at radius $`a`$. Assume that $`0\le\rho\le c/N`$, $`P_{1/N}(V)<c`$ and $`\theta`$ satisfies the same return test. The same torus argument still gives a large $`T`$ since its miss probability is below $`3c`$. Take the entire group of this slope. If $`r=|V\setminus T|>0`$, then

```math
P_{1/N}(V)\ \ge\
(1-2r/N-4c)\,P_{1/N+r/(2N^2)}(T). \tag{2}
```

Indeed for every $`w`$ outside the group we have $`(d+d w/B)\rho\ge1`$. Thus either $`d\ge N/(2c)`$ or $`d w/B\ge N/(2c)`$. The shift $`J/g+x`$ of [the one-step proof](order.md#1-one-step) applied at any time good for $`T`$ at the larger radius gives a hit probability at most $`2/N+4c/r`$ for this $`w`$. Sum over $`w`$ and average over the initial uniform time. The shift is independent of that time, so the shifted time is still uniform, proving (2).
