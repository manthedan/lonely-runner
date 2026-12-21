# Harmonic estimates at decreasing levels

[Main results and proof index](README.md)

Use the notation of [Theorem 1](README.md#1-setting) and include all positive integers $`m\asymp_* L`$ allowed by the uniform size bounds in

```math
H(u)=\sum_m |F(mu)|.
```

Write $`Z=N h`$. We recall the argument from [absolute sums](../prime-multipliers/tests.md#1-counting-the-large-values) with the cutoff reduced by $`R`$.

## 1. Weak square estimate

Take any common lower cutoff $`\lambda\asymp_*1/R`$. We have

```math
\int_{H\ge\lambda} H^2\lesssim L/N. \tag{6}
```

Indeed split into dyadic levels $`H\asymp H_0`$ there. On at least a subpower fraction of the measure of such a level there are $`\asymp_*\ell`$ multipliers per angle with $`|F(mu)|\asymp 1/B_0`$ and $`\ell/B_0\gtrsim H_0`$. This follows by dyadic selection on amplitudes above $`N^{-3}`$ and on the contributing count, since the smaller amplitudes are negligible. In particular $`B_0\lesssim R\ell`$ and $`1\le\ell\lesssim L`$.

By the Sobolev estimate in the cited argument the large cells of $`F`$ in the partition at resolution $`Z`$ number at most $`\lesssim hB_0^2`$. Use the midpoints of all cells of width comparable to $`1/(ZL)`$ meeting the retained set. Multiplying them by the corresponding labels puts them in the large cells or in a subpower number of neighboring cells. As in the cited proof, [centered projection](../dense-completion/completion.md#1-a-centered-estimate) bounds the number $`J`$ of midpoints by

```math
J\ell\lesssim J h B_0^2 L/Z + L\sqrt{J h B_0^2}.
```

The first term is absorbed by $`R^2 L^2/N`$ saving a power, so

```math
J\lesssim hL^2 B_0^2/\ell^2
  \lesssim h L^2/H_0^2. \tag{7}
```

Divide by $`ZL`$ and sum over the levels to obtain (6).

## 2. Saturation on an assignment-free set

Put

```math
N_*=N/R^2,\qquad h_*=h R^2,\qquad K_*=h_* L^2=h(P/A)^2,
  \qquad X_*=Z L.
```

Suppose a measurable set $`U`$ has measure $`\asymp_* K_*/X_*`$ and satisfies [the assignment bound](../prime-multipliers/assignment.md) at these last two scales. Suppose a subcollection of the multipliers in $`H`$, possibly depending measurably on $`u`$, has absolute sum $`\gtrsim1/R`$ on $`U`$.

On a retained subset of measure $`\gtrsim K_*/X_*`$ take $`\ell,B_0`$ as above using just the indicated multipliers. By (7) and the measure lower bound,

```math
B_0\asymp_* R\ell,\qquad J\asymp_*K_*.
```

Keep $`\gtrsim K_*`$ midpoints whose cells contain $`\gtrsim1/X_*`$ measure of this subset. They inherit the discrete assignment bound since any family of assigning arcs covers their cells on increasing all radii by a fixed factor. Each has $`\gtrsim\ell`$ labels to at most $`\lesssim h_*\ell^2`$ cells, including the neighboring cells as above.

Apply [Dense Completion Lemma 1](../dense-completion/README.md#1-a-graph-lemma) with the base parameter $`N_*`$, height ratio $`h_*`$ and multiplier scale $`L`$. Indeed $`N_*`$ grows by a fixed power and so does $`h_*`$. We have $`Z=N_* h_*`$, and

```math
[L^3/N_*]=3\alpha-d-2a-1\le0.
```

The lemma yields $`\ell\lesssim1`$. In particular on this retained subset at least one indicated multiplier gives $`|F(mu)|\asymp_*1/R`$. All lower bounds can depend on the original data sequence.

In applying (3) we may throughout drop any collection of terms of the inner sum contributing less than $`\lambda`$ at each $`(p,t)`$, choosing $`\lambda`$ sufficiently small up to subpowers. Indeed the [raw tail bound](../raw-center-tail/tail.md#1-statement) gives $`|S|\lesssim P/(N A^3)`$, since the unnormalized threshold is $`\gtrsim NA/P`$ compared with mean $`O(BN/P)`$. Thus the dropped contribution to (3) is $`\lesssim (P/N)R\lambda`$. In particular when testing $`I\gtrsim P/N`$ we can keep just incidences with $`H(pt)\ge\lambda`$, taking $`\lambda\asymp_*1/R`$ small enough to retain half the lower bound.
