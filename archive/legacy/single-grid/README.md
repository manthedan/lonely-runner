# A positive fraction of Lonely Runner speeds on a single near-linear grid

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For at most $`N`$ distinct positive integer speeds, suppose the probability of a hit within distance $`1/N`$ of the starting point tends to one, and the maximum after division by the common gcd is at most $`N^{4/3+o(1)}`$. We show that, on a subsequence, one integer grid of length $`N^{1+o(1)}`$ contains a positive fraction of N labels. No additive energy assumption is needed.

## 1. Statement

Let V be a nonempty set of at most N distinct positive integers. Use

```math
M(V)=\max V/\gcd V,\qquad
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}\{\|vt\|>1/N
\text{ for every }v\in V\},
```

with uniform t and distance to the nearest integer. Write $`g[1,L]`$ for the positive multiples of a positive integer g through $`gL`$.

**Theorem.** On any sequence with $`N\to\infty`$, $`M(V)\le N^{4/3+o(1)}`$ and $`p_N(V)\to0`$, each subsequence has a further subsequence with

```math
|V\cap g[1,N^{1+o(1)}]|\ge\delta N
```

for some constant $`\delta>0`$ and steps $`g=g_N`$. In particular for every fixed $`\kappa>0`$ there are $`c,\xi>0`$ and $`N_0`$ such that

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad
|V\cap g[1,N^{1+\kappa}]|\ge c N
\text{ for some positive integer }g.
```

The constant $`\delta`$ may depend on the subsequence. The last assertion follows from the first by taking counterexamples with $`N\to\infty`$ and $`c,\xi\to0`$ at a fixed $`\kappa`$. The statement concerns almost covers. It leaves open a bound by a fixed multiple of N on the grid length and the Lonely Runner Conjecture.

The proof starts with [the estimates for lists having few pairs of near-linear height](../near-linear-pairs/README.md). It also uses the [Poisson law for varying denominators](../poisson-rows/README.md) and the [estimates with one axis position](../axis-pairs/README.md). These allow several sparse lists on translates to interact with the same rational grid class. To control different translates at that step we prove a [trilinear estimate](translates.md) using [a scalar square estimate](squares.md). The [exterior comparison](exterior.md) applies it after filtering. The [partition into classes](classes.md) is used for [mixed products](products.md) and for [the centered sparse moments](centered.md).

## 2. Conditional moments without a positive grid

Suppose the subsequential conclusion fails. Pass to a subsequence [free of a positive grid](classes.md), meaning every grid of length $`N^{1+o(1)}`$ contains $`o(N)`$ of the labels. Divide by the common gcd, preserving avoidance by time dilation and the grid condition by scaling back. We now have maximum at most $`N^{4/3+o(1)}`$.

Repeat [the conditional argument for grids](../near-linear-grid/README.md#2-conditional-moments-under-grid-exclusion) with the ordinary grid exclusion on the sparse list W and the selected structural labels S replaced by absence of a positive grid. The following are the precise inputs.

1. The [centered bound (1)](centered.md#1-the-two-assertions) gives uniform integrability of each sparse factorial pair, and a third factorial moment upper bound $`w^3/q^3`$ in the limiting law at radius $`1/(qN)`$ with $`w=\lim2|W|/N`$. Indeed take the cap to infinity after the upper limit, as in the cited argument.
2. The [pair formula of Conditioning (2)](../centered-rank-two/conditioning.md#1-inputs-to-the-prime-argument) holds with all fixed numerator restrictions by [Close §§1–2](../poisson-rows/close.md#1-a-linear-scale-observation). In particular the ratio height $`H(v,w)=\max(v,w)/(v,w)`$ satisfies $`H(v,w)/N\to\infty`$ in measure, as needed for the simultaneous prime lift. The fixed-residue pair formula applies on arbitrary sublists with original masks and fixed interval scalings.
3. For the extra observation in Conditioning (3) use [the mixed product bound](products.md#2-mixed-products-with-a-structural-window). This applies directly to a full layer. For each fixed truncation take the sparse pair and one chosen witness exactly as there, removing equal centers by the same coincidence estimate and uniform integrability. This gives the required $`O_R(q^{-3})`$ bound independent of truncation, so the truncation can be removed.
4. All these inputs apply on any fixed finite union of fixed positive integral dilates of W, with internal or containing elections as in that argument. Indeed $`dv\in g[1,L]`$ implies $`v\in (g/(g,d))[1,L]`$, and the additive energy bound follows by the Fourier triangle inequality. They therefore give all the conditional laws of [Conditioning §2](../centered-rank-two/conditioning.md#2-changing-the-sparse-hypotheses), including their coefficient and fixed-level forms, and the first conditional moment on two columns. The uses of high pair heights there are through item 2 above.

5. Apply [Conditioning §§3–4](../centered-rank-two/conditioning.md#3-two-sparse-hits-and-a-structural-selection) using the mixed product bound on the selection and its complement. Comparison with the full observed window gives equality in the limiting law. The fixed-divisibility argument uses only the fixed dilates of item 4, and the application on selected lines uses the same approximations of winning on a line. A zero layer in horizontal dimension one has negligible selected mass since it lies on a grid of length $`O(N)`$.

## 3. The covering contradiction

Apply [the covering argument for grids](../near-linear-grid/README.md#3-the-covering-argument) with these inputs. The minimal prefix and every structural selection inherit absence of a positive grid. Close §1 applies to the prefix, giving the pair hypothesis for [the averaging lemma](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points). The slab argument gives the speed bound on all fixed enlargements of the finite presentations. The sparse count X and structural count T of separate winners have positive total almost surely in the limiting law, and their means $`m,t`$ have $`3/2\le m+t\le2`$. The dilation proof there gives $`m\ge1`$ via §2.

Use [the centered bound (2)](centered.md#1-the-two-assertions) on the sparse list, where $`m\le w\le2-t`$. It gives

```math
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le (2-t)^3-6(m-1)(2-m-t)
```

by taking k to infinity after passage to the limiting law. The line and displacement laws follow as in the cited proof since they use §2 above and the same structural position laws. Thus [the two-displacement certificates](../coupled-mass/counts.md#1-using-a-certificate) give $`t>5/9`$.

Finally use the [return-pair contradiction](../centered-rank-two/README.md#5-the-return-pair-contradiction) exactly as for grids. The mesh, last sparse departure and second endpoint arguments require the conditional line and mixed products from §2. The remaining structural estimates on independent triples and angular costs use only the same presentation and raw mean bounds. This contradicts the last display and proves the theorem.

## 4. Finite checks

Run the [checker](check.py) using Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The exact checks cover 389,504 inverse branches, 160,000 center congruences, 1,555,200 signed multiplier comparisons and 524,388 changes of center in a plane. These are finite checks of the stated identities and inequalities. The proof also uses the [earlier certificates](../near-linear-grid/README.md#4-finite-checks).
