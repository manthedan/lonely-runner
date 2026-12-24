# Wave 67E results

All four results are AI-audited. Neither parent bridge is fully settled.

## Cooperation at zero starts

**THM_W67E_LINEAR_EDITS** gives a linear lower bound on the number of affected cores. At k≥15 and height ≤20k, failure would require at least (k+1)/2^60 holes in each seed g[1,k] for g in {2,4,6,12}, spread across at least (k+1)/2^90 cores. The proof permits assistance from every other core. It reserves one multiple for each partnered hole very near the top, then tests other holes on specially chosen unit classes. A second moment of q/φ(q) converts the resulting weighted cost to a linear count. This rules out a sublinear number of cooperating cores asymptotically. The explicit bounds do not resolve every finite pair or triple.

**THM_W67E_SIMULTANEOUS_EQUALITY** characterizes equality under simultaneous replacements q → bq in the top interval q>b(k+1)/(b+1). For instance, in 2[1,283] replace 560 and 564 by 1120 and 1128. Then L=1/284. A three-core example at k=23173 also has (k+1)L=1. Both beat the earlier sampled 201/200, and CRT gives equality for arbitrarily many cores. These examples preserve size. They do not demonstrate a net saving. All 35,424 indexed pair and triple screens at k=15,…,90 passed, including 17,808 with a one-speed saving from the seed.

## High valuations and half starts

**THM_W67E_PLANE_RETURN** converts a small nonzero return into an independent direction and rounds a witness on the resulting plane. For primitive speeds, strict passage follows above height 78,364,164,096 at eight with one arbitrary start or above 481,890,304 at seven with two arbitrary starts. It uses THM_VOLUME_ANCHOR, THM_W58E_ONE_SEVEN and THM_W62C_TWO_SIX.

**BARRIER_W67E_DYADIC_BRANCH** classifies all infinite failing dyadic branches at eight with at most one half start. Either a stationary coordinate is identically zero or the branch is proportional by a 2-adic unit to a bounded integral direction of clearance ≤1/9. For largest stationary valuation A≥44, the first passing depth is between A+1 and A+50. An explicit family has first depth A+2 and defeats any prescribed finite list of extra rational grids by choosing its odd multiplier and A. Steps 16a–f prove the repeated-row extension. After collapsing identical rows, the only possible repetition is a stationary speed shared with the half-start runner. The induction counts both rows. The shallow search keeps every matching lift. With four or six light rows the proof replaces the mover by a distinct speed on the same dyadic grid and tracks all witness denominators in Wave 58E. With five light rows an independent replay checks both placements of the pair, including the reflected cells. It covers 154 patterns with light twins and 136 with heavy twins.

The finite residual in **OPEN_W67E_FINITE_DEFECT** still requires a proof or exhaustive verification. At seven the single-start question already follows from THM_W58E_ONE_SEVEN. The outstanding half-start cases here are one at eight and two at seven. **OPEN_W67E_DENSE_CORES** records what remains of the multi-core question.

## Replay

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` in this directory. The verifier uses exact integer and rational arithmetic. It checks the finite screens, constants, equality certificates, mixed-phase lifts, heavy bases, reflected light cells and delay examples. In the repository it additionally calls the shared oracle for three controls. The universal proofs and reductions are in the numbered blueprint.
