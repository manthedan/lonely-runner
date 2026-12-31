# A local inequality at every diverging length

Sprint 5, written against commit fd415a45. The three companion proofs are [contact](../replays/sprint5_traces/contact.md), [lower limit](../replays/sprint5_traces/lower.md) and [application](../replays/sprint5_traces/application.md). The only proof dependency here is the explicit argument and arithmetic in [the homogeneous proof](sprint5_homogeneous.md), denoted H below. We use its Steps 3–15 with the changes proved here. This builds on the one-sided principle in a review of the height extension.

**1. Statement.** Let L be an integer tending to infinity, L≤n, and take any set V of integers in [1,3n−3L/4]. Write N(I)=n+LI and D(I)=2n+LI for real open intervals I. Count a miss at a reduced a/q, 0≤a<q, if no v in V satisfies ‖va/q‖≤1/n. On the following two order bands the same definition with < gives identical results. Suppose the total M of misses there is o(L²).

    N((−.15,−.03)),      D((−.35,−.02)).

Let A_e,A_o,E,B∈[0,1]. Assume the following inequalities in the limit on every fixed subinterval of the indicated offsets. Rates use the population of the specified parity as denominator.

* In N((−.31,0)) the even and odd omission rates have liminf at least A_e and A_o respectively.
* In D((−.35,0)) the even and odd selection rates have limsup at most E and B respectively.
* In N((0,.18)) the odd selection rate has limsup at most B.

If B>0 then

    E+B > min(A_e+A_o, 2(1+A_o)/3).                              (T)

There is no size assumption or restriction on the growth of n relative to L. The strict conclusion can fail at B=0 on either grid. These are upper and lower bounds, so (T) applies in particular with the tightest bounds. Step 8 gives a uniform finite formulation.

**2. Orders and clearance.** In all estimates on moving subintervals use the respective one-sided errors o(L), by upper and lower mesh approximation. Retain the five roles of H Step 7, replacing X,Y,U,Q and its interval called L there by

    N((−.20,−.16)), N((−.15,−.03)), N((0,.01)), D((−.15,−.02)), N((−.25,−.15)).

Write J for the last interval. All summands are actual integers. For B, A, YX, QX and Sum respectively the offsets of the sums in D lie in (−.15,−.02), (−.30,−.06), (−.35,−.19), (−.15,−.02), (−.25,−.14). The sums plus the smaller summand exceed 3n minus respectively .30L, .61L, .55L, .35L, .50L. Thus each inverse test requires one of its two summands or the sum. All these positions are inside the stated bands for their roles. The order and residue recover the two summands in order. The y in Y with missing y and 2y cost φ(y) misses each since 3y exceeds the height. No other tests are used.

Alternatively the strict clear measure p=o((L/n)³) suffices. At each miss the distance to the nearest integer is at least ⌈q/n⌉/q for every speed, giving a margin ≥.01L/n² on both bands. The disjoint arcs of radius L/(400n³) around the reduced fractions stay strictly clear since the height is ≤3n and the spacing is ≥1/(4n²). Hence M≤200n³p/L.

**3. Short intervals.** Throughout H Steps 3–15 replace the mark λ(x) by λ_L(x), the product of 1−1/p over the odd primes p≤L dividing x. For any interval of O(L) consecutive integers, also in one parity, the total reciprocal contribution from R<p≤L is O(L/R+log(2L)) by counting multiples. Consequently all CRT limit statements of H Step 3 hold at length proportional to L with the same product law, including fixed residue conditions and moving translates. This includes H Step 10's five translates. For the single-order costs in Step 2 only, use the full product. If L≤√n then φ(y)≥√(y/2) by factoring into prime powers, enough to force o(L) bad y. If L>√n, the same reciprocal estimate up to 3n has error O(log(3n))=o(L). H Step 4 gives F(0)=0, again forcing o(L) bad y.

**4. Coprimality.** All split tests have summands within .31L of n. The difference is nonzero and has absolute value <L in every role. Thus no prime >L can divide both. The pairs used to count coprimality at pivots are (y,u), (2y,u), (y,x), (q,x) and (u,v) respectively, with u odd, v odd, x of parity opposite y in YX and x even and q odd in QX. For A and QX use the equality of gcd with that of the summands. For A use λ_L(2y)=λ_L(y).

For any pivot role, the fraction of compatible partners coprime to the pivot is λ_L of the pivot up to o(1), uniformly off o(L) exceptional pivots. Indeed restricting to primes through fixed R gives the finite product with uniform count error O_R(1) by CRT. The total loss over all pivots from larger common primes is bounded up to an absolute factor by

    Σ_{R<p≤L} (L/p+1)² = O(L²/R + L log(2L)).

The average mark error is o(1) in the successive limits by Step 3. This proves convergence in mean absolute error, allowing a slowly vanishing exception threshold. The same pair estimate, divided by the fixed conditioning density before sending R to infinity, handles the tail in H Step 13. By recovery discard also o(L) pivots with more than o(L) missed pairs in each role. No pointwise estimate for coprimes in a long progression relative to the pivot is needed.

**5. Reconstruct the two scalar inequalities.** Suppose (T) fails. Put S=E+B, b=B, b_e=E, a_o=min(A_o,S), a_e=S−a_o and r=S/2. Then a_i≤A_i, b_e+b=2r and r+a_e≤1. Indeed a_e=0 or 3S/2−A_o≤1. In each moving subinterval of Y of length proportional to L, the fraction of simultaneous selections y,2y is at most (1−r)+E−1+o(1)=m+o(1), by Steps 2–3 and the bijection onto even labels. Thus m=E−r≥0. With t=a_e−b, d=a_o−b, this proves (1) of H Step 6, in fact 2m=t+d.

**6. Transfer of the positive-t argument.** Every partner rate in H Step 8 is used as an upper bound on selections. Steps 2–5 give all of its thresholds off o(L) pivots, including a_e≤F(2b), 1−F(1−t)≤b, and 2m≥1−F(1−d) for d>0 by the forced even y. Since b>0, d≤1−b<1. H Steps 4,5,9 imply (3). H Step 11 only subtracts a lower bound on forced joint selections from upper bounds on the two individual selection counts, giving (4). In H Steps 12–13 conditional on y=(u+v)/2 avoiding the first odd primes, the two marginal omission averages are bounded below by 1−b and b+d up to o(1). The norm bound 1/2 and variance bounds 1/4 are unchanged. For fixed u the y form a full consecutive interval of length .05L+O(1) in Y. Hence the unconditional simultaneous selection fraction there is at most m+o(1) and the conditional one at most m/w_P+o(1). With the common-prime estimate of Step 4 this yields (5). H Steps 14–15 exclude t>0 and t=0 with b<.5. These steps use the same 58,000 exact cells and the same five product tables.

**7. Translation at b=.5.** Here t=d=m=0. Discard the o(L) exceptional y including joint selections. As in H Step 10 take any h divisible by 15 in (0,.005L], and y in N((−.14,−.06)). The five translates y+ih can be chosen good with λ_L≥1−12/P, for fixed sufficiently large P and then L large, by Step 3 and CRT. At each, either the double is absent (A) or the label is absent (B). In either letter the sum of the two partner selection means on odd u in U is at most 1+o(1), each mean at most .5+o(1). The fraction of joint zeros is at most 12/P+o(1) by Step 4 and trial coverage. So the fraction of joint ones is also at most 12/P+o(1), and the U mean differs from .5 by at most 12/P+o(1). This recovers the complementary identities with total failure probability at most 24/P+o(1), combining both kinds of error. The 32 words yield adjacent A or distance-two B, hence equality at u and u+2h off O(L/P)+o_P(L) odd u in the overlap. Summing counts each same-class pair mod 30 once. Letting P grow after L shows each class constant up to o(L) errors, impossible for mean .5 on the 15 classes. This proves (T).

**8. Finite consequence.** For every β∈(0,1] there are a dyadic mesh, δ>0 and L₀ such that whenever L≥L₀ and B≥β, one of the following holds. Some one-sided rate bound fails by more than δ on a mesh interval, M≥δL², or the left side of (T) exceeds the right side by at least δ. Use all subintervals with endpoints on the mesh or at the original band ends. Otherwise take nested meshes of spacing 2⁻ʲ, δ=1/j and counterexamples with L≥j·2²ʲ. Pass to convergent parameters. Each fixed dyadic subinterval inherits the respective bounds. Endpoint approximation gives Step 1, contradicting failure of (T). Thus even exact covers cannot evade the test by making L grow arbitrarily slowly.

**9. What this tests.** If both low omission rates and high selection rates stabilize to matching sums at the two boundaries, with common upper odd rate b>0 and a_e+(a_e+a_o)/2≤1, then the two unshifted bands already force a contradiction. The result allows arbitrary behavior outside the small neighborhoods. It provides no automatic equality of boundary rates on a general list. The translate (n,2n] hits both bands by multiples and has A_e=A_o=E=B=1, illustrating why the second term in the minimum matters. The doubled grid gives equality with B=0.
