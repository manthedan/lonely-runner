# THM_MEDIAN_BAND

[THM_MEDIAN_BAND](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MEDIAN_BAND]. Let $`V=V_N`$ be an almost cover at radius $`1/N`$ by at most $`N`$ distinct positive integer speeds, $`N\to\infty`$. Assume

```math
\sup_{g\ge1}|V\cap g[CN]|=o_C(N)\qquad(C>0\text{ fixed}).
\tag{1}
```

Let $`B`$ be any ordinary median of $`V`$ and let $`\omega_v`$ be the fraction of numerators modulo $`v`$ won by $`v`$ in the **original** list. Set

```math
D_\xi=\{v\in V:\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}
  \ge N^{1-\xi}\}.
```

Here $`H(v,w)=\max(v,w)/(v,w)`$. For a triple of speeds set $`D=\max v_i/\gcd(v_1,v_2,v_3)`$ and write $`\lambda`$ for the shortest sup norm of a nonzero integral relation among them.

Step 2 [uses Step 1]. On a further subsequence of every subsequence there are constants $`11/8<a<b<2.702`$, $`C_0>1`$ and $`c,\nu,\xi>0`$, and $`W\subset V`$ with $`E_+(W)=o(N^3)`$. There are at least $`cN^2`$ pairwise edge-disjoint triangles on $`W`$, each with all vertices satisfying $`\omega_v\ge c`$ and

```math
\begin{gathered}
B/C_0\le v_1,v_2\le C_0B,\qquad v_3\le C_0B,\\
N^a\le H_{\min}\le H_{\max}\le D\le N^b,\qquad
D/H_{\min}=N^{o(1)},\qquad N^\nu\le\lambda\le N^{1+o(1)}.
\end{gathered} \tag{2}
```

Each triangle has at least two vertices outside $`D_\xi`$, and either all third speeds belong to $`[B/C_0,C_0 B]`$ or all are $`o(B)`$ uniformly. For every fixed $`\theta>0`$ there are also $`\gg_\theta N^3`$ triangles satisfying the same vertex conditions and having all three pair heights in $`[N^a,N^b]\cap[R,RN^\theta]`$ for one $`R=R_N`$. We do **not** require the additional bounds on $`D`$ or $`\lambda`$ for the latter triangles.

Step 3 [uses THM_MEDIAN_LIST_INPUT]. By [Middle Band, Products §1](../../archive/legacy/middle-band/products.md#1-the-sparse-lists) delete the zero atom of the empirical winning fractions and use [Fixed Height](../../archive/legacy/fixed-height/README.md) to retain an almost cover $`U`$, polynomial after dividing by a common step $`g`$. In particular

```math
\lim_{\delta\downarrow0}\limsup_N
N^{-1}\#\{v\in U:\omega_v<\delta\}=0. \tag{3}
```

Every winner in $`V`$ at a retained speed remains a winner in $`U`$. After division its winning fraction in the new list is unchanged from $`U`$, since each numerator test repeats $`g`$ times. Condition (1) persists in $`U/g`$. By [Scale Mass (1)](../../archive/legacy/scale-mass/README.md) all but $`o(1)`$ winning mass in that list has $`o_J(N^2)`$ pairs of height $`\le JN`$ for each fixed $`J`$. Omitted mass here implies omitted size $`o(N)`$ by (3), so the pair condition holds on the entire list.

Step 4 [uses THM_SPARSE_MEDIAN]. Apply Sparse Median to $`U/g`$. Write $`X,S`$ for the sparse fast and slow parts, $`W'=X\cup S`$. Its scale $`B'`$ satisfies $`gB'\asymp B`$: by tightness and the strict majority there is one compact subinterval of $`(0,\infty)`$ in which more than $`N/2`$ original labels have $`v/(gB')`$. Use the shift $`\tau`$ of that theorem. At the midpoint of the two sampled times the fast count is exactly the winning count with radii $`\max(0,1-N\tau v/2)/N`$ in divided labels, up to null sets. The slow count may be read at the midpoint with unchanged unit radius parameter since $`\sup_S v/B'\to0`$. We have strict excess in the limiting law on positions $`X,X,X`$ or $`X,X,S`$, over the product of the three winning means.

Step 5 [uses Step 4, THM_MEDIAN_LIST_INPUT]. Reelect internally in $`W'`$. The three means change by $`o(1)`$. Indeed in Sparse Median's upper cut all removed competitors are faster. The intervening $`o(N)`$ deletions cost $`o(1)`$ by enclosing at radius $`1/N`$: every internal winner lost to a deleted slower label has its enclosing interval inside the latter interval at the same center. Each center has just one internal winner. For the structural part use finite unions of bounded-rank progressions of volume $`O(N)`$ leaving arbitrarily few labels in units of $`N`$, charging this tail the same way. For each progression the common-center contribution is $`o(1)`$ by [Progressions, Coincidence](../../archive/legacy/progressions/coincidence.md) with internal winners on $`W'`$. Its progression sparsity follows by Cauchy on pair sums from $`E_+(W')=o(N^3)`$.

Step 6 [uses Steps 4–5]. Impose a fixed cutoff $`K`$ on the enclosing internal winner count in $`W'`$. A large enough $`K`$ keeps strict excess in expectation at finite size. Indeed first truncate the limiting factorial expression at a constant retaining a strict gap, use the bounded integer test at finite size, then discard times above $`K`$ at cost tending to zero for that truncation by the raw first moment. Drop the truncation and enlarge to internal winners under this cutoff. Use the indicators of the resulting ordered winning triples as scores. Each has distinct centers, fixed cap $`K`$ at any pair, and total score bounded by $`K^3`$. By tightness restrict all fast roles to one compact ratio interval relative to $`B'`$, keeping positive excess: deleting $`o_\mathrm{compact}(N)`$ labels costs arbitrarily little by the pair cap and distinct-center bound $`O(N^{-2})`$.

Step 7 [uses THM_MEDIAN_RECT_INPUT, THM_WINNING_SHORT]. Write $`\mu`$ for these expected scores and $`\pi`$ for the product of internal winning masses before the cutoff. Apply [Grid Blocks Localization](../../archive/legacy/grid-blocks/local.md#2-three-tests-on-rectangles) using blocks of the entire $`W'`$. The pair atoms are $`O_K(N^{-2})`$. The fast and divisibility rectangle tests hold by [Grid Blocks Scores §2](../../archive/legacy/grid-blocks/scores.md#2-one-outside-position), using three sparse winners and (6) there. On every fixed block its internal election changes the single masses by $`o(1)`$ by [Scores §3](../../archive/legacy/grid-blocks/scores.md#3-an-internal-block). Divide by the block step and average the scores over the lifts. The caps survive, the required hits are admissible in the block election, and equality of centers at a common lift is invariant. The divided labels are $`\le N^{1+o(1)}`$, sparse with the same pair condition. Winning Short therefore bounds the block cube by its $`\pi`$-mass plus $`o(1)`$.

Step 8 [uses Step 7]. If the third rectangle test held as well, localization would give the product bound on the complement of the first $`J`$ block cubes in the successive limits $`N\to\infty`$, $`J\to\infty`$. Together with the fixed cubes this contradicts Step 6. Thus on some sequence of rectangles $`Q`$ and for fixed $`\beta,\eta>0`$,

```math
\mu(Q\cap\{H_{\min}>N^{1+\beta}\})>\pi(Q)+\eta. \tag{4}
```

Crucially, this compares **actual** winning means of the displaced fast labels also in the pure test.

Step 9 [uses THM_WINNING_BAND, THM_MEDIAN_RECT_INPUT]. Use Winning Band beginning with (4). After the O/G split in its Step 3 impose $`gv\notin D_\xi`$ at the two ordinary positions of every product. This costs arbitrarily little for small fixed $`\xi`$ by [Middle Band, Products §3](../../archive/legacy/middle-band/products.md#3-removing-neighbors-of-small-height): at every $`\xi_N\downarrow0`$ the survivors in that set are on subpower many near-linear grids after division, incompatible with positive size in the ordinary positions. Also impose $`\omega_{gv}\ge c`$ for small fixed $`c`$ by (3). Both deletions use the pair cap and reduce $`\pi`$. Continue Winning Band Steps 4–10. We obtain a family with the height comparisons of (2) and positive excess over its own $`\pi`$-mass.

Step 10 [uses THM_WINNING_BAND, THM_MEDIAN_RECT_INPUT]. The Fejér argument of Winning Band Step 6 works on any subset of this family. Its rounded masses majorize the original ones with arbitrarily small aggregate error. Thus imposing $`\lambda\le (C_\rho+1)ND_N=N^{1+o(1)}`$ leaves fixed positive excess. For small enough fixed $`\nu>0`$ imposing $`\lambda\ge N^\nu`$ leaves positive mass. Otherwise a diagonal has positive mass with $`\lambda=N^{o(1)}`$, contradicting [Harmonic Projections Theorem 2](../../archive/legacy/harmonic-projections/README.md#2-hits-and-the-single-grid-question): the contributing triples have polynomial labels, a fixed pair gap, distinct centers, the cap and a sparse role. Distinct lifted centers at simultaneous hits are distinct modulo one for large $`N`$.

Step 11 [uses Steps 6–10]. Select one triple of positive remaining mass at a time and delete all triangles sharing an unordered edge. This removes $`O_K(N^{-2})`$ mass per selection, counting all orientations. Hence we obtain $`\gg N^2`$ edge-disjoint triangles. Restore original units by $`g`$, preserving all ratios, heights, relations and energy. Take $`W=gW'`$ and enlarge $`C_0`$ as in Step 4. This proves (2).

Step 12 [uses THM_MEDIAN_RECT_INPUT]. Bin the selected minimum exponents in intervals of length $`\le\theta/2`$. In some bin $`\gg_\theta N^2`$ edge-disjoint triangles have all three edges in the stated window by (2). Take three vertex copies by role with edges from these triangles. The [triangle removal argument](../../archive/legacy/tagged-grid/obstruction.md#3-uniform-constants) gives $`\gg_\theta N^3`$ triangles in this tripartite graph. Each has distinct original labels since no edge repeats a label, and every edge has at least one vertex outside $`D_\xi`$. The role copies preserve the speed restrictions including the common choice for the third position. Returning to unordered triples loses at most a factor six.
