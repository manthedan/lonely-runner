# A majority below a speed cutoff

[Main results and proof index](README.md)

We use the following weighted form of [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628#page=3). It is [Polynomial height (11)](../polynomial-height/denominators.md#two-variance-bounds). Sum weighted interval indicators on the time circle about reduced fractions. At each reduced denominator $`q\ge1`$ use the same list of weights and radii at all its reduced numerators. The weights are nonnegative and sum to at most $`w`$ per center, and every radius is at most $`1/(2q)`$. If the resulting sum has integral $`M`$, its variance is

```math
O(wM+w^{1/2} M^{3/2}). \tag{1}
```

All sums may be finite. To recall the proof, for $`w>0`$ pick at most one radius per denominator with probabilities equal to the weights divided by $`w`$, independently across denominators. Use zero if none is chosen. The realized unweighted count has variance $`O(Z+Z^{3/2})`$ in time, where $`Z`$ is its integral, by the cited theorem. A finite choice can be extended beyond its largest denominator by a divergent tail. Since each chosen grid contributes at most one to the integral, $`\mathbb E Z=M/w`$ and $`\mathbb E Z^2\le(M/w)^2+M/w`$. Apply Cauchy–Schwarz to $`Z^{3/2}`$ and Jensen to the count centered at its realized integral, then restore the factor $`w`$.

**Lemma.** Suppose $`p_N(V)\to0`$ and at least $`(1/2+\epsilon)N`$ speeds lie in $`[1,B]`$, with $`\epsilon>0`$ fixed. Then for any $`R_N\to\infty`$ we have

```math
p_N(V\cap[1,R_N B])\to0.
```

**Proof.** Let $`J=J_N`$ be a positive integer tending to infinity sufficiently slowly that $`J^J\le R_N`$. Of the $`J`$ bands

```math
(J^k B,J^{k+1}B],\qquad 0\le k<J,
```

some band contains at most $`N/J`$ speeds. Remove them at cost at most $`2/J`$ in uncovered measure. Let the slow list be the speeds at most $`B'=J^k B`$ and the fast list those above $`JB'`$. Let $`F`$ be the set missed by the slow list. It has at most $`2NB'`$ boundary points.

Among the intervals of the fast list take the longest one at each distinct center. For a reduced fraction of denominator $`q`$ this interval has radius $`1/(Nv)`$ where $`v`$ is the least fast multiple of $`q`$, if present. Let $`M`$ be the sum of these interval lengths. Thus

```math
M\le 2\#\{\text{fast speeds}\}/N\le1-2\epsilon.
```

Set $`K=\min(\sqrt J,\sqrt N)`$. Enlarge each fast interval by a factor $`K`$ about its center and assign it weight $`1/K`$. The resulting count $`Y`$ has integral $`M`$ and by (1) has $`\|Y-M\|_2=o(1)`$, since $`qK/(Nv)\le K/N\le1/2`$.

Every original fast interval meeting $`F`$ enlarges to an interval contained in the $`2K/(NJB')`$-neighborhood $`F^+`$ of $`F`$. We have $`|F^+|\le |F|+O(K/J)`$. Thus the portion of $`F`$ covered by the original fast intervals has measure at most

```math
\int_{F^+}Y\le M |F|+o(1).
```

This portion has measure $`|F|-o(1)`$. Since $`M\le1-2\epsilon`$, the slow list alone almost covers. This gives the lemma.
