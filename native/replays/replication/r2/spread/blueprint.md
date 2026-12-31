# Phase 2 independent review of Product

**1 [scope].** I read the frozen [Product](../../r1/product/blueprint.md) with SHA-256 starting 0269949126a159ef. Verdict **keep 10a–14**, with the details below.
I independently checked 1, 3–4, 10, 15 and the deductions in 2 and 14 that use these. I checked the use of the graph theorem against its primary statement.
I have not audited the internal matroid proof 5–9a, the quantitative gap examples 16–18, the earlier program line by line, or the full literature list 19.
No claim of priority. No inference about all races. [Growth](growth.md) and [Obstructions](obstructions.md) are separate new drafts.

**2 [1, setup].** Nonempty rows B of a finite family H have size ≤r. Give vertex i price w_i>0 and nonempty S price w[S]=∏_{i∈S} w_i.
Fractional cover cost m minimizes ∑ x_S w[S] subject to x≥0 and ∑_{S⊆B} x_S≥1 per row. Integral cost K restricts x_S to zero or one.
By finite LP duality m maximizes ∑u_B subject to u_B≥0 and u(S)=∑_{B⊇S}u_B≤w[S] for all nonempty S.
Independent vertex sampling at c(t w_i), c(x)=1−exp(−x), gives probability F(t) of containing a row, hazard h(t)=−log(1−F(t)), and a_r(t)=−log(1−c(t)^r).
Empty payments would cap both costs at one and invalidate additivity on separate copies. The fixed-price restriction matters even for singleton rows.

**3 [3–4, keep].** For disjoint substitutions, give an inner block its optimal fractional price m_i. Lift an outer fractional payment by expanding the product of its inner covers.
For the reverse direction, on each outer row of dual mass u distribute u by independent inner dual laws normalized by m_i. For a test intersecting blocks I, only outer rows containing I contribute.
Their mass ≤∏_{i∈I}m_i cancels all denominators for restricted blocks. Summing over unrestricted inner samples costs nothing.
Thus disjoint OR adds m, K and h. Disjoint AND multiplies F and minimizes the products of m_i over nonempty subcollections. This last rule is for m.
For n AND copies the fractional cost is min(m,m^n). Greedy set cover costs ≤(1+n log |H|) times this, since with j uncovered rows some price per newly covered row is ≤m_n/j.
Here and below at t=1 let c=c(1), F=F(1). Replicating n-fold AND by disjoint OR allows floor(log(2)/(−log(1−F^n))) copies under F_total≤1/2.
The (nr)-th root tends to (min(1,m)/F)^(1/r) for either cost. This crucial amplification is absent if one only studies changing the sampling density.

**4 [10, keep].** For g_b(x)=1−(1−x)^b, g_b∘g_d=g_{bd}. At b≤1, g_b(zx)≤z g_b(x) for z∈[0,1] by convexity.
For b,d≤1 this gives g_{bd}(xy)≤g_d(y g_b(x))≤g_d(y)g_b(x). For b≤1≤d use g_d(y)≥y.
For d≥b≥1, g_b(xy)≤g_b(x)g_b(y) since log g_b(exp z) has decreasing derivative in z<0.
Indeed the reciprocal derivative is ∫₀¹ ((1−ux)/(1−x))^(b−1)du for x=exp z. Compare increments from log y to zero and from log(xy) to log x.
This proves propagation through AND. OR uses monotonicity of a_r in r. Common-rank substitution at a matroid gate follows *conditional on* the matroid result, since c(a_j(t))=c(t)^j.

**5 [10a, keep].** Discard repeats. Pad each short row to r with private vertices of prices ≥max(1,m). Each new test contains either an old subset with sufficient capacity or only private labels, enough for that row’s dual mass. Old covers still work. Hits can only become rarer.
After padding approximate by positive rational prices, using continuity of F and m. Clip primal entries at one and minimize a continuous function on a fixed compact feasible set. Rational LP optima exist for rational input.
For a rational optimal u let L clear all u_B/w[B]. Choose D so that all D w_i are integers divisible by L.
Replace i by D w_i equal clones at 1/D, with every label mod L equally represented. For each row keep the transversals with sum of labels mod L less than L u_B/w[B].
This deletes events after a full cloning that preserves F. Each row contributes D^r u_B edges, even when u_B=0.
For k fixed clones in distinct roles S, 1≤k<r, each completion has at least one freely varying label before the filter. Thus the codegree is D^(r−k)u(S)/w[S]≤D^(r−k).
Two clones in the same role cannot co-occur. For k=r use simplicity. Conversely these codegrees certify mass D^(−r) per edge, matched by buying all edges.
For an integral-cost lower bound one must not assume that deleting filtered transversals preserves K. Only m is certified.

**6 [10a graph endpoint, keep].** Delete isolates. [Sah–Sawhney–Stoner–Zhao, Thm 1.5](https://arxiv.org/pdf/1805.04021#page=3) applies to the graph at uniform activity exp(t/D)−1.
Divide its polynomial bound by exp(t |V|/D), distributing each endpoint's factor over its incident edges. This bounds avoidance by
∏_{ij}(1−c(t d_i/D)c(t d_j/D))^(1/(d_i d_j)). Use Step 4 with b=d_i/D, d=d_j/D≤1 and x=y=c(t), to obtain h≥|H|D^(−2)a_2(t).

**7 [11, keep].** For an optimal x and nonempty U, the cost of all x_T with T⊇U is at most w[U]. Otherwise erase those entries and buy U outright.
Rows losing any entry now contain U. This replacement does not depend on individual weights being ≤1.
Discard entries below 2^(−r−1), losing less than 1/2 in each row. Within a row group remaining sets by connected components under intersection.
Their disjoint unions A have total size ≤r. Some component has mass ≥|A|/(2r). Retain one such union per row, deduplicated.

**8 [12, keep].** A retained k-set occurs along some chain starting from an active T and adjoining meeting active sets, each strictly enlarging the union. A path from the initial set to any missing element supplies another such step.
Starting prices sum to ≤2^(r+1)m. At each partial union J of size ≤r, group extensions by U=T∩J≠∅. In this group ∑ w[T∖J]≤2^(r+1)∑_{T⊇U}x_T w[T]/w[U]≤2^(r+1).
There are fewer than 2^r groups. Multiplying factors along a chain gives its union price exactly.
Summing costs over chain lengths at most k gives ≤k 2^(r+1+(2r+1)(k−1))m≤2^(3rk)m, since log₂ k≤k−1 and k≤r. Multiple chains only overcharge.

**9 [13, keep].** Independently buy T at probability min(1,8r² x_T), then repair every retained A containing no purchase by buying A.
Each such failure has probability ≤exp(−4r|A|), also when some payment is certain. Thus repairs cost in expectation at most m∑_{k≥1}(8/e⁴)^(rk)≤m.
Every original row is covered and initial purchases cost at most 8r²m in expectation. Thus K≤(8r²+1)m, uniformly in the number of rows and vertices.
This is a fixed-price comparison. [Park–Vondrák, Defs 2–3, Thm 1](https://arxiv.org/pdf/2306.12576#page=1) instead compare to amplification by several independent samples.

**10 [14,15, keep].** Shrinking all prices slightly produces strict slack at the cutoff F≤1/2 since finite positive rates and at least one row make F strictly increasing.
Thus Step 5 equates the supremum of m with the normalized one A_r. To see equality also for squarefree prime prices, replace each vertex by a separate batch of fresh odd prime reciprocals with sum approaching w_i and largest term tending to zero.
Such batches exist by divergence of the prime reciprocal sum. Lift to *all* transversals. Any old payment lifts at the summed prices.
Conversely restrict a cover to one clone per vertex, chosen independently proportional to price. This preserves coverage with expected projected cost at most the original, for either kind of cover.
The hit probability at actual prime marginals tends to F by the logarithm of the product of absence probabilities. CRT gives independence. In reverse actual prime marginals dominate c(1/p).
One extra purchase per prime square dividing the odd modulus costs in total <1/2. Therefore A_r≤F_copy(r)≤1/2+(8r²+1)A_r, also if only squarefree members have bounded rank.

**11 [14, keep].** At p=c(1/D), the count Y of fully sampled normalized edges divided by (Dp)^r has mean m.
For fixed edge B, ∑_C D^(−r)(p^(−|B∩C|)−1)=∑_{∅≠S⊆B}(p^(−1)−1)^|S| D^(−r)deg(S)≤2^r−1 since exp(1/D)≥1+1/D.
Hence Var Y≤m(2^r−1), so F≥m/(m+2^r−1) and A_r≤2^r−1. Disjoint copies of r unit batches give m per copy one, F per copy c^r, realizing the lower root 1/c.
This yields only the unrestricted interval [1/c,2]. [Obstructions](obstructions.md) shows why even a row-by-row logarithmic improvement of this variance calculation meets a sharp obstruction.

**12 [14, powers, keep].** For divisor tests h>1 write exact labels (p,a) at prices (1−1/p)p^(−a). Expand h to one label per supporting prime with level at least its exponent up to the modulus cap.
The total product price is at most 1/h and each h-divisible row contains exactly one such expansion on that support.
Round by Step 9. Drop unused payments. A useful label set has at most one level per prime. Its divisor costs at most ∏_{p involved}p/(p−1)≤r+1 times its label cost by ordering the primes.
Thus K_div≤(r+1)(8r²+1)m_div. This argument uses incidence alone.

**13 [replay].** In this directory use the project native/check_verifier_ast.py with --strict verify.py, then python3 -OB -S verify.py and compare with results.txt.
The script imports the shared oracle for LP checks. The earlier project lint and graph checks were run on the supplied base export. Finite controls are illustrations only.

**14 [separate drafts for further review].** Two short routes deserve independent checking.

* [G1–G10](growth.md) give the sharp replication root when every positive codegree is within an exp(o(r)) factor of its cap. G9 needs this only on average, with a separate neighborhood bound.
  G3 charges the seed only once by Hölder. G5 uses conditional spread to control the loss from accepting each candidate at a probability capped by one.
  G12 gives a different sufficient condition. G13–G17 prove that every irrevocable one-row selection strategy can fail exponentially, with its exact optimal value on a path product.
* [P13–P16](obstructions.md) simplify the graph proof and give the sharp hazard with arbitrary incidence if at most two prices in each row are below one.
  In particular disjoint inner blocks at a graph gate can have different ranks. P16 permits many light vertices under a partite neighborhood condition.
  P2–P6 rule out a rowwise Laplace-transform argument even on the exponential scale. P7 is a distinct four-row obstruction to projection in expectation.
  P10–P11 give a necessary internal overlap condition after removing negligible dual mass from a proposed exponential counterexample.

The unrestricted inequality h≥m a_r and the unrestricted optimal root remain open here. All obstructions concern named proof methods.
During construction I corrected a heterogeneous fixture's infeasible dual by raising a vertex price from 3/2 to 7/4, made clone labels sortable, and made one rational division explicit.
The verified final program uses only standard Python and the shared oracle. No previous evidence was edited.
