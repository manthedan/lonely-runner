# Wave 53D · Companion audit of [Wave 52D](../wave52d/blueprint.md)

The independent offline Claude Opus 5.6 (`xhigh`) review returned `MINOR_REVISION`.
The following amendments govern the audited cards. The replay pins the original manifest and checks every file digest.

1. **Step 1, explicit hypothesis.** The definition of `OBJ_W32A_DILATION` in `native/objects.yaml`
   already requires ordered factorial measure bounded by its product. In part (i) assume stationarity,
   unit lengths, positive finite intensity m, all principal dilations and product-dominated
   (hence exact product by `THM_W35A_HARMONIC_COLLAPSE`) off-diagonal second factorial moment measure
   `(m * Leb x Haar)^{otimes 2}`, including finite local second moments.
   The distinct-point term cancels the product of the means. The diagonal contributes
   `m |I intersect J| / lcm(d,e)` since a shared mark belongs to both subgroups exactly on their intersection.
2. **Why this matters.** Let θ be uniform on [0,1), κ independent Haar on the profinite integers.
   The marked integer lattice {(n+θ, n+κ)} is stationary by reindexing and Haar translation.
   At dilation d, write κ=−r+dκ′ with r uniform in {0,...,d−1} and κ′ independent Haar.
   The selected points have n=r+dj, giving new independent phases (r+θ)/d and κ′.
   Yet `Var X_1([0,1)) = 0 != m = 1`. Dilation alone cannot supply the covariance formula.
3. **Steps 2–7.** In Step 4 choose actual triggers beyond d²+2d as stated. For an illustrative
   dyadic chain starting at two use `4*d*d` (strict even at two). This only illustrates the spacing,
   since a predetermined chain need not consist of triggers. The singularity and linear prediction rank conclusions stand.
4. **Step 8.** Bases act on column vectors, longitudinal coordinate last. The last inverse row thus
   contracts the longitudinal interval by 1/B at the diagonal basis. The separate layer argument needs no pair hypothesis.
5. **Steps 9–11.** Among all m < 2, the minimum possible integer cap in this system is exactly five,
   attained at m = 19/10. For cap four the expected product (X₁−1)(X₁−4) is (m−2)² > 0,
   contradicting its pointwise sign. Even cap five fails at m = 13/10 since
   `E[(X_1-1)(X_1-5)] = m²-5m+5 = 19/100 > 0`.
   The independent replay reads only the rational word data. The (4,1,5) discrepancy rules out
   full vector-law invariance of this witness. Both cards are audited. Existence in the full model remains open.
