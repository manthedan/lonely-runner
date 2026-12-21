module

public import ReplacementRigidity.SmallHole

/-! When 2q ≥ n the left endpoint gives zero error. The right endpoints
then force the gap condition. Two small cases have a different error. -/

public section
open Finset
namespace ReplacementRigidity
variable {n q g m w k : ℕ}

theorem large_law (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n) (hs : n ≤ 2 * q)
    (hm : n ≤ m) (hb : ¬ Strict n (race n g {q} {g * m})) :
    SingleLaw n g q (g * m) := by
  have hu (F : ℕ) (hf : F ∈ units n q) : q ∣ m ∧ m * (n - q) ≤ q * F := by
    obtain ⟨h, hc, hl, hr⟩ := forced_bounds hn hg hq hqn hb hf
    rw [cutoff, ite_eq_right (by omega), mul_zero, zero_sub, abs_neg, abs_of_nonneg (by positivity)] at hl
    have h0 : h = 0 := by
      have hl' : n * h ≤ q := by exact_mod_cast hl
      by_contra hnz
      nlinarith [show 1 ≤ h by omega]
    rw [h0, zero_mul] at hc
    refine ⟨Nat.modEq_zero_iff_dvd.mp hc,?_⟩
    have hp := (unit_bounds hqn hf).1
    have he := (abs_le.mp hr).2
    rw [h0, Nat.cast_zero, mul_zero, sub_zero, top,← mul_div_assoc, div_le_iff₀ (by positivity)] at he
    exact_mod_cast he
  obtain ⟨F, hf, _⟩ := inv_unit hq hqn (Nat.coprime_one_left q)
  obtain ⟨k, hk⟩ := (hu F hf).1
  rw [mul_comm] at hk
  have hl : 2 ≤ k := by by_contra! h; nlinarith
  have hu' (G : ℕ) (hG : G ∈ units n q) : k * (n - q) ≤ G := by
    apply (mul_le_mul_iff_right₀ hq).mp
    have := (hu G hG).2
    rw [hk] at this
    linarith
  refine Or.inl ⟨k, hl, by rw [hk],?_⟩
  intro G hG hc
  obtain ⟨hlo, hhi⟩ := mem_Ico.mp hG
  have hf' := (unit_bounds hqn hf).2.2
  have hG' : G ∈ units n q :=
    mem_filter.mpr ⟨mem_Ico.mpr ⟨hlo, hhi.trans ((hu' F hf).trans_lt hf')⟩, hc⟩
  exact hhi.not_ge (hu' G hG')

theorem single_necessary (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hw : 0 < w) (ho : w ∉ template n g) (hb : ¬ Strict n (race n g {q} {w})) :
    SingleLaw n g q w := by
  obtain ⟨m, rfl⟩ := forced_dvd hn hg hq hqn hw hb
  have hm : n ≤ m := by
    by_contra! h
    exact ho (mem_image.mpr ⟨m, mem_Ico.mpr ⟨Nat.pos_of_mul_pos_left hw, h⟩, rfl⟩)
  rcases le_or_gt n (2 * q) with h|h
  · exact large_law hn hg hq hqn h hm hb
  · exact small_law hn hg hq h hm hb

theorem single_suffices (hn : 4 ≤ n) (hg : 0 < g) (hq : 1 < q) (hqn : q < n)
    (hd : ¬ n ∣ m) (cover : ∀ F ∈ units n q, ∀ x : ℝ, cutoff n q ≤ x → x < top n q F →
      ∃ h : ℕ, m ≡ h * F [MOD q] ∧ |m * x - n * (h : ℝ)| ≤ q) :
    Exact n (race n g {q} {g * m}) := by
  refine ⟨⟨_, lattice_clear hn hg (fun v hv ↦ ⟨m, mem_singleton.mp hv, hd⟩)⟩,?_⟩
  rintro ⟨t, ht⟩
  change Free n (race n g {q} {g * m}) t at ht
  obtain ⟨u, hu, hs, j, hj, hjp, hjn, p, _, F, hf, hi, x, hx, hx1, he⟩ :=
    orient hn ht.grid_time.fract ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩
  obtain rfl := mem_singleton.mp hj
  have hF : F ≠ j := by
    rintro rfl
    have := (Nat.coprime_self _).mp (mem_filter.mp hf).2
    omega
  obtain ⟨hf1, _, hf2⟩ := unit_bounds hjn hf
  have htop := phase_upper hjp hjn hx hx1 he hf hi (hs F (mem_one.mpr ⟨⟨hf1, hf2⟩, hF⟩))
  have hlo : cutoff n j ≤ x := by
    unfold cutoff
    split
    · rename_i h
      exact (phase_lower hjp hjn hx he (fun h' ↦ hs _ (mem_one.mpr ⟨⟨by omega, h'⟩, by omega⟩)) h).le
    · exact hx
  have hb := (phase_hit hjp hjn hx he hi).mpr (cover F hf x hlo htop)
  have hv := ht (g * m) (mem_union_right _ (mem_singleton_self _))
  rw [dist_dilate,← dist_fract] at hv
  rcases hu with rfl|rfl
  · exact hv.not_ge hb
  · rw [dist_flip] at hb
    exact hv.not_ge hb

theorem single_exact (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hs : SingleLaw n g q w) : Exact n (race n g {q} {w}) := by
  rcases hs with ⟨k, hk, rfl, hgap⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
  · obtain ⟨F, hf, _⟩ := inv_unit hq hqn (Nat.coprime_one_left q)
    have hd := (hgap.lower hf).trans_lt (unit_bounds hqn hf).2.2
    have h2 := hgap.even hqn hk
    have hq' : 1 < q := by omega
    apply single_suffices hn hg hq' hqn (mult_nodiv hqn (by omega) hd)
    intro G hG x hl hu
    have hx := (cut_nonneg _ _).trans hl
    have hgp := (unit_bounds hqn hG).1
    have hd' := Nat.sub_pos_of_lt hqn
    rw [top, lt_div_iff₀ (by positivity)] at hu
    have h1 : (k : ℝ) * ↑(n - q : ℕ) ≤ G := by exact_mod_cast hgap.lower hG
    have h2 : k * x ≤ 1 := by
      apply (mul_le_mul_iff_left₀ (by positivity : (0 : ℝ) < ↑(n - q : ℕ))).mp
      linarith [mul_le_mul_of_nonneg_right h1 hx]
    refine ⟨0, by rw [zero_mul]; exact Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left _ _),?_⟩
    rw [Nat.cast_zero, mul_zero, sub_zero, abs_of_nonneg (by positivity)]
    push_cast
    linarith [mul_le_mul_of_nonneg_right h2 (Nat.cast_nonneg (α := ℝ) q)]
  · apply single_suffices hn hg (by decide) hqn (by decide)
    intro F hf x hl hu
    rw [show units 5 2 = {3} by decide, mem_singleton] at hf
    subst F
    refine ⟨1, by decide,?_⟩
    norm_num [cutoff, top, abs_le] at hl hu ⊢
    constructor <;> linarith
  · apply single_suffices hn hg (by decide) hqn (by decide)
    intro F hf x hl hu
    rw [show units 6 2 = {5} by decide, mem_singleton] at hf
    subst F
    refine ⟨1, by decide,?_⟩
    norm_num [cutoff, top, abs_le] at hl hu ⊢
    constructor <;> linarith
