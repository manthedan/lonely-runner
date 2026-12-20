module

public import MissingReplacements

public section

namespace MissingReplacements
open MeasureTheory

/-- Agreement with the metric distance to the embedded integers. -/
theorem distToInt_eq_infDist (x : ℝ) :
    distToInt x = Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) := by
  exact distance_formula x

/-- Equivalent fractional-part formula. -/
theorem distToInt_eq_min (x : ℝ) :
    distToInt x = min (Int.fract x) (1 - Int.fract x) := by
  exact abs_sub_round_eq_min x

/-- Dividing time by g compensates for multiplying every speed by g. -/
theorem clear_dilate (N g : ℕ) (V : Finset ℕ) (t : ℝ) (hg : 0 < g) :
    Clear N (V.image (fun v => g * v)) (t / g) ↔ Clear N V t := by
  exact rescale hg N V t

/-- The same time meets the non-strict threshold. -/
theorem clear_exact (N : ℕ) (V : Finset ℕ) (t : ℝ) (h : Clear N V t) :
    ∀ v ∈ V, 1 / ((N : ℝ) + 1) ≤ distToInt (v * t) := by
  exact fun v hv => (h v hv).le

/-- A strict interior witness gives positive uncovered Lebesgue measure. -/
theorem clear_measure (N : ℕ) (V : Finset ℕ) (t : ℝ)
    (ht : t ∈ Set.Ioo (0 : ℝ) 1) (h : Clear N V t) :
    0 < volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  exact positive_volume ht h

/-- A mesh witness gives an explicit lower bound for every positive speed bound H. -/
theorem mesh_measure (N d D p i H : ℕ) (V : Finset ℕ)
    (hp : p < d) (hi : 0 < i) (hi' : i < D) (hH : 0 < H) (hv : ∀ v ∈ V, v ≤ H)
    (h : Clear N V (meshTime N d D p i)) :
    ENNReal.ofReal (2 / ((d : ℝ) * D * (N + 1) * H)) ≤
      volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  exact mesh_bound (by omega) (by omega) hH hv (mesh_mem hp hi hi') h

/-- With 1 absent, every sufficiently fine even mesh supplies a rational witness. -/
theorem missing_one_rational (N k : ℕ) (V : Finset ℕ)
    (hv : ∀ v ∈ V, 0 < v) (hmiss : 1 ∉ V) (hm : 4 * (extras N V).card ≤ N)
    (hk : (∑ r ∈ extras N V, r) + (N + 1) < k) :
    ∃ i : ℕ, k < i ∧ i < 2 * k ∧ Clear N V (meshTime N 1 (2 * k) 0 i) := by
  exact one_mesh hv hmiss hm hk

/-- For a missing small d, use reduced residues and a mesh divisible by ten. -/
theorem missing_d_rational (N d k : ℕ) (V : Finset ℕ) (hv : ∀ v ∈ V, 0 < v)
    (hd : 0 < d) (hsmall : 5 * d ≤ 2 * N) (hmiss : d ∉ V)
    (hm : 20 * d * (extras N V).card ≤ N * d.totient)
    (hk : (∑ r ∈ extras N V, r) + (N + 1) * d.totient < k) :
    ∃ p i : ℕ, p < d ∧ d.Coprime p ∧ 5 * k < i ∧ i < 6 * k ∧
      Clear N V (meshTime N d (10 * k) p i) := by
  exact unit_mesh hv hd hsmall hmiss hm hk

/-- Strict clearance with up to N/4 arbitrary-height exceptions. -/
theorem missing_one_strict (N : ℕ) (V : Finset ℕ)
    (hv : ∀ v ∈ V, 0 < v) (hmiss : 1 ∉ V) (hm : 4 * (extras N V).card ≤ N) :
    ∃ t ∈ Set.Ioo (0 : ℝ) 1, Clear N V t := by
  let k := (∑ r ∈ extras N V, r) + (N + 1) + 1
  obtain ⟨i, hi, hi', h⟩ := missing_one_rational N k V hv hmiss hm (Nat.lt_succ_self _)
  exact ⟨_, mesh_mem (by decide : 0 < 1) (by omega) hi', h⟩

/-- Strict clearance with up to N φ(d)/(20 d) arbitrary-height exceptions. -/
theorem missing_d_strict (N d : ℕ) (V : Finset ℕ) (hv : ∀ v ∈ V, 0 < v)
    (hd : 0 < d) (hsmall : 5 * d ≤ 2 * N) (hmiss : d ∉ V)
    (hm : 20 * d * (extras N V).card ≤ N * d.totient) :
    ∃ t ∈ Set.Ioo (0 : ℝ) 1, Clear N V t := by
  let k := (∑ r ∈ extras N V, r) + (N + 1) * d.totient + 1
  obtain ⟨p, i, hp, _, hi, hi', h⟩ :=
    missing_d_rational N d k V hv hd hsmall hmiss hm (Nat.lt_succ_self _)
  exact ⟨_, mesh_mem (D := 10 * k) hp (by omega) (by omega), h⟩

/-- Positive uncovered measure in the missing-one case. -/
theorem missing_one_measure (N : ℕ) (V : Finset ℕ)
    (hv : ∀ v ∈ V, 0 < v) (hmiss : 1 ∉ V) (hm : 4 * (extras N V).card ≤ N) :
    0 < volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  obtain ⟨t, ht, hc⟩ := missing_one_strict N V hv hmiss hm
  exact clear_measure N V t ht hc

/-- Positive uncovered measure in the missing-d case. -/
theorem missing_d_measure (N d : ℕ) (V : Finset ℕ) (hv : ∀ v ∈ V, 0 < v)
    (hd : 0 < d) (hsmall : 5 * d ≤ 2 * N) (hmiss : d ∉ V)
    (hm : 20 * d * (extras N V).card ≤ N * d.totient) :
    0 < volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  obtain ⟨t, ht, hc⟩ := missing_d_strict N d V hv hd hsmall hmiss hm
  exact clear_measure N V t ht hc

end MissingReplacements
