# A boundary criterion for varying parity densities

Sprint 5. Use [the local inequality](blueprint.md). All bounds on limiting densities below are within their respective parities. The endpoint argument in Step 1 and the recentering observation in Step 5 were also given by the independent Astra window reviewer.

**1. Both zero cases.** In the notation of (T), let

    Δ = E+B − min(A_e+A_o, 2(1+A_o)/3).

Then Δ≥0. Equality is possible only at (A_e,A_o,E,B)=(0,0,0,0) or (0,1,1,0). Indeed the local proof covers B>0. For B=0 use only the B split y+u in that proof. For each retained omitted even y, the odd summands u and odd sums y+u both have selection upper bound zero. An odd omitted y permits instead even sums of rate ≤E. The argument with the truncated mark now gives A_e≤F(0)=0 and A_o≤F(E). In the notation of the homogeneous proof Step 5, F(E)<E for 0<E<1. This proves the assertion, and both tuples occur on the respective grids. The compactness proof of local Step 8 now works off any fixed neighborhood of these two tuples.

**2. Limiting profiles.** Fix 0<C<3, take integers n→∞ and sets V⊆[1,⌊Cn⌋], |V|≤n+o(n). Use either vanishing strict clear measure or o(n²) missed reduced unshifted fractions of order q≤2n excluding n,2n. Use either hit convention of the local proof. Pass to any weak limit of the selected even and odd counting measures rescaled by n in position and 2/n in mass. The two densities f_e,f_o are in [0,1] and extended by zero above C. Suppose they have the following one-sided traces in mean. For instance u is the limit as h↓0 of h⁻¹∫_{1−h}¹ f_e.

    u=f_e(1−), v=f_o(1−), w=f_o(1+), E=f_e(2−), z=f_o(2−), B=max(w,z).

Then E≥1−(u+v)/2, and

    E+B ≥ min(2−u−v, (4−2v)/3).                                  (A)

The second inequality is strict unless (u,v,E,B)=(1,1,0,0) or (1,0,1,0).

**3. Justification.** Choose fixed h decreasing to zero slowly, then L=⌊hn⌋. For each fixed h the rescaled counts converge at interval endpoints by absolute continuity. The definition of each trace gives its same limit over every fixed proportional subinterval by subtraction. A diagonal sequence ensures all such limits on rational offset intervals, L→∞ and either M=o(L²) or p=o((L/n)³). Use mesh approximation for arbitrary endpoints. The height condition holds eventually. Pair coverage in Y gives E≥1−(u+v)/2. Apply Step 1 with A_e=1−u and A_o=1−v. No constancy or residue independence in the interior is used.

**4. Stability.** Impose either of the following additional hypotheses.

1. For 0<C<3 use vanishing strict clear measure.
2. For C≤5/2 use the unshifted orders of Step 2 alone. This strengthens the original finite version using the new [contact proof](contact.md).

If the reverse weak inequality to (A) holds then min over g=1,2 of |V Δ g[1,n]| is o(n) on this converging subsequence. Indeed Step 2 gives z=0. In the first case, pass to any further profinite limit as in OBJ_ACTUAL_COVER, enlarging the cap to max(9/4,C). In Case 1 the native THM_TWO_SIDED_NEAR_UNIT_SAT makes all but o(n) odd labels with φ(q)/q sufficiently close to one present throughout a fixed band below 2n. Their limiting fraction within odd labels is positive and the same on each fixed subinterval, by CRT and the reciprocal prime tail. This contradicts z=0. Therefore THM_CASE2_ALL_HEIGHT applies and the dilation is 1 or 2. This rules out any subsequence a positive fractional distance from both grids.

In the second case z=0 and u=1 give both hypotheses of contact Step 1. Indeed u=1 gives positive integral on every left neighborhood of 1 by nonnegativity and the trace definition. The upper order band alone now finishes. More generally the [lower-limit criterion](lower.md) uses only (Z) and its two small families of lower orders in addition to the upper order band. Under either hypothesis both possible trace tuples determine the grid uniquely by convergence. It suffices that the trace assumptions and the reverse inequality hold on every weak limit to obtain the two-grid conclusion before extraction.

**An integral condition.** In particular it suffices that u≥E and

    u+v+E+max(w,z) ≤ ∫₀² (f_e+f_o).

In fact the integral is at most 2 by size, and u≥E≥1−(u+v)/2 implies 2−u−v≤(4−2v)/3. One family covered here has a nonincreasing even density on (0,2) and odd density satisfying just v+max(w,z)≤∫₀² f_o. This includes arbitrary nonincreasing convex odd densities on (0,2), by the midpoint inequality, and the two grids. The general criterion concerns five traces and allows variation on both unit intervals. It gives no result when the required comparison fails.

**5. Pointwise form.** Under just the test or measure assumptions of Step 2, without any trace or size assumptions, take a.e. x in (max(1/2,C/3),1). In (A) and the first inequality substitute

    u=f_e(x), v=w=f_o(x), E=f_e(2x), z=f_o(2x).

Both conclusions hold. In fact the only possible equality tuple is (1,0,1,0), since w=v. To see this take common Lebesgue points at x,2x, set n′=⌊xn⌋ and choose L=⌊hn⌋ as in Step 3. The two order bands satisfy q<n′<n or n<q<2n′. The integer residue cutoffs for 1/n′ and 1/n are identical there. The height fits for h small since 3x>C. In the measure case first use the elementary reduction to o(n²) misses from the homogeneous proof Step 2. Thus the same original labels pass the local hypothesis at parameter n′. Apply Step 1 at these centers.
