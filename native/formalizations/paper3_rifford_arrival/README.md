# Paper 3: exact first-arrival witnesses and quadrature certificates

Lean 4 package for the finite, exact part of
[`manuscript.tex`](../../../paper/rifford-first-arrival/manuscript.tex).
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

The manuscript gives the exact first arrival of Bonfioli's family only for `j = 1`; the formula for all
`j` is an addition.

The certificates differ from the manuscript in one respect. The coefficient of each power of `N` is
expanded in the Bernstein basis of its natural degree in `q` and `σ`, not of the uniform degree `ν = 6`
or `8`. These coefficients are nonnegative too. `defect1_eq` and `defect2_eq` identify the polynomials
with the finite sums, and `cert1A_eq`, …, `cert2C_eq` prove the expansions, so the generated
coefficients are not trusted.

## What is not proved here

- The upper bounds in Theorems 1.1 and 1.2 (`S₅ ≤ 95/66`, `S₆ ≤ 55/42`), that they are not attained, and
  the bound of Theorem 1.3 for bounded ratio. These rest on the manuscript's finite searches. The
  package therefore proves `S₅ ≥ 95/66` and `S₆ ≥ 55/42`, not equality, and not `S₅ > S₆ < S₇`.
- The ranges of `v_k/v₁` and the profile `Φ` in Theorems 1.1 and 1.2.
- Theorem 1.5 (dispersion) and Theorem 1.7 (the barrier for individual runners). Lemma 4.1, their
  computational input, is proved; the deductions are not.
- The results on arithmetic progressions and outliers, and the rows of the table in Section 6 other
  than `k = 9`.
- The value `max φ = 1296/625` in (4.1).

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
