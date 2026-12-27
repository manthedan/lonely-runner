# Closed coverage at the original height and an exact cut below two thirds

**Step 1 [setting, THM_S8_ROUNDING_CLOSED].** Fix rational C≥1. Let n→∞, Vₙ⊂[1,Cn] integral, |Vₙ|≤n+o(n).
Assume pₙ→0, the circle measure where all ‖vt‖>1/n. Extract any weak density f on [0,C]×K, K=Ẑ with Haar probability,
using weight 1/n at (v/n,v). For every ε>0 and finite list of continuous tests there is ONE finite mask B
of closed rational intervals in [0,C] in residue classes modulo M, with common initial interval, approximating f on these tests and in mass within ε. For **every** determinant-one real frame (horizontal row R, vertical row Y) and primitive residue row J modulo M,
there is a nonzero integral column a with |Ya|≤1 and either Ra=0 or 0<Ra≤C and B(Ra,Ja)=1 (allow either sign of a).
Consequently {1≤v≤CN : B(v/N,v)=1} covers at closed radius 1/N for **every** integer N≥2. Unlike strict purification this needs no height or radius enlargement. It makes no strict endpoint assertion.

**Step 2 [native input THM_SOLENOID_PURIFICATION §§2–7].** We use these proof steps, not just its strict-window conclusion.
In their notation take rational δ>0 small. On U=(x,J,Z) with length, Haar on K and the refined one-variable compact coefficient tower,
there is a Boolean D supported on 0<x≤C, with marginal f except for filling (0,δ). At almost every real frame,
profinite frame (horizontal row J) and two-variable coefficient point z, some column m v, v primitive, m≥1, hits:
    0<m Rv≤C, |m Yv|<1, D(m U_v)=1, U_v=(Rv,Jv,R_v z). Here R_v restricts coefficients to v, and m acts by multiplication on position and residue, substitution on coefficients.
Write D_{m,k} for the conditional mean of D(mU) given x, residue mod k!, and one-variable stage k.
Outside one null set E these mean values converge to D(mU) for every m and all projected points are Lebesgue points at every k.
Conditionally on fixed real frame, profinite frame mod k! and z_k, the projected value D_{m,k}(Rv,Jv,R_v z_k)
times ζ(2) bounds a.e. the conditional hit probability at m v by native §6. Restriction at finite stages is a smooth submersion.
Enlarge D to D⁺ by adding mE for all m within the cap (null by invertible substitution), and all states at x=0,C.

**Step 3 [finite open lists].** Use a finite number of bounded real frame charts modulo integral basis changes outside the cusp.
Indeed if a nonzero vector has length <δ/2 it already hits by the initial interval or zero. Otherwise compact representatives suffice
as in THM_SOLENOID_PURIFICATION §11. By signed exchange of columns use R=(r,s), r>0, Y=(t,(1+st)/r).
Take open boxes with r bounded away from zero and bounded closures, containing all required representatives. Only finitely many nonzero integral columns a=(i,j) can enter the closed box 0≤Ra≤C, |Ya|≤1 by bounded inverse matrices.
Partition horizontal positions by the lines X_a=0,C for X_a=ir+js and all changes in ordering of
    t=(±r−j)/X_a
against one another and the vertical parameter box ends. These comparisons are linear after cancelling r:
(αr−j)X_b−(βr−l)X_a=r(α X_b−β X_a+i l−j h) for b=(h,l). Ignore identical comparisons.
Over each open polygon P and each nonempty open t-gap inside the box the list A of columns with 0<X_a<C and |Ya|<1 is fixed.
Every R in P has a positive-length t-gap. Thus for a.e. (R,F,z) there, F the profinite frame, this same A hits D by Step 2 and Fubini. Indeed the row test depends only on R,F,z, and the real frame law has positive smooth density in the chart.

**Step 4 [2–3, keeping a list on its own closure].** For EVERY R in the closed polygon, F,z, some a=m v in this very A hits D⁺.
If not, all its positions are strictly internal, U_v avoids E and D(m U_v)=0. Choose k making the sum of displayed
D_{m,k} values <1/(2ζ(2)). Fix F modulo k! and average over shrinking balls in R,z_k at the chosen point, restricting R to P.
The unconditional ball average of the absolute deviation of each projected mean from its central value tends to zero:
the map to (Rv,R_v z_k) is a smooth submersion so normalized images have bounded densities relative to comparable target balls.
Restriction to P costs only a bounded factor by its positive interior angle. Step 2 then bounds the limiting upper probability
of a hit in A by 1/2, contrary to Step 3. This also excludes A empty. A separate hit available only on the boundary would not suffice.

**Step 5 [4, THM_SOLENOID_PURIFICATION §§11–12, THM_SOLENOID_WINDOWS §5].** Enclose D⁺ in a relatively open set of excess measure <η in [0,C]×K×the tower.
Use open cylinders with null boundaries inside it. Each list covers its compact product of closed polygon, profinite frames and coefficient points
by the open inverse images of these cylinders. Take finite subcovers over all lists, include [0,δ) throughout, and add
finitely many more such cylinders approximating the open set to measure η by inner regularity. The union O uses one finite stage and differs from D by at most 2η in measure. Every list still hits for every point of this stage by surjectivity. Substitute the physical coefficient graph Z_L(x) of the cited steps.
For every R these values on all columns are restrictions of one two-variable point, so each list still hits everywhere on its closure. The horizontal integrals of O on the graphs against the fixed tests converge to the state integrals by native §12, also for these
relative cylinders since the two endpoints have null length. Choose L sufficiently large. The graph is continuous, giving relatively open
horizontal sets. Again take finite subcovers on the same closures, now by relative interiors of closed rational subintervals in those sets,
including [0,δ/2] and approximating their measure to η from inside. Thus the tests have errors O(δ+η) at fixed norms.

**Step 6 [3–5].** Any frame in the charts is a limit from some fixed open cell and t-gap, so its list from that gap stays within the
closed vertical bound. The closure argument supplies a hit or zero. Primitive residue rows lift to profinite frames, and basis changes
preserve the assertion. Choose δ,η sufficiently small. Apply to columns (v,i)↦(v/N,N(vt+i)) with J=(1,0), where nonzero
vertical columns at horizontal zero cannot hit. This proves Step 1. Conversely approximations with errors tending to zero on a dense
test family realize f by diagonal Riemann sums, for mass ≤1. In particular separated almost-covers can be replaced by exact closed
covers at the same height and asymptotic size, since distances to fixed integer grids are mass and interval-residue tests with null boundaries.

**Step 7 [THM_S8_GEOMETRY_FIVE §§4–8, OBJ_S8_ROUNDING_CUT].** Now C=9/4, b=2/3. Use its pure and eight two-generator lists verbatim
([geometry](../../blueprints/sprint8_geometry.md) §§5–6), with 0<u<v for two generators, s=u+v, r=2u+v, t'=u+2v. Use generic open cells, dropping boundary lines. For integral tests multiply the generators by n and the two input integers coprime. For measurable tests use the same linear forms on
real positions and marks, all pure marks and primitive pairs (no common prime), with length times Haar, a.e. For a finite mesh take arbitrary integer M≥1 and rational partition of [0,C] with b an endpoint. Retain all list incidences on open bins
and marks mod M, requiring gcd(i,j,M)=1 for pairs. Incidence means nonempty open input region, decidable by rational linear inequalities.
A Boolean solution gives pₙ→0 by geometry §4 on reading the bins at v/n with all endpoints selected.
Conversely any finite mask of Step 1 gives such a solution upon refining its endpoints. A missed open incidence costs Ω(n) or Ω(n²)
failed tests by progression counts, in the latter case imposing coprimality first at finitely many primes then bounding the remaining common
prime loss by O(n²∑_{p>P}p⁻²). The finite prime product is bounded below independently of P. This contradicts geometry §4.
**Step 7a [7, contact].** In fact a finite Boolean solution with endpoints filled covers at closed radius for every N≥2.
Otherwise at some time t the columns (X,Y)=(j/N,N(i+jt)) have no nonzero hit, even allowing X=0. By local finiteness
and closedness, the same holds in a box about (x,z,w)=(0,1/N,Nt) for X=ix+jz, Y=(i+wX)/z and mark j mod M.
Take 0<x<z on a smaller open box. For large n there are Ω(n²) coprime pairs (h,q)≡(0,1) mod M with (h/n,q/n) there by Step 7.
Let a be inverse to h mod q. A selected hit v at a/q+w/(nq) would give i=av−q·round(v(a/q+w/(nq))), v=ih+jq,
X=v/n and |Y|≤1, impossible. These clear intervals have length ≫1/n² and bounded overlap by reduced spacing and h<q,
contrary to Step 7. This argument requires the finite interval reading with filled endpoints, not arbitrary isolated integer tests.

**Step 8 [7, collapse to paths].** Fix an arbitrary measurable binary mask U on b<x<C. Drop lists with a selected upper entry
and erase the upper part of every remaining list. The only possible pair left is the pure dyad u,2u for u<1/3. A pure triple
starts above 3/8. In T one has v>b since 2u+v or u+2v exceeds C, or v>9/8. D and Ua have 2u>3/4 and v>1
(in Ua, s+2u>3 with s<C). Ub,Fb have v>1, Fs has v>7/8, and Mb has t'>2 so v>b.
In Ma only u,v could be low. If both were low then r<2,t'<2 and the first alternative fails. Hence s>9/8 and exclusion
of T(u,s) gives 3u+v≤9/4. But then u+2s=3u+2v<9/4+b<3, giving T(u,s) after all.

**Step 9 [7a–8, exact price P(U)].** If empty residuals occur on positive input measure put P=∞. Otherwise let A be all positions
and marks below b except singleton demands. Remove pure singletons directly, and remove a root u if a positive-measure fiber of
partners v (position and mark) demands it. Fubini gives exactly the mandatory selections up to null sets. Write D(x,j)=(2x,2j),
μ=length times Haar. Then the least full mass, for either Boolean or linear [0,1] completions with list sums ≥1 a.e., is
**P(U)=μ(U)+b−∑_{k≥1}(−1)^{k−1} μ(⋂_{i=0}^{k−1} D^{-i} A).** (1)
Indeed D preserves μ onto its image, multiplying length by two and halving arithmetic measure. Each terminal (z,j), b/2<z<b,
has ancestors indexed 0 through ν₂(j) a.s. They partition the lower region, with each index integrated against terminal measure
on its domain. Permissible omissions form independent sets on each consecutive run of A. In a run of length l the maximum is
⌈l/2⌉, attained measurably by alternating from its terminal side, also optimal fractionally by disjoint adjacent pairs.
This equals ∑_{k=1}^l (−1)^{k−1}(l−k+1). Each term in (1) has unsigned size ≤b/2^{k−1}. Moreover any feasible lower profile
rounds with exact pointwise mean by threshold W or 1−W according to binary valuation parity, W uniform in (0,1). For rational interval-residue U the entire price is computable exactly (rational or infinite). Project the open linear systems for singletons,
keeping only compatible residues. For fixed lower mark almost surely every compatible residue has a positive fraction of primitive
partners, since ∑_{p|mark}1/p<∞. Thus A is rational interval-residue modulo M, constant per class on (0,b/2^L) for some L≥1.
In term k>L substitute y=2^{k−1}x∈(0,b), retaining the starting mark j. The first k−L slots test only the doubling orbit mod M
in this initial strip, hence stabilize as a joint condition by k−L=M. The last L slots depend only on y and 2^{k−L}j mod M.
Thus after removing 2^{1−k} the unsigned terms are eventually periodic rationals. Sum by geometric series.
Moreover every such U with finite price yields exact closed covers of size NP(U)+O_U(log N). In each dyadic shell
(b/2^{h+1},b/2^h), the optimal alternating choice only reads A at a point and its successive doubles up to the terminal.
Each positive endpoint of A pulls back to at most one interior cut per shell. Modulus M still suffices. For given N fill
the prefix below b/2^h≤1/N with minimal such h, and all mesh endpoints. The finite mask satisfies Step 7 by positive measure
of any open incidence, hence Step 7a applies. Progression counts cost O_U(1) per shell. The upper mask changes only at endpoints.
On a fixed mesh with full prefix b/2^k and all changes of real doubling depth above it inserted, residual edges are bipartite
by depth parity, so the mesh-restricted linear optimum also rounds exactly (it may exceed (1)). Equivalently pay fixed and singleton
costs then maximum fractional matching with capacities bin length divided by M, by vertex-cover duality.

**Step 10 [6–9,13, upper-only criterion].** Grid stability at 9/4 means o(n) edits to a nearest grid under Step 1. Equivalently: For each η>0 the infimum of P over U at L¹ distance ≥η on (b,C) from BOTH grid restrictions is >1.
One may take all measurable U or just rational interval-residue U. The grids are 1_{x<1} and 1_{x<2, mark even}.
A violating sequence gives separated almost-covers by integerizing the optimal completions as in Step 13 below.
Conversely from a separated subsequence extract f and take finite masks approaching f weakly by Step 1. By Step 7 their upper
prices are at most their masses. If f coincides with one grid on (b,C), it coincides everywhere. Indeed for 0<u<b,
9/8<v<7/6 the second T row applies. For the first grid both upper roles are absent. For the second they are absent
on odd partners when u has even mark. Almost every root admits positive measure of such primitive partners by Step 9.
Hence the lower grid entries are full, and mass ≤1 forces equality. Linear list sums pass to f from the finite masks:
each slot has bounded pushforward density, so test against bounded functions on the input domain and approximate the resulting
densities in L¹ by continuous functions. Grid distances on either range also pass. This proves the equivalence.

**Step 11 [7, sharpness for linear rounding].** For ANY larger cutoff c≤9/4 choose small rational h>0 with
2/3+17h<min(c,3/4). Set x_i=2/3+a_i h for a_i=1,4,16, and e=h/100. Use half on intervals I_i of radius e there,
zero on intervals of radii 2e,3e at x_i+x_j,x_i+2x_j respectively for i<j, one elsewhere, independently of marks.
All linear tests hold. The least slot is below one, so a possible violation must start in some I_i. Its double is full since
2a_i avoids every pair sum, handling pure, D and Ua. Ub and both F rows have a full partner in (7/8,9/8).
In a remaining pair test another half suffices, but a zero partner v>4/3 makes T impossible (s>2,t'>3,2u+3v>4)
and makes r,t'>9/4 in the respective M rows. Yet every I_i×I_j, i<j, gives Mb with both upper outputs zero.
With these zeros held fixed, Boolean solutions must pay ≥2 in summed conditional odd means on the three intervals, versus 3/2.
Indeed sample positions independently uniformly and three odd marks pairwise primitive. At each odd prime p independently assign a zero
residue to each possible single index with probability 1/p, none with probability 1−3/p, then draw all nonzeros uniformly independently
and use Haar higher digits. Each mark is odd Haar and each pair law is absolutely continuous against odd product by summable O(p⁻²)
total variation from product (finite replacements converge in variation). Every pair therefore requires at least one selection.
Thus no jointly measurable marginal-preserving rounding exists. Any zero interval below c also stays zero a.e. by its marginal.
This is sharp for the linear projection, not a weak actual profile, nor a mass-one counterexample.

**Step 12 [7, genuine limits allow a larger cutoff].** Suppose f∈[0,1] is binary above ONE, with no conductor restriction.
It occurs as a weak limit of pₙ→0 sequences iff on a.e. list some slot is full or two slots u,2u below one sum to ≥1.
No budget here (impose ∫f≤1 for size ≤n+o(n)). Indeed below one each list has at most u,v, or u,2u, by Step 7's domains:
s>1, multiples 3u in pure triples exceed one, and D,Ua have v>1. For necessity take joint limits of all list bits over
unrestricted integer inputs in the domain. Each slot has conditional mean f at that output by progression counting (multiples m
map a residue mod q onto one mod mq under scaling). For a primitive linear form complete to a unimodular coordinate pair,
then use product convergence and null real boundaries. The bits at u,v are independent conditionally by product convergence.
Primitivity can be imposed afterwards by the tail bound in Step 7. The upper bits are deterministic and geometry §4 excludes
joint misses. With two independent lower roles one must be full. For a dyad the union bound suffices.

**Step 13 [12, converse].** Alternate thresholds under doubling below one, using e.g. the parity of the binary valuation of the mark. The fixed upper and rounded lower meet every list a.e., for every constant seed in (0,1), with exact marginal in expectation.
To preserve weak limits use seed {L log₂ x} for integer L→∞ (assign 1/2 at exceptional zeros). It agrees on doubles.
Each binary mask thus hits a.e. and converges weakly as a sequence to f. Indeed after the logarithmic change these seeds are
asymptotically uniform on every measurable set of finite base measure by interval approximation, then approximate f uniformly by
finite-valued lower and upper bounds. For a fixed such binary mask approximate in L¹ by finite interval-residue masks.
The failed list measures tend to zero by bounded slot pushforwards, also for doubles by the real and arithmetic Jacobians.
Integerize each fixed approximation with all endpoints selected. Progression counts and the prime tail give the same limiting miss
rates. Diagonalize and apply geometry §4 to finish. This characterizes the binary upper regime, not arbitrary fractional upper limits.

**Step 14 [scope].** THM_S8_CHORDS_LAYERS §6 rounds two lifts on a fixed mesh. Here fixing the upper mask leaves paths across all geometry rows.
Next test the odd and even terms of (1) jointly against upper omissions, retaining the same available set A in every term. The replay checks algebra and controls, not the analytic arguments. Stability remains open.
