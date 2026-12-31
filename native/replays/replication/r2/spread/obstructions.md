# New draft P · Two routes that cannot give a universal sharp bound as stated

**P1 [setup].** Use [review §2](blueprint.md) at t=1 with any positive feasible dual u on the retained rows, total M. Put q(S)=u(S)/w[S] on nonempty S.
Delete zero rows first. All equalities about h below refer to the retained family, whose hazard is a lower bound for that of the original.
Let independent counts Z_i have Poisson means w_i and X(Z)=∑_E u_E ∏_{i∈E}(Z_i/w_i). Then X>0 is a hit.
The next calculation replaces a second moment by an exact sum for the logarithm of avoidance.

**P2 [an exact decomposition].** For s≥0 put H(s)=−log E exp(−sX). Differentiation is justified by E X=M.
Shifting the count of each vertex of E up by one in the Poisson sums for E[X exp(−sX)] gives H'(s)=∑_E u_E E exp(−s X(Z+1_E))/E exp(−s X(Z)).
Integrating from zero to infinity yields

    h(1)=∑_E u_E I_E,     I_E=∫₀^∞ E exp(−s X(Z+1_E)) / E exp(−s X(Z)) ds.

This is a Poisson size-bias identity. The denominator is at least the probability P of avoidance, which is positive.

**P3 [bounds, uses P2].** Write Δ_E=X(Z+1_E)−X(Z). This polynomial has nonnegative coefficients and constant term at least u_E/w[E]>0.
Since exp(−sΔ_E) and exp(−sX) both decrease in the independent counts, they have nonnegative covariance by the one-coordinate two-sample comparison and conditioning.
Thus

    1/(∑_{∅≠S⊆E} q(S)) ≤ E[1/Δ_E] ≤ I_E ≤ E[1/X(Z+1_E)] / P.

The lower side uses Jensen and the expansion E Δ_E=∑_{∅≠S⊆E}q(S). The upper side uses the denominator bound. In particular h≥∑ u_E/(2^|E|−1).
This holds for every mixture of row sizes without separating them. At rank r and P≥1/2 it gives m≤(2^r−1)log 2 by using an optimal dual.

**P4 [a special row].** Fix r≥2 and integer D≥2. Let x=1/D and b=1−x. Make r central vertices C of price x each.
For every nonempty S⊆C use a row E_S consisting of S and r−|S| private vertices each of price b. All private sets are disjoint.
Take u_{E_S}=w[E_S]=x^|S| b^(r−|S|). Thus q(T)=1 for every nonempty T⊆C by summing the binomial expansion.
A test involving a private vertex belongs to at most one row, and all prices are at most one, so it is feasible. Buying whole rows gives m=M=1−b^r.
Clone each private vertex into D−1 equal vertices at 1/D and use all transversals. The lifted edge prices are D^(−r), every nonempty k-set has codegree at most D^(r−k), and the central row remains unique.
The polynomial X, as a function of the independent aggregated counts, is unchanged because the charges are whole-row prices. Hence I_C and P are identical for either model.

**P5 [sharp obstruction for this decomposition].** In X(Z+1_C) keep only each term with all its central factors replaced by 1.
The resulting lower bound Y is a sum of independent products of r−|S| Poisson(b) counts. The central row contributes the deterministic 1.
Its mean is L=(1+b)^r−b^r. The sum of individual second moments is at most (1+b+b²)^r≤3^r.
For s>0 the bound exp(−z)≤1−z+z²/2 on z≥0 and independence give E exp(−sY)≤exp(−sL+s²3^r/2).
Using s=L/(2·3^r) yields Pr(Y≤L/2)≤exp(−L²/(8·3^r)).
Take D=r². Since L/2^r→1 and P≥exp(−r/D) by missing all central vertices, P3 implies

    1/(2^r−1) ≤ I_C ≤ exp(1/r) (2/L+exp(−L²/(8·3^r))).

Thus I_C^(1/r)→1/2. Even the exact integral cannot universally give a rowwise lower bound with root c=1−1/e.
This does **not** refute the corresponding bound on the sum. The central row carries only D^(−r) mass. Other rows may compensate.
Taking disjoint copies leaves each I_E unchanged by cancellation of the independent factors in the integral.

**P6 [finite witness, uses P4].** For r=3,D=8, Y has law 1+Poisson(21/8) plus three independent products of two independent Poisson(7/8) counts each.
The verifier checks E[1/Y]<23/100 by rounding each count down using rational probability bounds.
Take the disjoint AND of n copies. Whole rows still give an optimal dual of mass m^n, by [review §3](blueprint.md) since m<1. The product is normalized with D=8.
The polynomial X multiplies across copies. Planting the product central row gives I≤(23/100)^n/(1−F^n), F the single-copy hit probability.
Already n=2 gives I<c^6 using F≤3/8 and c>63/100. This is a normalized example with a fixed small D. The weak row is never an estimate for the whole sum.

**P7 [failed projection].** Take vertices a₁,a₂,b₁,b₂ priced one. For each i,j∈{1,2} add a private vertex z_ij of price 1/2 and the row {a_i,b_j,z_ij}.
Here m=2 by whole-row prices and the cover by both a vertices. Reveal z first. Keep the pairs a_i b_j with z_ij present.
Their fractional cost m' at the remaining prices is 0 for no edges, 2 for a perfect matching, and 1 otherwise by an intersecting star or a pair of disjoint edges.
Each pair survives independently with p=1−exp(−1/2), so

    E m' = 1−exp(−2)+2p²−p⁴ < 2(1−exp(−1)) = c m.

Indeed the difference c m−E m' equals 2p²(1−p)². Thus a c-factor induction through expected projected cover value fails even in a tripartite system.
Full cloning at price 1/2 gives the normalized version and preserves every projected cost. This disproves only that projection rule.

**P8 [a repair by heavy prices].** For arbitrary rank and arbitrary incidence, h(t)≥∑ u_E a_|E|(t) for all t>0 whenever every retained row has at most two vertices of price <1.
Call vertices with price ≥1 heavy. Condition on all heavy outcomes and project satisfied rows onto their other vertices, carrying their dual charges.
These charges are feasible on all nonempty remaining tests by the original constraints. A projected empty row forces avoidance zero.
Otherwise use the following estimate. Each distinct projected singleton i alone contributes t w_i to hazard and removes rows containing i from consideration.
This pays for all these rows at their respective projected rates a_k(t)≤t, by feasibility. On remaining pairs use [review §6](blueprint.md). Disconnected variable sets give additive hazards.
Thus conditional avoidance is bounded above by the product over E of factors exp(−u_E a_k(t) 1_{all heavy vertices of E present}), with k the projected size.
At k=0 the factor is zero on activation and one otherwise. Rows with no heavy vertices already contribute the desired constant.

**P9 [uses P8].** Eliminate the heavy vertices one at a time by ordinary Hölder. At vertex i, d=w_i, take weights u_E/d over the incident factors.
They sum to at most one. These weights are local to i. A single common exponent per row based on its minimum heavy price would not satisfy all constraints.
If all still unintegrated other heavy vertices of E are present, a factor with current rate a_k becomes at most

    (1−c(td) g_d(c(t)^k))^(u_E/d) ≤ exp(−u_E a_{k+1}(t)),

where g_d(x)=1−(1−x)^d. This uses c(td)=g_d(c(t)) and g_d(x)g_d(y)≥g_d(xy) for d≥1 by [review §4](blueprint.md).
For k=0 use c(t)^0=1. If another required vertex is absent the factor stays one. Iterating proves P8, including mixed row sizes.
Thus P7 satisfies the sharp bound despite the projection failure. The result also applies after full cloning, by [review §10](blueprint.md).
In the normalized setting with no such grouping, all labels can be light. The general sharp rate remains open in these drafts.

**P10 [large overlaps required in a counterexample, uses P3, P9].** Let the rank be ≤r, c=c(1). Write L_E for the set of vertices in E priced below one and
R_E=∑_{∅≠S⊆L_E}q(S), with R_E=0 if L_E is empty. First use P3 on the projected family in P8, retaining separate charges if projected rows coincide.
A conditional codegree ratio is at most the corresponding q(S) in the original family. Thus each surviving projected charge gets rate at least 1/R_E, interpreted as infinity for R_E=0.
Integrate the heavy coordinates by P9, starting from x=1−exp(−1/R_E) in place of c(t)^k. Each elimination multiplies x by at least c. Therefore

    h(1) ≥ ∑_E u_E c^(|E|−|L_E|) / (1+R_E).

Here −log(1−y)≥y and 1−exp(−1/R)≥1/(1+R). In particular o(r) light vertices per row suffice for the sharp exponential upper bound on replication.
Define the kernel A(E,F)=∑_{∅≠S⊆L_E∩L_F} 1/w[S], which is symmetric, so R_E=∑_F A(E,F)u_F.

**P11 [pruning, uses P10].** Suppose h(1)≤M c^r exp(−εr) for a fixed ε>0 along some sequence. Put T=exp(εr/2).
Repeatedly drop any remaining row E satisfying R_E≤T c^(−|L_E|), recomputing R on remaining rows. For a fixed ℓ, let J be the dropped rows with |L_E|=ℓ and M_J their dual mass.
Use R_E(J) computed in J. Symmetry charges each unordered pair to its earlier deletion and gives ∑_{E∈J}u_E R_E(J)≤2M_J T c^(−ℓ).
P10 restricted to J and Jensen for 1/(1+x) give h(1)≥M_J c^(r−ℓ)/(1+2T c^(−ℓ))≥M_J c^r/(1+2T).
Hence the surviving rows retain at least (1−(r+1)(1+2T)exp(−εr))M. Every survivor has internal R_E>T c^(−|L_E|).
This condition is necessary for an exponential violation. It is insufficient by itself, since disjoint unit batches of small prices can have R_E=2^r−1.
For normalized inputs the surviving system keeps the same D and almost all edges. By G9, either the support weight B or the mean logarithmic deficits must also escape the regime proved there.

**P12 [scope and comparison].** [Campos–Samotij §2, Theorem 2.1](https://link.springer.com/article/10.1007/s00493-026-00214-1) states a Janson bound with exponent μ²/(2Δ*) for common Bernoulli sampling and ordered intersecting pairs including the diagonal.
P2–P3 use Poisson counts and a Laplace transform to keep a separate coefficient for each row. P5 concerns these particular coefficients.
No claim that a Janson estimate or a particular charging method determines the actual optimum is needed here.

**P13 [a direct, more flexible graph argument].** Give each vertex i a number x_i∈(0,1), write t_i=−log(1−x_i), and activate independently with probability 1−exp(−w_i t_i).
For any feasible dual on a graph,

    h ≥ ∑_{ij} u_{ij} [−log(1−x_i x_j)].

Use [review §5](blueprint.md) with r=2 and the given dual, not necessarily optimal. Clones inherit t_i. Approximate arbitrary data by rounding w_i upward and u downward to rationals, preserving feasibility.
It suffices to treat prices p=1/D and degree ≤D with charge p² on each edge. Lifting all and then deleting edges can only lower hazard.
Reduce this graph to its bipartite double cover by [Zhao §2](https://arxiv.org/pdf/0909.3354#page=3).
In detail, let A,B be two independent sets. Leave A∩B unchanged. In each component of the graph induced on A△B, move the entire component to the side holding its least vertex.
No edge now crosses the sides. This is injective since the original proper two-coloring of each such component is recovered from the side of its least vertex.
Vertex multiplicities are preserved, so the product weight of the pair is unchanged even with different rates. The square of avoidance is at most double-cover avoidance. Each edge is counted twice there.

**P14 [bipartite case, uses G2].** Reveal the right side. A left vertex i contributes exp(−p t_i) if any neighbor is present, and 1 otherwise.
Use [G2](growth.md) with weight p on each left factor, since degrees are at most D. The log of avoidance is at most

    ∑_{i left} p log(1−x_i + x_i exp(−∑_{j adjacent i} p t_j))
      ≤ ∑_{i left} ∑_{j adjacent i} p² log(1−x_i x_j).

The last inequality uses convexity of z↦log(1−x_i+x_i exp(−z)), including weight 1−p deg(i) at zero. This proves P13.
It recovers the graph bound in Product 10a without the general irregular graph polynomial theorem. Choosing all x_i=c(t) gives that case.

**P15 [unequal block ranks, uses P9, P13–14].** More generally, assume each row has at most two vertices of price below one. Under the vertex-dependent activation law of P13,

    h ≥ ∑_E u_E [−log(1−∏_{i∈E}x_i)].

Condition as in P8. A projected singleton i pays for all incident projected rows because their rates are at most t_i. Use P13 on the remaining pairs.
At a heavy vertex of weight d use P9 with c(td) replaced by g_d(x_i) and c(t)^k by the product of all already incorporated x_j in that row.
This proves the display, including rows consisting solely of heavy vertices.
Now substitute disjoint independent systems of ranks r_i, fractional costs w_i and hazards ≥w_i a_{r_i}(t), with *no* common-rank requirement.
Their actual hits dominate the P13 law at x_i=c(t)^(r_i). If every outer row has at most two children costing below one, the resulting system has h≥m a_R(t)
for R=max_E ∑_{i∈E} r_i by [review §3](blueprint.md) and P15. This applies recursively, including at arbitrary graph nodes.

**P16 [another exact extension, uses G2 and P14].** Suppose an r-partite family has exactly one vertex in each part per row.
For every vertex j and every *earlier* part, require the total price of neighbors of j in that part to be ≤1.
Then the display of P15 holds for arbitrary vertex rates and any feasible dual. For instance, at common price 1/D this allows up to D earlier neighbors per part, and all vertices can be light.
Prove it by induction, with singleton rows immediate. Reveal every part after the first. Each vertex i in the first part contributes exp(−w_i t_i) when its link hits and one otherwise.
Apply G2 with exponent weight w_i by the neighborhood condition, ignoring unused vertices. The log of avoidance is at most
∑_i w_i log(1−x_i+x_i exp(−h_i)), where h_i is the hazard of the link through i.
The link inherits the condition and has feasible charges u_E/w_i for E containing i, of total ≤1 by the singleton constraint.
Apply induction to h_i, then use monotonicity and convexity of z↦log(1−x_i+x_i exp(−z)) with these charges, putting any leftover weight at zero.
Since substituting z=−log(1−∏_{j∈E∖{i}}x_j) gives log(1−∏_{j∈E}x_j), summing proves the claim.
For normalized full codegree caps, a pair can occur only once and still count toward the neighborhood. Consequently the condition here does not follow from those caps.
