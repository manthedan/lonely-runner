# Earlier ordinary centers and a common output

[Main results and proof index](README.md)

We prove [the second protocol](README.md#3-a-version-using-only-earlier-ordinary-centers). It is important here to specify exactly which time intervals are inspected.

## 1. Reindexing the entries

Fix a finite experiment of [Agreement](agreement.md) with deletion range $`[-D_1,D_1]`$, where $`D_1>D+L`$. For an eligible entry with $`n=dvu\in\mathbb Z`$, take

```math
k=\lceil n/d\rceil,\qquad j=dk-n\in\{0,\ldots,d-1\}.
```

This is a bijection between $`n\in\mathbb Z`$ and pairs $`k,j`$ in the indicated ranges. The ordinary center $`k/v`$ supplies

```math
s'=NB(T-k/v),\qquad
s=NB(T-u)=s'+N j/(d x),\qquad
r=-dk+j\bmod d^2.
```

Thus an entry of each original history is generated exactly by a detector of type (B). Use the shifted coordinate $`s`$ to group simultaneous entries, even if different ordinary times $`s'`$ gave them. Erase entries as in (A) before recording the aggregated marks. This reindexing only requires the individual speed at the detector and the prescribed intervals. The observer still sees just the resulting binned and capped histories.

All potential observation intervals in shifted coordinates have upper endpoints at most $`D`$. Split them at the deletion endpoints. For $`j=0`$ the coordinate is ordinary, so after deletion every retained observation interval lies below $`-D-L`$. For $`j\ne0`$,

```math
s'\le D-\frac{N}{d\max J}<-D-L
```

for all sufficiently large $`N`$, since $`d,J,D,L`$ are fixed. Consequently every observation that can be used by any decision is available by $`-D-L`$. The observer may compute its entire finite schedule at that time, without having to wait for the later offsets. No information about the witnessing speed is supplied in this calculation.

## 2. Reporting identical offsets

We refine the parameter choices of [Agreement §2](agreement.md#2-finite-decisions). The finite list of possible outputs should be the same for all observers, and on success they should choose the same element. To this end choose a rational mesh

```math
0<g<\min(1,\delta/b_1).
```

On $`\{S\le D_0\}`$ the distribution of $`S`$ has no atoms at deterministic points, since $`S`$ is an actual hit and the intensity has a Lebesgue time factor. There are only finitely many mesh points in $`[-D,D]`$. Thus choose $`\rho>0`$ smaller than $`g`$ and sufficiently small that

```math
\Pr\{S\le D_0,\ S\in \bigcup_{k\in\mathbb Z}[kg,kg+\rho]\}<\zeta.
```

For this $`\rho`$, obtain the provisional decisions of Agreement. Compute them from earlier ordinary centers as in §1. If the provisional decision is abstention, retain it. Otherwise replace the provisional $`q_i`$ by $`g\lfloor q_i/g\rfloor`$. On the desired event where $`S\le D_0`$ and all $`q_i\in(S-\rho,S)`$, except on the displayed set of probability below $`\zeta`$, every rounded value equals $`g\lfloor S/g\rfloor`$. This value is strictly below $`S`$ with error less than $`g<\delta/b_1`$. We may discard any provisional outcome giving an offset outside $`[-D,D]`$ since this cannot happen on that event. Equivalently start the provisional grid at $`-D_0-1`$ so rounding down by less than one stays in range.

The bound in [Agreement §3](agreement.md#3-returning-to-finite-lists) now passes to the finite lists with at most an extra $`\zeta`$ in failure probability. The tested event uses the rounded offsets and requires equality, a finite test on the decisions. The common witness in the limiting estimate still has $`x\in J_0`$, so its error bound survives passing to the original winner as before. The deterministic selection argument still works since $`8c-3\zeta-8\zeta/\epsilon>7c`$.

These are reports by time $`-D-L`$, with every successful target in $`[-D,D]`$. The advance is at least $`L`$ in the observation order. The unshifted ordinary intervals used in §1 can go arbitrarily far to the left as $`N`$ grows. No claim of bounded lookback in that coordinate is made.
