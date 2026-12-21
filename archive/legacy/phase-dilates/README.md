# Counting distinct sums in a phase test

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a pair of speeds we test whether the possible third speeds lie in a set with small additive doubling. We allow that set to depend on the pair. We use the number of distinct sums of a progression to find many frequencies giving nearly equal phases throughout the progression. Collisions among the sums help this argument, even when the progression was initially proper.

## 1. Small doubling

Use at most $`C N`$ distinct positive integer speeds, with no upper bound on their size. Choose $`t`$ uniformly modulo one. At a hit of speed $`v`$ write $`|vt-n_v|\le T/N`$ using an integral $`n_v`$. For three speeds $`x,y,z`$ at distinct centers $`n_v/v`$, use

```math
\begin{aligned}
  &x\ge y,\qquad X=x/(x,y),\qquad L=\log N,\\
  &h=\|(a,b,c)\|_\infty,\qquad
    (a,b,c)\perp (x,y,z),(n_x,n_y,n_z),
\end{aligned}
```

where the normal is primitive and integral. Also write $`\lambda`$ for the minimum maximum norm of a nonzero integral vector orthogonal to $`(x,y,z)`$ alone.

Fix $`B,C,T>0`$ and exponents

```math
0<\theta,\gamma\le 1,\qquad 0<\alpha,\xi,\qquad
\max(2\alpha,\xi)<\min(\theta,\gamma-\alpha).
\tag{1}
```

For each $`x,y`$ and each dyadic band $`H/2<h\le H`$, prescribe at most $`\exp(L^\xi)`$ finite sets $`Z`$ of integers, independently of time, with

```math
|Z+Z|\le |Z|\exp(L^\alpha).
```

**Theorem 1.** The probability of any such triple of hits satisfying

```math
\exp(L^\theta)\le h\le N^B,\qquad z\in Z,\qquad
X\ge h\max(N,|Z|)\exp(L^\gamma)
\tag{2}
```

for any corresponding listed set tends to zero.

**Theorem 2.** In the [score setting of Common valuation levels, §3](../relative-digits/README.md#3-excess-in-a-score-bound) let $`\mu`$ be expected score and $`\pi`$ the raw product mass on a given ordered triple. Prescribe the lists as above with the bands referring to $`\lambda`$. On triples satisfying

```math
\lambda\ge\exp(L^\theta),\qquad z\in Z,\qquad
X\ge \lambda\max(N,|Z|)\exp(L^\gamma)
\tag{3}
```

for any corresponding listed set, the sum of $`(\mu-\pi)_+`$ tends to zero.

In particular, with a fixed power lower bound on $`h`$ or $`\lambda`$ and a fixed power margin $`X\ge N^{1+\delta}h`$ or $`X\ge N^{1+\delta}\lambda`$, one may take $`|Z|\le C N`$ and any $`\alpha<1/3`$ with $`\xi=\alpha>0`$. Use $`\theta,\gamma`$ close enough to one from below. This extends the [range below 1/12](../relative-digits/README.md#4-a-small-doubling-consequence). The height gap is essential to our proof. The unrestricted single-grid problem remains open.

## 2. Proof guide

* [A finite phase test](test.md) gives a bound using distinct sums. It also works for lists of progressions with no doubling hypothesis.
* [From doubling to distinct sums](growth.md) uses a Bohr set theorem, a model in a finite cyclic group and a dyadic dilation estimate.
* [The application](hits.md) proves both theorems.

## 3. Checks

[Finite examples](checks.md) test the separate steps.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
