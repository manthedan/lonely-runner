# THM_WINNING_BAND

[THM_WINNING_BAND](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_WINNING_BAND]. Write $`\lesssim`$ for $`N^{o(1)}`$ losses. Use at most $`N`$ distinct positive integer labels per role, of height $`\le N^{C}`$ with fixed $`C`$. Assume additive energy $`o(N^3)`$ on at least one role. At a hit $`N(vt-n)\in I_v\subset[-R,R]`$ use a mark $`p_v((v,n))\in[0,1]`$ nonincreasing under divisibility, with interval and mark allowed to vary by label and role, $`R`$ fixed. Let $`\pi`$ use the product of the single masses

```math
m_v=\frac{|I_v|}{N}\mathbb E_{n\bmod v}p_v((v,n)).
```

Use nonnegative measurable periodic triple scores at most the product of marks, zero on missing hits, requiring distinct centers in a common lift and
$`H_{\min}>N^{1+\epsilon}`$ for fixed $`\epsilon>0`$, where $`H(v,w)=\max(v,w)/(v,w)`$. Require uniformly integrable total and fixed pointwise cap on the sum over completions of every pair of labels in prescribed positions. Write $`\mu`$ for expected scores.

Step 2 [uses Step 1]. Suppose on a union of subpower many disjoint Cartesian products we have $`\mu>\pi+\eta`$ for fixed $`\eta>0`$. On a subsequence there are fixed $`11/8<a<b<2.702`$ and a family of label triples with $`\mu>\pi+\eta'`$ for some fixed $`\eta'>0`$, on which uniformly

```math
N^a\le H_{\min}\le H_{\max}\le D\le N^b,\qquad D/H_{\min}\lesssim1,
  \qquad D=\max_i v_i/\gcd(v_1,v_2,v_3).
```

The new family need not be Cartesian. Thus scores omitting this entire intermediate range, even with its comparisons imposed up to arbitrarily small fixed powers, obey the product bound. The intervals need not be centered, and the masses retain the original marks.

Step 3 [uses THM_WINNING_PARTS_INPUT]. By [Tagged Grid, Partitions §1](../../archive/legacy/tagged-grid/planes.md#1-partition-statement) retain at least $`\eta/2`$ excess on disjoint products with the O or G exclusions. In particular no centered integral progression of rank at most two of volume $`\le N^{1+\kappa}`$ contains $`\ge N^{1-\kappa}`$ labels of each of the three sublists, with one fixed $`\kappa>0`$ throughout.

Step 4 [uses THM_WINNING_PARTS_INPUT, Step 3]. Apply the preliminary cuts of [Blocks §1](../../archive/legacy/tagged-grid/blocks.md#1-the-estimate-for-exact-blocks). Round outwards at fixed mesh and enlarge marks to

```math
p'_v(n)=p_v((n,d_v)),\qquad d_v=(v,D_N),\qquad D_N\lesssim1.
```

Take the mesh small enough that the product charge $`\pi'`$ increases in total by at most $`\eta/16`$ eventually. Removed triples cost at most their own $`\pi'`$-mass plus $`o(1)`$ together. The remaining subpower many disjoint blocks specify dyadic speed bands and exact pair gcds. The two largest speeds are comparable up to subpowers, the pair gcds are at most subpower times the triple gcd, and $`D_*/2<D\le D_*`$ with $`D_*`$ the largest band endpoint divided by the triple gcd. Hence $`D/H_{\min}\lesssim1`$.

Step 5 [uses THM_WINNING_PARTS_INPUT, Step 4]. Fix $`2.70<B<b<2.702`$ with $`B`$ above the threshold of Step 8. For some $`11/8<A<B`$, the blocks with $`D_*\le N^A`$ cost at most their own $`\pi'`$-mass plus $`\eta/16`$ eventually. Otherwise along a diagonal $`A\downarrow11/8`$ these selected blocks contradict Tagged Grid Proposition 3. All exclusions and caps survive this selection.

Step 6 [uses Step 4]. On the blocks with $`D_*>N^B`$, let $`\lambda`$ be the shortest sup norm of a nonzero integral relation of the three speeds. We first charge the labels with $`\lambda>(C_\rho+1) N D_N`$ for fixed small $`\rho>0`$ and a sufficiently large fixed $`C_\rho`$. In $`v t/d_v`$ use one interval per residue modulo $`d_v`$ for the enlarged hit test. Enlarge each end by $`\rho/(Nd_v)`$, convolve with the Fejér kernel of order $`\lceil C_\rho Nd_v\rceil`$, and divide by $`1-\rho`$. This majorizes the indicator since the kernel mass outside that distance is at most $`\rho`$, by the geometric sum. Sum with the nonnegative weights $`p'_v`$. Its integral is $`m'_v+O_R(\rho/N)`$. A nonconstant combination giving frequency zero would produce

```math
0=\sum_i k_i v_i/d_{v_i},\qquad |k_i|\le (C_\rho+1) N d_{v_i}.
```

Multiplying by $`D_N`$ contradicts the length cutoff. Thus the total charge is at most $`\pi'`$ on these labels plus $`\eta/16`$ by first taking $`\rho`$ small. This residue calculation works for all three marks at once.

Step 7 [uses THM_DENSE_PLANES_INPUT, Steps 3–6]. Among the high blocks, the number of contributing triples with $`\lambda\le(C_\rho+1) N D_N`$ is power smaller than $`N^3`$. Otherwise retain $`N^{3-o(1)}`$ in one product. The shortest relation has no zero entry by the pair gap, and $`D\ge N^{B-o(1)}`$. [Dense Planes Theorem 1](../../archive/legacy/dense-planes/README.md#1-statement) places $`N^{3-o(1)}`$ triples in one common centered rank-two progression of volume $`N^{1+o(1)}`$, contradicting Step 3.

Step 8 [uses THM_ANCHORED_INPUT, Steps 4,7]. The triples counted in Step 7 cost $`o(1)`$ in total. Indeed along any subsequence with positive cost, first consider $`\lambda\le N^{1-\gamma}`$ for fixed $`\gamma>0`$. The chosen primitive shortest relation annihilates the numerator vector by integrality and the bounded errors. The [central estimate](../../archive/legacy/central-unbounded/anchored.md#2-application-to-central-scores) applies to their union, with the fixed enclosing radius $`R`$, since $`D\ge N^{B-o(1)}`$, both speed and gcd comparisons hold, and the cap and one sparse role persist. This excludes positive cost in every such range.

Step 9 [uses Step 8]. Otherwise there is positive cost with $`\lambda=N^{1+o(1)}`$ by diagonalization. Majorize the three enclosing **unmarked** intervals with degree $`O_R(N)`$ Fejér polynomials as in Step 6, each Fourier coefficient $`O_R(1/N)`$. In the frequency box all integral relations are collinear, since the cross product of two independent ones would be a nonzero integer multiple of the primitive speed vector of norm $`D\gg N^2`$. Thus only $`N^{o(1)}`$ relations contribute, giving $`N^{-3+o(1)}`$ cost per triple. This contradicts Step 7.

Step 10 [uses Steps 3–9]. The remaining blocks with $`N^A<D_*\le N^B`$ retain a positive excess even against their full $`\pi'`$-mass. Take any $`11/8<a<A`$ and use Step 4. This proves Step 2.
