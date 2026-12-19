module

public import GroupCubes.LargeLinks

/-! Tripled differences of approximate periods avoid the set. Adjoining zero
makes the entire stabilizer count towards the lower bound in Kneser's theorem. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Kneser
open scoped Classical Pointwise
variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G}

def doubles (A : Finset G) : Finset G := A.filter fun x => (2:ℕ) • x ∈ A

omit [Fintype G] in
@[simp] lemma mem_doubles {x : G} : x ∈ doubles A ↔ x ∈ A ∧ (2:ℕ) • x ∈ A := by
  simp [doubles]

lemma doubles_density (A : Finset G) : dens A + layer A 2 - 1 ≤ dens (doubles A) := by
  have hp (x : G) : hit A x + hit A ((2:ℕ) • x) - 1 ≤ hit (doubles A) x := by
    by_cases hx : x ∈ A
    · simp [hit, hx]
    · linarith [hit_not hx, hit1 A ((2:ℕ) • x), hit0 (doubles A) x]
  have hh := avg_mono hp
  rw [avg_sub, avg_add, avg_const] at hh
  exact hh

lemma tripled_miss (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) (he : 581/1000 ≤ layer A 2)
    {x : G} (hx : x ∈ diff (insert 0 (doubles A))) : (3:ℕ) • x ∉ A := by
  have hb (y : G) (hy : y ∈ insert 0 (doubles A)) : rho A ((3:ℕ) • y) ≤ 2 - 3 * dens A := by
    rcases mem_insert.mp hy with rfl | hr
    · have hl : link A 0 = A := by ext; simp
      rw [smul_zero, rho_eq, hl]
      linarith [h.thirds s]
    · exact h.period (mem_doubles.mp hr).1 (mem_doubles.mp hr).2
  obtain ⟨u, hu, v, hv, rfl⟩ := mem_diff.mp hx
  rw [smul_sub]
  intro hm
  have hr := rho_sub A ((3:ℕ) • u) ((3:ℕ) • v)
  rw [rho_eq A (_ - _)] at hr
  linarith [hb u hu, hb v hv, small_links h s ht hd he hm]

lemma stab_miss {D : Finset G} (hd : D.Nonempty) (ht : ¬ 3 ∣ Nat.card G)
    (hm : ∀ x ∈ diff D, (3:ℕ) • x ∉ A) : Disjoint A (period (diff D)) := by
  refine disjoint_left.mpr fun x hx hy => ?_
  have h₃ : ¬ 3 ∣ Nat.card (stab D) := fun e => ht (e.trans (stab D).card_addSubgroup_dvd_card)
  obtain ⟨y, e⟩ := (triple_perm h₃).2 (⟨x, hy⟩ : stab D)
  have e' : (3:ℕ) • y.val = x := congrArg Subtype.val e
  exact hm _ (stab_subset hd y.property) (e'.symm ▸ hx)

lemma difference_lower {S : Finset G} (ht : ¬ 3 ∣ Nat.card G) (hs : S ⊆ A)
    (hm : ∀ x ∈ diff (insert 0 S), (3:ℕ) • x ∉ A) :
    2 * #S ≤ #(diff (insert 0 S)) := by
  let D := insert (0:G) S
  let P := period (diff D)
  have hz : (0:G) ∈ D := mem_insert_self ..
  have hd : D.Nonempty := ⟨0, hz⟩
  have hh : Disjoint S P := (stab_miss hd ht hm).mono_left hs
  have hi : S ∪ P ⊆ D + P := by
    intro x hx
    rcases mem_union.mp hx with h | h
    · exact extend D (zero_period _) (mem_insert_of_mem h)
    · exact mem_add.mpr ⟨0, hz, x, h, zero_add _⟩
  have hb := card_le_card hi
  rw [card_union_of_disjoint hh] at hb
  have hk : 2 * #(D+P) ≤ #(diff D) + #P := kneser_diff hd
  change 2 * #S ≤ #(diff D)
  omega

lemma low_even (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) : layer A 2 < 581/1000 := by
  by_contra! he
  let D := insert (0:G) (doubles A)
  have hm : ∀ x ∈ diff D, (3:ℕ) • x ∉ A := fun _ => tripled_miss h s ht hd he
  have hl : 2 * #(doubles A) ≤ #(diff D) :=
    difference_lower ht (filter_subset _ _) hm
  let T := (diff D).image (fun x => (3:ℕ) • x)
  have hu : Disjoint T A := by
    refine disjoint_left.mpr fun x hx => ?_
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hx
    exact hm y hy
  have hc := card_le_univ (T ∪ A)
  rw [card_union_of_disjoint hu, show #T = #(diff D) from
    card_image_of_injective _ (triple_perm ht).1] at hc
  have hb : 2 * dens (doubles A) + dens A ≤ 1 := by
    rw [dens_eq, dens_eq, ← mul_div_assoc, ← add_div, div_le_iff₀ (by positivity), one_mul]
    exact_mod_cast (show 2 * #(doubles A) + #A ≤ Fintype.card G by omega)
  linarith [doubles_density A]

end GroupCubes
