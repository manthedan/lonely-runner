# A five-percent stability threshold for tight grids

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Theorem

Let $`[m]=\{1,\ldots,m\}`$. For each $`N`$ let $`V_N`$ be a set of at most $`N`$ distinct positive integers and $`g=g_N`$ a positive integer. Write

```math
p_N(V_N)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\ \text{for every }v\in V_N),
  \qquad r_N=|g[N-1]\setminus V_N|,
```

with uniform time and distance to the nearest integer.

**Theorem.** Suppose the sets almost cover the circle at radius $`1/N`$ and are tight on the grid of step $`g`$, meaning

```math
p_N(V_N)\longrightarrow0,\qquad
  \lim_{C\to\infty}\limsup_{N\to\infty}
|V_N\setminus g[\lfloor CN\rfloor]|/N=0.
```

If

```math
\limsup_{N\to\infty}|V_N\setminus g[N]|/N\le1/20,
```

then $`|V_N\triangle g[N-1]|=o(N)`$.

This doubles the exterior threshold in [stability from the lower half](../half-interval/README.md#1-two-criteria). The theorem allows arbitrary congruence biases, $`o(N)`$ exceptions off the grid and no upper bound on the largest label. By [sharp template stability](../template-stability/README.md#1-theorem), for some absolute $`K`$ and all sufficiently large $`N`$,

```math
r_N\le\log^* N+K+K N\sqrt{p_N(V_N)}. \tag{1}
```

Here $`\log^*`$ counts iterations of the natural logarithm needed to reach a value at most one.

## 2. A finite consequence

For every fixed $`C\ge1`$ there are $`\eta>0`$ and $`N_0`$ such that (1) holds for every $`N\ge N_0`$ and every $`g`$ under the conditions

```math
p_N(V_N)\le\eta,\qquad
|V_N\setminus g[\lfloor CN\rfloor]|\le\eta N,\qquad
|V_N\setminus g[N]|\le(1/20+\eta)N.
```

If also $`|V_N|=N-1`$, then some $`t`$ satisfies $`\|vt\|\ge1/N`$ for every $`v\in V_N`$.

Indeed fix a positive threshold on $`r_N/N`$ small enough for sharp template stability and the [replacement theorem](../bounded-height/replacement.md#statement). For suitable $`\eta,N_0`$ the hypotheses force this threshold, since counterexamples with $`\eta\downarrow0`$ and $`N\to\infty`$ would contradict §1. The cited theorems now apply. This argument gives no effective value for $`\eta`$.

## 3. Proof

Discard the labels not divisible by $`g`$, which number $`o(N)`$ by tightness. Their hit probability is $`o(1)`$ by the union bound. Divide the remaining labels by $`g`$, preserving Haar time probabilities. Thus it suffices to prove the theorem on the unit grid.

On any subsequence extract a further subsequence with the [limiting horizontal profile and patterns](../half-interval/direct.md#1-patterns-and-a-transverse-window). These retain scaled position and all fixed congruence data. Let $`B`$ be the limiting number of exterior labels divided by $`N`$.

* [A transverse window with parity](aperture.md) bounds the normalized mass of holes in the lower half by $`.00061(20B)^2`$. It also limits the depth of a hole in the upper half in terms of the prime factors of its index. The main estimate counts offsets allowed by both the position and the residue data.
* [Charging the motion of exterior terms](drift.md) uses the [moving boundary law](../half-interval/half.md#1-moving-the-boundary). Reducing the boundary parameter by an amount depending on the index shifts contributions by different fractions of that amount. The exterior mass on positive slopes costs at least nine percent of its size in lower-half holes. Successive halvings then force $`B=0`$ and exclude all remaining holes.

This proves the theorem on every such extracted subsequence, hence on the original sequence.

## 4. Finite checks

Run both standard-library scripts using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_aperture.py
python3 -IB check_drift.py
```

[The angular checker](check_aperture.py) verifies all 106 rows of the [weight table](boundary_prices.txt), sweeping 3,544,577 breakpoint events. It computes rigorous upper bounds for the lower-half deficits using the prime distribution. [The drift checker](check_drift.py) verifies the Euler products, the bound for large moduli, the remaining 3,277 direct residue sums and the final two endpoint inequalities.
