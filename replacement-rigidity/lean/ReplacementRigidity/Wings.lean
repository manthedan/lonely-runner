module

public import ReplacementRigidity.Arcs

/-! For each unit F there is one centre in (0,1]. The corresponding open
intervals and their reflections recover the singleton measure exactly. -/

@[expose] public section
open Finset MeasureTheory Filter
namespace ReplacementRigidity
noncomputable section
variable {n q j p F G : ℕ} {t : ℝ} {D : Finset ℕ}

def center (q F : ℕ) : ℕ :=
  if h : 0 < q ∧ F.Coprime q then (inv_range h.1 h.2 1).choose else 0

theorem center_spec (hq : 0 < q) (hf : F ∈ units n q) :
    center q F ∈ Icc 1 q ∧ center q F * F ≡ 1 [MOD q] := by
  have hc := (mem_filter.mp hf).2
  rw [center, dite_eq_left (show 0 < q ∧ F.Coprime q from ⟨hq, hc⟩)]
  obtain ⟨h1, h2⟩ := (inv_range hq hc 1).choose_spec
  rw [mem_Ico] at h1
  exact ⟨mem_Icc.mpr ⟨h1.1, by omega⟩, by rw [mul_comm]; exact h2⟩

theorem center_eq (hq : 0 < q) (hf : F ∈ units n q) (hp : p ∈ Icc 1 q)
    (hi : p * F ≡ 1 [MOD q]) : center q F = p := by
  obtain ⟨h1, h2⟩ := center_spec hq hf
  have he := h2.trans hi.symm
  rw [mul_comm _ F, mul_comm p] at he
  have hc := Nat.ModEq.cancel_left_of_coprime (mem_filter.mp hf).2.symm he
  rw [mem_Icc] at h1 hp
  exact le_antisymm (hc.le_of_lt_add (by omega)) (hc.symm.le_of_lt_add (by omega))

def wing (n q F : ℕ) := arc n q (center q F) (cutoff n q) (top n q F)

def side (n q : ℕ) := ⋃ F ∈ units n q, wing n q F

def zone (n q : ℕ) := both (side n q)

theorem side_meas (n q : ℕ) : MeasurableSet (side n q) :=
  MeasurableSet.iUnion fun _ ↦ MeasurableSet.iUnion fun _ ↦ measurableSet_Ioo

theorem zone_meas (n q : ℕ) : MeasurableSet (zone n q) :=
  (side_meas n q).union (mirror_meas (side_meas n q))

theorem wing_arc (hq : 0 < q) (hqn : q < n) (hf : F ∈ units n q)
    (ht : t ∈ wing n q F) : t ∈ arc n q (center q F) 0 1 := by
  have hn : 0 < n := by omega
  obtain ⟨x, hl, hu, he⟩ := (arc_iff hn hq).mp ht
  exact (arc_iff hn hq).mpr ⟨x, (cut_nonneg _ _).trans_lt hl,
    hu.trans_le (top_bounds hqn hf).2, he⟩

theorem side_left (hq : 0 < q) (hqn : q < n) : side n q ⊆ leftArc n q := by
  intro t ht
  obtain ⟨F, hf, h⟩ := Set.mem_iUnion₂.mp ht
  exact Set.mem_iUnion₂.mpr ⟨_, (center_spec hq hf).1, wing_arc hq hqn hf h⟩

theorem zone_inside (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) :
    zone n q ⊆ Set.Ioo (0 : ℝ) 1 :=
  both_inside ((side_left hq hqn).trans (left_inside hn hq))

theorem wing_disjoint (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) :
    (units n q : Set ℕ).PairwiseDisjoint (wing n q) := by
  intro F hf G hg hne
  apply Set.disjoint_left.mpr
  intro t ht ht'
  have he := arc_unique hn hq (wing_arc hq hqn hf ht) (wing_arc hq hqn hg ht')
  have h1 := (center_spec hq hf).2
  rw [he] at h1
  have hc := Nat.ModEq.cancel_left_of_coprime (Nat.coprime_of_mul_modEq_one F h1).symm
    (h1.trans (center_spec hq hg).2.symm)
  obtain ⟨_, _, _⟩ := unit_bounds hqn hf
  obtain ⟨_, _, _⟩ := unit_bounds hqn hg
  exact hne (le_antisymm (hc.le_of_lt_add (by omega)) (hc.symm.le_of_lt_add (by omega)))

theorem side_safe (hq : 0 < q) (hqn : q < n) (ht : t ∈ side n q) :
    Free n (grid n {q}) t ∧ distance (q * t) ≤ 1 / (n : ℝ) := by
  obtain ⟨F, hf, h⟩ := Set.mem_iUnion₂.mp ht
  obtain ⟨x, hl, hu, he⟩ := (arc_iff (by omega) hq).mp h
  exact ⟨fun _ hm ↦ retained_clear hq hqn hf (center_spec hq hf).2 he hl hu hm,
    phase_self hq hqn ((cut_nonneg _ _).trans hl.le)
      (hu.le.trans (top_bounds hqn hf).2) he⟩

theorem zone_safe (hq : 0 < q) (hqn : q < n) (ht : t ∈ zone n q) :
    Free n (grid n {q}) t ∧ distance (q * t) ≤ 1 / (n : ℝ) := by
  rcases ht with h|h
  · exact side_safe hq hqn h
  · obtain ⟨hs, hq'⟩ := side_safe hq hqn (show 1 - t ∈ side n q from h)
    rw [dist_flip] at hq'
    exact ⟨by simpa using hs.flip, hq'⟩

theorem zone_subset (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) (hd : q ∈ D) :
    zone n q ⊆ {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t} := by
  intro t ht
  refine ⟨zone_inside hn hq hqn ht,?_⟩
  intro m hm
  obtain ⟨h, hne⟩ := mem_grid.mp hm
  exact ((zone_safe hq hqn ht).1 m (mem_one.mpr ⟨h, fun he ↦ hne (he.symm ▸ hd)⟩)).le

theorem one_zone (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) :
    uncovered n {q} = volume.real (zone n q) := by
  apply measureReal_congr
  filter_upwards [regular_ae n] with t hr
  refine ⟨?_, fun h ↦ zone_subset hn hq hqn (mem_singleton_self _) h⟩
  rintro ⟨ht, hc⟩
  obtain ⟨u, hu, hs, j, hj, _, _, p, hp, F, hf, hi, x, hx, hx1, he⟩ := free_orient hn ht hr hc
  rw [mem_singleton] at hj
  subst j
  have hl : cutoff n q < x := by
    unfold cutoff
    split
    · rename_i h
      exact phase_lower hq hqn hx.le he (fun h' ↦ hs _ (mem_one.mpr ⟨⟨by omega, h'⟩, by omega⟩)) h
    · exact hx
  have ht' : x < top n q F := by
    obtain ⟨h1, _, h2⟩ := unit_bounds hqn hf
    by_cases h : F = q
    · subst F
      have hh := (Nat.coprime_self q).mp (mem_filter.mp hf).2
      have := (unit_bounds hqn hf).2.1
      omega
    exact phase_upper hq hqn hx.le hx1.le he hf hi (hs _ (mem_one.mpr ⟨⟨h1, h2⟩, h⟩))
  have hw : u ∈ wing n q F := by
    rw [wing, center_eq hq hf hp hi]
    exact (arc_iff (by omega) hq).mpr ⟨x, hl, ht',he⟩
  have hu' : u ∈ side n q := Set.mem_iUnion₂.mpr ⟨F, hf, hw⟩
  rcases hu with rfl|rfl
  · exact Or.inl hu'
  · exact Or.inr hu'

theorem one_formula (hn : 4 ≤ n) (hq : 0 < q) (hqn : q < n) :
    uncovered n {q} = 2 / (q * n : ℝ) *
      ∑ F ∈ units n q, (↑(n - q : ℕ) / (F : ℝ) - cutoff n q) := by
  rw [one_zone hn hq hqn, zone, both_length hn hq (side_meas n q) (side_left hq hqn), side,
    measureReal_biUnion_finset (wing_disjoint hn hq hqn) (fun _ _ ↦ measurableSet_Ioo)
      (fun _ _ ↦ measure_Ioo_lt_top.ne), mul_sum, mul_sum]
  apply sum_congr rfl
  intro F hf
  rw [wing, arc_length (by omega) hq _ (top_bounds hqn hf).1.le, top]
  ring

theorem disjoint_lower (hn : 4 ≤ n) (hd : D ⊆ Ico 1 n) :
    ∑ q ∈ D, uncovered n {q} ≤ uncovered n D := by
  have hs : (⋃ q ∈ D, zone n q) ⊆ {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t} := by
    refine Set.iUnion₂_subset fun q hq ↦ ?_
    obtain ⟨hp, hqn⟩ := mem_Ico.mp (hd hq)
    exact zone_subset hn hp hqn hq
  have hdis : (D : Set ℕ).PairwiseDisjoint (zone n) := by
    intro q hq j hj hne
    apply Set.disjoint_left.mpr
    intro t ht ht'
    obtain ⟨hp, hqn⟩ := mem_Ico.mp (hd hq)
    obtain ⟨hp',hjn⟩ := mem_Ico.mp (hd hj)
    exact ((zone_safe hp' hjn ht').1 q (mem_one.mpr ⟨⟨hp, hqn⟩, hne⟩)).not_ge
      (zone_safe hp hqn ht).2
  have hfin (q : ℕ) (hq : q ∈ D) : volume (zone n q) ≠ ⊤ := by
    obtain ⟨hp, hqn⟩ := mem_Ico.mp (hd hq)
    exact ((measure_mono (zone_inside hn hp hqn)).trans_lt measure_Ioo_lt_top).ne
  rw [sum_congr rfl (fun q hq ↦ one_zone hn (mem_Ico.mp (hd hq)).1 (mem_Ico.mp (hd hq)).2),
    ← measureReal_biUnion_finset hdis (fun q _ ↦ zone_meas n q) hfin]
  exact measureReal_mono hs ((measure_mono (Set.sep_subset _ _)).trans_lt measure_Ioo_lt_top).ne
