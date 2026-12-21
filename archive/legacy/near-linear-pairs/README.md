# Positive mass of pairs at near-linear height

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For every almost-covering sequence at reduced exponent $`4/3+o(1)`$, along a further subsequence a positive fraction of the ordered pairs have reduced height at most $`N^{1+o(1)}`$. A positive fraction of the labels there lie in a single rational enlargement of a linear grid. This follows from a triple estimate allowing the speeds to occupy subpower many near-linear grids without any mass on an individual grid.

## 1. Statement

Let $`N\to\infty`$ and $`V=V_N`$ be sets of at most N distinct positive integers. Use

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\{\|vt\|>1/N\text{ for all }v\in V\},\qquad
H(v,w)=\max(v,w)/(v,w)
```

with uniform t and $`(v,w)=\gcd(v,w)`$. Suppose

```math
\frac{\max V}{\gcd V}\le N^{4/3+o(1)},\qquad
p_N(V)=o(1).
```

**Theorem.** Every subsequence has a further subsequence on which there is a constant $`\delta>0`$ and a choice $`J_N=N^{1+o(1)}`$ with

```math
\#\{(v,w)\in V^2:H(v,w)\le J_N\}\ge\delta N^2.
```

After passage to a further subsequence there is a positive integer G depending on N with at least $`\delta' N`$ labels v satisfying

```math
\frac G{(G,v)}\le N^{o(1)},\qquad
  \frac vG\le N^{1+o(1)}
```

for some $`\delta'>0`$.

The positive constants may depend on the subsequence. The denominators $`G/(G,v)`$ are bounded individually, with no subpower bound asserted on their least common multiple. The statement does not imply a positive proportion on one integer grid of near-linear length, or settle the Lonely Runner Conjecture.

The proof uses [aggregation](aggregation.md) to combine the previously known estimates under a grid exclusion with new estimates for [products with a grid role](exterior.md). The new comparison uses a [trilinear estimate](trilinear.md) in both the main and shorter ranges, the latter in controlling [growing relations](growing.md). Its additional inputs are [scalar grid residuals](../scalar-grid/README.md) and [Fourier sampling](../grid-sampling/README.md).

## 2. Passing to the conditional laws

If the first assertion fails, pass to a subsequence separated in measure in the sense of [Aggregation](aggregation.md). Divide out the common gcd. The avoidance probability is unchanged by time dilation and every pair height is unchanged. No grid of length $`N^{1+o(1)}`$ can contain a positive proportion of the labels since all pairs inside have height at most the length.

Use [the conditional argument for grids](../near-linear-grid/README.md#2-conditional-moments-under-grid-exclusion), replacing grid exclusion throughout by separation in measure on both the sparse and the selected structural lists. Here are the needed inputs in this setting.

1. Separation in measure passes to sublists and finite unions of fixed integer dilates, since $`H(av,bw)\ge H(v,w)/(ab)`$ for positive integers $`a,b`$. The additive energy of such a union is still $`o(N^3)`$ when that of the original sparse list is, by the Fourier triangle inequality.
2. The [new aggregation estimates](aggregation.md#1-statement) now apply at each such list, giving the capped cubic with bound $`w^3/q^3`$ in the limit, the mixed estimate for a full layer, and the mixed estimates for selections and complements. As in the cited conditional argument they imply uniform integrability of the factorial pairs, the narrow-window bound for an extra observation, and the selected-layer upper bounds.

3. The sparse pair formula with fixed numerator residues in [Conditioning (2)](../centered-rank-two/conditioning.md#1-inputs-to-the-prime-argument) holds by [the weak pair formula](../poisson-rows/close.md#2-a-pair-estimate-with-fixed-residues), since $`H(v,w)/N\to\infty`$ in measure. Alternatively for every tolerance first discard at most that fraction of pairs so that $`H(v,w)\ge N^{1+c}`$ on the remainder for some fixed $`c>0`$. This is possible by diagonalization from separation in measure. Use the per-pair estimate in Conditioning on the latter, the $`O_K(N^{-2})`$ distinct-center bound on each exception, and send the tolerance to zero.
4. The simultaneous prime lifts require only $`H(v,w)/N\to\infty`$ in measure. The other uses of separation in the conditional proof are through the inputs just supplied. The sparse first- and second-order conditional identities on the lattice observations, their fixed-residue and two-column versions, and the selected structural products therefore follow by [Conditioning §§2–4](../centered-rank-two/conditioning.md#2-changing-the-sparse-hypotheses) with these substitutions. For selected structural products use the equality by full-layer comparison with the complement. No selected zero layer of horizontal dimension one can have positive density, by the exclusion of a positive fraction on linear grids.

## 3. Contradiction

Apply [the covering argument](../near-linear-grid/README.md#3-the-covering-argument) with §2 in place of its conditional estimates. The minimal prefix and every list in its progression decomposition inherit separation in measure. The exclusion of positive density on fixed linear grids and $`H(v,w)/N\to\infty`$ in measure give the averaging inputs there. Every fixed observation enlargement has the same height bound by the slab argument there, so the mixed estimates apply.

In particular with sparse and structural counts $`X,T`$ of means $`m,t`$ in the limiting law, that argument gives $`3/2\le m+t\le2`$ and $`m\ge1`$. Apply the second assertion of Aggregation to the sparse list of raw mean w, giving

```math
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le (2-t)^3-6(m-1)(2-m-t).
```

The same two-displacement certificates use this bound and the same six-count laws, which follow from §2 and the structural position laws as in the cited proof. Thus $`t>5/9`$. The return-pair contradiction there uses precisely these inputs, the mixed and line laws supplied in §2 and the structural estimates independent of pair heights. This proves the first assertion.

For the second assertion use the [maximal rational decomposition](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations) on the divided lists. The positive proportion of pairs gives at least one part of positive limiting size divided by N, with the claimed individual bounds at its step. Multiply this step by the original common gcd to return to the original labels. This proves the theorem.

## 4. Finite checks

Run the [checker](check.py) using Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The exact checks cover 262,144 bit products imposing six pair gcds, 302,052 divisions of grids, 383,742 endpoint equations, 253,125 intersections of translated progressions and 1,758,276 comparisons of cubic corrections. These are finite checks of the stated identities and inequalities. The proof also uses the [earlier certificates](../near-linear-grid/README.md#4-finite-checks).
