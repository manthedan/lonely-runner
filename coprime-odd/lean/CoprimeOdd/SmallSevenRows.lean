module

public import CoprimeOdd.SmallFive

/-! At orders supported on five and seven, a dense set has a unit in
its largest nonzero row modulo seven. Translation by that unit bounds
the mass on the multiples of seven. -/

@[expose] public section
namespace CoprimeOdd.Five
open Finset
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

omit [NeZero n] in
lemma seven_dvd (hp : n.primeFactors.erase 5 = {7}) : 7 ∣ n :=
  Nat.dvd_of_mem_primeFactors (mem_erase.mp (show 7 ∈ n.primeFactors.erase 5 by simp [hp])).2

lemma five_or_seven (hp : n.primeFactors.erase 5 = {7}) {p : ℕ}
    (h : p.Prime) (hd : p ∣ n) : p = 5 ∨ p = 7 := by
  by_cases he : p = 5
  · exact .inl he
  have := mem_erase.mpr ⟨he,h.mem_primeFactors hd (NeZero.ne n)⟩
  rw [hp,mem_singleton] at this
  exact .inr this

lemma seven_triangle (hd : 5 ∣ n) (hp : n.primeFactors.erase 5 = {7})
    (hf : Free A) {x y : ZMod n} (hx : x ∈ A) (hy : y ∈ A)
    (hz : x+y ∈ A) (hpx : ¬5 ∣ x.val) (hpy : ¬5 ∣ y.val) (hpz : ¬5 ∣ (x+y).val) :
    #A ≤ 2*(n/5) := by
  by_contra! hhigh
  have h7 := seven_dvd hp
  let f := ZMod.castHom h7 (ZMod 7)
  let R := fun i => A.filter fun t => f t = i
  have h0 : #(R 0) ≤ n/7 := by
    rw [← card_cast_fiber h7 0]
    exact card_le_card (filter_subset_filter _ (subset_univ _))
  let I := (univ : Finset (ZMod 7)).erase 0
  obtain ⟨i,hi,hmax⟩ := exists_max_image I (fun i => #(R i)) (by decide)
  have hsum : #A ≤ #(R 0) + 6 * #(R i) := by
    have h := sum_card_fiberwise_eq_card_filter A univ f
    rw [filter_true_of_mem (fun _ _ => mem_univ _),
      ← add_sum_erase _ _ (mem_univ 0)] at h
    rw [← h]
    exact Nat.add_le_add_left ((sum_le_card_nsmul I _ _ hmax).trans_eq
      (by rw [show #I = 6 by decide]; rfl)) _
  have hunit : ∃ t ∈ R i, t.val.Coprime n := by
    by_contra! hh
    let g := ZMod.castHom hd (ZMod 5)
    have he : 7 * #(R i) ≤ n / 5 := by
      have h35 : 35 ∣ n := by omega
      have hs : #(R i) ≤ n/35 := by
        rw [← card_cast_fiber h35 0]
        obtain h | ⟨a,ha⟩ := (R i).eq_empty_or_nonempty
        · simp [h]
        have h5 (u : ZMod n) (hu : u ∈ R i) : g u = 0 := by
          obtain ⟨q,hq,hqu,hqn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hh u hu)
          rcases five_or_seven hp hq hqn with rfl|rfl
          · unfold g
            rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
          · have ht := (mem_filter.mp hu).2
            unfold f at ht
            rw [ZMod.castHom_apply,ZMod.cast_eq_val,(ZMod.natCast_eq_zero_iff _ _).mpr hqu] at ht
            exact ((mem_erase.mp hi).1 ht.symm).elim
        apply card_le_card_of_injOn (· - a) _ sub_left_injective.injOn
        intro u hu
        refine mem_filter.mpr ⟨mem_univ _,?_⟩
        change ZMod.castHom h35 (ZMod 35) (u-a) = 0
        rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
        have hf₁ : f (u-a) = 0 := by
          rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp ha).2,sub_self]
        have hg₁ : g (u-a) = 0 := by rw [map_sub,h5 _ hu,h5 _ ha,sub_self]
        unfold f at hf₁
        unfold g at hg₁
        rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at hf₁ hg₁
        omega
      omega
    omega
  obtain ⟨t,ht,hcop⟩ := hunit
  have hdis : Disjoint (R i) (R 0 + {t}) := by
    refine disjoint_left.mpr fun z hz hz' => ?_
    obtain ⟨y,hy,b,hb,rfl⟩ := mem_add.mp hz'
    rw [mem_singleton.mp hb] at hz
    exact hf y (mem_filter.mp hy).1 t (mem_filter.mp ht).1 (mem_filter.mp hz).1
      (hcop.gcd_left _)
  have hb : #(R i) + #(R 0) ≤ n/7 := by
    rw [← card_add_singleton (R 0) t, ← card_union_of_disjoint hdis, ← card_cast_fiber h7 i]
    apply card_le_card
    intro z hz
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rcases mem_union.mp hz with hz|hz
    · exact (mem_filter.mp hz).2
    obtain ⟨y,hy,b,hb,rfl⟩ := mem_add.mp hz
    change f (y+b) = i
    rw [map_add,mem_singleton.mp hb,(mem_filter.mp hy).2,(mem_filter.mp ht).2,zero_add]
  let D := A \ R 0
  have shift (z : ZMod n) (h : z ∈ A) (h' : ¬5 ∣ z.val) (u : ZMod n) (hu : u ∈ D) :
      u+z ∉ A := by
    intro he
    obtain ⟨hu,hu'⟩ := mem_sdiff.mp hu
    obtain ⟨q,hq,hg,hqn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf _ hu _ h he)
    obtain ⟨hqu,hqz⟩ := Nat.dvd_gcd_iff.mp hg
    rcases five_or_seven hp hq hqn with rfl|rfl
    · contradiction
    exact hu' (mem_filter.mpr ⟨hu,by
      unfold f
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]⟩)
  have ht' := triangle_count (show D ⊆ A from sdiff_subset)
    (shift x hx hpx) (shift y hy hpy) (shift _ hz hpz)
  have hu : #D + #(R 0) = #A :=
    card_sdiff_add_card_eq_card (show R 0 ⊆ A from filter_subset ..)
  omega

end CoprimeOdd.Five
