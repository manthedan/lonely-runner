module

public import GroupCubes.Correlation

/-! High density forces a sum-free even slice. Applying the near-half theorem
to the pullback under quadrupling excludes all octuples at once. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G}

lemma high_odd (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) :
    SF (slice A 0) ∧ 496/1000 ≤ layer A 4 := by
  have he := low_even h s ht hd
  obtain ⟨a, ha⟩ := odd_exists (show layer A 2 < dens A by linarith)
  have hf := fourths_lower h s ht ha hd
  have hb := slice_odd s ha A
  unfold oddDens at hb
  have hx := slice_zero A
  have hy := slice_layer A
  have hn := no_even_double h (show 2/3 < dens (slice A a) by linarith)
  have hc := no_double hn
  refine ⟨sf_slice h (a := a) ?_, hf⟩
  by_contra! hu
  exact narrow_impossible h s (a := a) (by linarith) (by linarith) (by linarith) hu

lemma slice_twice {x : G} : x ∈ slice (slice A 0) 0 ↔ (4:ℕ) • x ∈ A := by
  simp only [mem_slice, zero_add, ← mul_smul, show 2*2 = 4 by rfl]

lemma no_octuples (hs : SF (slice A 0)) (s : Small G) (hf : 496/1000 ≤ layer A 4) :
    ∀ x ∈ A, x ∉ multiples G 8 := by
  have ht := hs.even_slice
  have hd : 49/100 ≤ dens (slice (slice A 0) 0) := by
    rw [slice_zero, slice_layer]; linarith
  intro x hx hm
  obtain ⟨y, rfl⟩ := mem_mul.mp hm
  exact (ht.near_half hd s).2 _ (slice_twice.mpr (by rw [← mul_smul]; exact hx))
    (mul_mem 2 y)

lemma eight_dvd (hf : 496/1000 ≤ layer A 4) (hn : ∀ x ∈ A, x ∉ multiples G 8) :
    8 ∣ Nat.card G := by
  have hh : 0 < dens (slice (slice A 0) 0) := by rw [slice_zero, slice_layer]; linarith
  obtain ⟨x, hx⟩ := dense_has hh
  let q := QuotientAddGroup.mk' (multiples G 8)
  have eq (n : ℕ) : addOrderOf (q x) ∣ n ↔ n • x ∈ multiples G 8 := by
    rw [addOrderOf_dvd_iff_nsmul_eq_zero, ← map_nsmul]
    exact QuotientAddGroup.eq_zero_iff _
  have he := (eq 8).mpr (mul_mem 8 x)
  have hne : ¬ addOrderOf (q x) ∣ 4 := fun e => hn _ (slice_twice.mp hx) ((eq 4).mp e)
  have hd : addOrderOf (q x) = 8 := by
    obtain ⟨k, hk, hk'⟩ := (Nat.dvd_prime_pow Nat.prime_two (m := 3)).mp he
    interval_cases k <;> first | exact hk' | exact (hne (by rw [hk']; decide)).elim
  rw [← hd]
  exact (addOrderOf_map_dvd q x).trans (addOrderOf_dvd_natCard x)

lemma high_outside (hs : SF (slice A 0)) (s : Small G)
    (hf : 496/1000 ≤ layer A 4) (hn : ∀ x ∈ A, x ∉ multiples G 8)
    (he : 8 ∣ Nat.card G) : dens (A \ extremal G) ≤ 4/1000 := by
  obtain ⟨φ, hφ⟩ := mod_eight s he
  obtain ⟨a, ha⟩ := hφ 1
  have hm : a ∉ multiples G 2 := by rw [mod_two s hφ, ha]; decide
  let T := A \ extremal G
  have hz (x : G) (hx : x ∈ T) : x ∈ multiples G 2 ∧ x ∉ multiples G 4 := by
    obtain ⟨h₁, h₂⟩ := mem_sdiff.mp hx
    rw [mem_extremal] at h₂
    exact ⟨by tauto, fun h => h₂ (.inr ⟨h, hn _ h₁⟩)⟩
  have hodd (x : G) (hx : (4:ℕ) • x ∈ A) : x ∉ multiples G 2 := by
    intro h
    obtain ⟨y, rfl⟩ := mem_mul.mp h
    rw [← mul_smul] at hx
    exact hn _ hx (mul_mem 8 y)
  have point (x : G) : hit T ((2:ℕ) • x) + hit A ((4:ℕ) • x) ≤
      1 - bit (x ∈ multiples G 2) := by
    by_cases hx : (2:ℕ) • x ∈ T
    · have hu : x ∉ multiples G 2 := by
        rintro ⟨y, rfl⟩
        exact (hz _ hx).2 (mem_mul.mpr ⟨y, mul_smul 2 2 y⟩)
      have hx' : x ∈ slice A 0 := mem_slice.mpr (by rw [zero_add]; exact (mem_sdiff.mp hx).1)
      have hy : (4:ℕ) • x ∉ A := fun hy => hs _ hx' _ hx'
        (mem_slice.mpr (by rw [zero_add, ← two_smul ℕ, ← mul_smul]; exact hy))
      simp [hx, hu, hy]
    rw [hit_not hx, zero_add]
    by_cases hy : (4:ℕ) • x ∈ A
    · simp [hy, hodd x hy]
    rw [hit_not hy]
    exact sub_nonneg.mpr (bit1 _)
  have hh := avg_mono point
  rw [avg_add, avg_sub, avg_const, avg_mem, s.index_two hm] at hh
  have hp := avg_dilate 2 (hit T)
  have eq : (fun x => bit (x ∈ multiples G 2) * hit T x) = hit T := by
    funext x
    by_cases hx : x ∈ T
    · simp [(hz x hx).1]
    · simp [hx]
  rw [eq, s.index_two hm] at hp
  push_cast at hh hp
  change dens T ≤ _
  unfold dens layer at *
  linarith

lemma missing_model (hs : SF (slice A 0)) (s : Small G) (hf : 496/1000 ≤ layer A 4)
    (hn : ∀ x ∈ A, x ∉ multiples G 8) (he : 8 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) : dens (extremal G \ A) ≤ 5/1000 := by
  obtain ⟨φ, hφ⟩ := mod_eight s he
  have hm : dens (extremal G) = 5/8 := by
    rw [mod_model s hφ, pull_zmod hφ, show #model = 5 by decide]
    norm_num
  have hc := high_outside hs s hf hn he
  have eq : dens (extremal G \ A) + dens A = dens (A \ extremal G) + dens (extremal G) := by
    have h₁ := card_sdiff_add_card_inter (extremal G) A
    have h₂ := card_sdiff_add_card_inter A (extremal G)
    rw [inter_comm] at h₂
    simp only [dens_eq, ← add_div]
    congr 1
    exact_mod_cast (show #(extremal G \ A) + #A = #(A \ extremal G) + #(extremal G) by omega)
  linarith

end GroupCubes
