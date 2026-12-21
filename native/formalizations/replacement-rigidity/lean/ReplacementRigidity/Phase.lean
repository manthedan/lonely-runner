module

public import ReplacementRigidity.Objects
public import ReplacementRigidity.Avoid
public import ReplacementRigidity.Matching
public import Mathlib.NumberTheory.DiophantineApproximation.Basic

/-! A primitive centre p/q and phase x satisfy n(p − qt) = x. An inverse
F in [n − q,n) turns the integer hit condition into a modular test. -/

@[expose] public section

open Finset
namespace ReplacementRigidity
noncomputable section

variable {n q g m F p : ℕ} {x y t : ℝ}

theorem dist_iff : y ≤ distance t ↔ ∀ z : ℤ, y ≤ |t - z| :=
  ⟨fun h z ↦ h.trans (round_le t z), fun h ↦ h _⟩

theorem dist_lt_iff : y < distance t ↔ ∀ z : ℤ, y < |t - z| :=
  ⟨fun h z ↦ h.trans_le (round_le t z), fun h ↦ h _⟩

theorem dist_neg (t : ℝ) : distance (-t) = distance t := by
  have h (s : ℝ) : distance s ≤ distance (-s) := by
    unfold distance
    convert round_le s (-round (-s)) using 1
    rw [Int.cast_neg,← abs_neg]
    ring_nf
  exact le_antisymm (by simpa using h (-t)) (h t)

theorem dist_shift (t : ℝ) (z : ℤ) : distance (t - z) = distance t := by
  rw [distance, distance, round_sub_intCast, Int.cast_sub, sub_sub_sub_cancel_right]

theorem dist_flip (m : ℕ) (t : ℝ) : distance (m * (1 - t)) = distance (m * t) := by
  rw [show (m : ℝ) * (1 - t) = -(m * t - (m : ℤ)) by push_cast; ring, dist_neg, dist_shift]

theorem dist_fract (m : ℕ) (t : ℝ) : distance (m * Int.fract t) = distance (m * t) := by
  rw [Int.fract, mul_sub,← Int.cast_natCast m,← Int.cast_mul, dist_shift]

theorem dist_dilate (g m : ℕ) (t : ℝ) :
    distance (↑(g * m : ℕ) * t) = distance (m * (g * t)) := by
  rw [Nat.cast_mul, mul_left_comm (m : ℝ), mul_assoc]

theorem dist_div (hg : 0 < g) (m : ℕ) (t : ℝ) :
    distance (↑(g * m : ℕ) * (t / g)) = distance (m * t) := by
  rw [dist_dilate, mul_div_cancel₀ _ (by positivity : (g : ℝ) ≠ 0)]

theorem mem_grid {D : Finset ℕ} : m ∈ grid n D ↔ (1 ≤ m ∧ m < n) ∧ m ∉ D := by
  simp only [grid, mem_sdiff, mem_Ico]

theorem mem_one : m ∈ grid n {q} ↔ (1 ≤ m ∧ m < n) ∧ m ≠ q := by
  rw [mem_grid, mem_singleton]

theorem inv_range (hq : 0 < q) (hp : p.Coprime q) (d : ℕ) :
    ∃ F ∈ Ico d (d + q), p * F ≡ 1 [MOD q] := by
  obtain ⟨u, hu⟩ := inverse_exists hp
  let F := d + (u + d * (q - 1)) % q
  have h1 : F ≡ d + (u + d * (q - 1)) [MOD q] := (Nat.mod_modEq _ _).add_left d
  have h2 : d + (u + d * (q - 1)) = u + d * q := by
    have := Nat.mul_le_mul_left d hq
    rw [Nat.mul_sub, Nat.mul_one]
    omega
  rw [h2] at h1
  have h3 : F ≡ u [MOD q] := Nat.modEq_add_mul_modulus_iff.mp h1
  refine ⟨F, mem_Ico.mpr ⟨Nat.le_add_right _ _, Nat.add_lt_add_left (Nat.mod_lt _ hq) d⟩,?_⟩
  exact (h3.mul_left p).trans (by rw [mul_comm]; exact hu)

theorem inv_unit (hq : 0 < q) (hqn : q < n) (hp : p.Coprime q) :
    ∃ F ∈ units n q, p * F ≡ 1 [MOD q] := by
  obtain ⟨F, hF, he⟩ := inv_range hq hp (n - q)
  rw [Nat.sub_add_cancel hqn.le] at hF
  exact ⟨F, mem_filter.mpr ⟨hF, Nat.coprime_of_mul_modEq_one p
    (by rwa [mul_comm] : F * p ≡ 1 [MOD q])⟩, he⟩

theorem unit_bounds (hqn : q < n) (hf : F ∈ units n q) :
    0 < F ∧ n - q ≤ F ∧ F < n := by
  obtain ⟨h1, h2⟩ := mem_Ico.mp (mem_filter.mp hf).1
  exact ⟨by omega, h1, h2⟩

def top (n q F : ℕ) : ℝ := ((n - q : ℕ) : ℝ) / F

theorem top_bounds (hqn : q < n) (hf : F ∈ units n q) :
    cutoff n q < top n q F ∧ top n q F ≤ 1 := by
  obtain ⟨hp, hl, hu⟩ := unit_bounds hqn hf
  rw [top, cutoff, lt_div_iff₀ (by positivity), div_le_iff₀ (by positivity), one_mul]
  refine ⟨?_, by exact_mod_cast hl⟩
  split
  · rename_i h
    linarith [show (F : ℝ) < 2 * ↑(n - q : ℕ) by exact_mod_cast (by omega : F < 2 * (n - q))]
  · rw [zero_mul]
    exact_mod_cast Nat.sub_pos_of_lt hqn

theorem cut_nonneg (n q : ℕ) : 0 ≤ cutoff n q := by unfold cutoff; split <;> norm_num

/-- Signed phase with the inverse convention pF ≡ 1. -/
def Phase (n q p : ℕ) (x t : ℝ) : Prop :=
  (n : ℝ) * (p - q * t) = x

theorem phase_dist (hn : 0 < n) (hq : 0 < q) (ht : Phase n q p x t)
    (m : ℕ) (z : ℤ) :
    |(m : ℝ) * t - z| = |m * x - n * ((↑((m : ℤ) * p - q * z) : ℝ))| / (n * q) := by
  have hp : (0 : ℝ) < n * q := by positivity
  rw [← abs_of_pos hp,← abs_div,← abs_neg ((m : ℝ) * t - z)]
  congr 1
  unfold Phase at ht
  rw [← ht]
  push_cast
  field_simp
  ring

theorem phase_block (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (ht : Phase n q p x t) :
    distance (m * t) ≤ 1 / (n : ℝ) ↔
    ∃ h : ℕ, m * p ≡ h [MOD q] ∧ |m * x - n * (h : ℝ)| ≤ q := by
  have hn : 0 < n := by omega
  have aux (z : ℤ) : |(m : ℝ) * t - z| ≤ 1 / (n : ℝ) ↔
      |m * x - n * ((↑((m : ℤ) * p - q * z) : ℝ))| ≤ q := by
    rw [phase_dist hn hq ht, div_le_iff₀ (by positivity)]
    field_simp
  constructor
  · intro h
    let z := round ((m : ℝ) * t)
    let a := (m : ℤ) * p - q * z
    have he : |m * x - n * (a : ℝ)| ≤ q := (aux z).mp h
    have ha : 0 ≤ a := by
      by_contra! hneg
      have hl : (a : ℝ) ≤ -1 := by exact_mod_cast (by omega : a ≤ -1)
      linarith [(abs_le.mp he).2, mul_nonneg (Nat.cast_nonneg (α := ℝ) m) hx,
        mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) n),
        (show (q : ℝ) < n by exact_mod_cast hqn)]
    refine ⟨a.natAbs, Nat.modEq_iff_dvd.mpr ⟨-z,?_⟩,?_⟩
    · rw [Int.natAbs_of_nonneg ha, Nat.cast_mul]
      unfold a
      ring
    · rwa [← Int.cast_natCast a.natAbs, Int.natAbs_of_nonneg ha]
  · rintro ⟨h, hc, he⟩
    obtain ⟨z, hz⟩ := Nat.modEq_iff_dvd.mp hc.symm
    refine (round_le _ z).trans ((aux z).mpr ?_)
    rw [Nat.cast_mul] at hz
    rw [show (m : ℤ) * p - q * z = h by linarith, Int.cast_natCast]
    exact he

theorem phase_hit (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (ht : Phase n q p x t)
    (hi : p * F ≡ 1 [MOD q]) :
    distance (m * t) ≤ 1 / (n : ℝ) ↔
    ∃ h : ℕ, m ≡ h * F [MOD q] ∧ |m * x - n * (h : ℝ)| ≤ q := by
  rw [phase_block hq hqn hx ht]
  refine exists_congr fun h ↦ and_congr_left fun _ ↦ ?_
  constructor
  · intro hc
    apply Nat.ModEq.trans _ (hc.mul_right F)
    rw [mul_assoc]
    simpa using hi.symm.mul_left m
  · intro hc
    apply (hc.mul_right p).trans
    rw [mul_assoc, mul_comm F]
    simpa using hi.mul_left h

theorem retained_clear (hq : 0 < q) (hqn : q < n) (hf : F ∈ units n q)
    (hi : p * F ≡ 1 [MOD q]) (ht : Phase n q p x t)
    (hl : cutoff n q < x) (hu : x < top n q F) (hm : m ∈ grid n {q}) :
    1 / (n : ℝ) < distance (m * t) := by
  have hx := (cut_nonneg _ _).trans_lt hl
  obtain ⟨⟨hp, hn⟩, hne⟩ := mem_one.mp hm
  obtain ⟨hfp, hd, _⟩ := unit_bounds hqn hf
  by_contra! h
  obtain ⟨a, hc, hb⟩ := (phase_hit hq hqn hx.le ht hi).mp h
  have hqp : (0 : ℝ) < q := by positivity
  by_cases ha : a = 0
  · rw [ha, zero_mul] at hc
    obtain ⟨l, rfl⟩ := Nat.modEq_zero_iff_dvd.mp hc
    have h2 : 2 ≤ l := by
      by_contra! h'
      rcases (show l = 0 ∨ l = 1 by omega) with rfl|rfl <;> simp_all
    have hm' : 2 * q ≤ q * l := by nlinarith
    rw [cutoff, ite_eq_left (hm'.trans_lt hn)] at hl
    rw [ha, Nat.cast_zero, mul_zero, sub_zero] at hb
    have hr : (2 : ℝ) * q ≤ ↑(q * l) := by exact_mod_cast hm'
    nlinarith [(abs_le.mp hb).2, mul_le_mul_of_nonneg_right hr hx.le]
  · have hm' := hc.le_of_lt_add (by
      have := Nat.mul_le_mul_right F (show 1 ≤ a by omega)
      omega)
    have hr : (m : ℝ) ≤ a * (F : ℝ) := by exact_mod_cast hm'
    have h1 : (1 : ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
    rw [top, lt_div_iff₀ (by positivity), Nat.cast_sub hqn.le] at hu
    linarith [mul_le_mul_of_nonneg_right hr hx.le,
      mul_lt_mul_of_pos_left hu (by linarith : 0 < (a : ℝ)),
      mul_le_mul_of_nonneg_right h1 hqp.le, (abs_le.mp hb).1]

theorem phase_self (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (ht : Phase n q p x t) : distance (q * t) ≤ 1 / (n : ℝ) := by
  apply (phase_block hq hqn hx ht).mpr
  refine ⟨0, Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right q p),?_⟩
  rw [Nat.cast_zero, mul_zero, sub_zero, abs_of_nonneg (by positivity)]
  exact mul_le_of_le_one_right (by positivity) hx1

theorem phase_lower (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (ht : Phase n q p x t)
    (hs : 2 * q < n → 1 / (n : ℝ) < distance (↑(2 * q : ℕ) * t)) :
    2 * q < n → 1 / 2 < x := by
  intro h
  by_contra! hl
  apply (hs h).not_ge
  apply (phase_block hq hqn hx ht).mpr
  refine ⟨0, Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left (dvd_mul_left q 2) p),?_⟩
  rw [Nat.cast_zero, mul_zero, sub_zero, abs_of_nonneg (by positivity)]
  push_cast
  nlinarith [mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) q)]

theorem phase_upper (hq : 0 < q) (hqn : q < n) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (ht : Phase n q p x t) (hf : F ∈ units n q) (hi : p * F ≡ 1 [MOD q])
    (hs : 1 / (n : ℝ) < distance (F * t)) : x < top n q F := by
  obtain ⟨hfp, _, hfn⟩ := unit_bounds hqn hf
  rw [top, lt_div_iff₀ (by positivity), Nat.cast_sub hqn.le]
  by_contra! hl
  apply hs.not_ge
  apply (phase_block hq hqn hx ht).mpr
  refine ⟨1, by rwa [mul_comm],?_⟩
  rw [Nat.cast_one, mul_one, abs_le]
  have h1 : (F : ℝ) < n := by exact_mod_cast hfn
  constructor <;> linarith [mul_le_of_le_one_right (Nat.cast_nonneg (α := ℝ) F) hx1,
    Nat.cast_nonneg (α := ℝ) q]

theorem sample_phase (hn : 0 < n) (hq : 0 < q) (p : ℕ) (x : ℝ) :
    Phase n q p x ((p - x / n) / q) := by
  unfold Phase
  field_simp
  ring
