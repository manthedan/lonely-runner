# A positive proportion on one grid at the pair exponent

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a set $`V`$ of at most $`N`$ distinct positive integers put

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for all }v\in V),\qquad
g[L]=\{gj:j\in\mathbb Z,\ 1\le j\le L\}.
```

Time is uniform and $`g`$ is a positive integer. An almost cover has $`N\to\infty`$ and $`p_N(V)\to0`$. At each rational center $`n/v`$ elect the smallest speed in $`V`$ giving the center. Write $`\omega_v`$ for the fraction of numerators modulo $`v`$ won by $`v`$. All sublists keep the original $`N`$.

## 1. Results

**Theorem 1.** There are absolute $`c,\eta>0`$ such that, for all sufficiently large $`N`$,

```math
p_N(V)<c \quad\Longrightarrow\quad
\max_{g\ge1}\#\{v\in V\cap g[N^{2.702-\eta}]:\omega_v\ge c\}
  \ge cN. \tag{1}
```

There is no height bound. This improves the [positive fraction theorem](../positive-grid/README.md) by a full power of $`N`$ in the stated threshold, reaching the exponent range in the [pair theorem](../return-pairs/README.md). All these labels hit simultaneously with probability at least $`2N^{-3.702+\eta}`$ by taking $`\|gt\|\le N^{-3.702+\eta}`$, without requiring the hits then to win.

**Theorem 2.** There is an absolute $`\xi>0`$ with the following property. Fix $`0\le\rho\le 2/3+\xi`$. Suppose $`V`$ is an almost cover and all but $`o(N)`$ labels admit an assignment to grids of any steps, with

```math
\#\{\text{grids}\}\le N^{\rho+o(1)},\qquad
\max\{\text{lengths}\}\le N^{1-\rho+o(1)}. \tag{2}
```

Then on every subsequence there is a further subsequence with some $`c>0`$ and $`g=g_N`$ satisfying

```math
\#\{v\in V\cap g[N^{2+o(1)}]:\omega_v\ge c\}\ge cN
  \qquad\text{eventually}. \tag{3}
```

This improves the exponent $`3+\epsilon`$ of [the earlier assignment result](../high-steps/README.md#1-statements). For each fixed $`\epsilon>0`$ we may use length $`N^{2+\epsilon}`$ with a constant $`c>0`$ depending only on $`\epsilon,\rho`$, provided $`p_N(V)<c`$ and (2) holds with exponent errors at most $`c`$ and at most $`cN`$ unassigned labels, for sufficiently large $`N`$.

The results count labels on a grid. The conclusion that a single grid of length $`NH_N`$ almost covers for every $`H_N\to\infty`$ is open for general speeds. The [many-grid theorem](../many-grids/README.md) gives that stronger conclusion for a sufficiently small power in the number of initial near-linear grids.

## 2. Proofs

Both arguments use the [grid extraction from actual winners](../shared-grids/README.md). Its compactness input comes from [the exclusion of dependent triples at every divisibility frequency](../panel-completion/README.md).

* [Transferring cubic bounds](transfer.md) treats scores that can use separate elections. One fixed thinning of the labels converts a localized excess to a law of winning triples in a single list.
* [Arbitrary heights](arbitrary.md) gives the new sparse cubic estimate and checks the exponents for the structural and mixed arguments, proving Theorem 1.
* [Grids with short index sets](assignment.md) gives Theorem 2 using the product bound for three large steps and original winning means.

## 3. Exact checks

Run the finite diagnostics with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_transfer.py
python3 -IB check_assignment.py
```

They test the election and thinning comparison, cuts by divisibility and normalization of grid assignments. The asymptotic arguments also use the [previous line-probability certificate](../positive-grid/check_common.py) with [its data](../positive-grid/common.txt) for Theorem 1.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
