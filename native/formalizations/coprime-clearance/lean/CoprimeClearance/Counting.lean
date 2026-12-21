module

public import CoprimeClearance.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A signed determinant and a block of primary indices identify a unique pair of centers.
Away from zero, splitting by sign removes the additive error in the interval count. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open Finset

def centers (v u : ℕ) := range v ×ˢ range (u + 1)

def gap (v u : ℕ) (q : ℕ × ℕ) : ℝ := (q.2 : ℝ) / u - (q.1 : ℝ) / v

def det (v u : ℕ) (q : ℕ × ℕ) : ℤ :=
  ((v / Nat.gcd v u : ℕ) : ℤ) * q.2 - ((u / Nat.gcd v u : ℕ) : ℤ) * q.1

theorem det_scale {v u : ℕ} (hv : 0 < v) (hu : 0 < u) (q : ℕ × ℕ) :
    (det v u q : ℝ) * (Nat.gcd v u : ℝ) = gap v u q * (v * (u : ℝ)) := by
  have h₁ : ((v / Nat.gcd v u : ℕ) : ℝ) * Nat.gcd v u = v := by
    exact_mod_cast Nat.div_mul_cancel (Nat.gcd_dvd_left v u)
  have h₂ : ((u / Nat.gcd v u : ℕ) : ℝ) * Nat.gcd v u = u := by
    exact_mod_cast Nat.div_mul_cancel (Nat.gcd_dvd_right v u)
  unfold det gap
  simp only [Int.cast_sub, Int.cast_mul, Int.cast_natCast]
  rw [sub_mul, mul_right_comm, mul_right_comm _ (q.1 : ℝ), h₁, h₂]
  field_simp

theorem key_injective {v u : ℕ} (hv : 0 < v) :
    Function.Injective (fun q : ℕ × ℕ => (q.1 / (v / Nat.gcd v u), det v u q)) := by
  let a := v / Nat.gcd v u
  let b := u / Nat.gcd v u
  have ha : 0 < a := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left v u))
    (Nat.gcd_pos_of_pos_left u hv)
  have hab : a.Coprime b := Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_left u hv)
  rintro ⟨i, j⟩ ⟨k, l⟩ h
  change (i / a, (a : ℤ) * j - (b : ℤ) * i) = (k / a, (a : ℤ) * l - (b : ℤ) * k) at h
  obtain ⟨hd, he⟩ := Prod.mk.inj h
  have eq : a * j + b * k = a * l + b * i := by
    exact_mod_cast (show (a : ℤ) * j + b * k = a * l + b * i by linarith)
  have hm : b * k ≡ b * i [MOD a] := by
    have e := congrArg (· % a) eq
    simpa [Nat.add_mod, Nat.ModEq] using e
  have hr : k % a = i % a := Nat.ModEq.cancel_left_of_coprime hab hm
  have hi : i = k := by
    have h₁ := Nat.div_add_mod i a
    rw [hd, ← hr, Nat.div_add_mod] at h₁
    exact h₁.symm
  subst k
  exact Prod.ext rfl (Nat.eq_of_mul_eq_mul_left ha (Nat.add_right_cancel eq))

theorem int_window {x y : ℝ} (h : x ≤ y) :
    ((Finset.Icc ⌈x⌉ ⌊y⌋).card : ℝ) ≤ y - x + 1 := by
  rw [Int.card_Icc]
  by_cases hc : 0 ≤ ⌊y⌋ + 1 - ⌈x⌉
  · rw [← Int.cast_natCast, Int.toNat_of_nonneg hc]
    push_cast
    linarith [Int.floor_le y, Int.le_ceil x]
  · rw [Int.toNat_eq_zero.mpr (by omega), Nat.cast_zero]
    linarith

theorem count_window {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {S : Finset (ℕ × ℕ)} (hS : S ⊆ centers v u) {x y : ℝ} (h : x ≤ y)
    (hw : ∀ q ∈ S, gap v u q ∈ Set.Icc x y) :
    (S.card : ℝ) ≤ (y - x) * (v * (u : ℝ)) + Nat.gcd v u := by
  let g := Nat.gcd v u
  let P := (v : ℝ) * u
  have hg : 0 < g := Nat.gcd_pos_of_pos_left u hv
  have hg' : 0 < (g : ℝ) := by exact_mod_cast hg
  have hP : 0 < P := by unfold P; positivity
  have ha : 0 < v / g := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left v u)) hg
  have hc : S.card ≤ ((range g) ×ˢ Finset.Icc ⌈x * P / g⌉ ⌊y * P / g⌋).card := by
    apply card_le_card_of_injOn _ _ (key_injective (u := u) hv).injOn
    intro q hq
    apply mem_product.mpr
    refine ⟨mem_range.mpr ((Nat.div_lt_iff_lt_mul ha).mpr ?_), mem_Icc.mpr ?_⟩
    · rw [mul_comm, Nat.div_mul_cancel (show g ∣ v from Nat.gcd_dvd_left v u)]
      exact mem_range.mp (mem_product.mp (hS hq)).1
    · rw [Int.ceil_le, Int.le_floor, div_le_iff₀ hg', le_div_iff₀ hg']
      change x * P ≤ (det v u q : ℝ) * g ∧ (det v u q : ℝ) * g ≤ y * P
      rw [show (det v u q : ℝ) * g = gap v u q * P from det_scale hv hu q]
      exact ⟨mul_le_mul_of_nonneg_right (hw q hq).1 hP.le,
        mul_le_mul_of_nonneg_right (hw q hq).2 hP.le⟩
  rw [card_product, card_range] at hc
  have hi := int_window (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right h hP.le) hg'.le)
  calc
    _ ≤ (g : ℝ) * ((Finset.Icc ⌈x * P / g⌉ ⌊y * P / g⌋).card : ℝ) := by exact_mod_cast hc
    _ ≤ g * (y * P / g - x * P / g + 1) := by gcongr
    _ = (y - x) * P + g := by field_simp

theorem count_away {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {S : Finset (ℕ × ℕ)} (hS : S ⊆ centers v u) {R : ℝ} (hR : 0 ≤ R)
    (hw : ∀ q ∈ S, gap v u q ≠ 0 ∧ |gap v u q| ≤ R) :
    (S.card : ℝ) ≤ 2 * R * (v * (u : ℝ)) := by
  rcases S.eq_empty_or_nonempty with he | ⟨q, hq⟩
  · rw [he, card_empty, Nat.cast_zero]; positivity
  have hp : 0 < (v : ℝ) * u := by positivity
  have hg : 0 < (Nat.gcd v u : ℝ) := by exact_mod_cast Nat.gcd_pos_of_pos_left u hv
  let δ := (Nat.gcd v u : ℝ) / (v * (u : ℝ))
  have hδ (t) (ht : t ∈ S) : δ ≤ |gap v u t| := by
    have he := det_scale hv hu t
    have hd : det v u t ≠ 0 := by
      intro hz
      rw [hz, Int.cast_zero, zero_mul] at he
      exact mul_ne_zero (hw t ht).1 hp.ne' he.symm
    have hh : (1 : ℝ) ≤ |(det v u t : ℝ)| := by
      exact_mod_cast (show 1 ≤ |det v u t| by have := abs_pos.mpr hd; omega)
    have hl := congrArg abs he
    rw [abs_mul, abs_of_pos hg, abs_mul, abs_of_pos hp] at hl
    exact (div_le_iff₀ hp).mpr (by linarith [mul_le_mul_of_nonneg_right hh hg.le])
  have hr := (hδ q hq).trans (hw q hq).2
  let f (t : ℕ × ℕ) := 0 ≤ gap v u t
  have h₁ := count_window hv hu (Finset.Subset.trans (filter_subset f S) hS) hr
    (by
      intro t ht
      obtain ⟨ht, h⟩ := mem_filter.mp ht
      exact ⟨by simpa only [abs_of_nonneg h] using hδ t ht, (abs_le.mp (hw t ht).2).2⟩)
  have h₂ := count_window hv hu
    (Finset.Subset.trans (filter_subset (fun t => ¬f t) S) hS) (neg_le_neg hr)
    (by
      intro t ht
      obtain ⟨ht, h⟩ := mem_filter.mp ht
      have he := hδ t ht
      rw [abs_of_neg (lt_of_not_ge h)] at he
      exact ⟨(abs_le.mp (hw t ht).2).1, by linarith⟩)
  have he : δ * (v * (u : ℝ)) = Nat.gcd v u := div_mul_cancel₀ _ hp.ne'
  rw [← card_filter_add_card_filter_not f, Nat.cast_add]
  linarith

end CoprimeClearance
