module

public import ReplacementRigidity.Regular

/-! One-sided open arcs avoid double counting the centre. Their reflected
copies give the full measure of the bad interval for a single speed. -/

@[expose] public section
open Finset MeasureTheory Filter
namespace ReplacementRigidity
noncomputable section
variable {n q p u : ℕ} {x t a b : ℝ} {D : Finset ℕ}

def arc (n q p : ℕ) (a b : ℝ) :=
  Set.Ioo ((p - b / n) / q) ((p - a / n) / q)

theorem arc_iff (hn : 0 < n) (hq : 0 < q) :
    t ∈ arc n q p a b ↔ ∃ x : ℝ, a < x ∧ x < b ∧ Phase n q p x t := by
  have hn' : (0 : ℝ) < n := by positivity
  have hq' : (0 : ℝ) < q := by positivity
  rw [arc, Set.mem_Ioo, div_lt_iff₀ hq',lt_div_iff₀ hq',
    sub_lt_comm, lt_sub_comm, lt_div_iff₀ hn',div_lt_iff₀ hn']
  unfold Phase
  constructor
  · exact fun h ↦ ⟨n * (p - q * t), by linarith [h.2], by linarith [h.1], rfl⟩
  · rintro ⟨x, h1, h2, rfl⟩
    constructor <;> linarith

theorem arc_length (hn : 0 < n) (hq : 0 < q) (p : ℕ) (hab : a ≤ b) :
    volume.real (arc n q p a b) = (b - a) / (q * n : ℝ) := by
  rw [arc, Real.volume_real_Ioo_of_le (by gcongr)]
  ring

def leftArc (n q : ℕ) := ⋃ p ∈ Icc 1 q, arc n q p 0 1

def both (A : Set ℝ) := A ∪ mirror A

theorem left_meas (n q : ℕ) : MeasurableSet (leftArc n q) :=
  MeasurableSet.iUnion fun _ ↦ MeasurableSet.iUnion fun _ ↦ measurableSet_Ioo

theorem left_inside (hn : 4 ≤ n) (hq : 0 < q) :
    leftArc n q ⊆ Set.Ioo (0 : ℝ) 1 := by
  intro t ht
  obtain ⟨p, hp, h⟩ := Set.mem_iUnion₂.mp ht
  obtain ⟨h1, h2⟩ := mem_Icc.mp hp
  have h3 : (1 : ℝ) ≤ p := by exact_mod_cast h1
  have h4 : (p : ℝ) ≤ q := by exact_mod_cast h2
  have h5 : 1 / (n : ℝ) < 1 := (div_lt_one (by exact_mod_cast (show 0 < n by omega))).mpr
    (by exact_mod_cast (show 1 < n by omega))
  rw [arc, Set.mem_Ioo, div_lt_iff₀ (by positivity), lt_div_iff₀ (by positivity), zero_div] at h
  constructor <;> nlinarith [h.1, h.2]

theorem both_inside {A : Set ℝ} (h : A ⊆ Set.Ioo (0 : ℝ) 1) :
    both A ⊆ Set.Ioo (0 : ℝ) 1 := by
  rintro t (ht|ht)
  · exact h ht
  · have h1 : 1 - t ∈ Set.Ioo (0 : ℝ) 1 := h ht
    constructor <;> linarith [h1.1, h1.2]

theorem arc_bounds (hn : 4 ≤ n) (hq : 0 < q) (h : t ∈ arc n q p 0 1) :
    (q : ℝ) * t < p ∧ (p : ℝ) < q * t + 1 / 2 := by
  obtain ⟨x, h1, h2, he⟩ := (arc_iff (by omega) hq).mp h
  unfold Phase at he
  have hn' : (4 : ℝ) ≤ n := by exact_mod_cast hn
  constructor <;> by_contra! h <;> nlinarith

theorem arc_unique (hn : 4 ≤ n) (hq : 0 < q) (h : t ∈ arc n q p 0 1)
    (h' : t ∈ arc n q u 0 1) : p = u := by
  obtain ⟨hl, hu⟩ := arc_bounds hn hq h
  obtain ⟨hl',hu'⟩ := arc_bounds hn hq h'
  have h1 : p < u + 1 := by exact_mod_cast (show (p : ℝ) < u + 1 by linarith)
  have h2 : u < p + 1 := by exact_mod_cast (show (u : ℝ) < p + 1 by linarith)
  omega

theorem left_disjoint (hn : 4 ≤ n) (hq : 0 < q) :
    Disjoint (leftArc n q) (mirror (leftArc n q)) := by
  apply Set.disjoint_left.mpr
  intro t ht ht'
  obtain ⟨p, _, h⟩ := Set.mem_iUnion₂.mp ht
  obtain ⟨u, _, h'⟩ := Set.mem_iUnion₂.mp (show 1 - t ∈ leftArc n q from ht')
  obtain ⟨hl, hu⟩ := arc_bounds hn hq h
  obtain ⟨hl',hu'⟩ := arc_bounds hn hq h'
  have h1 : q < p + u := by exact_mod_cast (show (q : ℝ) < p + u by linarith)
  have h2 : p + u < q + 1 := by exact_mod_cast (show (p : ℝ) + u < q + 1 by linarith)
  omega

theorem both_length (hn : 4 ≤ n) (hq : 0 < q) {A : Set ℝ}
    (ha : MeasurableSet A) (hs : A ⊆ leftArc n q) :
    volume.real (both A) = 2 * volume.real A := by
  have hd : Disjoint A (mirror A) := (left_disjoint hn hq).mono hs (Set.preimage_mono hs)
  have ht := both_inside (hs.trans (left_inside hn hq))
  have hf := (measure_mono (μ := volume) ht).trans_lt measure_Ioo_lt_top
  rw [both, measureReal_union hd (mirror_meas ha)
    ((measure_mono Set.subset_union_left).trans_lt hf).ne
    ((measure_mono Set.subset_union_right).trans_lt hf).ne, mirror_volume ha, two_mul]

theorem left_volume (hn : 4 ≤ n) (hq : 0 < q) :
    volume.real (both (leftArc n q)) = 2 / (n : ℝ) := by
  have hn' : 0 < n := by omega
  rw [both_length hn hq (left_meas n q) (Set.Subset.refl _)]
  unfold leftArc
  rw [measureReal_biUnion_finset (fun _ _ _ _ h ↦ Set.disjoint_left.mpr fun _ hx hy ↦
    h (arc_unique hn hq hx hy)) (fun _ _ ↦ measurableSet_Ioo)
    (fun _ _ ↦ measure_Ioo_lt_top.ne)]
  simp_rw [arc_length hn' hq _ (by norm_num : (0 : ℝ) ≤ 1), sum_const, nsmul_eq_mul,
    Nat.card_Icc, Nat.add_sub_cancel, sub_zero]
  field_simp

theorem universal (hn : 4 ≤ n) (hd : D ⊆ Ico 1 n) :
    uncovered n D ≤ min 1 (2 * (D.card : ℝ) / n) := by
  have ht : {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t} ⊆ Set.Ioo (0 : ℝ) 1 := fun _ h ↦ h.1
  apply le_min
  · simpa [uncovered] using (measureReal_mono (μ := volume) ht measure_Ioo_lt_top.ne)
  let B := fun q ↦ both (leftArc n q)
  have hsub : (⋃ q ∈ D, B q) ⊆ Set.Ioo (0 : ℝ) 1 := Set.iUnion₂_subset fun q hq ↦
    both_inside (left_inside hn (mem_Ico.mp (hd hq)).1)
  have he : {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t} ≤ᵐ[volume] ⋃ q ∈ D, B q := by
    filter_upwards [regular_ae n] with t hr
    rintro ⟨ht',hc⟩
    obtain ⟨u, hu, _, q, hq, hqp, _, p, hp, _, _, _, x, hx, hx1, h⟩ := free_orient hn ht' hr hc
    have hu' : u ∈ leftArc n q := Set.mem_iUnion₂.mpr
      ⟨p, hp, (arc_iff (by omega) hqp).mpr ⟨x, hx, hx1, h⟩⟩
    refine Set.mem_iUnion₂.mpr ⟨q, hq,?_⟩
    rcases hu with rfl|rfl
    · exact Or.inl hu'
    · exact Or.inr hu'
  apply (ENNReal.toReal_mono ((measure_mono hsub).trans_lt measure_Ioo_lt_top).ne
    (measure_mono_ae he)).trans
  apply (measureReal_biUnion_finset_le (μ := volume) D B).trans
  rw [sum_congr rfl (fun q hq ↦ left_volume hn (mem_Ico.mp (hd hq)).1), sum_const, nsmul_eq_mul]
  exact le_of_eq (by ring)
