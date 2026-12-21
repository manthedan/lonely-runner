# Nearly linear height beyond three quarters of the speed budget

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose at most $`3N/4`$ speeds cover almost all times at radius $`1/N`$. One can keep an almost cover whose largest speed, after removing a common factor, is at most $`N`$ times any prescribed divergent factor. We prove this with an absolute margin above three quarters, and a version that can use more speeds when many of their rational centers coincide.

## 1. The height reduction

For a list $`V=V_N`$ of at most $`N`$ distinct positive integers write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for every }v\in V),
```

where time is uniform and the norm denotes distance to the nearest integer. We call $`V`$ an almost cover if $`p_N(V)\to0`$ as $`N\to\infty`$. Use the original $`N`$ on sublists.

At each distinct center $`n/v`$ modulo one keep the interval of length $`2/(Nv)`$ for the **least** speed giving that center. That speed wins the center. Write $`\omega_v`$ for the fraction of centers won by $`v`$, and

```math
M_V(U)=\frac2N\sum_{v\in U}\omega_v,\qquad
M_V(V)\le2|V|/N.
```

These are sums of lengths, with the election always made in the full list.

**Theorem.** There is an absolute $`\eta>0`$ such that any almost cover with

```math
\limsup_N M_V(V)\le 3/2+2\eta
```

has the following property. For every $`T_N\to\infty`$ there are nonempty sublists $`V'\subseteq V`$ for all sufficiently large $`N`$ such that

```math
\boxed{\displaystyle p_N(V')\to0,\qquad
  \frac{\max V'}{\gcd(V')}\le NT_N.}
```

In particular this holds whenever $`\limsup |V|/N\le3/4+\eta`$. We obtain no numerical value of the extra margin.

Equivalently, at the stated mass bound, for every $`\epsilon>0`$ there exist constants $`C,\delta>0`$ such that for all sufficiently large $`N`$,

```math
M_V(V)\le3/2+2\eta,\quad p_N(V)<\delta
  \quad\Longrightarrow\quad
p_N(V\cap g[CN])<\epsilon\quad\text{for some integer }g\ge1.
```

Here $`g[CN]=\{gj:1\le j\le CN,\ j\in\mathbb N\}`$. Indeed failure would give counterexamples with $`C=j`$, $`\delta=1/j`$ and increasing $`N`$. Apply the theorem with $`T_N=j`$ and take $`g=\gcd(V')`$. Conversely one may let the required accuracy improve arbitrarily slowly, reducing $`\eta`$ if needed for the limsup formulation.

Removing a common factor preserves uncovered measure by invariance of uniform time under multiplication. Thus for lists using at most three quarters of the budget, to prove a uniform positive lower bound for the uncovered measure it suffices to consider heights bounded by $`NT_N`$ for **one** divergent sequence. This improves the [earlier reduction](../light-grid/README.md) at $`0.5759N`$. The positive lower bound at the reduced height remains open here. The theorem alone gives no new universal clearance constant.

## 2. The alternative when the linear grids leave a gap

Pass to a subsequence and [extract](decomposition.md) a partition $`V=S\sqcup W`$. The set $`S`$ can be approximated to within arbitrarily small fractions of $`N`$ by finitely many grids of lengths $`O(N)`$, with constants depending on the accuracy. In $`W`$ every such grid contains $`o(N)`$ labels. Put

```math
P=\lim p_N(S),\qquad q=1-P,\qquad
2\sigma=\lim M_V(S),\qquad m=\lim M_V(W).
```

Here $`2\sigma\ge q`$ even though the election is made before partitioning. We may delete labels of vanishing winning mass in $`W`$ so that its remaining pairs obey [the large reduced ratio condition](decomposition.md#3-preparing-the-remaining-centers).

If $`P>0`$ we prove

```math
m\ge1+P^2/2,\qquad
2\sigma+m\ge3/2+q^2/2. \tag{1}
```

Moreover the left side of the second inequality stays above $`3/2`$ by an absolute positive amount, including as $`P\to1`$.

The key step is to sample a nearby time missed by $`S`$. Its displacement is chosen using the lengths of the intervals retained on $`W`$. This allows the cost of the ends next to gaps to be subtracted even when the grid tests oscillate rapidly there. Only first moments of the remaining speeds are conditioned on the grids. Pair estimates are applied without conditioning.

## 3. Proof

* [Spans between successive centers](spans.md) gives the geometry and the integral for overlapping pairs. On its own it yields $`2\sigma+m\ge\sqrt2`$ if $`P>0`$.
* [Averaging at moving ends](averages.md) uses [independence of marked grids](../grid-independence/README.md) and [the outside first moment](../grid-remainder/README.md). It applies simultaneously to finitely many tests at arbitrarily shifted times.
* [A nearby missed time](anchor.md) uses these facts to show $`m-1\ge bP-b^2/2`$ for $`0<b\le m`$ when $`P>0`$. Taking $`b=P`$ gives (1).
* [Positive excess](excess.md) rules out equality in the case $`P=1`$, using second moments on adjacent short intervals.

To see uniformity, suppose there were examples of limiting decompositions with $`P>0`$ and $`2\sigma+m\to3/2`$. Then $`q\to0`$ and $`m\to3/2`$ by (1). From the $`j`$-th sequence choose one sufficiently large $`N`$ with the following properties, using the remaining elected intervals of $`W`$ after deletion.

1. The uncovered measure for these intervals alone is at most $`q+1/j`$. This follows by adding the probability of hitting $`S`$ to the uncovered measure for the combined system.
2. Their mass differs from $`m`$ by at most $`1/j`$.
3. At most $`N^2/j`$ ordered pairs of remaining labels have reduced height at most $`jN`$.

Choose the $`N`$'s increasing. These selected intervals alone form an almost cover with mass tending to $`3/2`$, gcd-dependent masks, distinct centers and the large reduced ratio condition. Apply [strictness at full uncovered probability](excess.md#4-strictness-at-full-uncovered-probability) with the grid part empty. The proof in that case uses only these hypotheses on the intervals. Indeed the grid miss indicator is identically one, so no conditional estimate is needed. This contradiction gives an absolute margin. Choose $`2\eta`$ strictly smaller than the margin.

It follows that under the theorem's mass bound we must have $`P=0`$. Now [the finite grid alternative](decomposition.md#4-if-the-grid-part-already-almost-covers) gives the required sublist. To pass back from subsequences, minimize the uncovered measure over all nonempty sublists meeting the height bound at each large $`N`$. The preceding argument on every subsequence gives a further subsequence on which this minimum tends to zero, proving the assertion.

## 4. Exact checks

The finite checks illustrate the geometric assignments and moment identities. They do not establish the limiting estimates. Run from this directory with Python 3.10 or later.

```sh
python3 -IB check_anchor.py
python3 -IB check_excess.py
```

[Reference displacements](check_anchor.py) checks assignments to overlapping intervals, the costs at both ends and the nearest successful sample. [Adjacent cells](check_excess.py) checks the second-moment accounting, the clipping integral and the mass bounds with exact arithmetic.
