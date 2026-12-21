module

public import CoprimeOdd.SmallFive

/-! Remove zero and its two neighbors from an odd cycle. The remaining
path splits into adjacent pairs, each paying for any excess in the
three exceptional columns. -/

@[expose] public section
namespace CoprimeOdd.Seven
open Finset
variable {q : ℕ} [NeZero q] {t : ZMod q}

def path (t : ZMod q) := ((univ.erase 0).erase t).erase (-t)

lemma path_mem {i : ZMod q} : i ∈ path t ↔ i ≠ -t ∧ i ≠ t ∧ i ≠ 0 := by
  simp [path]

lemma path_aux (hq : q.Prime) (h7 : 7 ≤ q) (ht : t ≠ 0) :
    -t ≠ t ∧ t+t ∈ path t ∧ -t + -t ∈ path t ∧ t+t ≠ -t + -t := by
  let : Fact q.Prime := ⟨hq⟩
  have h (i : ℕ) (h : 0 < i) (h' : i < q) : (i:ZMod q) * t ≠ 0 :=
    mul_ne_zero (by rw [Ne,ZMod.natCast_eq_zero_iff]; exact Nat.not_dvd_of_pos_of_lt h h') ht
  have a := h 2 (by decide) (by omega)
  have b := h 3 (by decide) (by omega)
  have c := h 4 (by decide) (by omega)
  norm_num only [Nat.cast_ofNat] at a b c
  rw [path_mem,path_mem]
  refine ⟨?_,⟨?_,?_,?_⟩,⟨?_,?_,?_⟩,?_⟩
  · intro e; apply a; linear_combination -e
  · intro e; apply b; linear_combination e
  · intro e; apply ht; linear_combination e
  · intro e; apply a; linear_combination e
  · intro e; apply ht; linear_combination -e
  · intro e; apply b; linear_combination -e
  · intro e; apply a; linear_combination -e
  · intro e; apply c; linear_combination e

lemma split (ht : t ≠ 0) (hnt : -t ≠ t) (a : ZMod q → ℕ) :
    ∑ i, a i = a 0 + a t + a (-t) + ∑ i ∈ path t, a i := by
  rw [← add_sum_erase _ _ (mem_univ 0),
    ← add_sum_erase _ _ (show t ∈ univ.erase 0 by simp [ht]),
    ← add_sum_erase _ _ (show -t ∈ (univ.erase 0).erase t by simp [ht,hnt])]
  unfold path
  omega

private lemma pairs (b : ℕ → ℕ) (M k : ℕ)
    (h : ∀ i, i < k → b (2*i+2) + b (2*i+3) ≤ M) :
    ∑ i ∈ range (2*k+2), b i ≤ b 0 + b 1 + k*M := by
  induction k with
  | zero => simp [sum_range_succ]
  | succ k ih =>
    have := ih fun i hi => h i (by omega)
    have := h k (by omega)
    rw [show 2*(k+1)+2 = 2*k+2+1+1 by omega,sum_range_succ,sum_range_succ,
      add_mul,one_mul]
    omega

lemma path_sum (hq : q.Prime) (h7 : 7 ≤ q) (ht : t ≠ 0)
    (a : ZMod q → ℕ) (M : ℕ)
    (h : ∀ i, i ≠ 0 → i + t ≠ 0 → a i + a (i+t) ≤ M) :
    ∑ i ∈ path t, a i ≤ (q-3)/2*M := by
  let : Fact q.Prime := ⟨hq⟩
  let b := fun i : ℕ => a (i*t)
  have eq : ∑ i, a i = ∑ i ∈ range q, b i := by
    refine (sum_bij' (s := range q) (t := univ) (f := b) (g := a)
      (fun i _ => (i : ZMod q)*t) (fun i _ => (i/t).val)
      (by intros; exact mem_univ _) (fun i _ => mem_range.mpr (ZMod.val_lt _))
      ?_ ?_ (by intros; rfl)).symm
    · intro i hi
      rw [mul_div_cancel_right₀ _ ht,ZMod.val_natCast,Nat.mod_eq_of_lt (mem_range.mp hi)]
    · intro i _
      rw [ZMod.natCast_zmod_val,div_mul_cancel₀ _ ht]
  have ho := hq.odd_of_ne_two (by omega)
  rw [Nat.odd_iff] at ho
  let k := (q-3)/2
  have he : q = 2*k+3 := by unfold k; omega
  have hp := pairs b M k (by
    intro i hi
    have hne (j : ℕ) (hj : 0 < j) (hh : j < q) : (j:ZMod q) * t ≠ 0 :=
      mul_ne_zero (by rw [Ne,ZMod.natCast_eq_zero_iff]; exact Nat.not_dvd_of_pos_of_lt hj hh) ht
    have e : ((2*i+3 : ℕ):ZMod q)*t = ((2*i+2 : ℕ):ZMod q)*t+t := by
      rw [show 2*i+3 = 2*i+2+1 by omega,Nat.cast_add,Nat.cast_one,add_mul,one_mul]
    unfold b
    rw [e]
    exact h _ (hne _ (by omega) (by omega)) (e ▸ hne (2*i+3) (by omega) (by omega)))
  have hlast : b (2*k+2) = a (-t) := by
    have hh : ((2*k+2 : ℕ):ZMod q)+1 = 0 := by
      rw [← Nat.cast_succ,show (2*k+2).succ = q by omega,ZMod.natCast_self]
    unfold b
    rw [eq_neg_of_add_eq_zero_left hh,neg_one_mul]
  have h₀ : b 0 = a 0 := by simp [b]
  have h₁ : b 1 = a t := by simp [b]
  rw [split ht (path_aux hq h7 ht).1,congrArg range he,sum_range_succ,hlast] at eq
  change _ ≤ k*M
  omega

end CoprimeOdd.Seven
