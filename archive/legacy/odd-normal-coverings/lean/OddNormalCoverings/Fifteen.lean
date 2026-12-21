module

public import OddNormalCoverings.Descent
public import OddNormalCoverings.Endpoint
public import OddNormalCoverings.Multiples
public import OddNormalCoverings.Profile
public import OddNormalCoverings.Rank
public import OddNormalCoverings.UnionProfile

/-! # The sharp threshold at odd multiples of fifteen

Keep both prime coordinates in the descent. At or above the threshold,
the union profile forces every occupied residue into the two subgroups.
Counting their union then gives both the bound and rigidity.
-/

@[expose] public section
namespace OddNormalCoverings.Rank
open Finset

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma valid_fifteen (ho : Odd n) (hd : 15 ∣ n) (hf : Free A) :
    Valid 6 A hd := by
  let m := ∏ p ∈ n.primeFactors, p
  have hm : m ∣ n := Nat.prod_primeFactors_dvd _
  have : NeZero m := ⟨(Nat.pos_of_dvd_of_pos hm (NeZero.pos n)).ne'⟩
  have hp (p : ℕ) (hh : p ∈ n.primeFactors) : p ∣ m := dvd_prod_of_mem _ hh
  have h₂ : ¬ 2 ∣ n := by have := Nat.odd_iff.mp ho; omega
  have h6 : (2:ℝ) ≤ 6 := by norm_num
  have hv := profile_valid h6 hm hp (fun t ht h => by
    have htn := h.trans (Nat.div_dvd_of_dvd hm)
    have : t ≠ 2 := by rintro rfl; contradiction
    exact_mod_cast (show 6 ≤ 2*t by omega)) hf
  have hsq : Squarefree 15 := (Nat.squarefree_mul (by decide : Nat.Coprime 3 5)).mpr
    ⟨Nat.prime_three.squarefree,Nat.prime_five.squarefree⟩
  refine retain hd hsq h6 ?_ hv
  intro p h hn
  obtain ⟨hpr,hpn,_⟩ := Nat.mem_primeFactors.mp h
  have hodd := hpr.odd_of_ne_two (by rintro rfl; contradiction)
  have h7 : 7 ≤ p := by
    have := hpr.two_le
    have h3 : p ≠ 3 := by rintro rfl; exact hn (by decide)
    have h5 : p ≠ 5 := by rintro rfl; exact hn (by decide)
    rw [Nat.odd_iff] at hodd
    omega
  exact sorted_of_endpoint h7 hodd h6 (by exact_mod_cast (show 6 ≤ p by omega)) (endpoint h7 hodd)

private lemma containment (ho : Odd n) (hd : 15 ∣ n) (hf : Free A) (he : 7*n ≤ 15*#A) :
    A ⊆ multiples n 3 ∪ multiples n 5 := by
  have ht : (∑ i, density A hd i) = (#A : ℝ) / (↑(n/15 : ℕ) : ℝ) := by
    simp only [density, fiber, ← sum_div, ← Nat.cast_sum]
    rw [sum_card_fiberwise_eq_card_filter,filter_true_of_mem (fun _ _ => mem_univ _)]
  have hs : (7:ℝ) ≤ ∑ i, density A hd i := by
    rw [ht, le_div_iff₀ (divisor_pos hd)]
    exact_mod_cast (show 7*(n/15) ≤ #A by omega)
  have hv := valid_fifteen ho hd hf
  have hu := union_profile Nat.prime_five le_rfl (by norm_num; exact sorted_five)
    (density A hd) (density_unit A hd) (by norm_num; exact hv) (by norm_num; exact hs)
  intro x hx
  by_contra h
  simp only [multiples,mem_union,mem_filter,mem_univ,true_and,not_or] at h
  let i := ZMod.castHom hd (ZMod 15) x
  have heq : i.val = x.val % 15 := by
    unfold i
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.val_natCast]
  have hz := hu i (by rw [heq,Nat.dvd_mod_iff (by decide : 3 ∣ 15)]; exact h.1)
    (by rw [heq,Nat.dvd_mod_iff (by decide : 5 ∣ 15)]; exact h.2)
  have hc : 0 < #(fiber A hd i) := card_pos.mpr ⟨x,mem_filter.mpr ⟨hx,rfl⟩⟩
  exact (div_pos (Nat.cast_pos.mpr hc) (divisor_pos hd)).ne' hz

theorem fifteen_example (hd : 15 ∣ n) :
    Free (multiples n 3 ∪ multiples n 5) ∧ 15 * #(multiples n 3 ∪ multiples n 5) = 7*n := by
  obtain ⟨_,hf,hc⟩ := two_factors_result (show 3 ∣ n by omega) (show 5 ∣ n by omega)
    Nat.prime_three Nat.prime_five (by decide)
  exact ⟨hf,by omega⟩

theorem fifteen_rigidity (ho : Odd n) (hd : 15 ∣ n) (hf : Free A) (he : 7*n ≤ 15*#A) :
    A = multiples n 3 ∪ multiples n 5 := by
  have := (fifteen_example hd).2
  exact eq_of_subset_of_card_le (containment ho hd hf he) (by omega)

theorem fifteen_bound (ho : Odd n) (hd : 15 ∣ n) (hf : Free A) : 15*#A ≤ 7*n := by
  rcases le_total (15*#A) (7*n) with h|h
  · exact h
  rw [fifteen_rigidity ho hd hf h]
  exact (fifteen_example hd).2.le

end OddNormalCoverings.Rank
