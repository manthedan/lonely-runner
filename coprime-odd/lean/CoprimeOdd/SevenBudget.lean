module

public import CoprimeOdd.SevenCycle

/-! Adjacent pairs control the sum of the positive deficits.
For a heavy center the exceptional columns are charged to every pair. -/

@[expose] public section
namespace CoprimeOdd.Seven
open Finset
variable {q : ℕ} [NeZero q] {t : ZMod q}

lemma cycle_budget (hq : q.Prime) (h7 : 7 ≤ q) (ht : t ≠ 0)
    (a c : ZMod q → ℕ) (M : ℕ)
    (hf : ∀ i, i ≠ 0 → 2 * a i + a (i + t) ≤ M)
    (hb : ∀ i, i ≠ 0 → 2 * a i + a (i + -t) ≤ M)
    (hk : ∀ i j, i ≠ 0 ∨ j ≠ 0 → 3*c (i-j) ≤ M+4*(M-3*a i)+2*(M-3*a j))
    (hs : ∀ i, c (-i) = c i) :
    3 * ∑ i, a i ≤ q*M ∧
    3 * ∑ i, c i + 36 * ∑ i, a i ≤ 13*(q*M) := by
  obtain ⟨hnt,htt,hnn,hd⟩ := path_aux hq h7 ht
  let J := path t
  let D (i : ZMod q) := M - 3*a i
  let k := (q-3)/2
  have ho := hq.odd_of_ne_two (by omega)
  rw [Nat.odd_iff] at ho
  have hqk : q = 2*k+3 := by unfold k; omega
  have he : q*M = 2*(k*M) + 3*M := by rw [hqk,add_mul,mul_assoc]
  have hj : #J = 2*k := by
    unfold J path
    rw [card_erase_of_mem (by simp [ht,hnt]),card_erase_of_mem (by simp [ht]),
      card_erase_of_mem (mem_univ _),card_univ,ZMod.card]
    omega
  have hJ : (∑ i ∈ J, D i) + 6 * ∑ i ∈ J, a i ≤ 4*(k*M) := by
    have h := path_sum hq h7 ht (fun i => D i + 6*a i) (4*M) (by
      intro i hi hi'
      have := hf i hi
      have h := hb (i+t) hi'
      rw [add_neg_cancel_right] at h
      unfold D
      omega)
    rw [sum_add_distrib,← mul_sum,mul_left_comm ((q-3)/2) 4] at h
    exact h
  have h₁ := hf _ (neg_ne_zero.mpr ht)
  have h₂ := hb _ ht
  rw [neg_add_cancel] at h₁
  rw [add_neg_cancel] at h₂
  have ha : ∑ i, a i = a 0 + a t + a (-t) + ∑ i ∈ J, a i := split ht hnt a
  have hd₁ : 3 * ∑ i, a i ≤ q*M := by omega
  refine ⟨hd₁,?_⟩
  by_cases h0 : M ≤ 3 * a 0
  · let C := 3*(c 0 + c t + c (-t))
    have hcost := path_sum hq h7 ht (fun i => C + 72*a i) (54*M) (by
      intro i hi hi'
      have h := hb (i+t) hi'
      rw [add_neg_cancel_right] at h
      have g := hf i hi
      have u := hk i i (.inl hi)
      have v := hk (i+t) (i+t) (.inl hi')
      have w := hk i (i+t) (.inl hi)
      have z := hk (i+t) i (.inl hi')
      rw [sub_self] at u v
      rw [show i-(i+t) = -t by abel,hs] at w
      rw [add_sub_cancel_left] at z
      unfold C
      rw [hs]
      omega)
    rw [sum_add_distrib,sum_const,smul_eq_mul,← mul_sum,mul_left_comm ((q-3)/2) 54 M] at hcost
    change #J*C + 72 * ∑ i ∈ J, a i ≤ 54*(k*M) at hcost
    rw [hj,mul_assoc] at hcost
    have hhcost : C + 18 * ∑ i ∈ J, a i ≤ 3*M + 12*(k*M) := by
      rcases le_or_gt C (3*M) with h|h
      · omega
      have := Nat.mul_le_mul_left (k-2) h.le
      rw [Nat.sub_mul,Nat.sub_mul,mul_left_comm k 3] at this
      have := Nat.mul_le_mul_right M (show 2 ≤ k by omega)
      have := Nat.mul_le_mul_right C (show 2 ≤ k by omega)
      omega
    have hh := sum_le_sum (s := J) (f := fun i => 3*c i) (g := fun i => M+2*D i)
      (fun i hi => by
        have u := hk 0 i (.inr (path_mem.mp hi).2.2)
        rw [zero_sub,hs,Nat.sub_eq_zero_of_le h0] at u
        unfold D; omega)
    rw [← mul_sum,sum_add_distrib,sum_const,smul_eq_mul,hj,mul_assoc,← mul_sum] at hh
    rw [split ht hnt c]
    change 3*(c 0 + c t + c (-t) + ∑ i ∈ J, c i) + _ ≤ _
    unfold C at *
    omega
  have hD : (∑ i, D i) + 9 * ∑ i, a i ≤ 3*(q*M) := by
    have hsum : D (t+t) + D (-t + -t) ≤ ∑ i ∈ J, D i := by
      rw [← sum_pair hd]
      exact sum_le_sum_of_subset (by rw [insert_subset_iff,singleton_subset_iff]; exact ⟨htt,hnn⟩)
    have h3 := hf _ ht
    have h4 := hb _ (neg_ne_zero.mpr ht)
    have hE : 2*(D 0+D t+D (-t)) + 6*(a 0+a t+a (-t)) ≤
        6*M + D (t+t) + D (-t + -t) := by unfold D; omega
    rw [split ht hnt D]
    change D 0 + D t + D (-t) + (∑ i ∈ J, D i) + _ ≤ _
    omega
  let I := univ.erase (0 : ZMod q)
  obtain ⟨i,hi,hmin⟩ := exists_min_image I D ⟨t,mem_erase.mpr ⟨ht,mem_univ _⟩⟩
  have low : (q-1)*D i + 3*∑ j, a j ≤ q*M := by
    by_cases hz : M ≤ 3*a i
    · rw [show D i = 0 from Nat.sub_eq_zero_of_le hz,mul_zero,zero_add]
      exact hd₁
    have h := sum_le_sum (s := I) (f := fun j => D i+3*a j) (g := fun _ => M)
      (fun j hj => by
        have := hmin j hj
        unfold D at *
        omega)
    have hI : #I = q-1 := by simp [I,ZMod.card]
    rw [sum_add_distrib,sum_const,← mul_sum,sum_const,hI,smul_eq_mul,smul_eq_mul] at h
    rw [← add_sum_erase _ _ (mem_univ 0)]
    change _ + 3*(a 0 + ∑ j ∈ I, a j) ≤ _
    rw [Nat.sub_mul q 1 M,one_mul] at h
    have := Nat.mul_le_mul_right M (show 1 ≤ q by omega)
    omega
  have hsum := sum_le_sum (s := univ) (fun j _ => hk i j (.inl (mem_erase.mp hi).1))
  rw [← mul_sum,show (∑ j, c (i-j)) = ∑ j, c j from Equiv.sum_comp (Equiv.subLeft i) c,
    sum_add_distrib,sum_const,smul_eq_mul,card_univ,ZMod.card,mul_add,
    mul_left_comm q 4,← mul_sum] at hsum
  change _ ≤ q*M+4*(q*D i)+2*∑ j, D j at hsum
  have hg := Nat.mul_le_mul_right (D i) (show 3 ≤ q by omega)
  rw [Nat.sub_mul,one_mul] at low
  omega

end CoprimeOdd.Seven
