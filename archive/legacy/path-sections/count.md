# Counting the sections

[Main results and proof index](README.md)

Use the regularized systems of [Right §3](right.md#3-keeping-the-ordinary-sizes), with

```math
1/3\le\beta\le.34,\qquad
E=3\beta-1,\qquad b=\min(t,E/4).
```

Take limits of exponents on subsequences. We prove the last assertion of (2).

## 1. Projected paths

For fixed chosen original bins $`y`$ and auxiliary labels $`r`$ use the counts $`d_{y,r}`$ in [Path Repetitions §3](../path-repetitions/alternative.md#3-controlling-overlaps-of-endpoint-labels). We have the slightly stronger bound

```math
\sum_{y,r}d_{y,r}^2\lesssim RP^{3+E/4}.
```

Indeed if the sum had exponent $`\log_P R+3+e`$ up to a vanishing error, with $`e>E/4`$, the reversed system argument for (A2) gives

```math
G\ge4-2\beta-k+4e>3+\beta-k.
```

Thus the same strict comparison as in (A2) holds. Its restoration, stopping at the class size contradiction, only needs $`e>0`$ after this comparison. This argument uses the original rows and bins, independently of the deletion of right vertices in (9).

Write $`N(x,x')`$ for the number of original four-step paths at original endpoints $`x,x'`$, as there. Count a pair of lifted endpoints with its system, calling this an indexed pair. Then

```math
\sum_{\text{indexed pairs}} N(x,x')
  \lesssim KP^{6+b}. \tag{10}
```

In fact for $`b=E/4`$ this follows from (A3) and the index count in [§4 there](../path-repetitions/alternative.md#4-a-reduced-family-of-planes) using the improved estimate above.
For the other bound the number of indexed pairs over $`x,x'`$ is $`\lesssim P^{2+t}`$ since there are $`\lesssim\ell`$ common first labels $`r`$, $`\lesssim P`$ choices of $`p`$, and $`\lesssim P^t`$ choices of a second row at each endpoint. The sum of $`N`$ without indices is $`\lesssim K P^4`$ as in the same proof.

## 2. One scale of records

The number of paths in our systems is at least

```math
\gtrsim RP^3 P^{j+2\rho}
\gtrsim KP^{6-2\beta}. \tag{11}
```

Indeed count from one edge using the regularized degrees and the fixed-label bounds, requiring four distinct labels. Each path gives a record $`(A,B,C)`$ in the sense of [Path Repetitions §2](../path-repetitions/alternative.md#2-excluding-a-single-plane-per-pair). At a fixed indexed pair one record has subpower multiplicity. Discard indexed pairs with at least one thousandth of their records in some real plane, as in the proof of (8). Also discard indexed pairs with fewer than a sufficiently small subpower fraction of $`P^G`$ records, using the bound on the number of endpoint pairs per system. Select a dyadic band of record sizes $`\asymp_* P^s`$ retaining the path exponent. Thus

```math
4-2\beta-k\le G\le s\le u=3+\beta-k,\qquad
u-s\le E.
```

By (10)–(11) there are still enough indexed pairs to retain (11) when imposing

```math
N(x,x')\lesssim P^m,\qquad m=s+2\beta+b.
```

Indeed at least $`\gtrsim KP^{6-2\beta-s}`$ indexed pairs occur before this cut, so take a sufficiently large subpower multiplier on the mean upper bound in (10).

## 3. The upper bound by sublattices

At fixed original endpoints $`x,x'`$ use the projected records from [Path Repetitions §4](../path-repetitions/alternative.md#4-a-reduced-family-of-planes). Thus each indexed pair gives the records

```math
(A,B,pC-Ad+Bd'),
```

with the two endpoint digits $`d,d'`$ and a single linear congruence modulo $`p`$. The real transformation on triples is invertible. Across the indexed pairs at these endpoints there are $`\lesssim P^m`$ projected records by the bound on $`N`$. They are primitive and pairwise nonproportional when counted without repetitions. The common box has volume $`\lesssim P^6/X\lesssim P^{1+u}`$.

Take one indexed pair for each distinct sublattice. Theorem 1 applies since

```math
0\le u-s\le .02,\qquad s\ge4-2\beta-k\ge .32,
  \qquad m-s=2\beta+b\le .685<\min(1,5s/2).
```

Consequently there are at most $`\lesssim P^{2m+\max(1,u)-3s}`$ sublattices. For each sublattice there are $`\lesssim P^u`$ records in all by triangulation, since they span three real dimensions. We now count all indexed paths over this sublattice.

The sublattice determines $`p`$ and the two digits modulo $`p`$. At a fixed projected record the four ordered path labels follow up to subpowers by factoring $`A,B`$. There are only subpower many projected paths with these data. Indeed the endpoint lifts are fixed up to an error $`\lesssim1/T`$, and the two distinct labels at the middle fix its lift to this precision by coprimality, as in the [path equivalence proof](../path-repetitions/README.md#2-the-graph). The original middle row follows up to subpowers by spacing. Now the final assertion of [Right §3](right.md#3-keeping-the-ordinary-sizes) gives $`\lesssim P^z`$ choices of $`r`$. At a fixed $`r`$ there is subpower multiplicity in this count, by the local estimates in the same path equivalence proof.

Hence (11) implies

```math
\begin{aligned}
  k+6-2\beta
  &\le 2k+2m+\max(1,u)-3s+u+z\\
  &\le 2k+5\beta+2b+\max(1,u)+E-2t.
\end{aligned}
```

That is,

```math
k+\max(1,u)\ge7-10\beta+(2t-E/2)_+.
```

If $`u\ge1`$ this would require $`3+\beta\ge7-10\beta`$, impossible for $`\beta\le.34`$. Substituting the other branch gives (2).
