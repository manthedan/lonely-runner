# Wave 36C · Audit of both Wave 35A phases

Base `121e238df94b8b520137b3c5b7943770e2189af0`. The deltas supersede the indicated wording. Eight audited after corrections, one falsified, one open. The four examples retain their example schema.

## THM_W35A_HARMONIC_COLLAPSE — AUDITED with narrower corollaries

Take **all** lengths at once. Product domination kills spatial ties (including repeated points), bounds local second moments and gives a positive deficit measure. In first position and positive displacement coordinates stationarity factors the first coordinate as Lebesgue measure by translation uniqueness on bounded displacement sets. Shells are measurable countable valuation conditions. Summability of $`p^{-2}`$ excludes infinitely many common factors almost surely, and infinite valuations are null.
For total rate $`L`$, shell probability $`\gamma_P/d^2`$ and normalized shell deficit $`h_d`$, pulling back rectangles under restriction gives $`h_d(t)=h_1(t/d)`$ almost everywhere. The first position and displacement Jacobians each contribute $`1/d`$. Countably many identities suffice.
Variance on length $`T`$ bounds the integral of the averaged deficit against $`(1-t/T)_+`$ by $`1/(2L)`$. Monotone convergence and Tonelli give

```math
\gamma_P \sum_{d\in\langle P\rangle}d^{-1}\int_0^\infty h_1(s)\,ds \le 1/(2L).
```

Even the primes diverge. Thus the full positive deficit vanishes on each bounded window by marginalization and exchange. This covers arbitrary mark rectangles without differentiation or uniform integrability. A random component intensity would contribute quadratic variance by conditioning, impossible under the linear bound. No ergodicity assumption enters.
For unit lengths a short pair forces a short consecutive gap by local finiteness. A dead zone on shell one propagates to all shells since retained consecutive pairs stay consecutive. Full dilation covers therefore qualify for the exact-pair infimum. Only strict pair deficits are excluded by pair equality alone.

## THM_W35A_FINITE_PRIME_BARRIER — AUDITED with corrected strictness

`OBJ_W35A_SHELL_JITTER` has summable shell rates $`\mu/d`$ by the Euler product. Dividing by shell mass gives constant marked rate. Cross-shell pairs factor, so strict deficit in `EX_W35A_DYADIC_COVER` means on a positive-measure subset. Compress the adjacent-jitter process from $`15/8`$ by factor $`15/16`$ to get rate two. Shell one covers, division by a prime relabels independent surviving copies bijectively and transports conditional Haar. Wave 32A padding gives every stated exact rate. Real scaling repeats identical length mass in every geometric annulus. Log coordinates transport multiplicative Haar to Lebesgue and fixed log lengths to fixed intervals.

## THM_W35A_DILATION_LIMIT — AUDITED

Wave 32A Phase 2 steps 19–23 apply with the new cutoff. Exposed facing pairs survive restriction, and rescaling both space and contact time cancels shell weight. The overtaking contribution is at most $`a^2 V/2`$, dominated by $`K V`$. With $`U+V=J`$ the truncation and differentiability-point limit gives $`1\le am+KJ`$. The exact sweep below gives $`a=41/100,D=200,K<1344/10000`$. Both strict tests pass, including a uniform margin at the infimum.

## BARRIER_W35A_TWO_POINT_SAT — AUDITED for the two separate relaxations

`OBJ_W35A_DIL_GAP` records consecutive-pair intensity and gap-length mass (each point starts one gap and gaps tile the line). Principal restriction preserves each surviving gap. Under all-coset invariance, distinct residues cost at most their product mass and the equal-residue terms sum to $`f(t/d)/d`$.
`EX_W35A_SAT_STEP` respects every nested scaling. The endpoint sums over five and four active indices give opposite signs and decreasing zeroth moment above $`3/5`$. For `EX_W35A_SAT_COSET`, $`t(1-f)=\min(t,C)`$ is increasing. The displayed endpoint is **not** an equality witness. Vary $`C`$ continuously from zero, where the first moment minus squared mass is $`-1/2`$, to $`1/8`$, where it is positive by the log series. Dominated convergence and decreasing mass give an interior equality above the same mass threshold. Neither witness establishes realizability or excludes other pair constraints.

## THM_W35A_G3_DILATION — AUDITED

Counting intermediate points with the ordered triple bound costs at most $`Cmt`$ after division by pair intensity, shell by shell. Without dilation, filling the last interval at density one first gives $`1/m^2\le 1/m-1/(2m^2)`$, hence $`m\ge3/2`$. This supplies the missing feasibility condition $`m\ge1+1/(2C)`$. Above the triangular floor fill the rightmost remaining mass starting at $`b=1-1/m+1/(2Cm)`$. Its first moment plus the floor moment gives the claimed formula. The three coupled tests use the weaker floor at the tested upper endpoint.

## THM_W35A_ADELIC_LATTICE — AUDITED · FALSE_W35A_POISSON_RIGIDITY — FALSIFIED

For `EX_W35A_ADELIC_LATTICE_ND` use conditional product Haar on primitive rows. The graph phase has fundamental domain a real lattice cell times the full mark group. Translation gives stationarity, unfolding gives intensity, and countably many last-row hyperplanes exclude ties. Bounded sections ensure local finiteness.
At level $`d`$ uniform primitive rows can be generated by changing basis on the principal congruence cover. Elementary operations over each prime power reduce a unimodular vector to the first basis vector, and CRT lifts the elementary matrices. Row and column stabilizers are distinct but both actions are transitive. Right deck translations equalize primitive residue sums. Their sum is integrable on compact tests by primitive Siegel, so each contributes Lebesgue measure divided by the primitive residue count and $`\zeta(n)`$.
Writing the difference uniquely as positive content times a signed primitive vector gives Jacobian $`k^{-n}`$. For $`b=(k,d),q=d/b`$ primitive reduction to level $`q`$ has constant fibers. Multiplication by $`k/b`$ permutes that level. The content weight $`b^{-n}\prod_{p\mid q}(1-p^{-n})`$ equals the shell fraction, including zero residue. Projection gives one factor $`1/d`$, phase the other. Cylinder exhaustion gives the full product.
For prime restriction choose the row chart reducing to the first covector. Conjugating by the first-coordinate stretch divides the upper right block by the prime and multiplies the lower left block by it, bijecting the stabilizers. Removing scalar determinants makes the real map left and right translations in the special linear group. The row map divides the remaining coordinates, transporting conditional Haar onto the first-entry chart and acting by units elsewhere. The final projection counts columns solving $`uv=1`$, exactly $`p^{n-1}`$ for each nonzero row. Normalize after counting. Surjectivity modulo the prime makes every phase representable in the restricted subgroup, uniquely modulo its lattice intersection. Division transports that quotient Haar and leaves the section fixed.
For the box, apply the pair identity to the middle thirds. Extrapolation stays inside the full section and forces singular mass at least $`(m/3^{n-1})^2`$. Singularity precludes a bounded density even when the moment is finite.
After unfolding the first point, the triple integral is bounded by window volume times the second moment of the nonzero lattice count in a bounded difference box, finite by Rogers for $`n\ge3`$. Replace the cusp heuristic in dimension two. For each primitive direction take offsets $`au,bu`$ with $`1\le a<b`$. If $`gu`$ lies in a fixed small ball divided by $`b`$, overlap contains a fixed inner box. These ordered offsets are unique. Primitive Siegel gives a positive constant times $`\sum_{b\ge2}(b-1)/b^2=\infty`$ as lower bound.
The void estimate in Phase 2 step 4 holds on the interior of its box. The vertical lower bound for nonzero last index increases with its absolute value, so one suffices. In dimension two the specified epsilon gives horizontal error $`(R+1/10)/(10R+19)<1/10`$ and slope loss $`\epsilon+\epsilon^2/(1/2-\epsilon)<1/20`$ for $`R\ge1`$. Higher dimensions follow by continuity at zero perturbation. Positive phase measure follows from openness of the quotient map.

## THM_W35A_NO_CLUSTER_REPAIR — AUDITED after two-sided repair

Require a jointly stationary split in `OBJ_W35A_BURST_SPLIT`. Phase 2 step 6 transports the split without justification and step 7 needs the opposite sign. Given the dilated total, **resample** its split by the original regular conditional law (standard Borel configuration spaces). Both splits now have the prescribed marginals.
On the retained points in the fixed source window and its image, compare source-base pairs with fresh target-base pairs. Source excess requires a target burst and is bounded by the source base count squared on that event. Target excess requires a source burst and is bounded symmetrically. Both probabilities vanish by finite unit covers. Each square is UI since a sum squared is bounded by the number of terms times the sum of squares. No independence is needed.
Thus uniformly over displacement tests both errors vanish. Taking positive and negative sets after cancelling the common shell Jacobian gives local $`L^1`$ convergence of the difference of the two densities. Step 5 follows by expanding variance with base mean rate $`m_k-\delta_k`$. On $`[0,dR]`$ the triangular weight is at least half for $`T=2RD`$. First take limsup in the sequence, then let the harmonic cutoff diverge. This kills the shell-one deficit. Fixed shells follow by the same comparison, then the summable shell tail vanishes.
Wave 32A uses **24** bins, so the unscaled support radius is one, not fourteen site widths. It still fits before scaling since $`d=8195/5184>1`$. The weights sum to 114 with square sum 570. Symmetry gives $`114^2/(24\cdot570\cdot2d)=12312/40975`$. Normalizing by total squared rate only increases the deficit. A unit window meets at most 39 sites and the parent rate times the expanded window length bounds burst probability.

## THM_W35A_BOUNDED_MULT — AUDITED

The endpoint quadratic has negative discriminant through three. At four equality forces mean two and counts one or four. Diffuse intensity removes fixed rational endpoints, product pairs remove all ties and pairs at distance one by countable exhaustion. On each compact interval the sliding half-open count is right continuous with finitely many single jumps. Its rational values constrain every plateau, forbidding jumps. Doubling the window therefore quadruples variance to eight whereas product pairs require four. No reflection or ergodicity is used.
For larger bounds a window with $`X`$ points contains exactly $`(X-1)_+\ge X(X-1)/B`$ consecutive pairs. Integration gives the triangular row of Phase 2 step 9. All eight endpoint and derivative tests pass.

## Independent exact replay

The upstream snapshots permit isolated master replay. Both originals run with optimization and AST checks. For weight $`w(t)=\max(t,c)-\lambda`$ use zero floor or $`L(t)=(1-Cm_0t)_+`$. Subtract the floor globally. Positive weights start after the floor ends. For each active rescaled child put $`z=w(ds)/d`$, $`x=f_1(s)-L(s)`$, $`y=f_d(ds)`$. The oracle certifies $`zy-zx\le zL(s)`$ from the restriction row, then bounds the combined parent coefficient by its positive part times remaining capacity. Negative child residuals cost zero. Split at every breakpoint and coefficient root. Endpoint and midpoint quadrature integrates each quadratic exactly using one-sided active sets. The tail uses full capacity and the gamma coefficient is negative for each coupled test. All twelve bounds agree exactly with the upstream sweeps. Negative controls reject infeasible multipliers and detect the support and comparison errors. Finite tests supplement the proofs above.

## OPEN_W35A_DIL_EXISTENCE — OPEN

The lattice has voids. Conditional lower bounds do not require every finite cover to have singular triples. The burst exclusion requires persistent positive base deficit.
