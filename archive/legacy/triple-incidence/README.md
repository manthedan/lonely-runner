# Three independent hits in progression lattices

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For three returns from bounded-rank progressions, take an arbitrary subset of indices in each position. We prove a product formula for the returns on linearly independent columns, under a high pair condition. If the three positions come from one progression lattice, we also allow an arbitrary joint weight. The result describes positions and congruences of the three columns. It leaves open the conditional law given the whole lattice.

## 1. Presentations and triple counts

Use finitely many pairwise noncomparable presentations from [Bases §§1–2](../progressions/bases.md), with all speeds in each fixed enlarged window bounded by a fixed power of $`N`$ in absolute value. In a single factor the columns are

```math
(Bj,N(vt-n),k),\qquad v=aBj+h^Tk,\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

We use $`n`$ for the numerator, the negative of the original vertical index. Here $`d\ge1`$, $`\det B=1/N`$, the basis columns tend to zero, $`aB`$ and $`h`$ are integral, and the shortest nonzero relation $`aBj+h^Tk=0`$ has size $`\|(Bj,k)\|`$ tending to infinity. Time is uniform modulo $`N!`$.

Use three positions, each in a prescribed factor and fixed layer $`k`$. In each position take all $`j`$ in a fixed bounded window for $`Bj`$ with null boundary. Omit $`j=0`$ on layer zero. The resulting speeds are eventually nonzero and distinct within a position. Both signs are allowed. For each factor used in the triple let $`b`$ be its number of positions and $`s`$ the rank of their layer matrix. Require

```math
b-s\le d. \tag{1}
```

For instance $`d\ge3`$ always suffices. A single factor with $`d=2`$ suffices if at least one of its three layers is nonzero.

Write $`\widehat b=2.704189443196209\ldots`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples). For each two positions assume that apart from $`o(N^2)`$ ordered pairs,

```math
H(v,w)=\frac{\max(|v|,|w|)}{\gcd(v,w)}
  \ge N^{\widehat b-o(1)}. \tag{2}
```

The condition is on full windows. [The layer test](independent.md#2-layers-and-high-pairs) verifies it as soon as each layer contains at least one pair of the indicated high height, as happens for positive-density sublists satisfying the high-pair condition.

At each index in each position take a bounded scaled error interval $`I_j\subset[-R,R]`$ and a subset $`C_j`$ of numerator residues modulo a fixed $`q\ge1`$. All these choices may vary with $`N`$ and the position. Empty tests are allowed. A hit has $`N(vt-n)\in I_j`$ and $`n\bmod q\in C_j`$. Put

```math
m_i=\lim\frac1N\sum_{j\text{ in position }i}
|I_j|\frac{|C_j|}{q}.
```

Take subsequences with all limits in use. Call an ordered triple **independent** when in each factor its extended columns, including their layers, are linearly independent. This is automatic across different factors once independence is checked within each.

**Theorem.** In every joint limiting law retaining the indicated hits and ordinary frames, the expected number of independent triples of hits is

```math
m_1m_2m_3. \tag{3}
```

Equivalently insert a continuous compact cutoff in the ordinary frames, take the limit and then exhaust by increasing cutoffs. The assertion concerns that order of limits. Uncapped finite third moments could also contain a contribution escaping every compact set.

**Joint weights in one factor.** Suppose all three positions use one factor, allowing any fixed layers satisfying (1). Then for every fixed $`C`$ only $`o(N^3)`$ triples of indices admit any nonzero integer relation of height at most $`CN`$ among their speeds. Moreover for an arbitrary deterministic weight $`F_N(j_1,j_2,j_3)`$ of absolute value at most one, the weighted expectation in (3) is

```math
\lim\frac1{N^3}\sum_{j_1,j_2,j_3}
F_N(j_1,j_2,j_3)
\prod_{i=1}^3 |I_{j_i}|\frac{|C_{j_i}|}{q}.
\tag{4}
```

This includes arbitrary horizontal congruence conditions. Together the formulas for all fixed $`q`$ and bounded intervals identify the position and congruence measures by approximation.

## 2. Winners

Let $`S`$ consist of $`O(N)`$ distinct positive speeds in finitely many bounded windows on fixed layers. Each label has one assigned representation. Fixed common denominators in the indices are allowed as explained in [the proof](conclusion.md#3-elections). Assume

```math
\#\{(v,w)\in S^2:H(v,w)<N^{\widehat b-\eta_N}\}=o(N^2)
  \qquad\text{for some }\eta_N\to0.
```

Order the speeds by increasing size and at each rational center keep the least speed in $`S`$ having that center. Make all selections of sublists **after** this election. Take three counts of winning hits, on any sublists with any uniformly bounded scaled error intervals. Suppose (1) holds for each triple of layers in use.

**Corollary.** The expected number of independent triples, one winning hit from each count, equals the product of the three limiting means. In particular for a single centered winning count $`T`$ of limiting mean $`t_0`$, using three copies, the independent part of $`\mathbb E(T)_3`$ is exactly $`t_0^3`$. Every other triple of distinct winners in the limit belongs to a single factor and spans a plane there. The assertion partitions a count in the limiting law and places no finiteness requirement on its dependent part.

## 3. Proof map

1. [Independent columns](independent.md) gives the ordinary intensity and the high-pair test on entire layers. It also explains the estimates for a single fast speed and unequal pair gcds with fixed numerator residues.
2. [Relation heights](height.md) eliminates the central levels. In one factor a small integral matrix puts the three speeds and the relation coefficients into comparable ranges while preserving the size bounds on the lists.
3. [Narrow windows and elections](conclusion.md) tests near zero to show that almost all remaining triples have relation height growing faster than $`N`$. It finishes the counting argument by Fourier approximation, complements and a finite expansion of the election tests.

## 4. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_transform.py
python3 -IB check_windows.py
```

* [The matrix check](check_transform.py) treats 11,808 invertible matrices, 47,232 mixed triples, 141,696 normalized displacements and 7,035 complete or incomplete residue counts.
* [The window check](check_windows.py) compares 1,080 translated interval tests and 35,370 pair overlaps. It also checks 462 central triples in 98 narrow windows and 28,160 election tests.

The computations illustrate the finite identities. The limiting arguments are independent of them.
