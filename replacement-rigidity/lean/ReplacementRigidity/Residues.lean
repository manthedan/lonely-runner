module

public import ReplacementRigidity.Tests
public import Mathlib.Data.Int.Interval
public import Mathlib.Algebra.Order.Floor.Semiring
public import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The negative and positive error ranges have different lengths. Counting
them separately after deleting zero avoids a rounding surcharge. -/

@[expose] public section
open Finset
namespace ReplacementRigidity
noncomputable section

def solutions (M v : ℕ) (e : ℤ) :=
  (range M).filter fun U : ℕ ↦ (M : ℤ) ∣ e - (v : ℤ) * U

/-- Each residue equation vU ≡ e modulo M has at most gcd(M, v) solutions. -/
theorem solutions_card {M : ℕ} (hM : 0 < M) (v : ℕ) (e : ℤ) :
    (solutions M v e).card ≤ Nat.gcd M v := by
  let h := Nat.gcd M v
  let d := M / h
  have hd : h * d = M := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have hp : 0 < d := Nat.div_pos (Nat.le_of_dvd hM (Nat.gcd_dvd_left _ _))
    (Nat.gcd_pos_of_pos_left _ hM)
  apply le_trans _ (card_range h).le
  apply card_le_card_of_injOn (fun U ↦ U / d)
  · intro U hu
    exact mem_range.mpr ((Nat.div_lt_iff_lt_mul hp).mpr
      (by rw [hd]; exact mem_range.mp (mem_filter.mp hu).1))
  · intro U hu T ht he
    have hc : v * U ≡ v * T [MOD M] := by
      rw [Nat.modEq_iff_dvd]
      push_cast
      convert dvd_sub (mem_filter.mp hu).2 (mem_filter.mp ht).2 using 1
      ring
    have hmod : U % d = T % d := hc.cancel_left_div_gcd hM
    calc
      U = U % d + d * (U / d) := (Nat.mod_add_div _ _).symm
      _ = T % d + d * (T / d) := by rw [hmod, show U / d = T / d from he]
      _ = T := Nat.mod_add_div _ _

def signed (a b : ℝ) : Finset ℤ :=
  (Icc (- (⌊a⌋₊ : ℤ)) (⌊b⌋₊ : ℤ)).erase 0

theorem signed_card {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    ((signed a b).card : ℝ) ≤ a + b := by
  have h : (signed a b).card = ⌊a⌋₊ + ⌊b⌋₊ := by
    rw [signed, card_erase_of_mem (mem_Icc.mpr ⟨by omega, by omega⟩), Int.card_Icc]
    omega
  rw [h, Nat.cast_add]
  exact add_le_add (Nat.floor_le ha) (Nat.floor_le hb)

theorem mem_signed {a b : ℝ} {z : ℤ} (hz : z ≠ 0)
    (ha : -(z : ℝ) ≤ a) (hb : (z : ℝ) ≤ b) : z ∈ signed a b := by
  have aux {t : ℤ} {u : ℝ} (h : (t : ℝ) ≤ u) : t ≤ ⌊u⌋₊ := by
    by_cases ht : 0 ≤ t
    · lift t to ℕ using ht
      exact_mod_cast Nat.le_floor (by simpa using h)
    · omega
  exact mem_erase.mpr ⟨hz, mem_Icc.mpr ⟨neg_le.mp (aux (by simpa using ha)), aux hb⟩⟩

/-- Nonzero errors e = gcd(M, v) z for tests with 0 < x ≤ C, where M = gq. -/
def indices (n M v : ℕ) (C : ℝ) :=
  signed ((M : ℝ) / (n * (Nat.gcd M v : ℝ))) (((M : ℝ) + v * C) / (n * (Nat.gcd M v : ℝ)))

def width (M v : ℕ) (C : ℝ) : ℝ := min (C / 4) (2 * M / (v : ℝ))

theorem width_nonneg (M v : ℕ) {C : ℝ} (hC : 0 < C) : 0 ≤ width M v C :=
  le_min (by positivity) (by positivity)

def fee (n M v U : ℕ) (C : ℝ) : ℝ :=
  ∑ z ∈ indices n M v C, if U ∈ solutions M v (Nat.gcd M v * z)
    then width M v C else 0

theorem fee_nonneg (n M v U : ℕ) {C : ℝ} (hC : 0 < C) : 0 ≤ fee n M v U C :=
  sum_nonneg fun _ _ ↦ by split; exact width_nonneg _ _ hC; exact le_rfl

theorem index_of_hit {n g q v U : ℕ} {e : ℤ} {x C : ℝ} (hn : 0 < n)
    (hu : U < g * q) (hx : 0 < x) (hxc : x ≤ C) (hne : e ≠ 0)
    (hit : Hit n g q U v x e) :
    ∃ z ∈ indices n (g * q) v C, e = (Nat.gcd (g * q) v : ℤ) * z ∧
      U ∈ solutions (g * q) v e := by
  let M := g * q
  let h := Nat.gcd M v
  have hd : (h : ℤ) ∣ e := by
    have h₁ : (h : ℤ) ∣ (M : ℤ) := by exact_mod_cast Nat.gcd_dvd_left M v
    have h₂ : (h : ℤ) ∣ (v : ℤ) := by exact_mod_cast Nat.gcd_dvd_right M v
    simpa using dvd_add (h₁.trans hit.1) (dvd_mul_of_dvd_left h₂ (U : ℤ))
  obtain ⟨z, rfl⟩ := hd
  refine ⟨z,?_, rfl, mem_filter.mpr ⟨mem_range.mpr hu, hit.1⟩⟩
  have hp : 0 < h := Nat.gcd_pos_of_pos_left _ (Nat.zero_le U |>.trans_lt hu)
  apply mem_signed (by intro h0; simp [h0] at hne)
  all_goals
    apply (le_div_iff₀ (by positivity : (0 : ℝ) < n * (h : ℝ))).mpr
    have he := abs_le.mp hit.2
    push_cast at he ⊢
    unfold h M
    linarith [mul_le_mul_of_nonneg_left hxc (Nat.cast_nonneg (α := ℝ) v),
      mul_nonneg (Nat.cast_nonneg (α := ℝ) v) hx.le]

/-- Sum strip lengths over all lifts for a single insertion. The gcd cancels
between the count of possible errors and the count of lifts for each error. -/
theorem fee_bound {n M v : ℕ} {C : ℝ} (hn : 0 < n) (hM : 0 < M) (hv : 0 < v)
    (hC : 0 < C) : ∑ U ∈ range M, fee n M v U C ≤ 10 * M * (C / 4) / n := by
  let h := Nat.gcd M v
  let w := width M v C
  have hp : 0 < h := Nat.gcd_pos_of_pos_left _ hM
  have hw : 0 ≤ w := width_nonneg _ _ hC
  have hf : ∀ e : ℤ, ∑ U ∈ range M, (if U ∈ solutions M v e then w else 0) ≤ h * w := by
    intro e
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    apply mul_le_mul_of_nonneg_right _ hw
    exact Nat.cast_le.mpr ((card_le_card (show ((range M).filter fun U ↦ U ∈ solutions M v e)
      ⊆ solutions M v e from fun _ hu ↦ (mem_filter.mp hu).2)).trans (solutions_card hM v e))
  have he : (2 * (M : ℝ) + v * C) * w ≤ 10 * M * (C / 4) := by
    have h1 : w ≤ C / 4 := min_le_left _ _
    have h2 : w * v ≤ 2 * M :=
      (le_div_iff₀ (by positivity : (0 : ℝ) < v)).mp (min_le_right _ _)
    linarith [mul_le_mul_of_nonneg_left h1 (Nat.cast_nonneg (α := ℝ) M),
      mul_le_mul_of_nonneg_right h2 hC.le]
  unfold fee
  rw [sum_comm]
  apply le_trans (sum_le_sum fun z _ ↦ hf (Nat.gcd M v * z))
  rw [sum_const, nsmul_eq_mul]
  refine le_trans (mul_le_mul_of_nonneg_right (signed_card
    (by positivity : 0 ≤ (M : ℝ) / (n * (h : ℝ)))
    (by positivity : 0 ≤ ((M : ℝ) + v * C) / (n * (h : ℝ)))) (by positivity : 0 ≤ (h : ℝ) * w)) ?_
  calc
    _ = (2 * (M : ℝ) + v * C) * w / n := by field_simp; ring
    _ ≤ _ := div_le_div_of_nonneg_right he (by positivity)
