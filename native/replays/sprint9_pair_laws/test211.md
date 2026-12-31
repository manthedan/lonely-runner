<!-- Sprint 9 (27 December 2026) source file round11/chain/TEST.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# A test of the same pair with two different laws

27 December 2026. Exact replay and output. This is a finite diagnostic for [Direct §§11–18](direct.md). The grid locations, weights and displacement are chosen for this example. They do not claim the asymptotic window parameters or the scale algorithm would select these data. In particular no distribution theorem for primes is needed for this test.

## 1. An isolated anchor with genuine conditioning

Let n=211, g=13, W=2n²(n−1)+1=18698821. Use

    X = [1,210] ∖ {2,3}   in integers
    V = g X ∪ {W,gW},     I = {125g,127g}
    t₀ = 1/(ng),          h = 1/(2W).

The 210 labels are distinct and positive. The verifier checks all closed inequalities at t₀. Labels g and 210g tie there from opposite sides, isolating it. The pinned oracle gives the stationary list X strict length 1459/264594, so the full list is below the 5/n shortcut. No claim that every full safe point is isolated is needed.

Use the 16 rows (p,k,J₁,J₂) in the grid table, or only the first five. Choose a row uniformly. Put mass 1/3 at t₀ and 1/3 on each of two laws as follows. With J=J₁ or J₂ put

    Y=(k/n+J)/p,       t=(Y+δ+K)/g.

Take δ initially uniform on [−h,h]. Given δ, take K uniform among the residues modulo g avoiding the strict hit by W. Then within the position reject a strict hit by gW. This gives one law, chosen without seeing an output. Each position has exactly one enlarged core contact at distance ≤(1+1/n)/n, respectively 125 and 127 in X, moving since p does not divide it. The entire displacement keeps that owner strictly hit and every other core label strictly safe by the verified margins. The anchor and both conditional laws are thus on the actual closed deletion K_I.

The phase x=W(Y+δ) ranges over length one. As W is a unit modulo g and 2g<n, the first test forbids exactly one K when ‖x‖<g/n and none otherwise. Translating x by an integer just renumbers K. The final rejection depends only on ‖x‖<1/n. Its acceptance is a=209/211 at each position. On the accepted sample the probability that the first test banned a residue is 24/209. If instead we started with independent uniform K and δ and conditioned them jointly on passing both tests, the probability would be 288/2693. The difference tests the order of conditioning. The replay checks the cells and boundary decisions over a full cycle. Endpoints have zero δ-mass.

## 2. Both laws pass through n², including both erased labels

If g does not divide an output u, among the 13 lifts at most one is hit. At least 12 are available even after the first test, and the second test leaves that conditional law unchanged. The total cost is ≤(1+2/12)/3=7/18 at **every** such output.

Write u=gv otherwise. The lift disappears, so before final rejection the two shifted costs can be evaluated at the same uniform δ since their marginals are unchanged. The final costs are bounded by their respective initial costs divided by a. If p does not divide v, the phase difference is v(J₁−J₂)/p of norm ≥1/p>2/n. The two costs sum to ≤1 before rejection.

For u≤n² we have v≤3424 and vh<1/n. If n does not divide v, the anchor misses. Where p divides v both shifted phases before displacement equal (v/p)k/n modulo one. This is a nonzero residue divided by n. At a tie at most half of the symmetric displacements hit, and at any larger distance none hit. Again the two initial costs sum to ≤1. Thus this case costs ≤1/(3a). If n divides v, write v=nm with m≤16. Each p exceeds m and the checked k+nJ is nonzero modulo p. The shifted phases have norm ≥1/p>1/n+vh, so only the anchor hits. This proves the 7/18 bound for both laws, and H=n²=44521 exceeds 1625 and 1651.

## 3. The five-grid law fails above half

Take m=31·37=1147 and u=gnm=3146221. The anchor hits. In the first two grids both shifted positions start at phase zero. The symmetric phase interval has half-length mn/(2W) between 1/n and 1/2. The initial hit fraction b=2W/(n²m) is reduced at worst to (b−(1−a))/a by final rejection. Even ignoring all three other grids, the load is at least

    1/3 + (4/15)(b−(1−a))/a = 400562197/758723295 > 1/2.

This disproves an inference from passing **one** large horizon, even with strict slack below 2/5 and both erased labels tested, to that same law working at every height. It leaves intact the implication to existence of an ordinary point. The next part excludes any interpretation as a counterexample on the prescribed pair itself.

## 4. A complete all-output certificate for the sixteen-grid law

Continue with u=gv. An initial shifted cost is always at most 2/n + 1/(nvh). Indeed on a phase interval of length 2vh, full periods cost exactly their mean and the remainder costs at most 2/n in length.

When n does not divide v and v≤4W/n, at most three displayed p divide v since their four smallest have product exceeding 4W/n. Use cost two on each exceptional row and cost one on the rest for the sum before rejection. Including the missing anchor gives 19/(48a)=211/528. Above 4W/n the interval bound gives at most (2/3)(2/n+1/2)/a, smaller.

For v=mn the anchor hits. The two shifted phases are m(k+nJ)/p modulo one, retaining the J term at **each** position. For 1≤m≤10500 the script sums the exact initial fractions over all 32 positions. In coordinates of period 2Wnp the center is 2Wn(m(k+nJ) mod p), the hit radius 2Wp and the phase half-span mn²p. The function

    P(t) = 4Wp floor((t+2Wp)/(2Wnp)) + min((t+2Wp) mod (2Wnp), 4Wp)

has derivative equal almost everywhere to the periodic hit indicator. Difference its endpoints and divide by twice the half-span. The verifier also reduces u times the actual position numerator modulo gnp and intersects the segment with the single nearest hit interval, possible since shift plus radius is below half a period over this scan. The largest sum is 149590568/51065587 at m=1147, giving load ≤119861927/303489318 after rejection and mixing. For m>10500 the interval bound gives

    1/3 + (2/(3a))(2/n+2W/(10500 n²)) = 136674196/347279625.

The largest of all upper bounds is **211/528 < 2/5**. This is one law on a full deletion, with unrestricted outputs. The grid selection is a diagnostic chosen for a narrow margin. No claim of optimality or many pairs at this n follows.
