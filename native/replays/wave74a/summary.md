# Wave 74A results

**At C=3 the new uniform bound is limsup γ₀/N ≤ 746741/940992.**
Two 209-term dual certificates give the sharp costs of the separate refinements
for odd N with φ(N)/N bounded below positively. With sublinear discrepancy
at (6,24) the ratio is at least 4457/5616. At (12,12) it is at least
50909/64152. The (12,24) construction beats both. Every near-minimizer in
that regime must have linear discrepancy in both tests.

**At (3,13) a P₁ point of mass 215/18 improves the upper bound of 12.**
The verifier checks arbitrary integral normals using two auxiliary covers.
The point minimizes mass on the affine line of Step 2 plus the nonnegative
orthant. The unrestricted interval is now [32650/2901, 215/18], with the
lower endpoint from THM_W73A_JOINT_PRICING.

**In all four finite cases, x₁≥1 forces mass above N−1 in P₂.**
At (4,11) a mass-ten survivor has x₂₂ in [1/4,5/6] and every other
coordinate at most 3/4. The lower endpoint is from Wave 73A.
At (4,12) and (3,14) the mass cap gives x₁≤3/4. At (3,15) it gives
x₄₀≤4/5, and nine successive zeros exclude x₁≥1.

All four unrestricted second crossings, the exact unrestricted first minimum
at 13 and the global asymptotic rank gap remain open. Both theorems are AI-audited.
Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here.
