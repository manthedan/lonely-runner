module

public import Replacement.Tests

@[expose] public section
open Finset
namespace Replacement.Race
noncomputable section
variable (R : Race)

def num (v : ℕ) := v / Nat.gcd R.g v
def den (v : ℕ) := R.g / Nat.gcd R.g v

def fractional := R.I.filter fun v ↦ ¬ R.g ∣ v

/-- In reduced units a/b, only a = lq with l(n−q) < bY can give a zero residue. -/
def Active (q v : ℕ) : Prop :=
  q ∣ R.num v ∧ ((R.num v / q : ℕ) : ℝ) * R.gap q < R.den v * R.height q

open Classical in
def active (q : ℕ) := R.fractional.filter (R.Active q)

def weight (q : ℕ) : ℝ := ∑ v ∈ R.active q, 1 / (R.den v : ℝ)

variable {R} {q v U F : ℕ} {x : ℝ}

theorem den_pos (R : Race) (v : ℕ) : 0 < R.den v :=
  Nat.div_pos (Nat.le_of_dvd R.hg (Nat.gcd_dvd_left _ _)) (Nat.gcd_pos_of_pos_left _ R.hg)

theorem den_dvd (R : Race) (v : ℕ) : R.den v ∣ R.g :=
  ⟨Nat.gcd R.g v, (Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)).symm⟩

theorem num_pos (hv : v ∈ R.V) : 0 < R.num v :=
  Nat.div_pos (Nat.le_of_dvd (R.pos v hv) (Nat.gcd_dvd_right _ _))
    (Nat.gcd_pos_of_pos_left _ R.hg)

theorem den_large (hv : v ∈ R.fractional) : 2 ≤ R.den v := by
  by_contra! hl
  have h : R.den v = 1 := by have := R.den_pos v; omega
  have e := Nat.div_mul_cancel (Nat.gcd_dvd_left R.g v)
  change R.den v * _ = _ at e
  rw [h, one_mul] at e
  exact (mem_filter.mp hv).2 (e ▸ Nat.gcd_dvd_right R.g v)

theorem mem_active : v ∈ R.active q ↔ v ∈ R.fractional ∧ R.Active q v := by
  classical
  exact mem_filter

theorem weight_nonneg (R : Race) (q : ℕ) : 0 ≤ R.weight q :=
  sum_nonneg fun _ _ ↦ by positivity

theorem height_le_integer (hq : q ∈ R.H) {l : ℕ}
    (hi : R.g * (l * q) ∈ R.I) : R.height q ≤ l * R.gap q := by
  have hl : 2 ≤ l := by
    have hp := R.pos _ (mem_sdiff.mp hi).1
    by_contra! h
    rcases (show l = 0 ∨ l = 1 by omega) with rfl | rfl
    · simp at hp
    · apply (mem_sdiff.mp hi).2
      rw [one_mul]
      exact mem_image.mpr ⟨q,mem_Ico.mpr ⟨(mem_holes.mp hq).1,(mem_holes.mp hq).2.1⟩,rfl⟩
  by_cases hs : 2 * l * (R.n - q) < R.n
  · have hp : R.Pair q l := ⟨hl,hs,hi⟩
    rw [height_paired (show R.Paired q from ⟨l,hp⟩)]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast R.mult_le hp) (gap_pos hq).le
  · have hs' : (R.n : ℝ) ≤ 2 * l * R.gap q := by
      rw [← gap_cast hq]
      exact_mod_cast le_of_not_gt hs
    by_cases hp : R.Paired q
    · rw [height_paired hp]
      linarith [pair_small hq (R.mult_spec hp)]
    · rw [height_unpaired hp]
      exact max_le (by linarith)
        (mul_le_mul_of_nonneg_right (by exact_mod_cast hl) (gap_pos hq).le)

/-- A zero residue forces an active denominator dividing the lift. Integer
insertions are excluded by the choice of height. -/
theorem zero_hit (hq : q ∈ R.H) (hu : U * F ≡ 1 [MOD q])
    (hl : R.gap q < x * R.height q)
    (hv : v ∈ R.I) (hit : Hit R.n R.g q U v x 0) :
    v ∈ R.active q ∧ R.den v ∣ U := by
  have hd : R.g * q ∣ v * U := by
    have hh := hit.1
    rw [zero_sub, dvd_neg] at hh
    exact_mod_cast hh
  have hb := (abs_le.mp hit.2).2
  simp only [Int.cast_zero, mul_zero, sub_zero] at hb
  let c := Nat.gcd R.g v
  have hc : 0 < c := Nat.gcd_pos_of_pos_left _ R.hg
  have hg : c * R.den v = R.g := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have he : c * R.num v = v := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hdiv : R.den v * q ∣ R.num v * U := by
    apply Nat.dvd_of_mul_dvd_mul_left hc
    rwa [← mul_assoc, ← mul_assoc, hg, he]
  have hden := (Nat.coprime_div_gcd_div_gcd hc).dvd_of_dvd_mul_left
    (dvd_trans (dvd_mul_right (R.den v) q) hdiv)
  have hqv := (Nat.coprime_of_mul_modEq_one F hu).symm.dvd_of_dvd_mul_right
    (dvd_trans (dvd_mul_left q (R.den v)) hdiv)
  let l := R.num v / q
  have heq : l * q = R.num v := Nat.div_mul_cancel hqv
  have hp : 0 < l := Nat.div_pos (Nat.le_of_dvd (num_pos (mem_sdiff.mp hv).1) hqv)
    (mem_holes.mp hq).1
  have hxl : (l : ℝ) * x ≤ R.den v := by
    have eq : c * q * l = v := by rw [mul_assoc, mul_comm q, heq, he]
    have hqp : 0 < q := (mem_holes.mp hq).1
    apply (mul_le_mul_iff_right₀ (by positivity : 0 < (c : ℝ) * q)).mp
    rw [← mul_assoc, ← Nat.cast_mul, ← Nat.cast_mul, eq]
    rw [Nat.cast_mul, mul_right_comm (c : ℝ), ← Nat.cast_mul, hg]
    exact hb
  have small : (l : ℝ) * R.gap q < R.den v * R.height q := by
    have h₁ := mul_lt_mul_of_pos_left hl (by positivity : (0 : ℝ) < l)
    linarith [mul_le_mul_of_nonneg_right hxl (height_pos hq).le]
  refine ⟨mem_active.mpr ⟨mem_filter.mpr ⟨hv,?_⟩,hqv,small⟩, hden⟩
  intro hgv
  have hcg : c = R.g := Nat.gcd_eq_left hgv
  have h1 : R.den v = 1 := Nat.mul_left_cancel hc (by rw [hg, mul_one, hcg])
  have hi : R.g * (l * q) ∈ R.I := by rw [← hcg,heq,he]; exact hv
  rw [h1,Nat.cast_one,one_mul] at small
  exact small.not_ge (height_le_integer hq hi)

/-- For fixed numerator, the possible multipliers occupy fewer than 2b units. -/
theorem active_window (hq : q ∈ R.H) (hv : v ∈ R.active q) :
    let l := R.num v / q
    0 < l ∧ l * q = R.num v ∧ R.num v < l * R.n ∧
      l * R.n < R.num v + 2 * R.den v * R.n := by
  obtain ⟨hf,hd,hs⟩ := mem_active.mp hv
  let l := R.num v / q
  have he : l * q = R.num v := Nat.div_mul_cancel hd
  have hp := num_pos (mem_sdiff.mp (mem_filter.mp hf).1).1
  have hl : 0 < l := Nat.div_pos (Nat.le_of_dvd hp hd) (mem_holes.mp hq).1
  refine ⟨hl, he, he.symm.trans_lt (Nat.mul_lt_mul_of_pos_left (mem_holes.mp hq).2.1 hl), ?_⟩
  have hh := mul_le_mul_of_nonneg_left (height_bounds hq).2
    (Nat.cast_nonneg (α := ℝ) (R.den v))
  have ht : (l : ℝ) * (R.n - (q : ℝ)) < R.den v * (2 * (R.n : ℝ)) :=
    hs.trans_le hh
  have hr : (l : ℝ) * R.n < l * (q : ℝ) + 2 * R.den v * R.n := by linarith
  have hnat : l * R.n < l * q + 2 * R.den v * R.n := by exact_mod_cast hr
  rwa [he] at hnat

open Classical in
theorem active_count (R : Race) (v : ℕ) :
    (R.H.filter fun q ↦ v ∈ R.active q).card ≤ 2 * R.den v := by
  let S := R.H.filter fun q ↦ v ∈ R.active q
  let f := fun q ↦ R.num v / q
  have spec : ∀ q ∈ S, 0 < f q ∧ f q * q = R.num v ∧ R.num v < f q * R.n ∧
      f q * R.n < R.num v + 2 * R.den v * R.n := fun q hq ↦
    active_window (mem_filter.mp hq).1 (mem_filter.mp hq).2
  have lt : ∀ q ∈ S, ∀ t ∈ S, f q < f t + 2 * R.den v := by
    intro q hq t ht
    apply (Nat.mul_lt_mul_right R.npos).mp
    rw [add_mul]
    exact (spec q hq).2.2.2.trans (Nat.add_lt_add_right (spec t ht).2.2.1 _)
  apply le_trans _ (card_range (2 * R.den v)).le
  apply card_le_card_of_injOn (fun q ↦ f q % (2 * R.den v))
  · exact fun _ _ ↦ mem_range.mpr (Nat.mod_lt _ (Nat.mul_pos (by decide) (R.den_pos v)))
  intro q hq t ht he
  have hc : f q ≡ f t [MOD 2 * R.den v] := he
  have hl := le_antisymm (hc.le_of_lt_add (lt q hq t ht)) (hc.symm.le_of_lt_add (lt t ht q hq))
  apply Nat.mul_left_cancel (spec q hq).1
  rw [(spec q hq).2.1,hl,(spec t ht).2.1]

/-- Sum first over the holes at which a fixed fractional insertion can be active. -/
theorem total_weight (R : Race) :
    ∑ q ∈ R.H, R.weight q ≤ 2 * (R.fractional.card : ℝ) := by
  classical
  let T := fun v ↦ R.H.filter fun q ↦ v ∈ R.active q
  have he (v : ℕ) (hv : v ∈ R.fractional) :
      ∑ q ∈ R.H, (if R.Active q v then 1 / (R.den v : ℝ) else 0) ≤ 2 := by
    rw [← sum_filter]
    have ht : (R.H.filter fun q ↦ R.Active q v) = T v := by
      ext q
      simp [T,mem_active,hv]
    rw [ht, sum_const, nsmul_eq_mul, ← mul_div_assoc, mul_one, div_le_iff₀
      (by exact_mod_cast R.den_pos v : (0 : ℝ) < R.den v)]
    exact_mod_cast R.active_count v
  simp only [weight,active,sum_filter]
  rw [sum_comm]
  exact (sum_le_sum he).trans (by simp [mul_comm])
