# Wave 61F · Independent second opinions

Claude Sonnet 5.6 and Opus 5.6 reviewed the following results at high effort. The 28 distinct cards in the supplied list move from AUDITED to DOUBLE_AUDITED. The Wave 23B and 29B revision notes below summarize the local proofs and earlier amendments. The original numbered review text was unavailable.

## Sonnet

1. Wave 41B covers LINEAR, HEIGHT, TRIPLES, SIEVE, MOMENTS and ENERGY. In TRIPLES translate time by one common shift τ. The phase displacement of label v is vτ modulo one. Averaging in τ makes each displacement uniform, so the mean departure count averages to kq(1−q). Continuity gives a common shift with mean 1/3.
2. Wave 45D SPARSE uses the same estimate outside the finitely many shifts selected by unbalanced relations. For N=k+1 and k≥4 the bracket −20+112s−144s² increases to a negative value at s=1/5. For N=k and 58≤k<64 retain the factor (k−1)(k−2)/k² on the third factorial moment error by counting ordered distinct triples. This gives the required strict bound 7/2000. From 64 onward the original coarser error suffices since 4/k+48/k² decreases. The recorded card still starts at 64 in this case.
3. Wave 42B received ACCEPT for UNIFORM, DENSE, COVER, PRODUCT and GRID. Wave 41D VOID assumes dimension at least two. EXCESS uses h=23/250 and k=3. DIL_BOUND uses mesh 1/2000 augmented by all rescaled knots from the verifier.
4. Wave 37A Phase 2 received ACCEPT for CUBIC, SHORT_TRIPLES and QUADRATIC_FAMILY. Both Phase 1 barriers retain AUDITED.
5. Wave 23B promotes only MU_STAR_GT_3Q. BARRIER_W23B_ALLV_AMPLIFY and BARRIER_W23B_G2_AMPLIFY retain AUDITED.

### Wave 23B revision notes

- R1. The two-moment examples are abstract probability laws. For fixed μ>1 require the stated lower bound on k for all probabilities to be nonnegative.
- R2. At d=c/k the tree sum is O(log(k)/k). The harmonic sum is multiplied by 2d. For fixed μ>1 the resulting lower bound eventually becomes nonpositive.
- R3. The tiny uniform measure guarantee applies at 0.5275/k. The calculation starting at 0.53565/k is hypothetical.
- R4. Amplify only positive guarantees. In the one-gap argument 3/4 is a supremum. The quadratic estimate at the owner cutoff bounds the certified lower bound and gives no endpoint measure guarantee.

## Opus

1. Wave 32A review covers blueprint.md only. FIRST, STRIP, SPLIT, BAND, JITTER and MOMENTS advance. SCALE_CUT, ONE_LAYER, DILATION and RAW_DILATION retain AUDITED.
2. Wave 36A covers THM_VOLUME_ANCHOR and THM_DISPLACEMENT.
   - R1. In Step 7 use d_v=2/(Nv) ≤ 1/(10v) < 1/v for N≥20.
   - R2. For the anchor let u_i be the covectors, c_i the widths, w_i=c_i/|u_i|² and A the identity minus the sum of w_i u_i u_iᵀ. For displacement let Z count selected intervals at a uniform time, a=2−E Z, e=Pr(Z outside {1,4}) and δ=a+e. For speeds v and w use g=gcd(v,w), ℓ=vw/g and H=max(v,w)/g.
3. Wave 29B promotes only THM_W29B_CE_EXACT_FORM. THM_W29B_FOURIER_SLICE_RANK, THM_W29B_ORDER_HIERARCHY and BARRIER_W29B_RADIAL_ELLIPSOID retain AUDITED.

### Wave 29B revision notes

See Wave 31B Steps 20–29 for the amended arguments.

- R1. Use the projected cube for the clearance body. The central slice has a separate inradius.
- R2. For the radial tail reduce time to the half interval. A negative Dirichlet numerator requires time at least 1/(2k+1).
- R3. The two-sided volume estimate concerns the maximum inscribed ellipsoid volume. The upper bound alone applies to every inscribed ellipsoid.
- R4. Integrate the Fourier slice along the unit normal. Normalize real rank-one factors to mean one before applying the sign argument.
- R5. If all factors vanish on their bad arcs they may change sign elsewhere. Analyticity still precludes this case. Use a lower bound on the sine to upper-bound the weighted budget.
- R6. The radial Gaussian calculation uses the specified Gaussian difference extension. Arbitrary interpolations need separate justification.
- R7. Specify representatives when restricting to orbits. For the smoothed order-three construction subtract k²ε before normalizing to preserve the bad-set sign.
