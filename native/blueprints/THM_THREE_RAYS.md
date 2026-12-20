# [THM_THREE_RAYS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [uses OBJ_PROFINITE_LIMIT]. For a countable family of unary bits $`a_N(n)`$ on integer inputs write $`\bar a(x,r)`$ for subsequential limits of $`a_N(n)`$ on $`(n/N,n)\in\mathbb R\times G`$, $`G=\widehat{\mathbb Z}`$, with weight $`1/N`$. Pass to further subsequences below. Fix pairwise nonparallel integral forms $`L_1,L_2,L_3`$ on $`\mathbb Z^2`$. In a bounded open input region with primitive profinite data $`(r,s)`$ and any open cylinder restrictions, suppose all but $`o(N^2)`$ primitive integer inputs satisfy $`\prod_i a_{i,N}(L_i)=0`$. Then almost everywhere in that region and those data

```math
\min_i \bar a_i(L_i)=0\quad\text{or}\quad \sum_i \bar a_i(L_i)\le1. \tag{A}
```

Taking $`a_i`$ as simultaneous misses of all eligible multiples on each of three primitive rays, the active probabilities therefore include a 1 or have sum at least 2. A fourth ray with zero active probability can be omitted.

Step 2 [uses 1]. For every fixed integer $`D\ge1`$ and $`j>4D`$, retain all frequencies on the mesh $`1/(jN)`$ with

```math
N^{-1}|\sum_{|n|\le DN}a_N(n)e(n\theta)|\ge1/j,\qquad e(t)=e^{2\pi i t}.
```

There are $`O_D(j^3)`$ by Parseval, so enumerate sequences, padding with zeros. For every finite rational combination of the enumerated sequences and a rational constant pass diagonally so $`N`$ times its distance to the nearest integer tends to infinity or the signed scaled difference converges. Use representatives in $`[0,1)`$ before rational combinations. Greedily retain generators $`\theta_{i,N}`$ with no relation of the second kind modulo previous generators, clearing denominators. Every enumerated mode is now

```math
b+\sum q_i\theta_{i,N}+\lambda/N+o(1/N)\pmod1,\qquad b,q_i\in\mathbb Q.
```

Indeed dividing a relation leaves finitely many choices of rational branch, fixed by subsequencing.

Step 3 [uses 2]. Put $`K=\operatorname{Hom}(\bigoplus_i\mathbb Q,\mathbb T)`$ with compact product topology, a connected inverse limit of tori using finitely generated free subgroups. Nonzero rational multiplication is an automorphism. The additive maps

```math
j_N(n)=(n/N,n,(q\mapsto n\sum_i q_i\theta_{i,N}\bmod1))
```

with counting weight $`1/N`$ converge in distribution on bounded real intervals to Lebesgue times Haar on $`G\times K`$. Use characters and geometric sums by independence in Step 2. Take further subsequences to get density limits $`a^*`$ on these coordinates for all bits by domination. Their $`K`$-means are the given $`\bar a`$.

Step 4 [uses 2–3]. Approximate $`a^*`$ on $`|x|\le D`$ by continuous $`0\le g\le1`$ within $`\epsilon`$ in $`L^1`$. For $`a_N-g\circ j_N`$ the supremum over all frequencies of the normalized transform of Step 2 has limsup at most $`2\epsilon`$. Otherwise pass to a subsequence with a witnessing frequency at which one term exceeds $`\epsilon`$. For the bit, round to a mesh in Step 2 with $`j`$ fixed sufficiently large, costing $`O_D(1/j)`$. For $`g`$, approximate uniformly by finitely many characters times smooth real coefficients. A large term requires cancellation of its frequency to $`O(1/N)`$ by summation by parts. In either case the witness has the representation at the end of Step 2 after another subsequence. Now Step 3 evaluates the discrepancy against that character times $`e(\lambda x)`$, bounded by $`\epsilon`$ in the limit.

Step 5 [uses 3–4]. On each real rectangle compactly inside the region, the normalized triple count tends to the integral of the three $`a_i^*`$ pulled back by the forms on two independent extended inputs, with the stated real and profinite restrictions. Such rectangles suffice by countable exhaustion. Cut primitivity at $`p\le P`$, costing $`O(1/P)+o(1)`$ by summing common divisors on the integer box, with the origin dropped. Approximate the real rectangle in the first two form coordinates by finite unions of boxes at arbitrary small cost by nonsingularity. Choose $`D`$ enclosing all outputs there.

Step 6 [uses 5 setup]. In form coordinates impose one relation $`\sum c_i n_i=0`$ with integral $`c_i\ne0`$ and finitely many residue specifications on the outputs. Indeed the inverse on the first two forms has denominator dividing their determinant, so residues modulo that determinant times the input modulus suffice. Replace each bit by $`g\circ j_N`$. Residue restrictions preserve the Step 4 bound by Fourier expansion, and individual real intervals do too up to arbitrarily small loss by approximation with a fixed trigonometric polynomial in $`n/N`$ and boundedness of the factors. For a single replacement integrate the product of three unnormalized transforms at $`c_i t`$ on $`\mathbb T`$. Bound one by Step 4 and the other two by $`O_D(\sqrt N)`$ in $`L^2`$ by Parseval. Thus the normalized error vanishes with $`\epsilon`$ at fixed outer cuts. For continuous factors apply Step 3 on both inputs. Their approximations then cost $`O(\epsilon)`$ in the limit by bounded pushforward densities for nonzero forms. Undo the cuts, proving Step 5.

Step 7 [uses 5–6]. By nonnegativity, conditionally on almost every admissible real and profinite input the product vanishes for Haar-almost all inputs on $`K^2`$. The first two forms are independent Haar there by rational invertibility, and multiplying them by nonzero rationals makes the third their sum. Write $`A,B,C`$ for the positivity sets after these changes. If all have positive measure, $`\mu(A)+\mu(B)+\mu(C)\le1`$ by Step 8. Each $`\bar a_i`$ is bounded by the corresponding measure. This proves (A), since a zero measure set gives zero mean.

Step 8 [connected sumset bound]. The open positivity set $`U`$ of $`1_A*1_B`$ is disjoint from $`C`$ up to null sets. Along a common sequence of symmetric shrinking neighborhoods of zero, relative densities in translates tend to one almost everywhere on $`A`$ and $`B`$ respectively, by translation continuity in $`L^1`$ then subsequencing. Every sum of these density points belongs to $`U`$ by intersection. It suffices by inner regularity to show that two nonempty compact sets $`D,E`$ of positive measure with $`D+E\subset U`$ have $`\mu(D)+\mu(E)\le\mu(U)`$ when $`\mu(U)<1`$.

Step 9 [uses 8 setup]. Among nonempty compact pairs whose sum lies in the fixed compact $`D+E`$, maximize the sum of measures, then the first measure, by compactness in Hausdorff distance and upper semicontinuity. If the bound fails, for the maximizing pair $`D',E'`$ both measures are positive and strictly below one since each translate lies in $`U`$. Choose $`t`$ with

```math
0<\mu(E'\cap(D'-t))<\mu(E').
```

The intersection measure is continuous on connected $`K`$ with mean $`\mu(D')\mu(E')`$. Now $`D'\cup(E'+t)`$ and $`E'\cap(D'-t)`$ have sumset contained in $`D'+E'`$, unchanged total measure and larger first measure. This contradiction finishes the proof.

Step 10 [finite diagnostic]. The oracle tests 17,148 pairs on prime cycles of orders through seven. Among 6,925 admitting a positive third color, 3,837 attain sum of densities $`1+1/p`$, illustrating the finite-component loss if Step 3 omits rational residues.
