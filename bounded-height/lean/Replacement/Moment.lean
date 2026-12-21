module

public import Replacement.Euler

@[expose] public section
open Finset
namespace Replacement
noncomputable section

/-- Count multiples in a terminal interval by their quotient's distance
from the last quotient. -/
theorem multiples_bound {n d : ℕ} {S : Finset ℕ} {L : ℝ} (hd : 0 < d)
    (hL : 0 ≤ L) (hs : ∀ q ∈ S, q ≤ n ∧ (n : ℝ) - q ≤ L) :
    (((S.filter fun q ↦ d ∣ q).card) : ℝ) ≤ L / d + 1 := by
  have hp : (0 : ℝ) < d := by exact_mod_cast hd
  have h : (S.filter fun q ↦ d ∣ q).card ≤ (Icc 0 ⌊L / d⌋₊).card := by
    apply card_le_card_of_injOn (fun q ↦ n / d - q / d)
    · intro q hq
      obtain ⟨hqs,hdiv⟩ := mem_filter.mp hq
      obtain ⟨hle,hgap⟩ := hs q hqs
      refine mem_Icc.mpr ⟨Nat.zero_le _,Nat.le_floor ((le_div_iff₀ hp).mpr ?_)⟩
      have hnat : (n / d - q / d) * d ≤ n - q := by
        rw [Nat.sub_mul,Nat.div_mul_cancel hdiv]
        exact Nat.sub_le_sub_right (Nat.div_mul_le_self _ _) _
      apply le_trans _ hgap
      rw [← Nat.cast_sub hle]
      exact_mod_cast hnat
    · intro q hq t ht he
      obtain ⟨hq,hqd⟩ := mem_filter.mp hq
      obtain ⟨ht,htd⟩ := mem_filter.mp ht
      have h₁ := Nat.div_le_div_right (c := d) (hs q hq).1
      have h₂ := Nat.div_le_div_right (c := d) (hs t ht).1
      have hqt : q / d = t / d := by dsimp at he; omega
      rw [← Nat.div_mul_cancel hqd,hqt,Nat.div_mul_cancel htd]
  rw [Nat.card_Icc,Nat.sub_zero] at h
  apply le_trans (Nat.cast_le.mpr h)
  rw [Nat.cast_add,Nat.cast_one]
  exact add_le_add_left (Nat.floor_le (by positivity)) _

theorem terminal_card {n : ℕ} {S : Finset ℕ} {L : ℝ} (hL : 1 ≤ L)
    (hs : ∀ q ∈ S, q ≤ n ∧ (n : ℝ) - q ≤ L) :
    (S.card : ℝ) ≤ 2 * L := by
  have h := multiples_bound (by decide : 0 < 1) (zero_le_one.trans hL) hs
  simp at h
  linarith

def momentConstant : ℝ := 2 + 2 * Real.exp 16

theorem moment_one : 1 ≤ momentConstant := by
  unfold momentConstant
  linarith [Real.exp_pos 16]

/-- Each small divisor m contributes at most 2L/m occurrences. The discarded
part contributes at most one per integer by the pointwise truncation. -/
theorem second_moment {n : ℕ} {W L : ℝ} {S : Finset ℕ} (hw : Controlled n W)
    (hL : W ≤ L) (hs : ∀ q ∈ S, 0 < q ∧ q ≤ n ∧ (n : ℝ) - q ≤ L) :
    ∑ q ∈ S, loss q ^ 2 ≤ momentConstant * L := by
  have hp := zero_lt_one.trans_le (hw.1.trans hL)
  have hs' : ∀ q ∈ S, q ≤ n ∧ (n : ℝ) - q ≤ L := fun q h ↦ (hs q h).2
  have hm : ∀ t ∈ short n L, ∑ q ∈ S, (if modulus t ∣ q then coeff t else 0) ≤
      2 * L * (coeff t / (modulus t : ℝ)) := by
    intro t ht
    obtain ⟨ht',htL⟩ := mem_filter.mp ht
    have hd : 0 < modulus t :=
      prod_pos fun i hi ↦ (mem_Ico.mp (mem_powerset.mp ht' hi)).1
    have hr : (0 : ℝ) < modulus t := by exact_mod_cast hd
    rw [← sum_filter,sum_const,nsmul_eq_mul]
    have hl := multiples_bound hd hp.le hs'
    calc
      _ ≤ (L / modulus t + 1) * coeff t := mul_le_mul_of_nonneg_right hl (coeff_nonneg t)
      _ ≤ (L / modulus t + L / modulus t) * coeff t :=
        mul_le_mul_of_nonneg_right (by gcongr; exact (one_le_div hr).mpr htL) (coeff_nonneg t)
      _ = _ := by ring
  apply le_trans (sum_le_sum fun q h ↦ truncated hw hL (hs q h).1 (hs q h).2.1)
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,mul_one,sum_comm]
  apply le_trans (add_le_add (terminal_card (hw.1.trans hL) hs') (sum_le_sum hm))
  rw [← mul_sum]
  have he : ∑ t ∈ short n L, coeff t / (modulus t : ℝ) ≤ Real.exp 16 :=
    (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun t _ _ ↦
      div_nonneg (coeff_nonneg t) (by positivity)).trans (euler_bound n)
  unfold momentConstant
  linarith [mul_le_mul_of_nonneg_left he hp.le]

theorem card_split (s : Finset ℕ) (p : ℕ → Prop) [DecidablePred p] :
    (s.card : ℝ) = (s.filter p).card + ((s.filter fun x ↦ ¬ p x).card : ℝ) := by
  exact_mod_cast (card_filter_add_card_filter_not (s := s) p).symm

theorem large_count {n : ℕ} {W L D A : ℝ} {S : Finset ℕ} (hw : Controlled n W)
    (hL : W ≤ L) (hd : 0 ≤ D)
    (hs : ∀ q ∈ S, 0 < q ∧ q ≤ n ∧ (n : ℝ) - q ≤ L ∧ D ≤ A * loss q) :
    (S.card : ℝ) * D^2 ≤ A^2 * momentConstant * L := by
  have hm := second_moment hw hL (S := S) fun q h ↦
    ⟨(hs q h).1,(hs q h).2.1,(hs q h).2.2.1⟩
  calc
    _ = ∑ _q ∈ S, D^2 := by simp
    _ ≤ ∑ q ∈ S, A^2 * loss q ^ 2 := sum_le_sum fun q h ↦ by
      rw [← mul_pow]; exact pow_le_pow_left₀ hd (hs q h).2.2.2 2
    _ ≤ _ := by rw [← mul_sum,mul_assoc]; exact mul_le_mul_of_nonneg_left hm (sq_nonneg _)

/-- Sum the second-moment bounds on doubling intervals, starting at distance L. -/
private theorem tail_aux {n : ℕ} {W L A : ℝ} {S : Finset ℕ} (hw : Controlled n W)
    (hL : W ≤ L) (m : ℕ)
    (hs : ∀ q ∈ S, 0 < q ∧ q ≤ n ∧ L ≤ (n : ℝ) - q ∧
      (n : ℝ) - q < 2^m * L ∧ (n : ℝ) - q ≤ A * loss q) :
    (S.card : ℝ) * L ≤ 4 * A^2 * momentConstant := by
  have hp := zero_lt_one.trans_le (hw.1.trans hL)
  have hm := zero_lt_one.trans_le moment_one
  induction m generalizing L S with
  | zero =>
    have he : S = ∅ := eq_empty_iff_forall_notMem.mpr fun q h ↦ by
      obtain ⟨_,_,hl,hu,_⟩ := hs q h
      simp only [pow_zero,one_mul] at hu
      exact hu.not_ge hl
    simp only [he,card_empty,Nat.cast_zero,zero_mul]
    positivity
  | succ m ih =>
    let p := fun q : ℕ ↦ (n : ℝ) - q < 2*L
    have hl : W ≤ 2*L := by linarith
    have h₁ : ((S.filter p).card : ℝ) * L^2 ≤ A^2 * momentConstant * (2*L) := by
      apply large_count hw hl hp.le
      intro q h
      obtain ⟨h,hp'⟩ := mem_filter.mp h
      obtain ⟨hq,hqn,ht,_,ha⟩ := hs q h
      exact ⟨hq,hqn,le_of_lt hp',ht.trans ha⟩
    have h₂ : ((S.filter fun q ↦ ¬ p q).card : ℝ) * (2*L) ≤ 4*A^2*momentConstant := by
      apply ih hl
      · intro q h
        obtain ⟨h,hp'⟩ := mem_filter.mp h
        obtain ⟨hq,hqn,_,ht,ha⟩ := hs q h
        rw [pow_succ,mul_assoc] at ht
        exact ⟨hq,hqn,le_of_not_gt hp',ht,ha⟩
      · positivity
    rw [card_split S p]
    have h₃ : ((S.filter p).card : ℝ) * L ≤ 2*A^2*momentConstant := by
      apply (mul_le_mul_iff_left₀ hp).mp
      linarith
    linarith

def tailConstant : ℝ := 2 + 4 * momentConstant

theorem tail_one : 1 ≤ tailConstant := by unfold tailConstant; linarith [moment_one]

/-- A terminal interval whose length varies with q. -/
theorem tail_count {n : ℕ} {W A : ℝ} {S : Finset ℕ} (hw : Controlled n W)
    (ha : W ≤ A) (hs : ∀ q ∈ S, 0 < q ∧ q ≤ n ∧ (n : ℝ) - q ≤ A * loss q) :
    (S.card : ℝ) ≤ tailConstant * A := by
  let p := fun q : ℕ ↦ (n : ℝ) - q < A
  have hp := zero_lt_one.trans_le (hw.1.trans ha)
  have h₁ : ((S.filter p).card : ℝ) ≤ 2*A := by
    apply terminal_card (hw.1.trans ha)
    intro q h
    obtain ⟨h,hp'⟩ := mem_filter.mp h
    exact ⟨(hs q h).2.1,le_of_lt hp'⟩
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt ((n : ℝ) / A) (by norm_num : (1 : ℝ) < 2)
  have h₂ : ((S.filter fun q ↦ ¬ p q).card : ℝ) * A ≤ 4*A^2*momentConstant := by
    apply tail_aux hw ha m
    intro q h
    obtain ⟨h,hp'⟩ := mem_filter.mp h
    obtain ⟨hq,hqn,hs'⟩ := hs q h
    exact ⟨hq,hqn,le_of_not_gt hp', (sub_le_self _ (Nat.cast_nonneg q)).trans_lt ((div_lt_iff₀ hp).mp hm), hs'⟩
  rw [card_split S p,tailConstant]
  apply (mul_le_mul_iff_left₀ hp).mp
  linarith [mul_le_mul_of_nonneg_right h₁ hp.le]
