module

public import CoprimeOdd.FivePeriod
public import CoprimeOdd.Stability

/-! A symmetric set meeting at most two classes and containing a unit
is contained in a single dilate of the open middle third modulo five. -/

@[expose] public section
namespace CoprimeOdd
open Finset

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

theorem five_rigidity (hd : 5 ∣ n) (ht : 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n)
    (hs : Symmetric A) (hf : Free A) (ha : 3999*n ≤ 10000*#A) :
    ∃ ψ : ZMod n →+ ZMod 5, Function.Surjective ψ ∧ ∀ x ∈ A, ψ x ∈ middle 5 := by
  let f := ZMod.castHom hd (ZMod 5)
  obtain ⟨u,hu⟩ := card_pos.mp (show 0 < #(Five.unitsIn A) by
    have := Five.many_units hd ht hf ha
    omega)
  obtain ⟨hu,hcop⟩ := mem_filter.mp hu
  have hn : f u ≠ 0 := by
    unfold f
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,Ne,ZMod.natCast_eq_zero_iff]
    exact fun h => Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 5) h hd hcop
  have hne : f u ≠ -f u := (by decide : ∀ i : ZMod 5, i ≠ 0 → i ≠ -i) _ hn
  have he : {f u, -f u} = A.image f := by
    refine eq_of_subset_of_card_le (insert_subset (mem_image_of_mem _ hu)
      (singleton_subset_iff.mpr ?_)) ?_
    · rw [← map_neg]
      exact mem_image_of_mem _ (hs _ hu)
    · rw [card_pair hne]
      exact Five.two_rows hd ht hf ha
  let : Fact (Nat.Prime 5) := ⟨Nat.prime_five⟩
  let c := 2 / f u
  have hc : c ≠ 0 := div_ne_zero (by decide) hn
  refine ⟨(AddMonoidHom.mulLeft c).comp f.toAddMonoidHom,?_,?_⟩
  · intro y
    obtain ⟨x,hx⟩ := ZMod.castHom_surjective hd (y/c)
    exact ⟨x,show c * f x = y by rw [show f x = y/c from hx,mul_div_cancel₀ _ hc]⟩
  · intro x hx
    change c * f x ∈ middle 5
    have hm := mem_image_of_mem f hx
    rw [← he,mem_insert,mem_singleton] at hm
    have hc' : c * f u = 2 := div_mul_cancel₀ _ hn
    rcases hm with h|h
    · rw [h,hc']; decide
    · rw [h,mul_neg,hc']; decide

lemma five_min (hn : n.Coprime 6) (hd : 5 ∣ n) :
    (secondPrimes n).Nonempty ∧
    (∀ h : (secondPrimes n).Nonempty, (secondPrimes n).min' h = 5) ∧
    5 * bound n = 2 * n := by
  have hm : 5 ∈ secondPrimes n := mem_filter.mpr
    ⟨Nat.prime_five.mem_primeFactors hd (NeZero.ne n),by decide⟩
  have h : (secondPrimes n).Nonempty := ⟨5,hm⟩
  have he : (secondPrimes n).min' h = 5 := by
    have hl := (secondPrimes n).min'_le 5 hm
    obtain ⟨hp,hr⟩ := mem_filter.mp ((secondPrimes n).min'_mem h)
    have hne : (secondPrimes n).min' h ≠ 2 := by
      intro e
      have h2 := Nat.dvd_of_mem_primeFactors hp
      rw [e] at h2
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2) h2 (by decide) hn
    omega
  refine ⟨h,fun _ => he,?_⟩
  rw [bound_of_coprime hn]
  have hi := third_identity h
  rw [he] at hi
  omega

def ThinFive (n : ℕ) : Prop :=
  5 ∣ n ∧ 11 * (∑ q ∈ n.primeFactors.erase 5, n/q) ≤ n

theorem five_close (hn : n.Coprime 6) (hp : ThinFive n)
    (hs : Symmetric A) (hf : Free A) {ε : ℝ} (K : ℕ)
    (ha : (bound n : ℝ) ≤ #A + min ε (1/10000) * n) : Close A ε K := by
  obtain ⟨hd,ht⟩ := hp
  obtain ⟨hm,he,hb⟩ := five_min hn hd
  have hbr : 5 * (bound n : ℝ) = 2 * n := by exact_mod_cast hb
  have h₁ : 3999*n ≤ 10000*#A := by
    have h₂ := mul_le_mul_of_nonneg_right (min_le_right ε (1/10000)) (Nat.cast_nonneg (α := ℝ) n)
    have h₃ : 3999*(n : ℝ) ≤ 10000*#A := by linarith
    exact_mod_cast h₃
  obtain ⟨ψ,hψ,hin⟩ := five_rigidity hd ht hs hf h₁
  refine ⟨5,by decide,ψ,hψ,fun h _ => (he h).symm,.inr ⟨hm,(he hm).symm⟩,?_⟩
  let S := univ.filter fun x => 5 < 3 * (ψ x).val ∧ 3 * (ψ x).val < 2 * 5
  have hsub : A ⊆ S := fun x hx => mem_filter.mpr ⟨mem_univ _,mem_middle.mp (hin x hx)⟩
  have hsize : #S ≤ bound n := by
    apply ordinary_upper hn
    intro x hx y hy h
    have hz := (mem_filter.mp h).2
    rw [map_add] at hz
    exact middle_free 5 _ (mem_middle.mpr (mem_filter.mp hx).2) _ (mem_middle.mpr (mem_filter.mp hy).2) (mem_middle.mpr hz)
  change ((#(A \ S) : ℝ) + #(S \ A) ≤ ε * n) ∧ _
  have h₂ : (#(S \ A) : ℝ) + #A = #S := by exact_mod_cast card_sdiff_add_card_eq_card hsub
  have h₃ : (#S : ℝ) ≤ bound n := by exact_mod_cast hsize
  have h₄ := mul_le_mul_of_nonneg_right (min_le_left ε (1/10000)) (Nat.cast_nonneg (α := ℝ) n)
  rw [sdiff_eq_empty_iff_subset.mpr hsub,card_empty,Nat.cast_zero,abs_of_nonpos
    (sub_nonpos.mpr ((Nat.cast_le.mpr (card_le_card hsub)).trans h₃))]
  constructor <;> linarith

theorem thin_five_stable : StableOn ThinFive := by
  intro ε he K
  refine ⟨min ε (1/10000),by positivity,0,?_⟩
  intro n _ _ hn hp A hs hf ha
  exact five_close hn hp hs hf K ha

end CoprimeOdd
