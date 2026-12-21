# A fixed grid of return times at radius $`c/N`$

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

The [fixed grid theorem](../period-grid/README.md) for almost covers locates every return of a majority of the speeds at sufficiently fine tolerances. Here we remove the logarithmic loss in the tolerance for a class of lists defined by the large primes in their speeds. The condition allows unbounded speeds, arbitrary powers of small primes, and arbitrary common factors on each of finitely many parts.

## 1. Results

For positive integers $`N`$ let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Write $`\|\cdot\|`$ for distance to the nearest integer. Assume an almost cover at the conjectured radius, meaning

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\ \text{for every }v\in V)\longrightarrow0
```

with $`t`$ uniform. Keep $`N`$ fixed on every sublist.

For a positive integer $`w`$ and $`T\ge2`$ put

```math
P_T(w)=\min\left(1,\sum_{\substack{p\mid w\\
  p>T\ \mathrm{prime}}}1/p\right).
```

We use the following hypothesis.

**Prime condition.** For every $`\eta>0`$, after discarding at most $`\eta N`$ speeds one can partition the rest into at most $`k_\eta`$ nonempty sets $`V_i`$, with $`a_i=\gcd V_i`$, so that

```math
\lim_{T\to\infty}\limsup_{N\to\infty}
  \frac1N\sum_i\sum_{v\in V_i}P_T(v/a_i)=0. \tag{1}
```

The partitions may depend on $`N,\eta`$. In particular one may take a single part and no deletions if (1) holds after division by the common gcd. It suffices that the number of distinct prime factors on each divided speed is bounded. More generally the number of prime factors can grow freely provided the indicated averaged tails tend to zero.

Use either of the following two settings.

* In general take $`m=\lfloor0.51 N\rfloor+1`$ and $`b=1/2+\kappa`$ for the absolute $`0<\kappa<.001`$ of [the uniform departure comparison](../uniform-turnover/transfer.md#1-a-common-comparison).
* If $`\sup_{a\ge1}|V\cap a[CN]|=o_C(N)`$ for every fixed $`C>0`$, one may take $`m=\lceil0.749N\rceil`$ and $`b=0.50023`$. Here $`a[CN]`$ denotes the first $`\lfloor CN\rfloor`$ positive multiples of $`a`$.

Write $`B`$ for the $`m`$th smallest speed and $`G`$ for the largest integer dividing at least $`m`$ speeds. These exist for all large $`N`$. Set

```math
\begin{aligned}
  \mathcal M_\rho&=\{\theta:\#\{v\in V:\|v\theta\|\le\rho\}\ge m\},\\
  \mathcal R_\rho&=\{\theta:\#\{v\in V:\|v\theta\|>\rho\}\le bN\}.
\end{aligned}
```

Both are periodic subsets of the real line. Use $`\mathcal N_\delta`$ for closed $`\delta`$-neighborhoods.

**Theorem 1.** Under the prime condition there are a constant $`c>0`$ and positive integers $`D,K`$ such that for all sufficiently large $`N`$, simultaneously for every $`0\le\rho\le c/N`$, with $`h=G/\gcd(G,D)`$,

```math
\boxed{\displaystyle
  \mathcal N_{\rho/(DB)}(h^{-1}\mathbb Z)
  \ \subseteq\ \mathcal M_\rho\ \subseteq\ \mathcal R_\rho
  \ \subseteq\ \mathcal N_{K\rho/B}((KG)^{-1}\mathbb Z).} \tag{2}
```

For each $`\theta\in\mathcal R_\rho`$ the nearest grid point $`r\in(KG)^{-1}\mathbb Z`$ is unique. At least $`m-bN`$ speeds have $`vr\in\mathbb Z`$ and $`|v(\theta-r)|\le\rho`$. Consequently for $`0<\rho\le c/N`$ the measures in one period satisfy

```math
|\mathcal M_\rho|\asymp|\mathcal R_\rho|
\asymp \rho G/B\ll\rho/N.
```

The constants may depend on the sequence through (1). The theorem does not give (2) at these tolerances for general almost covers.

## 2. A criterion depending on the return

Our proof gives another hypothesis for the main step. In this hypothesis only denominators up to fixed powers of $`\log N`$ matter.

Fix any $`X\to\infty`$ and any real $`\theta`$ depending on $`N`$ such that all but at most $`bN`$ speeds are **near**, meaning $`\|v\theta\|\le1/(NX)`$. Write $`X_0=\min(X,\log N)`$. Given $`A>0`$, consider the approximations

```math
|v\theta-a/d|\le1/(N X_0^{1/2}),\qquad
(a,d)=1,\qquad 1\le d\le(\log N)^A. \tag{3}
```

There is at most one per speed for large $`N`$.

**Denominator condition.** For every fixed $`A,\eta>0`$, after excluding at most $`\eta N`$ speeds, all denominators in (3) are bounded by a fixed constant or belong to a bounded number of ranges

```math
[Z_j,Z_j^{1+o(1)}],\qquad Z_j\to\infty.
```

The number of ranges and the bound for the small denominators may depend on $`A,\eta`$. For instance the large denominators can lie in finitely many dyadic intervals receding to infinity. This condition makes no restriction on speeds with no such approximation.

**Theorem 2.** In either setting, suppose $`p_N(V)\to0`$ and at most $`bN`$ speeds are not near. Assume either the prime condition or the denominator condition. There is a rational $`r`$ and a sublist $`W\subseteq V`$, both allowed to depend on $`N`$, with

```math
p_N(W)\to0,\qquad
vr=\operatorname{round}(v\theta)
  \quad\text{for every near }v\in W.
```

We assume no bound on the number of different rational directions $`\operatorname{round}(v\theta)/v`$ in the original list.

## 3. Proofs

* [Concentration at a projected center](centers.md) controls the averaged number of outside hits. An actual center numerator with small gcd forces the possible denominators into one fixed-factor interval at each projected point. The natural density of integers with a divisor in such an interval goes to zero.
* [Averaging the outside hits](transfer.md) applies this argument at every fixed radial contraction. The resulting uniform estimate holds even for intervals narrowed by different amounts at different speeds. The general estimate uses the uniform departure comparison. A calculation at seventeen times handles the allowance of $`0.50023N`$.
* [The grid](grid.md) deduces (2) and its uniform consequences from Theorem 2.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_primes.py
```

[The script](check_primes.py) checks 8,160 denominator reductions, 308,320 lifted center identities, 595,515 divisor-window tests, 5,160 conditional divisor probabilities and 6,080 interval contractions. It verifies the seventeen-time comparison using rational arithmetic. These checks illustrate the finite identities. The limiting estimates are proved in the text.
