module

public import GroupCubes.OtherModels

/-! Stability within 1/1000 of three quarters. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function Kneser
open scoped Classical Pointwise
variable {G : Type*} [AddCommGroup G] [Fintype G] {A B : Finset G}

lemma rho_pos (A : Finset G) (x : G) : 0 ≤ rho A x := by
  rw [rho_eq]
  exact sub_nonneg.mpr (dens_mono (filter_subset _ _))

lemma rho_mean (A : Finset G) : avg (rho A) = dens A - dens A ^ 2 := by
  have he (x : G) : rho A x = dens A - corr (hit A) x := by rw [rho_eq, corr_link]
  rw [avg_congr he, avg_sub, avg_const, corr_mean]
  rfl

def approx (A : Finset G) := univ.filter fun x => rho A x < 1/16

@[simp] lemma mem_approx {x : G} : x ∈ approx A ↔ rho A x < 1/16 := by simp [approx]

lemma CubeFree.rho_large (h : CubeFree A) (hd : 749/1000 ≤ dens A) {x : G} (hx : x ∈ A) :
    249/1000 ≤ rho A x := by
  rw [rho_eq]
  linarith [(h.sf hx).half]

lemma approx_size (h : CubeFree A) (hd : 749/1000 ≤ dens A) : 21/100 < dens (approx A) := by
  have hp (x : G) : (249/1000 : ℚ) * hit A x + (1-hit A x-hit (approx A) x) / 16 ≤
      rho A x := by
    by_cases hx : x ∈ A
    · linarith [hit_of hx, h.rho_large hd hx, hit0 (approx A) x]
    by_cases ha : x ∈ approx A
    · linarith [hit_not hx, hit_of ha, rho_pos A x]
    · linarith [hit_not hx, hit_not ha, not_lt.mp (mt mem_approx.mpr ha)]
  have hu := avg_mono hp
  simp only [div_eq_mul_inv, avg_add, avg_mul, avg_mul', avg_sub, avg_const, rho_mean] at hu
  change 249 * _ * dens A + (1 - dens A - dens (approx A)) * _ ≤ _ at hu
  nlinarith [h.quarters]

lemma approx_diff (h : CubeFree A) (hd : 749/1000 ≤ dens A) : diff (approx A) ⊆ Aᶜ := by
  intro x hx
  obtain ⟨a, ha, b, hb, rfl⟩ := mem_diff.mp hx
  exact mem_compl.mpr (fun he => by
    linarith [mem_approx.mp ha, mem_approx.mp hb, rho_sub A a b, h.rho_large hd he])

lemma index_four (hb : 21/100 < dens B) (hz : (0:G) ∈ B) (hd : dens (diff B) ≤ 251/1000) :
    (stab B).index = 4 := by
  let P := period (diff B)
  have hk : 2 * #(B + P) ≤ #(diff B) + #P := kneser_diff ⟨0, hz⟩
  have hl : #B ≤ #(B + P) := card_le_card (extend B (zero_period _))
  have hu : #P ≤ #(diff B) := card_le_card (stab_subset ⟨0, hz⟩)
  have hp : 21 * Fintype.card G < 100 * #B := by
    rw [dens_eq, lt_div_iff₀ (by positivity)] at hb
    exact_mod_cast (show 21 * (Fintype.card G:ℚ) < 100 * #B by linarith)
  have hq : 1000 * #(diff B) ≤ 251 * Fintype.card G := by
    rw [dens_eq, div_le_iff₀ (by positivity)] at hd
    exact_mod_cast (show (1000:ℚ) * #(diff B) ≤ 251 * Fintype.card G by linarith)
  have hle : #(B + P) ≤ #P := by
    by_contra! hh
    have hge : 2 * #P ≤ #(B + P) := by
      obtain ⟨k, hk'⟩ := dvd_thickening B (diff B)
      change #(B+P) = #P * k at hk'
      rw [hk'] at hh ⊢
      rw [mul_comm 2]
      exact Nat.mul_le_mul_left _ (by
        by_contra! he
        interval_cases k <;> simp_all)
    omega
  have hi : (stab B).index * #P = Fintype.card G := by
    rw [← Nat.card_eq_fintype_card, ← (stab B).index_mul_card, stab_card]
  by_contra! hn
  rcases lt_or_gt_of_ne hn with h | h
  · have := Nat.mul_le_mul_right (#P) (show (stab B).index ≤ 3 by omega)
    omega
  · have := Nat.mul_le_mul_right (#P) (show 5 ≤ (stab B).index by omega)
    omega

lemma exclude_four {φ : G →+ ZMod 4} (h : CubeFree A) (hd : 749/1000 ≤ dens A)
    (hf : Surjective φ) (ha : A ⊆ nonzero φ) : False := by
  let M := nonzero φ \ A
  have hb : 4 * dens M < 1 / Fintype.card (ZMod 4) := by
    have hm : dens M ≤ dens (nonzero φ) - dens A := deficit Subset.rfl ha
    rw [nonzero_density hf, ZMod.card] at hm
    rw [ZMod.card]
    norm_num at hm ⊢
    linarith
  have fill' {x : G} (hx : x ∉ M) (he : φ x ≠ 0) : x ∈ A :=
    by_contra fun hn => hx (mem_sdiff.mpr ⟨mem_nonzero.mpr he, hn⟩)
  have hb' : 2 * dens M < 1 / Fintype.card (ZMod 4) := by linarith [dens0 M]
  obtain ⟨x, hx, h₁, _⟩ := pick_two hf 1 bijective_id bijective_id hb'
  obtain ⟨y, hy, h₂, h₃⟩ := pick_two hf 1 bijective_id (Equiv.addLeft x).bijective hb'
  obtain ⟨z, hz, h₄, h₅, h₆, h₇⟩ := pick_four hf 1 x y (x+y) hb
  change x ∉ M at h₁
  change y ∉ M at h₂
  change x+y ∉ M at h₃
  apply h x y z (fill' h₁ _) (fill' h₂ _) (fill' h₄ _) (fill' h₃ _)
    (fill' h₅ _) (fill' h₆ _) (fill' h₇ _)
  all_goals simp only [map_add, hx, hy, hz]; decide

lemma quarters_stability (h : CubeFree A) (hd : 749/1000 ≤ dens A) :
    ∃ φ : G →+ Plane, Surjective φ ∧ A ⊆ nonzero φ := by
  have hz : 0 ∈ approx A := by
    rw [mem_approx, rho_eq, show link A 0 = A by ext; simp]
    linarith
  have hsub := approx_diff h hd
  have he : (stab (approx A)).index = 4 := index_four (approx_size h hd) hz
    ((dens_mono hsub).trans (by rw [compl_dens]; linarith))
  let H := stab (approx A)
  have hm (x : G) (hx : x ∈ A) : x ∉ H :=
    fun hy => mem_compl.mp (hsub (stab_subset ⟨0, hz⟩ hy)) hx
  have hn : ¬ IsAddCyclic (G ⧸ H) := by
    intro hc
    obtain ⟨φ, hf, hk⟩ := cyclic_map H he hc
    apply exclude_four h hd hf
    intro x hx
    rw [mem_nonzero, ne_eq, ← AddMonoidHom.mem_ker, hk]
    exact hm _ hx
  let := Fintype.ofFinite (G ⧸ H)
  obtain ⟨f, hf⟩ := plane_of_pgroup ⟨2, H.index_eq_card.symm.trans he⟩ hn
  have hi : Injective f := (Fintype.bijective_iff_surjective_and_card f |>.mpr ⟨hf, by
    rw [← Nat.card_eq_fintype_card, ← H.index_eq_card]
    simpa [Plane, ZMod.card] using he⟩).1
  refine ⟨f.comp (QuotientAddGroup.mk' H), hf.comp (QuotientAddGroup.mk'_surjective H), ?_⟩
  intro x hx
  rw [mem_nonzero, AddMonoidHom.comp_apply, ne_eq, map_eq_zero_iff f hi]
  exact mt (QuotientAddGroup.eq_zero_iff _).mp (hm _ hx)

end GroupCubes
