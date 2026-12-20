# THM_GRID_IDEAL

[THM_GRID_IDEAL](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_GRID_IDEAL].** For an integral $`m\times n`$ matrix $`V`$ of nonzero rows and shifts $`c_i\in\mathbb R`$, write

```math
B_\delta(V,c)=\{b\ge1:\ \text{no }X\in b^{-1}\mathbb Z^n
\text{ has }\|v_iX+c_i\|\ge\delta\ \forall i\}.
```

This is closed under divisors. For full row rank and $`0<\delta\le1/3`$ it is finite. Indeed one can realize all phases $`1/2`$ over the reals and then round on every sufficiently fine grid. It contains 1 at zero shifts when the row list is nonempty.

Fix $`0<\delta\le1/3`$ and $`h\ge2`$. **Every finite divisor-closed set containing 1** occurs as $`B_\delta(V,0)`$ for a full row rank matrix for which each subset of at most $`h`$ rows extends to an integral basis of $`\mathbb Z^n`$. Thus even perfect simultaneous solvability on every such sublist at every denominator $`\ge2`$ places no restriction on this finite set. The number of rows per maximal element can be bounded in terms of $`h,\delta`$ alone.

**Step 2 [parameters].** Put

```math
K=\lceil4/\delta\rceil,\quad L=\lceil\log_2(2hK)\rceil,\quad
r=64hL,\qquad m=16KrL.
```

Then $`L\ge5`$, $`Kr\le2^{3L}`$ and $`m\le2^{4L}`$ since $`5+\log_2 L\le 2L`$ and $`9+2\log_2 L\le3L`$. We construct a common $`m\times r`$ matrix $`U`$ with entries in $`\{-1,0,1\}`$.

**Step 3 [uses 2].** Draw entries independently as differences of two independent fair bits. For fixed $`x\in\mathbb T^r`$ the probability one row satisfies $`\|u x\|\le1/K`$ is at least $`1/K`$. Partition the circle into $`K`$ equal cells and use the probability that two independent random binary subset sums of the coordinates land in the same cell. Thus except with probability

```math
(Kr)^r (1-1/K)^m\le 2^{3rL-m/K}<1/8
```

there is a suitable row for every point of the grid with denominator $`Kr`$. Rounding coordinates shows

```math
\forall x\in\mathbb T^r,\quad
\min_i\|u_i x\|\le2/K<\delta.
```

**Step 4 [uses 2].** In any $`a\times 2b`$ matrix with this entry law, $`a\le b`$, the chance the rows fail independence modulo **some** prime is at most

```math
(1+a^2)2^{a-b}.
```

For a fixed prime and a block of $`b`$ columns expose rows in order. Given $`j`$ independent predecessors, membership in their span fixes $`b-j`$ coordinates after revealing $`j`$ pivot entries. Each residue atom has probability at most $`1/2`$, giving total failure probability $`\le 2^{a-b}`$. Apply this to the first block at 2. On success fix an odd determinant of size $`a`$ there. Its absolute value is at most $`a!`$, with at most $`a^2`$ distinct prime factors. Test only those primes on the independent second block.

**Step 5 [uses 2–4].** Apply Step 4 to every $`h`$ rows of $`U`$ and to $`U^\top`$. The sum of failure bounds is

```math
\le m^h(1+h^2)2^{h-r/2}+(1+r^2)2^{r-m/2}<1/4
```

by Step 2 and $`1+a^2\le2^{2a}`$. Fix a choice also satisfying Step 3. Over every prime field $`U`$ has rank $`r`$ and each subset of at most $`h`$ rows has full row rank. By Smith normal form this last condition is equivalent to extension to an integral basis.

**Step 6 [uses 3,5].** For each maximal element $`G`$ under divisibility take the block

```math
V_G=[U\mid G I_m].
```

Its column lattice contains $`G\mathbb Z^m`$ and its invariant factors are $`r`$ ones followed by $`m-r`$ copies of $`G`$ since $`U`$ has primitive column lattice. The row condition persists. A denominator dividing $`G`$ kills all the last coordinates, so Step 3 prevents clearance. Otherwise those coordinates alone realize independently all multiples of $`1/b'`$ where $`b'=b/(b,G)\ge2`$. Taking $`\lfloor b'/2\rfloor/b'`$ gives clearance at least $`1/3`$. The direct sum over the maximal elements proves Step 1 since good denominators intersect and the row condition persists on disjoint supports.

**Step 7 [uses THM_AFFINE_DEPTH, OBJ_DIGIT_RANK].** For any odd prime $`p`$ set $`D=(p+1)/(2p^2)`$ and $`R=2p-24\lceil\sqrt p\rceil`$. Take a matrix $`V`$ as in Step 1, now allowing row dependencies and arbitrary real shifts. Suppose at most $`p-1`$ rows per rational direction and $`m-\operatorname{rank}_{\mathbb Q} V\le R`$. Let $`r(e)`$ be the number of nonzero Smith factors of valuation at most $`e`$ and put

```math
e_*=\min\{e\in\mathbb Z_{\ge0}:m-r(e)\le R\}.
```

For $`s`$ the maximum valuation of a row or nonzero pair wedge as in [Affine Depth](THM_AFFINE_DEPTH.md),

```math
p^{e_*+s+4}\notin B_D(V,c).
```

**Step 8 [uses 7].** Take integral unimodular $`P,Q`$ with $`PVQ`$ in Smith form. In $`VQ`$ divide each column corresponding to a nonzero Smith factor of valuation $`a`$ by $`p^{\min(a,e_*)}`$. This produces integral rows of rank $`r(e_*)`$ modulo $`p`$, as seen by multiplying by $`P`$. All rational parallelisms persist. The unimodular column transformation preserves the valuations of rows and wedges, and the divisions do not increase them. Apply THM_AFFINE_DEPTH with the original shifts to these rows and undo the column change on the witness, costing at most $`e_*`$ additional digits.

**Step 9 [uses 5–8].** The coefficient one of $`e_*`$ is sharp even with $`s=0`$ and every at most $`h`$ rows extending to a basis, for any prescribed $`h\ge2`$. Take $`p`$ with $`R\ge0`$, $`\delta=D`$, $`G=p^M`$ and the single block of Step 6. Here $`m-r>R`$, $`e_*=M`$, $`s=0`$ and the exact first good depth is $`M+1`$. For contrast the coefficient one of $`s`$ is sharp with $`e_*=0`$ by THM_AFFINE_DEPTH Step 7. No sharp additive constant is asserted.

**Step 10 [sparse alternative, uses 6].** The realization in Step 1 can instead have at most three nonzero entries per row. Take any simple graph of girth above $`h`$ and chromatic number above $`k=\lceil1/\delta\rceil`$. Use signed edge incidence rows for $`U`$. Partitioning the circle into $`k`$ half-open equal cells shows some edge has difference strictly below $`\delta`$. Any $`h`$ edges form a forest and their rows have a unit minor by successive deletion of leaves. This suffices in Step 6.

For existence, on $`n`$ vertices sample edges independently with probability $`n^{-1+1/(2h)}`$. Expected cycles of length at most $`h`$ are $`O_h(\sqrt n)`$. Independent sets of size $`a=\lceil n/(2k)\rceil`$ have expected count at most $`2^n\exp(-n^{-1+1/(2h)}a(a-1)/2)=o(1)`$. For large $`n`$ take a realization with fewer than $`n/2`$ short cycles and no such independent set. Delete one vertex per short cycle.

**Step 11 [checks].** The exact replay checks 35 size bounds, ternary determinant probabilities on 19,683 blocks, 120 independent triples on a blocking quadric modulo three, 1,140 forests and 59,049 normalized three-colorings of the Mycielski graph of a five-cycle. The hidden coordinates are checked on 360 denominator pairs giving all 252 nonempty divisor ideals inside $`[1,12]`$.
