module

public import CoprimeOdd.SmallFive

/-! An exceptional zero row on an odd cycle. The neighbors of zero
pay for it, and all other rows can be paired along the cycle. -/

@[expose] public section
namespace CoprimeOdd.SmallCycle
open Finset
open scoped Pointwise

private lemma pairs (b : ℕ → ℕ) (M k : ℕ)
    (h : ∀ i, i < k → 3 * (b (2*i+2) + b (2*i+3)) ≤ 2 * M) :
    3 * ∑ i ∈ range (2*k+2), b i ≤ 3 * (b 0+b 1) + 2*k*M := by
  induction k with
  | zero => simp [sum_range_succ]
  | succ k ih =>
    have := ih fun i hi => h i (by omega)
    have := h k (by omega)
    rw [show 2*(k+1)+2 = 2*k+2+1+1 by omega,sum_range_succ,sum_range_succ,
      show 2*(k+1) = 2*k+2 by omega,add_mul]
    omega

lemma cycle {q : ℕ} [NeZero q] (hq : q.Prime) (hq3 : 3 ≤ q)
    (a : ZMod q → ℕ) {t : ZMod q} (ht : t ≠ 0) (M : ℕ)
    (hf : ∀ i, i ≠ 0 → 2 * a i + a (i + t) ≤ M)
    (hb : ∀ i, i ≠ 0 → 2 * a i + a (i + -t) ≤ M) :
    3 * ∑ i, a i ≤ q*M := by
  let : Fact q.Prime := ⟨hq⟩
  let b := fun i : ℕ => a (i*t)
  have eq : ∑ i, a i = ∑ i ∈ range q, b i := by
    refine (sum_bij' (s := range q) (t := univ) (f := b) (g := a) (fun i _ => (i : ZMod q)*t) (fun i _ => (i/t).val)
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
    have hne (j : ℕ) (hj : 0 < j) (h : j < q) : (j:ZMod q) * t ≠ 0 :=
      mul_ne_zero (by rw [Ne,ZMod.natCast_eq_zero_iff]; exact Nat.not_dvd_of_pos_of_lt hj h) ht
    have h := hf _ (hne (2*i+2) (by omega) (by omega))
    have g := hb _ (hne (2*i+3) (by omega) (by omega))
    have e : ((2*i+3 : ℕ):ZMod q)*t = ((2*i+2 : ℕ):ZMod q)*t+t := by
      rw [show 2*i+3 = 2*i+2+1 by omega,Nat.cast_add,Nat.cast_one,add_mul,one_mul]
    rw [e,add_neg_cancel_right] at g
    unfold b
    rw [e]
    omega)
  have h := hf _ (neg_ne_zero.mpr ht)
  have g := hb _ ht
  rw [neg_add_cancel] at h
  rw [add_neg_cancel] at g
  have hlast : b (2*k+2) = a (-t) := by
    have hh : ((2*k+2 : ℕ):ZMod q)+1 = 0 := by
      rw [← Nat.cast_succ,show (2*k+2).succ = q by omega,ZMod.natCast_self]
    unfold b
    rw [eq_neg_of_add_eq_zero_left hh,neg_one_mul]
  have h₀ : b 0 = a 0 := by simp [b]
  have h₁ : b 1 = a t := by simp [b]
  rw [eq,he,sum_range_succ,hlast,add_mul]
  omega

lemma packing {G : Type*} [AddCommGroup G] [DecidableEq G] {B C T : Finset G} {u v : G}
    (hc : C ⊆ T) (hu : ∀ x ∈ B, x+u ∈ T) (hv : ∀ x ∈ B, x+v ∈ T)
    (h₁ : ∀ x ∈ B, x+u ∉ C) (h₂ : ∀ x ∈ B, x+v ∉ C)
    (h₃ : ∀ x ∈ B, x+(v-u) ∉ B) : 2 * #B + #C ≤ #T := by
  let D := B.image (·+u)
  let E := B.image (·+v)
  have hd : D ⊆ T := image_subset_iff.mpr hu
  have he : E ⊆ T := image_subset_iff.mpr hv
  have h₄ : Disjoint D E := by
    refine disjoint_left.mpr fun x hx hy => ?_
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hx
    obtain ⟨b,hb,heq⟩ := mem_image.mp hy
    exact h₃ b hb (by rw [← add_sub_assoc,heq,add_sub_cancel_right]; exact ha)
  have h₅ : Disjoint (D ∪ E) C := by
    refine disjoint_left.mpr fun x hx hy => ?_
    rcases mem_union.mp hx with h|h
    · obtain ⟨a,ha,rfl⟩ := mem_image.mp h
      exact h₁ a ha hy
    obtain ⟨a,ha,rfl⟩ := mem_image.mp h
    exact h₂ a ha hy
  have h := card_le_card (union_subset (union_subset hd he) hc)
  rw [card_union_of_disjoint h₅,card_union_of_disjoint h₄,
    show #D = #B from card_image_of_injective _ (add_left_injective u),
    show #E = #B from card_image_of_injective _ (add_left_injective v),← two_mul] at h
  exact h

end CoprimeOdd.SmallCycle
