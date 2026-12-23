# Paper 3: exact first-arrival witnesses, progressions, dispersion and outliers

Lean 4 package for [`manuscript.tex`](../../../paper/rifford-first-arrival/manuscript.tex): the exact
lower bounds for `S₅`, `S₆`, `S₇`, `S₉`, and the results for general `k`: Theorems 1.4, 1.5, 1.7, 1.8 and
4.8, and Propositions 4.9, 4.11 and 5.2. What is left out rests on computer searches or is listed below.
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
| Lemma 2.1(a) | `chain_le`, `isLeast_of_chain` | a chain of forbidden intervals is a lower bound for every good time; if its last endpoint is good, it is the first arrival |
| Lemma 2.4 | `AffineJump.jump`, `isLeast_fam` | the same for a whole family `v = nA + B`, `n ≥ 1`, from finitely many integer inequalities |
| Thm. 1.1, Rem. 3.4, (3.5) | `isLeast_fam5`, `tau_fam5` | `τ = 475n / (3(110n+1))` for `v = n(38,90,110,145,190) + (0,0,1,1,1)`, every `n ≥ 1` |
| Thm. 1.1 | `S_five_ge`, `five_le_SInt` | `S₅ ≥ 95/66`, already over integer speeds |
| Rem. 3.4 | `tau_exceptional5` | `τ(79,228,300,396,518) = 553/444` |
| Thm. 1.2, (3.8) | `isLeast_fam6`, `tau_fam6` | `τ = 50·3509n / (7(19140n+1))` for `v = n(3509,8580,11310,14520,19140,21054) + (0,1,1,1,1,1)` |
| Thm. 1.2 | `S_six_ge`, `six_le_SInt` | `S₆ ≥ 55/42`, already over integer speeds |
| Thm. 1.3, (5.2), Table 2 | `isLeast_fam7`, `tau_fam7` | `τ = 26433n / (8(2209n+2))` for `v = n(297,698,931,1243,1551,1719,2209) + (0,2,1,2,1,2,2)` |
| Thm. 1.3 | `S_seven_ge`, `seven_le_SInt` | `S₇ ≥ 26433/17672`, already over integer speeds |
| §6, table, `k = 9` | `isLeast_witness9`, `tau_witness9` | `τ(2000,4596,5642,6479,8056,10239,12308,15043,18006) = 5050/3077` |
| §6 | `S_nine_ge`, `nine_le_SInt` | `S₉ ≥ 5050/3077` |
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
| Lemma 2.6 | `clear_grid` | clearing a grid: under (2.11) there is a good time close to `M/q`, where all fast phases lie in one translate of `ℤ/q` |
| Lemma 4.7 | `four_budget`, `mass_pos` | if a mass is removed completely in stages, four consecutive budgets have sum at least `1` |
| Thm. 4.8 | `shifted_dispersion` | runners with starts `βᵢ`, equal to `0` for the slow ones: if every window of ratio `Q⁴` holds at most `M ≤ ⌊k/2⌋` speeds, there is a good time `0 < t < 2/(h+3)`, `h = k+1-2M`; `k ≥ 3` |
| after Thm. 4.8 | `half_lap_majority` | common start, `k ≥ 3`: if `τ(v) ≥ 1/2`, more than `k/2` of the speeds lie in one window of ratio `(72(k+1)k²)⁴` |
| Prop. 4.9 | `half_sharp`, `tendsto_half_sharp` | for `k ≥ 5` and all `B`, `H`, `V` there are rational speeds and starts, with at most `m = ⌊(k+1)/2⌋+1` speeds in every window `[b, Bb]`, common start below `V`, and no good time in `[0, H]`; `m/k → 1/2` |
| Prop. 4.11 | `exists_overrun`, `lt_iSup_tau_overrun`, `lt_iSup_tau_overrun_nat` | if `2+1/k < B < 2+3/k`, the supremum of Theorem 1.8 is larger than `B/(k+1)`, already over integer speeds |
| Prop. 4.11 | `exists_overrun_pair`, `infinite_overruns` | there are infinitely many such `k`; `m` is then the first exponent beyond the range of Theorem 1.8 (`first_violation`) |
| Prop. 5.2 | `merging` | if `k ≥ 2` and `v_k ≥ (k(k+1)/2)^(k-1) v₁`, then `τ(v) ≤ S_{k-1} + 1/(k(k+1))` |

The manuscript gives the exact first arrival of Bonfioli's family only for `j = 1`; the formula for all
`j` is an addition.

The certificates differ from the manuscript in one respect. The coefficient of each power of `N` is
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
- The hypotheses `m ≥ 1` in Theorem 1.5 and `k ≥ 1/c` in Corollary 1.6(ii) are not needed. The upper
  bound of Theorem 1.8 does not need `k ≥ 3`.
- Theorem 4.8 is proved with `βᵢ = 0` only for `vᵢ < Q`. The manuscript assumes it for `vᵢ < Q²`. The
  hypothesis `M ≥ 1` follows from the window at `b = 1`.
- In Proposition 4.9 the conditions `B ≥ 2`, `H > 0` and `V > 0` are not needed.
- Proposition 5.2 is stated without `S_{k-1} < ∞`. It is trivial if `S_{k-1} = ∞`.

[`CheckStatements.lean`](lean/CheckStatements.lean) derives the main statements in the form of the
manuscript, with the package definitions unfolded.

## What is not proved here

- The upper bounds in Theorems 1.1 and 1.2 (`S₅ ≤ 95/66`, `S₆ ≤ 55/42`), that they are not attained, and
  the bound of Theorem 1.3 for bounded ratio. These rest on the manuscript's finite searches. The
  package therefore proves `S₅ ≥ 95/66` and `S₆ ≥ 55/42`, not equality, and not `S₅ > S₆ < S₇`.
- The ranges of `v_k/v₁` and the profile `Φ` in Theorems 1.1 and 1.2.
- The rows of the table in Section 6 other than `k = 9`.
- Remarks and examples in the text, such as Remark 2.11, the fractions after Lemma 4.7 that rule out
  three budgets, and the consequence of Theorem 4.8 for geometric growth.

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
`decide +kernel`, which adds no axiom.
