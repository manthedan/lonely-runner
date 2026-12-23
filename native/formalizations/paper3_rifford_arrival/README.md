# Paper 3: exact small cases, first-arrival witnesses, progressions, dispersion and outliers

Lean 4 package for [`manuscript.tex`](../../../paper/rifford-first-arrival/manuscript.tex): the exact
values `S₁ = 1/2`, `S₂ = 2/3`, `S₃ = 3/4`, `S₄ = 31/45`, `S₅ = 95/66` with both bounds, all of Theorem 1.1 on
five speeds, the lower bounds for `S₆`, `S₇` and the table of Section 6, all lemmas of Section 2 on trains,
chains, bound matrices and components, and the results for general `k`: Theorems 1.4, 1.5, 1.7, 1.8 and 4.8,
and Propositions 4.9, 4.11 and 5.2. What is left out rests on large computer searches and is listed below.
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in [`paper1_fourier_certificates`](../paper1_fourier_certificates).

`tau v` is the paper's `τ(v) = v₁ · inf {t > 0 : ‖vᵢ t‖ ≥ 1/(k+1) for all i}`, over real times and
real speeds, with values in `EReal` (`⊤` if there is no good time). `S k` is its supremum over
increasing vectors of positive reals, and `SInt k` the supremum over integer speeds. Distances to the
nearest integer are norms in Mathlib's `UnitAddCircle`. `arrivals v` is the set of good times in laps
of the slowest runner. Each first arrival below is proved as `IsLeast (arrivals v) x`: `x` is a good
time and no earlier time is good. Runners are numbered from `0`.

## What is proved

| Manuscript | Lean (`Paper3.`) | Statement |
|---|---|---|
| (1.1) | `tau_eq_mul_sInf`, `isLeast_arrivals` | if `v` has a good time, `τ(v)` is the real number `v₁ · inf {…}` and the infimum is a minimum |
| §1 | `isLeast_of_ratio_le`, `le_of_mem_arrivals` | `τ(v) ≥ 1/(k+1)` always, with equality if `v_k ≤ k v₁` |
| §1 | `S_one`, `tau_one` | **`S₁ = 1/2`**, attained by every speed |
| §1 | `S_two`, `tau_two_lt`, `isLeast_fam2` | **`S₂ = 2/3`**; `τ(v) < 2/3` for every pair, and `τ(n, 2n+1) = 4n/(3(2n+1))` |
| §1 | `S_three`, `tau_three_lt`, `isLeast_fam3` | **`S₃ = 3/4`**; `τ(v) < 3/4` for every triple, and `τ(n, 2n, 3n+1) = 9n/(4(3n+1))` for `n ≥ 4` |
| §1 | `S_four`, `tau_four_lt`, `isLeast_fam4` | **`S₄ = 31/45`**; `τ(v) < 31/45` for all four speeds, and `τ(11n, 24n+1, 36n+1, 99n+1) = 341n/(5(99n+1))` for `n ≥ 2` |
| §1 | `SInt_one`, `SInt_two`, `SInt_three`, `SInt_four` | the same four values over integer speeds |
| Thm. 1.1 | `S_five`, `SInt_five`, `tau_five_lt` | **`S₅ = 95/66`**, for real and for integer speeds; `τ(v) < 95/66` for all five speeds |
| Thm. 1.1, (1.2) | `exists_late_iff`, `ratio_of_late` | a vector with `τ(v) > 5/6` and `v₅/v₁ = ρ` exists if and only if `5 < ρ < 1235/187` |
| Thm. 1.1, (1.3) | `iSup_tau_eq_profile`, `tau_le_profile` | for each such `ρ` the supremum of `6τ(v)` over all `v` with `v₅/v₁ = ρ` is `Φ(ρ)` (`fiveProfile`) |
| Thm. 1.1 | `profile_attained_iff`, `tau_lt_profile` | this supremum is attained if and only if `ρ ≥ 89167/14399` |
| Prop. 3.1 | `not_cover_five_fast` | the trains of `17/5 ≤ a < b < c < e` do not cover `[1, 5]` |
| §1 | `S_four_lt_S_three`, `S_four_lt_S_five` | `S₃ > S₄ < S₅` |
| §1, Rifford | `not_late_of_le_four`, `exists_isGood_of_le_four` | for `k ≤ 4` there is a good time, and `τ(v) ≤ k/(k+1)`: no vector is late |
| (2.1), (2.2) | `norm_lt_iff_mem_train`, `lt_tau_iff_cover`, `late_iff_cover` | with `v₁ = 1`: `τ(v) > X/(k+1)` exactly when the trains cover `[1, X]`; `v` is late exactly when the trains of `v₂, …, v_k` cover `[1, k]` |
| Lemma 2.1(a) | `chain_le`, `isLeast_of_chain` | integer speeds: a chain of forbidden intervals is a lower bound for every good time; if its last endpoint is good, it is the first arrival |
| Lemma 2.1(a), (b) | `chainEnd_value_le`, `exists_jump` | real speeds: endpoints of chains are at most `T(v)`; an endpoint that is not good admits a jump |
| Lemma 2.1(c) | `exists_chain_isLeast`, `exists_chain_tau_eq` | if chains have bounded length, `T(v)` is finite and is the largest endpoint value of a chain |
| Lemma 2.1(d) | `exists_shortest_chain` | if `T(v) > X`, some chain passes `X`, and a shortest one satisfies (2.4) |
| Lemma 2.1 | `lt_tau_iff_chain` | `τ(v) > X/(k+1)` exactly when some chain passes `X` |
| Lemma 2.2(a) | `extension_iff`, `extension_nonempty`, `exists_extension`, `exists_ratioBounds` | for a matrix with (2.6), the admissible values of one more speed form the nonempty interval (2.7), and partial solutions extend, over any ordered field |
| Lemma 2.2(b) | `update_unsolvable`, `ratioBounds_update_iff`, `IsClosedBounds.update` | one more constraint contradicts the system or gives the matrix (2.8), which again has (2.6) |
| Def. 2.3 | `searchPath_spec`, `exists_searchPath`, `searchPath_realized`, `tau_eq_of_finite_search` | the chain search: every chain with `v_k < Λv₁` appears, every node is realized by rational speeds, and a finite search gives `τ(v)` |
| Lemma 2.4 | `AffineJump.jump`, `isLeast_fam` | a chain and the first arrival for a whole family `v = nA + B`, `n ≥ 1`, from finitely many integer inequalities |
| Lemma 2.5 | `component_two`, `component_three`, `of_cover_three` | components of the union of two or three trains, `D ≥ 6`: length less than `4p`, less than `2p+8q`; the bounds (c) for a covered interval of length `D-2` |
| Lemma 2.6 | `clear_grid` | clearing a grid: under (2.11) there is a good time close to `M/q`, where all fast phases lie in one translate of `ℤ/q` |
| Rem. 2.11(i) | `shifted_progression` | speeds `N+j` with starts `j/k`: no good time during the first `R` laps if `N > 2k(k+1)R` |
| Rem. 2.11(ii) | `first_intervals` | for `k ≥ 6` a chain that uses only first intervals stays below `k` |
| Thm. 1.1, Rem. 3.4, (3.5) | `isLeast_fam5`, `tau_fam5` | `τ = 475n / (3(110n+1))` for `v = n(38,90,110,145,190) + (0,0,1,1,1)`, every `n ≥ 1` |
| Thm. 1.1 | `S_five_ge`, `five_le_SInt` | the lower bound `S₅ ≥ 95/66`, already over integer speeds |
| Rem. 3.4 | `tau_exceptional5` | `τ(79,228,300,396,518) = 553/444` |
| Thm. 1.2, (3.8) | `isLeast_fam6`, `tau_fam6` | `τ = 50·3509n / (7(19140n+1))` for `v = n(3509,8580,11310,14520,19140,21054) + (0,1,1,1,1,1)` |
| Thm. 1.2 | `S_six_ge`, `six_le_SInt` | `S₆ ≥ 55/42`, already over integer speeds |
| Thm. 1.3, (5.2), Table 2 | `isLeast_fam7`, `tau_fam7` | `τ = 26433n / (8(2209n+2))` for `v = n(297,698,931,1243,1551,1719,2209) + (0,2,1,2,1,2,2)` |
| Thm. 1.3 | `S_seven_ge`, `seven_le_SInt` | `S₇ ≥ 26433/17672`, already over integer speeds |
| §6, table, `k = 9` | `isLeast_witness9`, `tau_witness9` | `τ(2000,4596,5642,6479,8056,10239,12308,15043,18006) = 5050/3077` |
| §6 | `S_nine_ge`, `nine_le_SInt` | `S₉ ≥ 5050/3077` |
| §6, table, the other rows | `isLeast_witness8`, `isLeast_witness10`, `…11`, `…12`, `…14`, `…16` | the exact first arrivals `56875/41787`, `277500/170357`, `10625/6486`, `236000/161681`, `728/543`, `410000/301597` |
| §6 | `S_eight_ge`, `S_ten_ge`, `S_eleven_ge`, `S_twelve_ge`, `S_fourteen_ge`, `S_sixteen_ge` | these numbers are lower bounds for `S₈`, `S₁₀`, `S₁₁`, `S₁₂`, `S₁₄`, `S₁₆`, already over integer speeds |
| §6, Bonfioli's family | `slow7_first_lap` | up to `8/9` of a lap the first seven runners are clear exactly at `n/289251`, `n ∈ {40000,50000,140000,175000}` |
| §6, Bonfioli's family | `bonfioli_late` | `τ(v(j)) ≥ 328000/289251 > 1.13` for every `j`, although `v₈/v₁ → ∞` (`tendsto_bonfioli_ratio`) |
| §6, Bonfioli's family | `isLeast_bonfioli`, `tau_bonfioli` | the exact value for every `j ≥ 1`: `328000/289251` if `5 ∤ j`, and `1000(2952j+5)/(2603259j)` if `5 ∣ j` |
| §6 | `no_ratio_cutoff_eight` | for every `Λ` there are eight integer speeds with `v₈/v₁ > Λ` and `8/9 < τ(v) < ∞` |
| (4.1) | `integral_phi`, `integral_sq_psi` | `∫φ = 1` and `I = ∫u²ψ = 4/105` |
| (4.5) | `cert1A`, `cert1B`, `cert1C` | the three certificates for (4.2): `2y⁵Δ ≥ 0` on the regions (4.4), for real `N ≥ 0` and `q, σ ∈ [0,1]` |
| (4.5) | `cert2A`, `cert2B`, `cert2C` | the three certificates for (4.3) |
| Lemma 4.1 | `quadrature_upper`, `quadrature_lower` | the inequalities (4.2) and (4.3), for the infinite sums over `j ≥ 1` and both signs `e = ±x` |
| (4.1) | `isGreatest_phi` | `max φ = 1296/625` |
| Thm. 1.7(i) | `barrier_attained` | for `0 < δ ≤ 1/8`: `J_δ(φ; y) ≤ 1` for every `y > 0`, and the initial departure costs at most `2δ` at `Θ = (10δ²)^(1/3)` |
| Thm. 1.7(ii) | `barrier_converse` | for `0 < δ < 1/2560`: every density on `[0,1]` within these budgets at a horizon `Θ` has `Θ > (δ²/320)^(1/3)` |
| Thm. 1.7 | `barrier` | both parts for one predicate `Feasible δ Θ`: the smallest horizon has order `δ^(2/3)` |
| (4.8) | `barrier_zbound` | `z³ < 8(512·I·∫₀ᶻg + δ²)` for `0 < z ≤ 1/2` |
| Thm. 1.5 | `dispersion` | if every window of ratio `R²` holds at most `m ≤ ⌊k/2⌋` of the speeds above `(1-δ)v₁/Θ`, then `τ(v) < Θ`; `k ≥ 7`, constants as in (1.6) |
| (4.10) | `dispersion_mass` | under the density `φ(x/Θ)/Θ` the good times in `[0,Θ]` have mass at least `η³/2000` |
| Cor. 1.6(i) | `late_majority` | if `τ(v) ≥ (40/(k+1)²)^(1/3)`, more than `k/2` of the speeds lie in one window `[a, 640000(k+1)⁶a]` and exceed `(1-δ)(40δ²)^(-1/3)v₁` |
| Cor. 1.6(ii) | `early_of_dispersed` | if every window `[a, C(k+1)⁴a]` holds at most `ck` speeds, `c < 1/2`, then `τ(v) < 32/((1-2c)(k+1))`; here `C = 12800²/(1-2c)⁴` |
| Lemma 4.3 | `loss_pair` | the pair inequality (4.15) |
| Lemmas 4.4–4.6 | `cut_bound`, `side_P`, `side_Y` | the median cut, solved with the reverse recurrence (4.17), and the two bounds for one side |
| Steps 3–5 | `loss_bound` | for finite sequences of real numbers: the total loss is at most `1 - η³/864` |
| Lemma 4.10 | `log_length_le` | in `[a, Ba]`, `B ≤ (2-δ)/(1-δ)`, the returns of one runner have logarithmic length at most `log((1+δ)/(1-δ))` |
| Thm. 1.8 | `tau_lt_of_outliers` | if `B = (1+2/k)^m ≤ 2+1/k` and `v_{k-m} ≤ (k/B)v₁`, then `τ(v) < B/(k+1)` |
| Thm. 1.8 | `iSup_tau_outliers`, `iSup_tau_outliers_nat` | the supremum of `τ` over these speeds is exactly `B/(k+1)`, for real and for integer speeds; by `tau_lt_of_outliers` it is not attained |
| Thm. 1.4 | `ap_barrier` | if `k ≥ 10` and `v₂, …, v_k` is an arithmetic progression, then `τ(v) ≤ min(k/(k+1), 1/2 + 5/k)` |
| Thm. 1.4 | `lt_P`, `tendsto_P`, `lt_PInt`, `tendsto_PInt` | the supremum `P_k` over this class exceeds `k/(2(k+1))` and tends to `1/2`, for real and for integer speeds |
| Lemma 4.7 | `four_budget`, `mass_pos` | if a mass is removed completely in stages, four consecutive budgets have sum at least `1` |
| after Lemma 4.7 | `three_budgets_fail` | the fractions `(1,3,8,8,10)/10` show that three budgets do not suffice |
| Thm. 4.8 | `shifted_dispersion` | runners with starts `βᵢ`, equal to `0` for the slow ones: if every window of ratio `Q⁴` holds at most `M ≤ ⌊k/2⌋` speeds, there is a good time `0 < t < 2/(h+3)`, `h = k+1-2M`; `k ≥ 3` |
| after Thm. 4.8 | `half_lap_majority` | common start, `k ≥ 3`: if `τ(v) ≥ 1/2`, more than `k/2` of the speeds lie in one window of ratio `(72(k+1)k²)⁴` |
| after Thm. 4.8 | `geometric_growth` | for every `ε > 0` there are `C`, `K` such that `τ(v) < C/k` whenever `k ≥ K` and all consecutive ratios are at least `k^((8+ε)/k)` |
| Prop. 4.9 | `half_sharp`, `tendsto_half_sharp` | for `k ≥ 5` and all `B`, `H`, `V` there are rational speeds and starts, with at most `m = ⌊(k+1)/2⌋+1` speeds in every window `[b, Bb]`, common start below `V`, and no good time in `[0, H]`; `m/k → 1/2` |
| Prop. 4.11 | `exists_overrun`, `lt_iSup_tau_overrun`, `lt_iSup_tau_overrun_nat` | if `2+1/k < B < 2+3/k`, the supremum of Theorem 1.8 is larger than `B/(k+1)`, already over integer speeds |
| Prop. 4.11 | `exists_overrun_pair`, `infinite_overruns` | there are infinitely many such `k`; `m` is then the first exponent beyond the range of Theorem 1.8 (`first_violation`) |
| Prop. 5.2 | `merging` | if `k ≥ 2` and `v_k ≥ (k(k+1)/2)^(k-1) v₁`, then `τ(v) ≤ S_{k-1} + 1/(k(k+1))` |

The manuscript gives the exact first arrival of Bonfioli's family only for `j = 1`; the formula for all
`j` is an addition.

The manuscript quotes `S₄ ≤ 31/45` from a separate computation that it does not reproduce. Here it is a
theorem. Let `1 < a < b < c` be the speeds and suppose that the trains cover `[1, 31/9)`.

- If `a > 6`, three gaps of the train of `a` lie in this range. A certificate with 46 inner nodes
  (`cert4`) shows that the trains of `b` and `c` cannot cover all three. The checker (`Cover`) decides
  linear inequalities with given integer multipliers and is proved sound in `not_covered_of_check`.
- If `a ≤ 6`, the speeds have bounded ratios and a chain search (Definition 2.3) ends below `31/9`. The
  search runs on matrices of fractions (`ChainSearch`) and is proved sound in
  `exists_free_of_chainSearch`. It is run for `81/31 < a ≤ 6` and for `a ≤ 81/31`. In the second case a
  short search with other margins first bounds `c/b`.

The kernel evaluates both the certificate and the searches; no computation outside Lean is trusted.

The upper bounds of Theorem 1.1 are also proved with certificates for the checker in `Cover`, and not with the
searches of the manuscript. Let `1 < a < b < c < e` be the speeds. The vector is late exactly when the trains
of `a, b, c, e` cover `[1, 5]`.

| Case | Claim | Certificates | Inner nodes |
|---|---|---|---|
| `a ≥ 17/5` | the trains of `b, c, e` do not cover the four gaps (3.2) | `certGap1`, `certGap2` | 206, 227 |
| `a ≤ 17/5`, `e ≥ 1235/187` | the trains do not cover `[1, 5]` | `certRange1`, `certRange2` | 119, 32 |
| `a ≤ 17/5`, `5 < e < 1235/187` | the trains do not cover both `[1, 5]` and the points from `7` to `Φ(e)` | `certProfile1`, …, `certProfile6` | 95, 46, 114, 28, 21, 22 |

If `e ≤ 5`, no train contains `1`. So a late vector has `5 < e < 1235/187` and a good value `s ≤ Φ(e)`. For
`e < 89167/14399` the certificates use a window without its right end and give `s < Φ(e)`; this is why the
supremum is not attained there. The ten certificates have 910 inner nodes and 7519 multiplier lists, in 217 kB
of text. They were found by a search program that is not part of this package. They are written as strings,
which an elaborator (`CoverSyntax`) turns into terms. Neither the program nor the elaborator is trusted, since
the kernel evaluates `check` on the resulting term. Redundant windows (`Window.shrink`) keep the certificates small: without the
trains of smallest parameter, the other trains cover a shorter window after a small enlargement.

The profile is reached by the five rows of Table 1 (`FiveProfile`). Each row is a chain with an explicit closed
matrix of ratio bounds that forces all its jumps (`isLateRow1`, …, `isLateRow5`). Lemma 2.2(a) turns it into
speeds with a given ratio `v₅/v₁`. That these rows suffice follows from the certificates, so the list of 1110
late nodes is not needed.

The certificates of Lemma 4.1 differ from the manuscript in one respect. The coefficient of each power of `N` is
expanded in the Bernstein basis of its natural degree in `q` and `σ`, not of the uniform degree `ν = 6`
or `8`. These coefficients are nonnegative too. `defect1_eq` and `defect2_eq` identify the polynomials
with the finite sums, and `cert1A_eq`, …, `cert2C_eq` prove the expansions, so the generated
coefficients are not trusted.

The proofs of the general theorems follow the manuscript, with these changes.

- Lemma 4.2 is replaced by a bound for the total rise of the surviving density (`Rise`): removing an
  interval increases the total rise by at most the mean of the density over that interval. The
  manuscript counts components in layers of the density. The resulting terms are the same.
- The median cut does not split a row into two copies. The row at the cut belongs to both sides, with
  weights that add up to `1`.
- In Lemma 4.10 the product of the ratios of the visits `j, …, 2j-1` is shown to decrease in `j`. The
  manuscript contracts the gaps and uses convexity.
- Lemma 2.1 is proved twice: `chain_le` for integer speeds, with inequalities between integers for
  `decide`, and `chainEnd_value_le` for real speeds with `v₁ = 1`.
- In Definition 2.3 the ratio bound `Λ` is rational, so that all matrices are rational.
- Lemma 2.5 is proved for every open interval inside the union of the trains. The connected components
  are then such intervals.
- The consequence of Theorem 4.8 for geometric growth is derived from Corollary 1.6(ii), which gives the
  same order.
- The hypotheses `m ≥ 1` in Theorem 1.5 and `k ≥ 1/c` in Corollary 1.6(ii) are not needed. The upper
  bound of Theorem 1.8 does not need `k ≥ 3`.
- Theorem 4.8 is proved with `βᵢ = 0` only for `vᵢ < Q`. The manuscript assumes it for `vᵢ < Q²`. The
  hypothesis `M ≥ 1` follows from the window at `b = 1`.
- In Proposition 4.9 the conditions `B ≥ 2`, `H > 0` and `V > 0` are not needed.
- Proposition 5.2 is stated without `S_{k-1} < ∞`. It is trivial if `S_{k-1} = ∞`.

[`CheckStatements.lean`](lean/CheckStatements.lean) derives the main statements in the form of the
manuscript, with the package definitions unfolded.

## What is not proved here

- The upper bound `S₆ ≤ 55/42` in Theorem 1.2, that it is not attained, the range of `v₆/v₁`, and the bound of
  Theorem 1.3 for bounded ratio. These rest on the manuscript's finite searches, which are much larger than
  the ones for five speeds. The package therefore proves `S₆ ≥ 55/42`, not equality, and not `S₅ > S₆ < S₇`.
- The propositions of Sections 3 and 5 that belong to these searches. The searches for five speeds, with
  their numbers of nodes, are replaced and not reproduced. The bounds `b < 9`, `c < 16` and `e < 16` of
  Propositions 3.2 and 3.3 follow from `e < 1235/187`.
- What the text cites from other papers or draws from these theorems, such as `τ(v) ≤ 223/168` for
  `v₇ ≥ 28⁶v₁`.

## Check

```bash
cd native/formalizations/paper3_rifford_arrival/lean
lake exe cache get          # skip if .lake/packages already holds a built Mathlib v4.37.0
lake build
lake env lean CheckStatements.lean   # main results with the definitions unfolded
lake env lean CheckAxioms.lean       # fails on any axiom beyond the three standard ones
lake env leanchecker Paper3RiffordArrival   # replays the declarations in the kernel
```

There is no `sorry`, `axiom` or `native_decide` in any file. The finite checks of chains use
`decide +kernel`, which adds no axiom, and so do the certificates and searches for four and five speeds.
