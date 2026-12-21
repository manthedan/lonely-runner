# LEM_CHART_JOININGS

[LEM_CHART_JOININGS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CHART_POSTERIOR, THM_ADELIC_ATLAS].** Use the full marked chart $`C`$ of [Atlas](THM_ADELIC_ATLAS.md) Steps 3–5 with step $`g=g_N`$, at arbitrary heights. Real and finite columns of its frame have coordinates

```math
(x,y)=(u/N,N(gut+n)),\qquad (J,W)=(u,n),\qquad u,n\in\mathbb Q.
```

All fixed rational columns in moving frames retain the horizontal marks. Use a countable generating family of indicator marks, including joint indicators on any fixed finite list of multiples. Write $`K=\widehat{\mathbb Z}`$. In the limit the ordinary frame $`A`$ is $`(A_\infty,A_f)\in SL_2(\mathbb R)\times SL_2(K)`$ up to simultaneous right multiplication by $`SL_2(\mathbb Z)`$, with Haar law. Denote by $`\bar A`$ its class after also identifying the changes $`A_p\mapsto\pm A_p`$ independently at each prime. This compact group quotient is standard Borel. The ordinary lattice is $`A_\infty\mathbb Z^2`$.

   The countable group of clocks

```math
t\longmapsto q t+\frac b g+\frac{s}{g N^2},
  \qquad q\in\mathbb Q_{>0},\quad b,s\in\mathbb Q, \tag{1}
```

acts in the limit by

```math
(x,y;J,W)\longmapsto (x,qy+sx;J,qW-bJ). \tag{2}
```

Indeed take $`n'=qn-bu`$. Marks travel unchanged. Applying (2) to the rational columns and taking those with integral finite entries recovers the new ordinary frame as in [Prime Joinings §1](../../archive/legacy/prime-joinings/README.md#1-lattice-data), transposing the convention and exchanging the two axes. The reindexing on local charts only uses finite congruences for fixed matrix changes. All fixed tests have a fixed integral period in $`t`$ before taking limits, as do their fixed clock transforms. Thus uniform sampling modulo $`N!`$ gives invariance. Real shears act continuously in the real frame and leave column marks unchanged on transported charts.

2. **Step 2 [uses 1]. Theorem.** Take any finite tuple of such marked chart laws, coupled invariantly under (2) with the same parameters on every chart. This need not be a coupling obtained from a common time before taking limits.
   * If two ordinary lattices are commensurable up to a scalar, their $`\bar A`$ are equal almost surely on that event.
   * If all $`\bar A`$ are pairwise distinct almost surely, the full marked charts are independent.
   * Every single marked law is ergodic for rational real shears alone.

3. **Step 3 [uses 1].** For two scalar-commensurable lattices there is a unique $`R\in GL_2^+(\mathbb Q)`$ up to positive rational rescaling with $`A'_\infty R=c A_\infty`$, $`c=\sqrt{\det R}>0`$. Choose $`\det R`$ a positive squarefree integer. This is measurable by enumeration. Put $`B_p=A'_p R A_p^{-1}`$. Independent basis choices do not change $`B_p`$. After common transformations (2) the reindexings have equal determinant $`1/q`$, so $`\det R`$ stays fixed and $`B_p`$ is conjugated by the finite two-by-two transformation in (2). Commensurability up to a scalar is invariant.

   Invariance under powers of $`q=p`$ at $`s=b=0`$ forces both off-diagonal entries of $`B_p`$ to vanish. Indeed a nonzero entry would have a valuation with a finite translation-invariant subprobability law on $`\mathbb Z`$ of positive mass. A single shear $`b=1`$ now forces the two diagonal entries to agree. Thus $`\det R`$ is a square over every $`\mathbb Q_p`$, hence one. Each $`B_p`$ is a local sign, and $`R`$ is everywhere integral of determinant one. This gives the first assertion.

4. **Step 4 [uses 1,3].** Distinct classes thus have unlinked ordinary lattices. Their ordinary frames are independent by [Slope Removal, Frames §§2–3](../../archive/legacy/slope-removal/frames.md#2-when-two-lattices-can-be-linked). Indeed transposition with the axes exchanged gives the shear and dilation used there. The proof only requires real shear invariance (extend from rationals by continuity), common rational dilation up to ordinary lattice commensurability, and no exceptional shear-periodic lattice, automatic by the Haar marginals. It applies conditionally on every positive real-shear invariant event once no shifted link occurs. In particular the product ordinary law is shear ergodic, also at every common congruence level.

5. **Step 5 [uses 1].** For each marked marginal adjoin the countably many approximating horizontal marks of [Grid Independence, §3](../../archive/legacy/grid-independence/separate.md#3-conditional-independence-on-one-grid) at every rational column. Use the original sequence and take further extractions for these decorations. For a primitive column with original horizontal index $`j`$, any finite group of predicates at rational multiples is a single arbitrary predicate on $`j`$ on a bounded patch. This is covered by the one-grid lemma there. Write $`\mathcal Z`$ for the ordinary frame and all the approximating marks. Given $`\mathcal Z`$, the marks on distinct rational lines are independent. The conditional means of indicators are limits of the approximating marks, in $`L^2`$ on compact patches. This decoration is itself equivariant for (2). Lift any joining to the decorations by sampling them independently conditional on the respective marked charts. Uniqueness of conditional distributions gives invariance.

   Each fixed finite family of approximating marks over the ordinary frame is a real-shear factor of a finite-stage homogeneous law, allowing also the inverse limit in the congruence level. This follows from [Nil Marks, Coefficients §§1–3](../../archive/legacy/nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice) and the simultaneous reduction as in [Shifted Diagonal, Transport §1](../../archive/legacy/shifted-diagonal/transport.md). Use two variables and no offsets. Formula (3) of Coefficients reads the marks in local charts, with arbitrarily deep fixed levels allowed for rational columns. Formula (2) there intertwines the real shear since the physical polynomial only uses the horizontal variable. At each stage and level the larger law is Haar on the quotient of

```math
G=SL_2(\mathbb R)\ltimes U
```

by the indicated semidirect lattice. The nilpotent Lie algebra and its lower central layers are sums of positive-degree homogeneous polynomial modules in two variables. Whenever needed, lift a joining of the factors to these larger laws by the same conditional sampling, now for real shears only. No identification of an auxiliary nil coordinate from the original marks is needed.

6. **Step 6 [uses 5].** Such a homogeneous law is real-shear ergodic. In a continuous unitary representation any vector fixed by lower shears is fixed by $`SL_2(\mathbb R)`$. Indeed multiply an upper shear of parameter $`\epsilon`$ on both sides by lower shears with parameters $`(d^{-1}-1)/\epsilon`$ on the left and $`(d-1)/\epsilon`$ on the right. The product tends to $`\operatorname{diag}(d,d^{-1})`$ for each $`d>0`$. Its action tends to the identity on the vector by unitarity. Conjugation by diagonals then gives invariance under upper shears by contraction.

   By writing points as $`(M,\pi(M)u)`$ in the notation of Coefficients, an invariant function therefore comes from a function of $`u`$ on the compact nilmanifold invariant under the principal congruence subgroup. Fourier-decompose in the last nonzero central layer of its lower central series. This torus acts by translations, with characters permuted by the congruence subgroup. Every nonzero character has infinite orbit. Otherwise a finite-index subgroup fixes it, hence so do both real shear groups by polynomiality on their integer multiples, impossible on the dual of a sum of positive-degree symmetric powers. Squared norms of components are summable and constant on orbits. Only the zero character remains. Quotient by this layer and repeat to obtain constants. This works also for the trivial nil group, and gives ergodicity on $`\mathcal Z`$ by approximation.

7. **Step 7 [uses 5,6].** The marked marginal itself is real-shear ergodic. A dense class after subtracting conditional expectations over $`\mathcal Z`$ consists of sums of products on compact charts with a centered factor on at least one marked line, the others using distinct lines, times bounded $`\mathcal Z`$-weights. Restrict to horizontal coordinates bounded away from zero at those positions, at arbitrarily small cost. The slopes $`y/x`$ then lie in bounded intervals. A sufficiently large real shear moves them to disjoint slopes, so the inner product of each such product with its translate is zero by conditional independence. Its averages along integer shears converge to zero in $`L^2`$ by expanding the square. An invariant function for rational shears therefore lies in $`\mathcal Z`$ and is constant by Step 6 and continuity there.

8. **Step 8 [uses 4–6].** For pairwise distinct classes the $`\mathcal Z_i`$ are jointly independent. Take finite stages in Step 5 and decompose a lifted joining into ergodic components for common real shear. By Steps 4 and 6 the respective one-factor projections and the simultaneous ordinary projection retain their full product or single Haar laws in almost every component. By [Ratner measure classification, Witte Morris, Corollary 1.3.7](https://arxiv.org/pdf/math/0310402#page=31), each such component is homogeneous on a connected subgroup orbit. The flow is unipotent on the Lie algebras by polynomial substitution. The subgroup projects onto every individual factor group and onto the whole product of the ordinary groups. Otherwise a projected orbit of smaller dimension has Haar measure zero.

   The subalgebra is the full product. Indeed each factor Lie algebra is perfect, since all its polynomial modules are spanned by the action of $`\mathfrak{sl}_2`$. Induct on the number of factors. For a subdirect product of the last Lie algebra and the product of the preceding ones, quotient by the ideals paired with zero on each side. The result is the graph of an isomorphism. If its common quotient is nonzero, killing the image of the last nil radical leaves a nonzero quotient since a nilpotent perfect algebra is zero. This further quotient is $`\mathfrak{sl}_2`$, killing the preceding nil radicals as well. The graph would impose a proper relation on the ordinary projections, impossible. This proves independence at finite stages, hence on passage to the factors.

9. **Step 9 [uses 4,5,8].** We spell out why [Grid Independence, Entropy Shifts §§2–5](../../archive/legacy/grid-independence/entropy-shifts.md#2-a-cut-at-high-primes) now applies in this abstract joining. Take compact local real chart weights at a fixed congruence level $`m`$, and horizontal indicators at primitive positions, grouping multiples on each line. Approximate bounded residue dependence by finite tests. Expand each indicator as conditional mean plus residual. All-mean terms factor by Step 8. To test a term with a residual choose one such position as target. All charts are active, with the same shifts $`b=mj/P`$ for $`0\le j<P`$. Cut to the target horizontal index being a unit at every prime of $`P`$ and each other position having a prime divisor in its own block. Here $`P`$ is a squarefree product of primes $`>R`$ with disjoint blocks of reciprocal sums between one and two, one for each other position and at least one block. By ordinary independence, the cut on the patches has probability bounded below given all fixed low levels and real frames. As in §2 there, its correlation with the fixed term is this probability times the expectation plus $`o(1)`$ by approximating its conditional expectation on ordinary data.

10. **Step 10 [uses 5,9].** At contributing shifts the target positions use distinct rational source lines, since $`J`$ is a unit at every prime of $`P`$ and the vertical changes are $`-bJ`$. They are independent given the target $`\mathcal Z`$, with the corresponding conditional means, by Step 5. The remaining factors have simultaneous records of entropy $`O_\epsilon(1+\log P+P/R)`$ to average error $`\epsilon`$ as in §4 there. In detail, the other ordinary frames can be restricted to compact patches and recorded to a fixed accuracy with residues modulo $`mP^3`$. A contributing rational basis change has denominator dividing $`P`$ and bounded entries. Thus the residue data check integrality and all cuts exactly, and real approximation suffices for the continuous chart weights by the compact support argument there. Each non-target physical column being read occurs at least $`p`$ times among the shifted ordinary lattices in the bounded window for some $`p>R`$, since $`p\mid J`$ permits shifts differing by $`m/p`$. Its horizontal readings agree at repeated occurrences by the reindexing in Step 1, also for the approximating marks of Step 5. The expected total number of ordinary window occurrences is $`O(P)`$ by the ordinary first moment. Recording quantized values at the distinct required columns therefore costs $`O_\epsilon(P/R)`$ in expectation. This count uses no independence between decorations of different charts.

   The conditional information inequality of §5 there bounds the absolute expectation with the cut by

```math
\epsilon+O_\epsilon\big(( (1+\log P)/P+1/R)^{1/2}\big).
```

First let $`R\to\infty`$, then $`\epsilon\downarrow0`$. By Step 9 the uncut term has zero expectation. The one-grid identity of Step 5 now gives independence on all marked tests, proving Step 2.
