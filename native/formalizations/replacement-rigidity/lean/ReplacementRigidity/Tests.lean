module

public import ReplacementRigidity.Base

/-! Test phases for arbitrary dilation. The lower bound on x is essential
whenever a retained multiple of q can occur. -/

@[expose] public section
open Finset
namespace ReplacementRigidity

/-- With time (x − nU) / (gqn), the inverse satisfies UF ≡ 1 modulo q. -/
def Hit (n g q U v : ℕ) (x : ℝ) (e : ℤ) : Prop :=
  ((g * q : ℕ) : ℤ) ∣ e - (v : ℤ) * U ∧
  |(v : ℝ) * x - n * (e : ℝ)| ≤ (g : ℝ) * q

namespace Race
variable {R : Race} {q U F v m : ℕ} {x : ℝ} {e : ℤ}

theorem obstruction (hq : q ∈ R.H) (U : ℕ) (x : ℝ) :
    ∃ v ∈ R.V, ∃ e : ℤ, Hit R.n R.g q U v x e := by
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  have hg : (0 : ℝ) < R.g := by exact_mod_cast R.hg
  have hqp : (0 : ℝ) < q := by exact_mod_cast (show 0 < q from (mem_holes.mp hq).1)
  let t := (x - R.n * (U : ℝ)) / ((R.g : ℝ) * q * R.n)
  have h := R.blocked
  unfold Strict at h
  push Not at h
  obtain ⟨v, hv, he⟩ := h t
  let z := round (v * t)
  refine ⟨v, hv, (v : ℤ) * U + ((R.g * q : ℕ) : ℤ) * z, ?_, ?_⟩
  · rw [add_sub_cancel_left]
    exact dvd_mul_right _ _
  · push_cast
    have eq : (v : ℝ) * x - R.n * ((v : ℝ) * U + R.g * (q : ℝ) * z) =
        (v * t - z) * (R.g * (q : ℝ) * R.n) := by
      unfold t
      field_simp
      ring
    rw [eq, abs_mul, abs_of_pos (by positivity : 0 < (R.g : ℝ) * q * R.n)]
    calc
      _ ≤ (1 / (R.n : ℝ)) * (R.g * (q : ℝ) * R.n) :=
        mul_le_mul_of_nonneg_right he (by positivity)
      _ = _ := by field_simp

/-- For a lattice speed, divide the signed error by g. Positivity of x and q < n
force the resulting integer to be nonnegative. -/
theorem integer_hit (hq : q ∈ R.H) (hu : U * F ≡ 1 [MOD q]) (hx : 0 < x)
    (hit : Hit R.n R.g q U (R.g * m) x e) :
    ∃ h : ℕ, e = (R.g : ℤ) * h ∧ m ≡ h * F [MOD q] ∧
      |(m : ℝ) * x - R.n * (h : ℝ)| ≤ q := by
  obtain ⟨⟨z, hz⟩, hb⟩ := hit
  push_cast at hz hb
  let a : ℤ := m * (U : ℤ) + q * z
  have he : e = (R.g : ℤ) * a := by unfold a; linarith
  rw [he] at hb
  push_cast at hb
  have hg : (0 : ℝ) < R.g := by exact_mod_cast R.hg
  rw [mul_assoc, mul_left_comm (R.n : ℝ), ← mul_sub, abs_mul, abs_of_pos hg] at hb
  have ha := (mul_le_mul_iff_right₀ hg).mp hb
  have hp : 0 ≤ a := by
    by_contra! hn
    have hl : (a : ℝ) ≤ -1 := by exact_mod_cast (by omega : a ≤ -1)
    have hq' : (q : ℝ) < R.n := by exact_mod_cast (mem_holes.mp hq).2.1
    nlinarith [(abs_le.mp ha).2, mul_nonneg (Nat.cast_nonneg (α := ℝ) m) hx.le,
      mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) R.n)]
  lift a to ℕ using hp with h hh
  refine ⟨h, he,?_, by simpa using ha⟩
  have hm : m * U ≡ h [MOD q] := by
    rw [Nat.modEq_iff_dvd]
    refine ⟨z, ?_⟩
    rw [hh]
    push_cast
    unfold a
    ring
  apply Nat.ModEq.trans _ (hm.mul_right F)
  rw [mul_assoc]
  simpa using (hu.symm.mul_left m)

theorem height_of_small (hq : q ∈ R.H) (hs : 2 * q ≤ R.n) :
    R.height q = 2 * R.gap q := by
  have h : (2 : ℝ) * q ≤ R.n := by exact_mod_cast hs
  have he : (R.n : ℝ) ≤ 2 * R.gap q := by unfold gap; linarith
  have hp : ¬ R.Paired q := by
    intro hp
    have hl := pair_small hq (R.mult_spec hp)
    have hk : (2 : ℝ) ≤ R.mult q := by exact_mod_cast (R.mult_spec hp).1
    nlinarith [gap_pos hq]
  rw [height_unpaired hp, max_eq_right (by linarith [gap_pos hq])]

/-- The congruence forces m ≤ hF for h positive. When h is zero the missing
speed forces m ≥ 2q, placing the test past the obstruction. -/
theorem retained (hq : q ∈ R.H) (hu : U * F ≡ 1 [MOD q])
    (hf : R.n - q ≤ F) (hx : 0 < x) (hl : R.gap q < x * R.height q)
    (hxf : x * F < R.gap q) (hv : v ∈ R.V) (ht : v ∈ template R.n R.g)
    (hit : Hit R.n R.g q U v x e) : False := by
  obtain ⟨m, hm, rfl⟩ := mem_image.mp ht
  obtain ⟨hm, hmn⟩ := mem_Ico.mp hm
  obtain ⟨h, _, hc, hb⟩ := integer_hit hq hu hx hit
  obtain ⟨hlo, hhi⟩ := abs_le.mp hb
  by_cases hh : h = 0
  · rw [hh, zero_mul] at hc
    obtain ⟨l, rfl⟩ := Nat.modEq_zero_iff_dvd.mp hc
    have h2 : 2 ≤ l := by
      by_contra! h
      rcases (show l = 0 ∨ l = 1 by omega) with rfl | rfl
      · simp at hm
      · simp only [mul_one] at hv
        exact (mem_holes.mp hq).2.2 hv
    have hm' : 2 * q ≤ q * l := by nlinarith
    rw [height_of_small hq (hm'.trans hmn.le)] at hl
    have hx' : 1 < 2 * x := by
      apply (mul_lt_mul_iff_left₀ (gap_pos hq)).mp
      linarith
    rw [hh] at hhi
    have hr : (2 : ℝ) * q ≤ ↑(q * l) := by exact_mod_cast hm'
    have hqp : (0 : ℝ) < q := by exact_mod_cast (show 0 < q from (mem_holes.mp hq).1)
    simp only [Nat.cast_zero, mul_zero, sub_zero] at hhi
    nlinarith [mul_le_mul_of_nonneg_right hr hx.le]
  · have hm' := hc.le_of_lt_add (by
      have := Nat.mul_le_mul_right F (show 1 ≤ h by omega)
      omega)
    have hr : (m : ℝ) ≤ h * (F : ℝ) := by exact_mod_cast hm'
    have h1 : (1 : ℝ) ≤ h := by exact_mod_cast (show 1 ≤ h by omega)
    unfold gap at hxf
    nlinarith [mul_le_mul_of_nonneg_right hr hx.le,
      mul_lt_mul_of_pos_left hxf (by linarith : 0 < (h : ℝ)),
      mul_le_mul_of_nonneg_right h1 (Nat.cast_nonneg (α := ℝ) q)]
