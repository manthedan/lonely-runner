module
public import WindowForcing.Boundary
public import WindowForcing.Strip

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma all_transfer (hn : 0 < N) (hh : 0 < H) (hd : 0 < D) (hV : Bounded V H) :
    2 * ∑ M ∈ Icc 1 D, weight N H D M * K N V M ≤ miss N V := by
  rcases V.eq_empty_or_nonempty with rfl|hv
  · have eq : miss N ∅ = 1 := by
      simp [miss, Clear]
      change volume.real (Set.Ioo (0 : ℝ) 1) = 1
      simp [Real.volume_real_Ioo]
    rw [eq]
    calc
      _ ≤ 2 * ∑ _M ∈ Icc 1 D, 1 / (2 * (D : ℝ) ^ 2) * D := by
        apply mul_le_mul_of_nonneg_left _ (by norm_num)
        apply sum_le_sum
        intro M hm
        apply mul_le_mul (min_le_right ..) _ (by positivity) (by positivity)
        apply Nat.cast_le.mpr
        unfold K nums units
        exact (card_filter_le ..).trans ((card_filter_le ..).trans
          (by rw [card_range]; exact (mem_Icc.mp hm).2))
      _ = 1 := by simp [Nat.card_Icc]; field_simp
  · exact transfer hn hh hd hv hV

lemma pay (hn : 0 < N) (hh : 0 < H) (hd : 0 < D) (hV : Bounded V H)
    (S : Finset ℕ) (sub : S ⊆ Icc 1 D) (w : ℝ) (hw : ∀ M ∈ S, w ≤ weight N H D M) :
    2 * w * (↑(∑ M ∈ S, K N V M) : ℝ) ≤ miss N V := by
  rw [mul_assoc, Nat.cast_sum, mul_sum]
  apply le_trans _ (all_transfer hn hh hd hV)
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  exact (sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi)
    (Nat.cast_nonneg _)).trans (sum_le_sum_of_subset_of_nonneg sub fun i hi _ =>
      mul_nonneg (weight_pos hn hh hd (mem_Icc.mp hi).1).le (Nat.cast_nonneg _))

lemma zero_of_exact (hn : 0 < N) (hh : 0 < H) (hm : 0 < M) (hV : Bounded V H)
    (e : miss N V = 0) : K N V M = 0 := by
  have h := pay hn hh hm hV {M} (by simp; omega) (weight N H M M)
    (by simp)
  rw [sum_singleton, e] at h
  by_contra! l
  have := weight_pos hn hh hm hm
  exact h.not_gt (by positivity)

lemma small_cost (hn : 3 ≤ N) (hh : 0 < H) (h : H < 2 * N) (hV : Bounded V H)
    (hm : 0 < M) (m' : M < 2 * N) (e : 0 < K N V M) :
    1 / (2 * (N : ℝ) ^ 3) ≤ miss N V := by
  have w : 1 / (4 * (N : ℝ) ^ 3) ≤ weight N H (2 * N) M := by
    apply le_min
    · have a : 1 ≤ ((M / N : ℕ) + 1 : ℝ) * N - M := by
        rw [le_sub_iff_add_le, add_comm]
        exact_mod_cast Nat.lt_mul_of_div_lt (Nat.lt_succ_self (M / N)) (by omega)
      apply div_le_div₀ (by linarith) a (by positivity)
      calc
        _ ≤ (2 * N : ℝ) * N * (2 * N) := by gcongr; exact_mod_cast m'.le; exact_mod_cast h.le
        _ = _ := by ring
    · push_cast
      have l : (2 : ℝ) ≤ N := by exact_mod_cast (show 2 ≤ N by omega)
      apply one_div_le_one_div_of_le (by positivity)
      nlinarith [mul_le_mul_of_nonneg_right l (sq_nonneg (N : ℝ))]
  have g := pay (by omega : 0 < N) hh (by omega : 0 < 2 * N) hV {M}
    (by simp; omega) _ (by simpa using w : ∀ i ∈ ({M} : Finset ℕ),
      1 / (4 * (N : ℝ) ^ 3) ≤ weight N H (2 * N) i)
  rw [sum_singleton] at g
  apply le_trans _ g
  have l : (1 : ℝ) ≤ K N V M := by exact_mod_cast e
  convert mul_le_mul_of_nonneg_left l (by positivity : 0 ≤ 2 * (1 / (4 * (N : ℝ) ^ 3))) using 1
  ring

lemma band_cost (hn : 3 ≤ N) (hh : 0 < H) (hV : Bounded V H)
    {η : ℝ} (he : 0 < η) (hr : η ≤ 1 / 2) :
    2 * (η / (9 * (N : ℝ) ^ 2)) * (↑(∑ M ∈ bandSet N H η, K N V M) : ℝ) ≤ miss N V := by
  apply pay (by omega) hh (by omega : 0 < 3 * N) hV _ (filter_subset ..)
  intro M h
  obtain ⟨_, ⟨l, t, r⟩, g⟩ := mem_filter.mp h
  have n' : 0 < N := by omega
  have m' : 0 < M := by omega
  have d : M / N = 2 := by
    have := (Nat.le_div_iff_mul_le n').mpr t
    have := (Nat.div_lt_iff_lt_mul n').mpr r
    omega
  unfold weight
  rw [d]
  push_cast
  apply le_min
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    calc
      _ ≤ η * ((3 * N : ℝ) * N * (3 * N)) := by
        gcongr
        · exact_mod_cast r.le
        · exact_mod_cast l.le.trans r.le
      _ = η * N * (9 * (N : ℝ) ^ 2) := by ring
      _ ≤ _ := by gcongr; linarith
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_le_mul_of_nonneg_right hr (sq_nonneg (N : ℝ))]
