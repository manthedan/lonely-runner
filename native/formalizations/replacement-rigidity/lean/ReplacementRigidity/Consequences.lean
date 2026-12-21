module

public import ReplacementRigidity.Threshold
public import ReplacementRigidity.Single
public import ReplacementRigidity.Cross

/-! Combine the matching estimate with explicit times, and derive the
classification and both endpoint consequences for a single insertion. -/

public section
open Finset Real
namespace ReplacementRigidity
variable {n q g m k : ℕ} {V : Finset ℕ}

theorem unit_time (hn : 4 ≤ n) (hg : 0 < g) (hc : V.card = n - 1) (hm : Matched n g V)
    {a : ℕ} (ha : a.Coprime n) : Clear n V (a / ((g : ℝ) * n)) := by
  obtain ⟨f, hf, _, he⟩ := matched_image hg hc hm
  intro v hv
  have hv' : ∃ m, v = g * m ∧ ¬n ∣ m := by
    by_cases ht : v ∈ template n g
    · obtain ⟨j, hj, rfl⟩ := mem_image.mp ht
      obtain ⟨hp, hl⟩ := mem_Ico.mp hj
      exact ⟨j, rfl, Nat.not_dvd_of_pos_of_lt hp hl⟩
    have h := mem_sdiff.mpr ⟨hv, ht⟩
    rw [← he] at h
    obtain ⟨j, hj, rfl⟩ := mem_image.mp h
    obtain ⟨hk, hd⟩ := hf j hj
    exact ⟨_, rfl, mult_nodiv (mem_holes.mp hj).2.1 (by omega)
      (paired_big (mem_holes.mp hj).2.1 hk hd.le).2.1⟩
  obtain ⟨j, rfl, hj⟩ := hv'
  have hja : ¬n ∣ a * j := fun h ↦ hj (ha.symm.dvd_of_dvd_mul_left h)
  convert explicit_clearance (by omega : 2 ≤ n) hg hja using 2
  push_cast
  ring

theorem main_result (hn : 10 ^ 8 ≤ n) (hg : 0 < g) (hc : V.card = n - 1)
    (hp : ∀ v ∈ V, 0 < v)
    (hr : 101 * (1 + logb 2 n) * (V \ template n g).card ≤ (n : ℝ)) :
    (∃ t, Clear n V t) ∧ (Strict n V ∨
      (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
      ∀ a : ℕ, a.Coprime n → Clear n V (a / ((g : ℝ) * n)))) := by
  by_cases h : Strict n V
  · refine ⟨?_, Or.inl h⟩
    obtain ⟨t, ht⟩ := h
    exact ⟨t, fun v hv ↦ (ht v hv).le⟩
  let R : Race := ⟨n, g, V, by omega, hg, hc, hp, h⟩
  have hm : Matched n g V := R.elementary_matching hn hr
  obtain ⟨hd, ht⟩ := matched_conclusion (by omega) hg hc hm
  exact ⟨⟨_, ht⟩, Or.inr ⟨hm, hd, fun _ ha ↦ unit_time (by omega) hg hc hm ha⟩⟩

theorem single_classification (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hw : 0 < m) (ho : m ∉ template n g) :
    let V := race n g {q} {m}
    (∃ t, Clear n V t) ∧ (Exact n V ↔ SingleLaw n g q m) ∧
      (Strict n V ↔ ¬ SingleLaw n g q m) := by
  let V := race n g {q} {m}
  have he : Exact n V ↔ SingleLaw n g q m :=
    ⟨fun h ↦ single_necessary hn hg hq hqn hw ho h.2, single_exact hn hg hq hqn⟩
  refine ⟨?_, he, ⟨fun h hs ↦ (he.mpr hs).2 h, fun hs ↦ ?_⟩⟩
  · by_cases h : Strict n V
    · obtain ⟨t, ht⟩ := h
      exact ⟨t, fun v hv ↦ (ht v hv).le⟩
    exact (he.mpr (single_necessary hn hg hq hqn hw ho h)).1
  · by_contra h
    exact hs (single_necessary hn hg hq hqn hw ho h)

theorem paired_iff (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hk : 2 ≤ k) (hd : 2 * k * (n - q) ≤ n) :
    Exact n (race n g {q} {g * (k * q)}) ↔ Gap n q k := by
  obtain ⟨h1, _, _⟩ := paired_big hqn hk hd
  have hl : n ≤ k * q := by nlinarith
  constructor
  · intro h
    rcases large_law hn hg hq hqn (by omega) hl h.2 with ⟨j, _, he, hg'⟩|h|h
    · have hkj := Nat.mul_right_cancel hq (Nat.mul_left_cancel hg he)
      rwa [hkj]
    · omega
    · omega
  · exact fun h ↦ single_exact hn hg hq hqn (Or.inl ⟨_, hk, rfl, h⟩)

theorem six_family (hn : 8 ≤ n) (hg : 0 < g) (h : n % 6 = 2) :
    Exact n (race n g {n - 2} {g * (2 * (n - 2))}) := by
  have h2 : n - (n - 2) = 2 := by omega
  apply (paired_iff (by omega) hg (by omega) (by omega) (by decide) (by omega)).mpr
  intro F hf hc
  rw [h2, mem_Ico] at hf
  have hd : F ∣ n - 2 := by
    rcases (show F = 2 ∨ F = 3 by omega) with rfl|rfl <;> omega
  have := hc.eq_one_of_dvd hd
  omega

theorem top_strict (hn : 4 ≤ n) (hg : 0 < g) (hw : 0 < m) (ho : m ∉ template n g) :
    Strict n (race n g {n - 1} {m}) := by
  apply (single_classification hn hg (by omega : 0 < n - 1) (by omega) hw ho).2.2.mpr
  rintro (⟨k, hk, _, hgap⟩|h|h)
  · apply hgap 1 _ (Nat.coprime_one_left _)
    rw [show n - (n - 1) = 1 by omega, mul_one, mem_Ico]
    exact ⟨le_rfl, hk⟩
  · omega
  · omega
