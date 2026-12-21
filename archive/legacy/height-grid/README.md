# Return times near the quadratic height threshold

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For almost covers at the Lonely Runner radius, we locate returns of a majority of the speeds near a single rational grid. The tolerance can depend on how far the normalized speed height lies above $`N^2`$. We also bound the measure of returns at the full radius $`1/N`$.

## 1. Results

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers of arbitrary sizes. Suppose that for uniform time $`t`$ modulo one

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)\to0,
```

where $`\|\cdot\|`$ denotes distance to the nearest integer. Keep $`N`$ fixed on all sublists. Use either of the following settings.

* In general take $`m=\lfloor0.51 N\rfloor+1`$ and $`b=1/2+\kappa`$ for the absolute $`0<\kappa<.001`$ of [the uniform departure comparison](../uniform-turnover/transfer.md#1-a-common-comparison).
* If $`\sup_{a\ge1}|V\cap a[CN]|=o_C(N)`$ for every fixed $`C>0`$, one may take $`m=\lceil0.749N\rceil`$ and $`b=0.50023`$. Here $`a[CN]`$ denotes the first $`\lfloor CN\rfloor`$ positive multiples of $`a`$.

Take $`B`$ the $`m`$th smallest speed and $`G`$ the largest positive integer dividing at least $`m`$ speeds. Both exist for large $`N`$. Set

```math
M=B/G,\qquad L=\log(3+M/N^2),\qquad
\mathcal R_\rho(\beta)=
  \{\theta\in\mathbb R:\#\{v\in V:\|v\theta\|>\rho\}\le\beta N\}.
```

Use $`\mathcal N_\delta`$ for closed $`\delta`$-neighborhoods and $`|\cdot|`$ for measure in one period.

**Theorem 1.** There are positive integers $`K,D`$ such that for all sufficiently large $`N`$ and all $`0\le\rho\le1/(KNL^K)`$, with $`h=G/\gcd(G,D)`$,

```math
\boxed{\displaystyle
  \mathcal N_{\rho/(DB)}(h^{-1}\mathbb Z)
  \ \subseteq\ \{\theta:\#\{v\in V:\|v\theta\|\le\rho\}\ge m\}
  \ \subseteq\ \mathcal R_\rho(b)
  \ \subseteq\ \mathcal N_{K\rho/B}((KG)^{-1}\mathbb Z).} \tag{1}
```

For every $`\theta\in\mathcal R_\rho(b)`$ the nearest point $`r`$ of the last grid is unique, and at least $`m-bN`$ speeds satisfy $`vr\in\mathbb Z`$ and $`|v(\theta-r)|\le\rho`$. For positive $`\rho`$ in this range,

```math
|\mathcal R_\rho(b)|\asymp\rho/M.
```

**Theorem 2.** Fix $`0<\epsilon<.009`$ and put $`\beta=b-\epsilon`$. There are constants $`c,C>0`$ such that for all sufficiently large $`N`$, if $`0<\rho\le N^{-1/2}`$ and $`M\rho^2\le cN`$, then

```math
\boxed{\displaystyle
  \frac{c\rho}{M}\ \le\ |\mathcal R_\rho(\beta)|
  \ \le\ \frac{C\rho}{M}
  \big((1+N\rho)\log(3+M\rho/N)\big)^C.} \tag{2}
```

In the upper bound the set is covered by arcs of radius $`C\rho/B`$, with at most $`CG`$ times the factor after $`C\rho/M`$ many arcs.

For example, when $`M\le N^2(\log N)^A`$ for fixed $`A>0`$, a fixed power of $`\log\log N`$ suffices both for the loss in tolerance in (1) and the loss in measure at $`\rho=1/N`$ in (2). When $`M=O(N^2)`$ both losses are bounded. The earlier [fixed grid theorem](../period-grid/README.md) and [rank argument](../return-rank/README.md) use powers of $`\log N`$ at general heights. The latter already gives bounded losses at $`M=O(N^2)`$ with the allowance there. Neither of the results here shows that almost covers are impossible.

## 2. Proof map

1. [Large-prime determinant errors](large-prime.md) extends the absolute comparison of pairs of shifted hits to arbitrarily slowly growing scales. Many coincidences modulo a large reduced prime force a shared rational approximation.
2. [Projected counts](centers.md) uses two distinct returning directions to count primitive vectors in a strip. This bounds the large prime divisors of numerators in the projected coordinates. A random divisor and a divisor interval estimate control two Fourier energies.
3. [The far speeds](far.md) combines these inputs. [The transfer](transfer.md) then recovers one rational direction by isolating two gaps in the approximations and controlling a pair of nearby times.
4. [The height cutoff](grid.md) gives Theorem 1. [A lattice moment](pairs.md) gives Theorem 2 by estimating how often several prime congruences hold on a sample.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_height.py
```

[The script](check_height.py) verifies the primitive vector area bound on 280 strips, checks 222,977 projected lifts and 15,705 Fourier projection identities, and compares the lattice moment in two ways on 58,755 congruence families with 367,440 intersections. The replay illustrates the finite identities. The asymptotic bounds are proved in the text.
