module

public import ReplacementRigidity.Progression
import Mathlib.Analysis.Complex.ExponentialBounds

/-! The indices in a short progression produce many denominators near n/2.
The explicit size hypothesis pays for the logarithmic counting error. -/

@[expose] public section
open Finset Real
namespace ReplacementRigidity
noncomputable section
variable {n q B C K L a j : ℕ}

def stride (B : ℕ) := 4 * B * B.factorial

def base (n K : ℕ) := n / (2 * K) + 1

theorem label_bounds (hB : 2 ≤ B) (hn : stride B ≤ n) (hj : j ∈ range (n / stride B)) :
    let q := label B.factorial (base n B.factorial) j
    n < 2 * q ∧ B * (2 * q) ≤ B * n + n ∧ q < n := by
  let K := B.factorial
  let q := label K (base n K) j
  have hk : 0 < K := Nat.factorial_pos _
  have h1 : n < 2 * K * base n K := by
    rw [mul_comm]
    exact (Nat.div_lt_iff_lt_mul (by omega : 0 < 2 * K)).mp (Nat.lt_succ_self _)
  have h2 : n < 2 * q := by
    unfold q label
    nlinarith
  have h3 : base n K + j ≤ n / (2 * K) + n / stride B := by
    unfold base
    have := mem_range.mp hj
    omega
  have h4 : 2 * q ≤ n + 2 * K * (n / stride B) + 2 := by
    unfold q label
    linarith [Nat.mul_le_mul_left (2 * K) h3, Nat.mul_div_le n (2 * K)]
  have h5 : B * (2 * q) ≤ B * n + n := by
    have hC : stride B = 4 * B * K := rfl
    have h6 := Nat.mul_div_le n (stride B)
    rw [hC] at hn
    have h7 : 4 * B ≤ n := (Nat.le_mul_of_pos_right _ hk).trans hn
    linarith [Nat.mul_le_mul_left B h4, show 4 * B * K * (n / stride B) ≤ n from h6]
  exact ⟨h2, h5, by by_contra! h; nlinarith⟩

theorem scale_large (hB : 2 ≤ B) (hC : 0 < C) (hn : (4 * B * C) ^ 2 ≤ n) :
    C ≤ n ∧ n ≤ 2 * C * (n / C) ∧ B < n ∧ log n + 1 ≤ ↑(n / C : ℕ) / (B : ℝ) := by
  have hB' : 0 < B := by omega
  have h1 : 4 * B * C ≤ n := (Nat.le_self_pow (by decide : 2 ≠ 0) _).trans hn
  have h2 : C ≤ n := (Nat.le_mul_of_pos_left C (by omega : 0 < 4 * B)).trans h1
  have h3 : B < n := by nlinarith
  have h4 : n ≤ 2 * C * (n / C) := by
    have h5 : n < (n / C + 1) * C := (Nat.div_lt_iff_lt_mul hC).mp (Nat.lt_succ_self _)
    have h6 : 1 ≤ n / C := (Nat.le_div_iff_mul_le hC).mpr (by simpa)
    nlinarith
  refine ⟨h2, h4, h3,?_⟩
  let T := (4 : ℝ) * B * C
  have ht : 0 < T := by unfold T; positivity
  have hn' : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have h5 := log_le_sub_one_of_pos (div_pos hn' ht)
  rw [log_div hn'.ne' ht.ne'] at h5
  have h6 : T ^ 2 ≤ n := by unfold T; exact_mod_cast hn
  have h7 : log n + 1 ≤ 2 * n / T := by
    have h8 : T ≤ n / T := (le_div_iff₀ ht).mpr (by linarith)
    rw [mul_div_assoc]
    linarith [log_le_sub_one_of_pos ht]
  apply h7.trans
  rw [div_le_div_iff₀ ht (by positivity)]
  unfold T
  have h9 : (n : ℝ) ≤ 2 * C * ↑(n / C : ℕ) := by exact_mod_cast h4
  linarith [mul_le_mul_of_nonneg_right h9 (Nat.cast_nonneg (α := ℝ) B)]

theorem good_many (hB : 2 ≤ B) (hn : B < n)
    (h : ∀ j ∈ range L, label B.factorial a j < n)
    (hL : log n + 1 ≤ L / (B : ℝ)) :
    L ≤ 2 * ((range L).filter fun j ↦ 1 - freq (label B.factorial a j) ≤ 4 / B).card := by
  let f := fun j ↦ 1 - freq (label B.factorial a j)
  let s := (range L).filter fun j ↦ ¬ f j ≤ 4 / B
  have hB0 : (0 : ℝ) < B := by exact_mod_cast (show 0 < B by omega)
  have h1 : (s.card : ℝ) * (4 / B) ≤ 2 * (L : ℝ) / B := by
    rw [← nsmul_eq_mul,← sum_const]
    apply le_trans (sum_le_sum (g := f) fun i hi ↦ le_of_not_ge (mem_filter.mp hi).2)
    apply le_trans (b := ∑ j ∈ range L, f j)
    · apply sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      intro i _ _
      apply sub_nonneg.mpr
      exact prod_le_one₀ (fun _ hp ↦ factor_nonneg (Nat.prime_of_mem_primeFactors hp).pos)
        fun _ _ ↦ sub_le_self _ (by positivity)
    exact (progression_sum (by omega) hn h).trans (by rw [mul_div_assoc]; linarith)
  rw [← mul_div_assoc, div_le_div_iff_of_pos_right hB0] at h1
  have h2 : 2 * s.card ≤ L := by exact_mod_cast (show 2 * (s.card : ℝ) ≤ L by linarith)
  have he : ((range L).filter fun j ↦ f j ≤ 4 / B).card + s.card = L :=
    (card_filter_add_card_filter_not _).trans (card_range _)
  change L ≤ 2 * ((range L).filter fun j ↦ f j ≤ 4 / B).card
  omega

theorem good_value (hn : 4 ≤ n) (hB : 2 ≤ B) (hqn : q < n) (hs : n < 2 * q)
    (h : B * (2 * q) ≤ B * n + n) (hf : 1 - freq q ≤ 4 / B) :
    2 * log 2 - 12 / B ≤ (n : ℝ) * uncovered n {q} := by
  have hq : 0 < q := by omega
  have hd := Nat.sub_pos_of_lt hqn
  have hb : (0 : ℝ) < B := by exact_mod_cast (show 0 < B by omega)
  let d : ℝ := ↑(n - q : ℕ)
  have hd' : 0 < d := by positivity
  have he : d = n - (q : ℝ) := Nat.cast_sub hqn.le
  have hs' : (n : ℝ) < 2 * q := by exact_mod_cast hs
  have h1 : log 2 ≤ log ((n : ℝ) / d) :=
    log_le_log (by norm_num) ((le_div_iff₀ hd').mpr (by linarith))
  have h2 : ((q : ℝ) - d) * log 2 ≤ 2 * q / (B : ℝ) := by
    apply le_trans (b := (q : ℝ) - d)
    · exact mul_le_of_le_one_right (by linarith) (by linarith [log_two_lt_d9])
    rw [le_div_iff₀ hb, he]
    linarith [show (B : ℝ) * (2 * q) ≤ B * n + (n : ℝ) by exact_mod_cast h]
  have h3 : (q : ℝ) - q.totient ≤ 4 * q / (B : ℝ) := by
    rw [totient_formula,← div_mul_eq_mul_div]
    linarith [mul_le_mul_of_nonneg_right hf (Nat.cast_nonneg (α := ℝ) q)]
  rw [normalized hn hq hqn hs.le]
  have hh := (unit_sum_bounds hqn).1
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
  unfold d at *
  rw [← div_mul_eq_mul_div] at h2 h3
  simp only [div_eq_mul_inv] at h1 h2 h3 hh ⊢
  linarith [mul_le_mul_of_nonneg_left h1 hd'.le]

theorem many_labels (hB : 2 ≤ B) (hn : 4 ≤ n) (hn' : (4 * B * stride B) ^ 2 ≤ n) :
    ∃ S ⊆ Ico 1 n, n ≤ 4 * stride B * S.card ∧
      ∀ q ∈ S, 2 * log 2 - 12 / B ≤ (n : ℝ) * uncovered n {q} := by
  let K := B.factorial
  let f := label K (base n K)
  let L := n / stride B
  have hk : 0 < K := Nat.factorial_pos _
  have hC : 0 < stride B := by
    unfold stride
    exact Nat.mul_pos (by omega) hk
  obtain ⟨hc, hl, hb, ht⟩ := scale_large hB hC hn'
  let T := (range L).filter fun j ↦ 1 - freq (f j) ≤ 4 / B
  have h (j : ℕ) (hj : j ∈ range L) : n < 2 * f j ∧ B * (2 * f j) ≤ B * n + n ∧ f j < n :=
    label_bounds hB hc hj
  refine ⟨T.image f,?_,?_,?_⟩
  · intro q hq
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hq
    exact mem_Ico.mpr ⟨Nat.succ_pos _, (h j (mem_filter.mp hj).1).2.2⟩
  · rw [card_image_of_injective _ (label_inj hk _)]
    have hh : L ≤ 2 * T.card := good_many hB hb (fun j hj ↦ (h j hj).2.2) ht
    apply hl.trans
    change 2 * stride B * L ≤ _
    linarith [Nat.mul_le_mul_left (stride B) hh]
  · intro q hq
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hq
    obtain ⟨hj',hf⟩ := mem_filter.mp hj
    obtain ⟨hs, h1, h2⟩ := h j hj'
    exact good_value hn hB h2 hs h1 hf
