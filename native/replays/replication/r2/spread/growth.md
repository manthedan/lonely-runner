# New draft G · Sharp replication rate from the distribution of extensions

**G1 [claim].** Use [review §2](blueprint.md) at t=1. Let integer r≥2 tend to infinity through finite r-uniform systems. For each, fix any feasible dual u of positive total M.
Work on its support, deleting zero rows, which can only lower h. For nonempty S inside some supported row set q(S)=u(S)/w[S]∈(0,1].
If all positive q(S) are at least exp(−o(r)), uniformly within the system, then

    liminf (h(1)/M)^(1/r) ≥ c = 1−1/e.

In particular a simple r-uniform family with weights 1/D and every positive k-codegree in [exp(−o(r))D^(r−k), D^(r−k)] has the sharp worst replication rate 1/c.
No structure of the incidence relation is assumed. This includes systems with unbounded D and arbitrarily many connected components.
G9 gives a weaker hypothesis using averages. This is an asymptotic result. It does not imply h≥m a_r for individual systems.

**G2 [independent coordinates].** A product inequality we use is Finner's form of Hölder. Suppose g_j≥0 depend on subsets T_j of independent coordinates.
If b_j>0 and ∑_{j:i∈T_j} b_j≤1 at each coordinate i, then E∏ g_j ≤∏(E g_j^(1/b_j))^b_j.
Integrate one coordinate by ordinary Hölder on the factors using it, with a factor 1 for spare exponent. The new factors raised to power 1/b_j are the corresponding conditional integrals.
Iterate. Bounded functions suffice here.

**G3 [one early seed, uses G2].** Represent sampling by independent rate-w_i Poisson processes on [0,1]. For each used vertex i let N_i be all other vertices co-occurring with i in a supported row.
Set B=max(r, max_i ∑_{j∈N_i} w_j). Under G1, log(B/r)=o(r) since ∑_{j∈N_i} w_j q({i,j})=(r−1)q({i}) for r≥2.
Use time 1/r for independent seeds. In the remaining interval let L_i indicate completion of a supported row through i, ignoring i itself.
It depends only on N_i. A completion plus the seed i gives a hit. Thus avoidance is at most E∏ exp(−w_i L_i/r).
In G2 take b_i=w_i/B, valid by symmetry of neighborhoods. Taking negative logs and using −log(1−x)≥x yields

    h(1) ≥ c(B/r) ∑_i w_i Pr(L_i=1) / B.

This step prevents a loss proportional to the number of copies. A single rooted path might have only exponentially small chance of success even when M is exponentially large.

**G4 [a random order].** Draw a row with probability u_E/M and order it uniformly. Let S_k be its first k entries as a set.
The first entry i has probability w_i q({i})/(rM). Given S=S_k, put n=r−k>0 and f_j=q(S∪{j})/q(S) for allowed continuations j, zero otherwise.
Then ∑ w_j f_j=n, and the next entry has law p_j=w_j f_j/n. Write L(S)=log(1/q(S)).
For unexposed continuations, the random remaining set T of size n has inclusion probabilities w_j f_j.
For nonempty U disjoint from S, Pr(U⊆T | S)≤w[U]/q(S). Expanding a product over U gives, for z_j≥0,

    E[∏_{j∈T}(1+z_j) | S] ≤ exp(L(S)+∑ w_j z_j).

**G5 [cost of capping, uses G4].** Choose z_j=max(0,f_j−1). Jensen for log bounds ∑_{j:f_j>1} w_j(f_j log f_j−f_j+1)≤L(S).
For x≥1, x log x−x+1≥(x−1)²/(2x) by integrating the second derivative 1/x. Thus Cauchy gives ∑_{f_j>1} w_j(f_j−1)≤√(2n L(S)).
Consequently the average log loss when a rate multiplier is capped at one satisfies

    ∑_{j:p_j>0} p_j max(0,log f_j) ≤ L(S)/n + √(2L(S)/n).

**G6 [growing a row, uses G4].** Choose 1≤s≤r−1 and 0<δ<1−1/r. In the next v=1−1/r−δ units of time start with S={i}.
For each arrival j accept with probability min(1,f_j), independently with fresh randomness, and on acceptance adjoin j and recompute.
The total transition rate is ≤n. Given the state, the density for the next accepted arrival to be j after delay z is at least

    n exp(−nz) p_j exp(−max(0,log f_j))     for p_j>0.

Indeed the exact rate for j is w_j min(1,f_j), and the future increments after each step are fresh. This tests one i at a time and does not assert independence between links.
Stop once s vertices remain missing. Multiplying the lower densities and integrating over delays summing to ≤v gives the law in G4 conditional on i, discounted by exp(−A),
times a common probability at least c(v)^(r−1). Here A is the sum of max(0,log f_j) for k=1,…,r−s−1 along that order.
The reference delays are independent exponentials of rates r−1,…,s+1. Adjoining the missing rates s,…,1 gives the maximum of r−1 independent unit exponentials by successive minima.
Empty path products use one.

**G7 [last s vertices].** At terminal S=S_{r−s}, the remaining s-sets T have dual charges d_T=u_{S∪T}/w[S] of total q(S).
Every nonempty subtest U has total charge at most w[U]. With counts Z_j in the last δ interval let X=∑_T d_T ∏_{j∈T} Z_j/(δ w_j), where the product includes all denominators.
Then E X=q(S). In the second moment a shared vertex contributes the factor 1+1/(δ w_j).
Expanding over nonempty shared subsets and using the subtest constraints gives Var X≤q(S)((1+1/δ)^s−1).
Since q(S)≤1, Pr(X>0)≥q(S)(1+1/δ)^(−s) by Cauchy. A positive X completes the row. Earlier arrivals unused by G6 can only help.

**G8 [combination, uses G3–G7].** Write D_k=E L(S_k). In G3 lower bound w_i by w_i q({i}), combine the path and final probabilities, and average over G4.
Jensen gives

    h(1)/M ≥ (r/B)c(B/r) c(v)^(r−1) (1+1/δ)^(−s) exp(−D_{r−s}−EA),
    EA ≤ ∑_{k=1}^{r−s−1} (D_k/(r−k)+√(2 D_k/(r−k))).

Under G1 take fixed 0<δ<1/3 and s=ceil(δr). All D_k=o(r) uniformly, so the sum is o(r).
Taking r-th roots gives at least c(1−δ)(1+1/δ)^(−δ) in the lower limit. Now let δ decrease to zero.

**G9 [averaged version].** It suffices that log(B/r)=o(r) and ∑_{k=1}^{r−1} D_k=o(r²).
Choose s in [δr,2δr] with D_{r−s}=o(r) by averaging. Cauchy in G8 bounds EA by o(r) and the same limit follows with exponent −2δ.
In particular there is no need for a lower bound on every positive high-order codegree when the entropy sums are small.
For normalized systems, use M=m=|H|/D^r, D_k the mean log of the reciprocal fraction of the codegree cap under a uniform row and a uniform k-subset within it.
One cannot simply assume the averages vanish. A single edge with all prices 1/2 gives q(S)=2^(|S|−r) and sum D_k=r(r−1)log(2)/2. It has the desired bound by direct multiplication.

**G10 [replication].** With M=m and avoidance ≥1/2, G8–G9 and fixed-price rounding give limsup K^(1/r)≤1/c.
Taking disjoint copies of r batches of total price one, all transversals, realizes q(S)=1 wherever positive, B=r, and the lower root from [review §11](blueprint.md).
Both conditions survive arbitrary disjoint replication of the same system. A prescribed subexponential deficit budget including zero therefore has this same sharp supremal root.
The lower examples can use disjoint prime batches via the full cloning approximation, with a tiny overshoot in each batch price and strict slack in copy count.
For example, on a batch of price b≥1 use probabilities proportional to its prices and a dual of mass one per copy. Then q(S)=∏ b^(−1) over represented batches.
Taking each b≤1+1/r² gives uniform log deficit ≤1/r and a dual asymptotically optimal in ratio, since buying one whole batch costs ≤1+1/r². Pick the overshoot and maximum reciprocal sufficiently small after fixing r, so one fewer copy than the Poisson cutoff gives strict slack. In G10 any M=m exp(−o(r)) suffices.
For actual prime Bernoulli probabilities an upper bound follows by domination of the Poisson probabilities, provided the same structural hypotheses hold for the chosen dual.

**G11 [boundary].** G1 is about the existence of a large feasible dual with the stated property. Cyclic thinning in [review §5](blueprint.md) does not imply it.
G5 charges large changes along an ordered row and G3 separately controls dependence among the possible starting vertices. Neither cost is known here to be negligible for arbitrary systems.

**G12 [a second criterion with no log deficit floor].** One can run G6 to completion with s=δ=0, using all the time after the seed.
In G3 keep the full w_i, so the expectation under G4 is reweighted by 1/q(S_1).
Let J be the sum of max(0,log(q(S_k)/q(S_{k+1}))) over k=1,…,r−1. Telescoping gives exp(−A)/q(S_1)=exp(−J)/q(S_r). Thus

    h(1)/M ≥ (r/B)c(B/r)c(1−1/r)^(r−1) E[exp(−J)/q(S_r)].

In particular log(B/r)=o(r) and E J=o(r) suffice even when G9 fails. The isolated edge in G9 has J=0.
The same applies if all positive q(S) are nondecreasing along inclusions. Then B=r by the identity in G3.
For uniform weights 1/D this condition simply asks that every positive codegree one level deeper is at least 1/D times its parent's codegree, starting with singleton parents.

**G13 [genuine barrier to this algorithm].** Take the four edges of a path on five vertices, all prices 1/2. This is normalized at D=2, m=1.
The two end vertices have q=1/2 and the three internal ones q=1. Every edge has q=1. Form n disjoint AND copies, of rank 2n, with m=1.
Here q(S) factors over the blocks on setting q(empty)=1 locally. Under G4 the internal orders in the blocks are independent.
Each block first visits an end vertex with probability 1/4. In this case it contributes log 2 to J unless it provided the global first entry.
Consequently E exp(−J) lies between (7/8)^n and 2(7/8)^n. The support load B grows only linearly.

**G14 [uses G13].** Even evaluating the one-path algorithm exactly cannot fix this exponential loss. In an untouched block the accepted first arrival has rate 2.
It is at an end with probability 1/4, leaving one partner of total rate 1/2. Otherwise two partners remain with rate 1.
The probability of finishing an untouched block in time one is

    d=∫₀¹ 2 exp(−2z) [c((1−z)/2)/4 + 3c(1−z)/4] dz < c(1)^2,

by comparison with rates 2 then 1. Since multipliers and random decisions within each block depend only on that block, their successes are independent.
Even after granting a successful seeded block and time one to every other block, a single G6 path succeeds with probability at most d^(n−1).
Trying every possible first vertex gives at most 5n d^(n−1). This obstruction is to the algorithm run to completion.
In one block the counts of independent sets of sizes 0,1,2,3 are 1,5,6,1. With z=exp(−1/2), the actual hit probability is c²+z²(1−z)³, strictly above c². Thus the product event is no counterexample to the conjectured hazard.

**G15 [comparison].** [Frankston–Kahn–Narayanan–Park §1, (4) and Proposition 1.5](https://arxiv.org/pdf/1910.13433#page=3) describe the uniform spread condition and its LP origin.
Their Theorem 1.6 concerns high probability at a logarithmically amplified density. Here G4 uses a spread upper bound conditionally after revealing a prefix.
The denominator q(S) records how much is lost by that conditioning. G5 bounds a different cost at unchanged density, the logarithm of the loss when capping individual extension rates.

**G16 [a sharp online obstruction, strengthens G14].** The same d^n is the optimum for the following class of procedures on the unseeded n-block example.
Read independent rate-1/2 arrivals chronologically. Accept or discard the current point, using any private randomness, previous observations and decisions in all blocks.
Accepted vertices must extend a prefix of a row and cannot be withdrawn. A discarded point cannot later be used, but a fresh arrival of the same label is eligible.
Success means accepting a whole row by time one. A new point in a block can only change the accepted prefix in that block.

**G17 [uses G16].** With u time left, assign a finished block value 1 and a block with one vertex value c(λu), λ the total partner rate.
Give an untouched block value d(u), defined by G14 with time u instead of one. Putting z=exp(−u/2) gives

    d(u)=3(1−z²)²/4+(1−4z/3+z⁴/3)/4,
    c(u/2)−d(u)=z(1−z)(5z²+5z−4)/6 ≥0    (3/5≤z≤1).

Here exp(1/2)<5/3. Thus even the less useful first arrival improves or preserves the current value. The sum over possible arrivals of rate times maximal value increase equals the derivative with respect to u in every state.
For the untouched state this is d'(u)=2(c(u/2)/4+3c(u)/4−d(u)). The one-vertex identity is c(λu)'=λ(1−c(λu)).
Take the product of values over blocks. An arrival changes only one factor, so the product has the same derivative identity.
Consequently its expected value cannot increase in elapsed time. On a time step b the deterministic decrease cancels the maximal expected jump to first order, with error O_n(b²) by bounded second derivatives and the probability of multiple arrivals.
Sum over a partition and let its mesh vanish. The terminal value is exactly the indicator of success. Greedy acceptance attains equality.
Thus even a union of exp(o(n)) such strategies has probability at most exp(o(n)) d^n by the union bound. The estimate allows shared randomness and joint use of past information.
It says nothing against simultaneous retention of many alternative prefixes or revision of past decisions. The event itself still has probability at least c^(2n).
